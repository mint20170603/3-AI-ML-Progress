# -*- coding: utf-8 -*-
"""Infers function starts and ranges from the instruction database.

usage: python -I -B -X utf8 funcs.py <bindb.pkl> <exe> <out_funcs.pkl>
in other tools: from funcs import load_funcs
"""
import sys, os, re, pickle, bisect, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pe import PE
from bindb import load_db, BinDB

DIRECT_RE = re.compile(r"^0x([0-9a-f]+)$")


class FuncDB:
    def __init__(self):
        self.starts = []  # sorted function starts
        self.end = {}  # start -> end of the code (without trailing padding and jump tables)
        self.callers = {}  # start -> [addresses of call instructions]
        self.ptr_refs = {}  # start -> [addresses in data sections that refer to it] (virtual tables and so on)
        self.kind = {}            # start -> 'call' / 'ptr' / 'both' / 'jmp' ...

    def func_of(self, addr):
        i = bisect.bisect_right(self.starts, addr) - 1
        if i < 0:
            return None
        s = self.starts[i]
        return s

    def next_start(self, start):
        i = bisect.bisect_right(self.starts, start)
        return self.starts[i] if i < len(self.starts) else None


def build(dbpath, exepath, outpath):
    db = load_db(dbpath)
    if not db.addrs:
        sys.exit("%s has no instructions" % dbpath)
    pe = PE(exepath)
    fdb = FuncDB()
    call_t = {}
    jmp_t = {}
    for a in db.addrs:
        n, mn, ops = db.insns[a]
        if mn == "call" or mn.startswith("j"):
            m = DIRECT_RE.match(ops)
            if m:
                t = int(m.group(1), 16)
                if db.text_lo <= t < db.text_hi and t in db.insns:
                    (call_t if mn == "call" else jmp_t).setdefault(t, []).append(a)
    # pointers in data sections to instruction starts in .text
    ptr_t = {}
    for s in pe.sections:
        if s.name not in (".rdata", ".data"):
            continue
        base = pe.image_base + s.vaddr
        raw = pe.data[s.raw_off:s.raw_off + s.raw_size]
        for off in range(0, len(raw) - 3, 4):
            v = struct.unpack_from("<I", raw, off)[0]
            if db.text_lo <= v < db.text_hi and v in db.insns:
                ptr_t.setdefault(v, []).append(base + off)
    # pointers as immediates in .text (push offset func / mov reg, offset func)
    imm_t = {}
    for a in db.addrs:
        n, mn, ops = db.insns[a]
        if mn in ("push", "mov", "lea", "cmp") and "0x" in ops:
            m = re.search(r"(?:^|,\s*)0x([0-9a-f]+)$", ops)
            if m:
                v = int(m.group(1), 16)
                if db.text_lo <= v < db.text_hi and v in db.insns:
                    imm_t.setdefault(v, []).append(a)

    def looks_like_start(a):
        """Is there padding, ret or jmp before a, so that a is not reached from above?"""
        i = bisect.bisect_left(db.addrs, a)
        if i == 0:
            return True
        p = db.addrs[i - 1]
        pn, pmn, pops = db.insns[p]
        if p + pn != a:
            return True  # data or a gap in front
        return pmn in ("int3", "ret", "retn", "jmp", "nop") or (pmn == "lea" and False)

    starts = set(call_t)
    for t in ptr_t:
        if looks_like_start(t):
            starts.add(t)
    for t in imm_t:
        if looks_like_start(t) and (t & 0xF) == 0:
            starts.add(t)
    # jump targets: a 16-byte aligned target after padding also counts as a function (tail call)
    for t in jmp_t:
        if (t & 0xF) == 0 and looks_like_start(t):
            i = bisect.bisect_left(db.addrs, t)
            p = db.addrs[i - 1] if i else None
            if p is not None and db.insns[p][1] == "int3":
                starts.add(t)
    # ---- Sequential split: follow the branch targets from each start to infer the range.  The first instruction after the
    # range is a new function. ----
    known = sorted(starts)
    jt_by_insn = {}
    TBL_RE = re.compile(r"jmp\b")
    for a in db.addrs:
        n, mn, ops = db.insns[a]
        if mn == "jmp" and "[" in ops:
            m = re.search(r"0x([0-9a-f]+)\]", ops)
            if m:
                t = int(m.group(1), 16)
                if t in db.jump_tables:
                    jt_by_insn[a] = db.jump_tables[t]
    unref = 0
    pos_i = 0
    addrs = db.addrs
    N = len(addrs)
    seq_starts = set()
    while pos_i < N:
        # skip padding
        while pos_i < N and db.insns[addrs[pos_i]][1] in ("int3",):
            pos_i += 1
        if pos_i >= N:
            break
        S = addrs[pos_i]
        seq_starts.add(S)
        ki = bisect.bisect_right(known, S)
        limit = known[ki] if ki < len(known) else db.text_hi
        maxt = S
        i = pos_i
        end_i = None
        while i < N and addrs[i] < limit:
            a = addrs[i]
            n, mn, ops = db.insns[a]
            if mn.startswith("j"):
                m = DIRECT_RE.match(ops)
                if m:
                    t = int(m.group(1), 16)
                    if S <= t < limit and t > maxt:
                        maxt = t
                elif a in jt_by_insn:
                    for e in jt_by_insn[a]:
                        if S <= e < limit and e > maxt:
                            maxt = e
            nxt_i = i + 1
            nxt = addrs[nxt_i] if nxt_i < N else db.text_hi
            if mn in ("ret", "retn", "jmp", "int3"):
                if maxt < nxt:
                    end_i = nxt_i
                    break
            i = nxt_i
        if end_i is None:
            end_i = i
        pos_i = max(end_i, pos_i + 1)
    for s_ in seq_starts:
        if s_ not in starts:
            unref += 1
            starts.add(s_)
    fdb.starts = sorted(starts)
    for s in fdb.starts:
        k = []
        if s in call_t:
            k.append("call")
        if s in ptr_t:
            k.append("ptr")
        if s in imm_t:
            k.append("imm")
        if s in jmp_t:
            k.append("jmp")
        fdb.kind[s] = "+".join(k) if k else "unref"
        fdb.callers[s] = call_t.get(s, [])
        fdb.ptr_refs[s] = ptr_t.get(s, [])
    # end of a function: before the next start, without trailing int3 padding and data
    for idx, s in enumerate(fdb.starts):
        nxt = fdb.starts[idx + 1] if idx + 1 < len(fdb.starts) else db.text_hi
        end = s
        for (a, n, mn, ops) in db.iter_range(s, nxt):
            if mn != "int3":
                end = a + n
        fdb.end[s] = end
    aligned = sum(1 for s in fdb.starts if (s & 0xF) == 0)
    print("function starts: %d (16-byte aligned: %d), unreferenced-after-padding: %d" % (len(fdb.starts), aligned, unref))
    print("  via call: %d, via data ptr: %d, via imm: %d" % (
        len(call_t), sum(1 for s in fdb.starts if s in ptr_t), sum(1 for s in fdb.starts if s in imm_t)))
    with open(outpath, "wb") as f:
        pickle.dump(fdb, f, protocol=pickle.HIGHEST_PROTOCOL)
    print("saved", outpath)


def load_funcs(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def main():
    import funcs as _self  # makes pickle record the module name instead of __main__
    _self.build(*repo.arguments(__doc__, 3)[:3])


if __name__ == "__main__":
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import repo
    repo.run(main)
