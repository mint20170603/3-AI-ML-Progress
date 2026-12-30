# -*- coding: utf-8 -*-
"""Turns the linear disassembly of llvm-objdump into structured data and stores it (pickle).
After data inside .text (jump tables of switch statements) a linear disassembly gets out of step.  So all jump tables
are located first, their bytes are marked as data, and decoding starts again at the end of each table.

usage: python -I -B -X utf8 bindb.py <text.asm> <exe> <out.pkl> <objdump.exe>
in other tools: from bindb import load_db
<text.asm> needs the bytes of every instruction.  work/original-db/original.dis does not have them.
"""
import sys, os, re, pickle, bisect, struct, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pe import PE

LINE_RE = re.compile(r"^\s*([0-9a-f]+):\s((?:[0-9a-f]{2} )*[0-9a-f]{2})\s*\t(.*\S.*)$")
ABS_MEM_RE = re.compile(r"\[([^\]]*)\]")
HEX_RE = re.compile(r"0x([0-9a-f]+)")


def parse_asm_text(text):
    """Returns [(addr, length, mnemonic, operands)]."""
    out = []
    for line in text.splitlines():
        m = LINE_RE.match(line)
        if not m:
            continue
        addr = int(m.group(1), 16)
        nbytes = len(m.group(2).split())
        rest = m.group(3).strip()
        if "\t" in rest:
            mn, ops = rest.split("\t", 1)
        else:
            mn, ops = rest, ""
        ops = re.sub(r"\s*<[^>]*>", "", ops).strip()
        out.append((addr, nbytes, mn.strip(), ops))
    return out


def complete(listing, pe, lo, hi):
    """Has a listing all instructions from lo to hi, one behind the other, with the bytes of this program?
    llvm-objdump writes only dots for a longer run of zeros."""
    at, dots = lo, False
    for line in listing.splitlines():
        m = LINE_RE.match(line)
        if not m:
            dots = line.strip() == "..."
            continue
        addr, code = int(m.group(1), 16), bytes.fromhex(m.group(2))
        if dots and addr > at and not any(pe.read(at, addr - at) or b"?"):
            at = addr
        if addr != at or pe.read(addr, len(code)) != code:
            return False
        at, dots = addr + len(code), False
    return at == hi


class BinDB:
    def __init__(self):
        self.insns = {}        # addr -> (len, mnem, ops)
        self.addrs = []  # sorted instruction addresses
        self.text_lo = 0
        self.text_hi = 0
        self.data_ranges = []  # [(lo, hi, kind)] data inside .text (jump tables)
        self.jump_tables = {}  # table_addr -> [targets]  (dword tables)
        self.byte_tables = {}  # table_addr -> bytes

    def finalize(self):
        self.addrs = sorted(self.insns)

    def iter_range(self, lo, hi):
        i = bisect.bisect_left(self.addrs, lo)
        while i < len(self.addrs) and self.addrs[i] < hi:
            a = self.addrs[i]
            yield (a,) + self.insns[a]
            i += 1

    def prev_insns(self, a, count):
        """Returns the count instructions before a, in ascending order."""
        i = bisect.bisect_left(self.addrs, a)
        res = []
        for j in range(max(0, i - count), i):
            x = self.addrs[j]
            res.append((x,) + self.insns[x])
        return res

    def in_data(self, a):
        i = bisect.bisect_right(self._dlo, a) - 1
        return i >= 0 and self.data_ranges[i][0] <= a < self.data_ranges[i][1]

    def index_data(self):
        self.data_ranges.sort()
        self._dlo = [r[0] for r in self.data_ranges]


def redisasm(objdump, exe, start, stop):
    r = subprocess.run([objdump, "-d", "--x86-asm-syntax=intel", "--print-imm-hex", "--section=.text",
                        "--start-address=0x%x" % start, "--stop-address=0x%x" % stop, exe],
                       capture_output=True, text=True, check=True)
    return parse_asm_text(r.stdout)


def find_tables(db, pe):
    """Finds all memory operands with an absolute address inside .text, and infers the kind and length of the table there.
    Returns {addr: (kind, size_bytes)}."""
    refs = {}   # table addr -> set of (kind, insn addr)
    for a in db.addrs:
        n, mn, ops = db.insns[a]
        if "[" not in ops:
            continue
        for mm in ABS_MEM_RE.finditer(ops):
            inner = mm.group(1)
            for hm in HEX_RE.finditer(inner):
                v = int(hm.group(1), 16)
                if db.text_lo <= v < db.text_hi:
                    # the hexadecimal number must be a displacement, not a scale factor
                    kind = "dword" if ("4*" in inner or "*4" in inner) else ("byte" if "byte ptr" in ops else "other")
                    refs.setdefault(v, set()).add((kind, a))
    tables = {}
    for t in sorted(refs):
        kinds = {k for k, _ in refs[t]}
        if "dword" in kinds:
            # read consecutive pointers into .text
            ents = []
            p = t
            while True:
                v = pe.u32(p)
                if v is None or not (db.text_lo <= v < db.text_hi):
                    break
                # do not run into the start of another table
                if p != t and p in refs:
                    break
                ents.append(v)
                p += 4
            if ents:
                tables[t] = ("dword", len(ents) * 4, ents)
        elif "byte" in kinds:
            tables[t] = ("byte", None, None)  # the length is inferred later
        else:
            tables[t] = ("other", None, None)
    # Byte table: use the limit of the cmp before the referring instruction if there is one; otherwise read up to the first
    # byte that is clearly no index.
    for t, (kind, size, ents) in list(tables.items()):
        if kind != "byte":
            continue
        bound = None
        for k, ia in refs[t]:
            if k != "byte":
                continue
            prev = db.prev_insns(ia, 10)
            for (pa, pn, pmn, pops) in reversed(prev):
                if pmn == "cmp":
                    m = re.search(r",\s*0x([0-9a-f]+)$", pops)
                    if m:
                        bound = int(m.group(1), 16) + 1
                    break
            if bound:
                break
        # upper limit: the next table, or a function start at a 16-byte boundary
        nxt = [x for x in refs if x > t]
        limit = min(nxt) if nxt else t + 0x400
        if bound is None or t + bound > limit:
            # scan: index bytes are normally below 0x80
            p = t
            while p < limit and (pe.u8(p) or 0) < 0x80 and pe.u8(p) != 0xCC:
                p += 1
            bound = p - t
        tables[t] = ("byte", bound, pe.read(t, bound))
    return tables


def build(asm_path, exe_path, out_path, objdump):
    pe = PE(exe_path)
    with open(asm_path, "r", encoding="latin1") as f:
        listing = f.read()
    db = BinDB()
    text = [s for s in pe.sections if s.name == ".text"][0]
    db.text_lo = pe.image_base + text.vaddr
    db.text_hi = db.text_lo + text.vsize
    if not complete(listing, pe, db.text_lo, db.text_hi):
        sys.exit("%s is not a complete listing of the code of %s with the bytes of every instruction" % (asm_path, exe_path))
    for a, n, mn, ops in parse_asm_text(listing):
        db.insns[a] = (n, mn, ops)
    db.finalize()
    print("instructions (linear sweep):", len(db.addrs))

    done_ends = set()
    for rnd in range(12):
        tables = find_tables(db, pe)
        # merge into data ranges
        rngs = []
        for t, (kind, size, ents) in tables.items():
            if size:
                rngs.append((t, t + size, kind))
        rngs.sort()
        merged = []
        for lo, hi, kind in rngs:
            if merged and lo <= merged[-1][1]:
                merged[-1] = (merged[-1][0], max(merged[-1][1], hi), merged[-1][2])
            else:
                merged.append((lo, hi, kind))
        changed = 0
        for lo, hi, kind in merged:
            # remove instructions that start in a data range or reach into one
            i = bisect.bisect_left(db.addrs, lo - 15)
            dels = []
            while i < len(db.addrs) and db.addrs[i] < hi:
                a = db.addrs[i]
                n = db.insns[a][0]
                if a + n > lo and a < hi:
                    dels.append(a)
                i += 1
            need_redis = False
            for a in dels:
                n = db.insns[a][0]
                if a < lo:
                    # An instruction before a table reaches into it: usually the table was inferred too long, or decoding was out of step
                    # before.  Keep it, but report it.
                    print("  WARN insn %x(+%d) overlaps table start %x" % (a, n, lo))
                    continue
                if a + n > hi:
                    need_redis = True
                del db.insns[a]
                changed += 1
            if hi not in db.insns and hi < db.text_hi:
                need_redis = True
            if need_redis and hi not in done_ends:
                done_ends.add(hi)
                new = redisasm(objdump, exe_path, hi, min(hi + 0x200, db.text_hi))
                for a, n, mn, ops in new:
                    if a in db.insns and db.insns[a] == (n, mn, ops):
                        break
                    # remove old instructions that overlap [a, a+n)
                    for oa in range(a - 15, a + n):
                        if oa in db.insns and oa != a:
                            on = db.insns[oa][0]
                            if oa < a + n and oa + on > a:
                                del db.insns[oa]
                    db.insns[a] = (n, mn, ops)
                    changed += 1
            db.finalize()
        print("round %d: tables %d, data ranges %d, changes %d" % (rnd, len(tables), len(merged), changed))
        if not changed:
            break
    tables = find_tables(db, pe)
    db.data_ranges = []
    for t, (kind, size, ents) in sorted(tables.items()):
        if not size:
            continue
        db.data_ranges.append((t, t + size, kind))
        if kind == "dword":
            db.jump_tables[t] = ents
        elif kind == "byte":
            db.byte_tables[t] = ents
    db.index_data()
    # check: the targets of all direct calls and jumps are instruction starts
    targets = {}
    for a in db.addrs:
        n, mn, ops = db.insns[a]
        if mn == "call" or mn.startswith("j"):
            m = re.match(r"^0x([0-9a-f]+)$", ops)
            if m:
                t = int(m.group(1), 16)
                if db.text_lo <= t < db.text_hi:
                    targets.setdefault(t, []).append(a)
    bad = sorted(t for t in targets if t not in db.insns)
    print("final instructions:", len(db.addrs), " dword tables:", len(db.jump_tables),
          " byte tables:", len(db.byte_tables))
    print("direct targets:", len(targets), " not on boundary:", len(bad))
    for t in bad[:40]:
        print("   bad target %x  from %s" % (t, ", ".join("%x" % x for x in targets[t][:4])))
    # targets in jump tables must be instruction starts as well
    badjt = [(t, e) for t, ents in db.jump_tables.items() for e in ents if e not in db.insns]
    print("jump table entries not on boundary:", len(badjt))
    for t, e in badjt[:20]:
        print("   table %x entry %x" % (t, e))
    with open(out_path, "wb") as f:
        pickle.dump(db, f, protocol=pickle.HIGHEST_PROTOCOL)
    print("saved", out_path)


def load_db(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def main():
    import bindb as _self  # makes pickle record the module name instead of __main__
    text, exe, out, objdump = repo.arguments(__doc__, 4)[:4]
    if not os.path.isfile(objdump):
        sys.exit("missing: " + objdump)
    _self.build(text, exe, out, os.path.abspath(objdump))  # Windows does not start a program from a relative path with a /


if __name__ == "__main__":
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import repo
    repo.run(main)
