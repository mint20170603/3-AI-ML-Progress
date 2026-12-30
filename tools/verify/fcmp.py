# -*- coding: utf-8 -*-
"""Compares the machine code of the rebuilt executable with the original, function by function.

verify.py runs the first two steps, so start with "verify.py" or "verify.py --build work/build".  <folder> is the output
folder that verify.py prints, such as work/verify.  It is not the folder of the build.

  fcmp.py prep  --dir <folder>     disassembles the rebuilt image, reads its map and listings, writes ours.pkl
  fcmp.py run   --dir <folder>     compares everything, writes fcmp.tsv and prints totals
  fcmp.py list  --dir <folder> [--st D] [--file Board] [--name Update] [--min 0.9] [--max 1.0] [--sort ratio|size|addr|nd]
                                   lists functions from fcmp.tsv: address, result, similarity, sizes, name, source line, notes.
                                   Functions without an address comment are not in it.  compare_builds.py lists them
  fcmp.py show  --dir <folder> <part of a name | original address> [...] [--full] [--raw] [--ctx N]
                                   prints a function: "-" only in the original, "+" only in the build
  fcmp.py showpair --dir <folder> <original address> <our name | our address> [...]
                                   the same for two functions that you name
  fcmp.py stats --dir <folder>     counts the kinds of differences in all functions with the result D

Before prep, the folder needs PlantsVsZombies.exe, PlantsVsZombies.map and the listings in cod/.
run, show, showpair and stats also read the databases of the original, which original_db.py makes.

Method:
  - The listings (.cod) written during linking give the source file and first line of each of our functions.
    The source has the original address of a function in a //0x... comment above it.  Together they pair the two.
  - llvm-objdump disassembles both images.  For the loose comparison, addresses in operands are replaced by a
    placeholder for their section, and the instructions are aligned.  For the strict comparison, the target of
    each aligned operand is checked.  Functions and global variables use a table from our symbol to the original
    address: annotated functions give it directly, the rest is learned by a vote over all aligned instructions.
    Strings and floating-point constants are compared by content, imports by name.
Results: M identical; m identical instructions with a reference that cannot be confirmed; O identical
instructions with a different target or constant; D different instructions; X we have no such function.
M allows other bytes where an instruction holds an address or a distance, because both images have their functions and
data at different places.  show gives the number of such instructions, and --raw prints them: "o" is the instruction of
the original, "b" the one of the build.
"""
import os, sys, re, pickle, struct, bisect, subprocess, difflib, ctypes, argparse, time, collections, csv

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import repo  # noqa: E402
from pe import PE
import bindb as bindb_mod
import funcs as funcs_mod
import srcdb as srcdb_mod
import original_db

ROOT = str(repo.path("src"))
ORIG_EXE = str(repo.path("original_exe"))
OBJDUMP = str(repo.path("llvm_bin") / "llvm-objdump.exe")

# ---------------------------------------------------------------- helpers
_dbghelp = None
_und_cache = {}

def undname(name, flags=0x1000):
    """Decorated name -> readable name (flags 0x1000 = name only)."""
    global _dbghelp
    key = (name, flags)
    if key in _und_cache:
        return _und_cache[key]
    res = name
    if name.startswith("?"):
        try:
            if _dbghelp is None:
                _dbghelp = ctypes.WinDLL("dbghelp.dll")
            buf = ctypes.create_string_buffer(2048)
            n = _dbghelp.UnDecorateSymbolName(name.encode("latin1"), buf, 2048, flags)
            if n:
                res = buf.value.decode("latin1")
        except Exception:
            pass
    _und_cache[key] = res
    return res

def bdir_of(folder):
    return os.path.abspath(folder)

# ---------------------------------------------------------------- map
MAP_RE = re.compile(r"^\s*([0-9a-f]{4}):([0-9a-f]{8})\s+(\S+)\s+([0-9a-f]{8})\s(.)\s(.)\s?(.*)$")

def parse_map(path):
    syms = []   # (addr, name, is_func, obj)
    with open(path, "r", encoding="latin1") as f:
        for ln in f:
            m = MAP_RE.match(ln)
            if not m:
                continue
            seg = int(m.group(1), 16)
            if seg == 0:
                continue
            addr = int(m.group(4), 16)
            syms.append((addr, m.group(3), m.group(5) == "f", m.group(7).strip()))
    return syms

# ---------------------------------------------------------------- cod
COD_INSN = re.compile(r"^  ([0-9a-f]{5})\t((?:[0-9a-f]{2} )*[0-9a-f]{2})\s*\t\s*(\S+)")
COD_CONT = re.compile(r"^\t((?:[0-9a-f]{2} )*[0-9a-f]{2})\s*(\t|$)")
# An instruction with more than five bytes takes two lines or more, and its mnemonic stands on the last one.
COD_WRAP = re.compile(r"^  [0-9a-f]{5}\t(?:[0-9a-f]{2} )*[0-9a-f]{2}\s*$")
# With five-digit line numbers the listing has no space in front of the colon ("; 10002: {"), so the pattern needs
# \s* there.  With \s+ every function after line 10000 of a file would be missed.
COD_LINE = re.compile(r"^; (\d+)\s*: ?(.*)$")
COD_PROC = re.compile(r"^(\S+)\s+PROC\b")
COD_ENDP = re.compile(r"^(\S+)\s+ENDP\b")
COD_REGARG = re.compile(r"^; (_\w+\$) = (\w+)\s*$")

class Proc:
    __slots__ = ("name", "obj", "file", "line", "size", "code_size", "lines", "regargs", "files")

def parse_cod(path, obj):
    procs = []
    cur = None
    cur_file = None
    cur_line = 0
    last = None  # previous instruction: [off, nbytes, is_data]
    in_x = False  # inside a text$x segment (unwind funclets and __ehhandler: counted separately, not part of the body)
    def commit():
        if last is None or cur is None:
            return
        e = last[0] + last[1]
        if e > cur.size:
            cur.size = e
        if not last[2] and e > cur.code_size:
            cur.code_size = e
    with open(path, "r", encoding="mbcs", errors="replace") as f:
        start = None  # the first lines of an instruction that goes on in the next line
        for ln in f:
            if start is not None:
                m = COD_CONT.match(ln)
                if m:
                    ln = start + " " + ln[1:]
                start = None
            if COD_WRAP.match(ln):
                start = ln.rstrip()
                continue
            if ln.startswith("; File "):
                cur_file = ln[7:].strip()
                if cur is not None and cur.file is None and not cur.lines:
                    cur.file = cur_file
                continue
            if cur is None:
                m = COD_PROC.match(ln)
                if m and not ln.startswith(("EXTRN", "PUBLIC")):
                    cur = Proc()
                    cur.name = m.group(1)
                    cur.obj = obj
                    cur.file = cur_file
                    cur.line = 0
                    cur.size = 0
                    cur.code_size = 0
                    cur.lines = []      # (offset, file, line)
                    cur.regargs = []
                    cur_line = 0
                    last = None
                    in_x = False
                continue
            if ln.startswith("text$x") or ln.startswith("_TEXT"):
                if "SEGMENT" in ln:
                    commit()
                    last = None
                    in_x = ln.startswith("text$x")
                elif "ENDS" in ln:
                    commit()
                    last = None
                continue
            m = COD_INSN.match(ln)
            if m:
                commit()
                if in_x:
                    last = None
                    continue
                off = int(m.group(1), 16)
                nb = len(m.group(2).split())
                mn = m.group(3)
                last = [off, nb, mn in ("DD", "DB", "DW", "DQ")]
                cur.lines.append((off, cur_file, cur_line))
                continue
            m = COD_CONT.match(ln)
            if m and last is not None:
                last[1] += len(m.group(1).split())
                continue
            m = COD_LINE.match(ln)
            if m:
                cur_line = int(m.group(1))
                if cur.line == 0:
                    cur.line = cur_line
                    cur.file = cur_file
                continue
            m = COD_REGARG.match(ln)
            if m:
                cur.regargs.append("%s=%s" % (m.group(1), m.group(2)))
                continue
            m = COD_ENDP.match(ln)
            if m:
                commit()
                procs.append(cur)
                cur = None
                last = None
    return procs

# ---------------------------------------------------------------- relocations
def parse_relocs(pe):
    rva, size = pe.dirs[5] if len(pe.dirs) > 5 else (0, 0)
    out = []
    if not rva:
        return out
    off = pe.rva2off(rva)
    end = off + size
    d = pe.data
    while off < end:
        page, blk = struct.unpack_from("<II", d, off)
        if blk == 0:
            break
        for i in range((blk - 8) // 2):
            e = struct.unpack_from("<H", d, off + 8 + i * 2)[0]
            if e >> 12 == 3:
                out.append(pe.image_base + page + (e & 0xFFF))
        off += blk
    out.sort()
    return out

# ---------------------------------------------------------------- prep
class Ours:
    pass

def cmd_prep(a):
    bdir = bdir_of(a.dir)
    exe = os.path.join(bdir, "PlantsVsZombies.exe")
    t0 = time.time()
    asm = os.path.join(bdir, "text.asm")
    with open(asm, "wb") as f:
        subprocess.run([OBJDUMP, "-d", "--x86-asm-syntax=intel", "--print-imm-hex", "--section=.text", exe],
                       stdout=f, check=True)
    log = os.path.join(bdir, "prep.log")
    old = sys.stdout
    with open(log, "w", encoding="utf-8") as lf:
        sys.stdout = lf
        try:
            bindb_mod.build(asm, exe, os.path.join(bdir, "bindb.pkl"), OBJDUMP)
            srcdb_mod.build(ROOT, os.path.join(bdir, "srcdb.pkl"))
        finally:
            sys.stdout = old
    os.remove(asm)
    o = Ours()
    o.syms = parse_map(os.path.join(bdir, "PlantsVsZombies.map"))
    o.procs = []
    cdir = os.path.join(bdir, "cod")
    for fn in sorted(os.listdir(cdir)):
        if fn.endswith(".cod"):
            o.procs.extend(parse_cod(os.path.join(cdir, fn), fn[:-4]))
    pe = PE(exe)
    o.relocs = parse_relocs(pe)
    with open(os.path.join(bdir, "ours.pkl"), "wb") as f:
        pickle.dump(o, f, protocol=pickle.HIGHEST_PROTOCOL)
    print("prep done in %.1fs: %d map symbols, %d procs in cod, %d relocs  (log: %s)" % (
        time.time() - t0, len(o.syms), len(o.procs), len(o.relocs), repo.show(log)))

# ---------------------------------------------------------------- loading both sides
BRANCH = re.compile(r"^(call|jmp|j[a-z]+|loop[a-z]*)$")
HEXRE = re.compile(r"(?<![\w.])(-?)0x([0-9a-f]+)")

class Side:
    """One executable: instruction database, sections and memory reads."""
    def __init__(self, exe, db):
        self.pe = PE(exe)
        self.db = db
        ib = self.pe.image_base
        self.secs = [(ib + s.vaddr, ib + s.vaddr + max(s.vsize, s.raw_size), s.name) for s in self.pe.sections]
        self.lo = self.secs[0][0]
        self.hi = max(s[1] for s in self.secs)
        self.imports = self.pe.imports()
        self._cls = {".text": "T", ".rdata": "R", ".data": "D"}

    def cls(self, v):
        for lo, hi, nm in self.secs:
            if lo <= v < hi:
                return self._cls.get(nm, "S")
        return "?"

    def insns(self, start, end):
        return list(self.db.iter_range(start, end))


class World:
    def __init__(self, tag):
        self.tag = tag
        self.bdir = bdir_of(tag)
        if not os.path.isfile(os.path.join(self.bdir, "ours.pkl")):
            raise SystemExit("%s has no ours.pkl.  Give the output folder of verify.py, such as work/verify, not a build folder."
                             % repo.show(self.bdir))
        self.odir = str(original_db.use())
        with open(os.path.join(self.bdir, "ours.pkl"), "rb") as f:
            self.o = pickle.load(f)
        self.ours = Side(os.path.join(self.bdir, "PlantsVsZombies.exe"),
                         bindb_mod.load_db(os.path.join(self.bdir, "bindb.pkl")))
        self.orig = Side(ORIG_EXE, bindb_mod.load_db(os.path.join(self.odir, "bindb.pkl")))
        self.fdb = funcs_mod.load_funcs(os.path.join(self.odir, "funcs.pkl"))
        self.src = srcdb_mod.load_src(os.path.join(self.bdir, "srcdb.pkl"))
        self.old_src = srcdb_mod.load_src(os.path.join(self.odir, "srcdb.pkl"))
        # our symbols
        self.sym_addrs = []
        self.addr_names = collections.defaultdict(list)
        self.name_addr = {}
        self.is_func = {}
        for addr, name, isf, obj in self.o.syms:
            self.addr_names[addr].append(name)
            self.name_addr.setdefault(name, addr)
            if isf:
                self.is_func[addr] = True
        self.sym_addrs = sorted(self.addr_names)
        self.relocs = self.o.relocs
        # functions in the listings
        self.proc_by_name = {}
        for p in self.o.procs:
            self.proc_by_name.setdefault(p.name, p)
        # source functions by file
        self.src_by_file = collections.defaultdict(list)
        for f in self.src.funcs:
            self.src_by_file[f.file.lower()].append(f)
        self.orig_names = {}
        for f in self.old_src.funcs:
            for ad in f.addrs:
                self.orig_names.setdefault(ad, f.name)
        for f in self.src.funcs:
            for ad in f.addrs:
                self.orig_names[ad] = f.name
        self.link()
        self.s2a = {}  # our address -> original address (symbol table)
        self.a2a = {}  # unnamed static data: our address -> original address, learned address by address (see check_ref)
        self.alias = {}  # our symbol -> note: the original address it was given belongs to another of our symbols (see find_aliases)
        self.a2a_dup = {}  # rejected pairs of unnamed data: our address -> (original address, reason) (see find_a2a_dups)
        self.endref = {}  # our symbol -> (previous symbol, original address): an immediate reference to its start is really the end of the previous array (see find_aliases)
        self.ambig = {}  # our symbol -> original address: shares that address with another symbol, owner unknown; references to it are unconfirmed
        self.ivotes = collections.defaultdict(collections.Counter)  # the part of votes that comes from immediates (not inside [ ])
        self.votes = collections.defaultdict(collections.Counter)  # votes of references that hit the start of a symbol
        self.ovotes = collections.defaultdict(collections.Counter)  # votes of the other references, as start = original value - offset
        self.avotes = collections.defaultdict(collections.Counter)  # data references that do not hit the start of a symbol: votes per address
        # ends of unnamed arrays (see find_a2a_ends):
        self.a2a_end = {}  # our address -> (array start pn, original address, [voting functions]): an immediate reference to it is the end of the previous unnamed array
        self.acmp = collections.defaultdict(collections.Counter)  # the part of avotes that comes from immediates of cmp
        self.avoters = collections.defaultdict(set)  # (our address, original address) -> functions that cast these votes (original addresses)
        self.immrefs = collections.defaultdict(set)  # function (original address) -> our addresses that it refers to as immediates
        self.cur_fn = None  # the function that compare() works on (original address)
        self.named_end = {}  # named_end_of: (address of our symbol, original value) -> (start of the unnamed array, function)
        self.folded = {}  # same_orig_code: (address of our symbol, original value) -> (learned original address, function)
        # displacements in front of a table base, for addresses that share an original address (see pre_base_of and find_a2a_dups):
        self.a2a_pre = {}  # our address -> (the named symbol after it, original address): a scaled memory operand that refers to it means "base of that table minus a constant"
        self.aidx = collections.defaultdict(collections.Counter)  # the part of avotes that comes from scaled memory operands (not immediates)
        for pr in self.pairs:
            self.s2a[pr["ours"]] = pr["orig"]
        self.seed = dict(self.s2a)

    def load_tables(self):
        """Reads the tables that the last run learned (used by show, stats and similar commands)."""
        for nm in ("s2a", "a2a", "alias", "endref", "ambig", "a2a_end", "a2a_pre"):
            sp = os.path.join(self.bdir, nm + ".pkl")
            if os.path.exists(sp):
                with open(sp, "rb") as f:
                    setattr(self, nm, pickle.load(f))

    # ---- pair the listed functions with source functions and original addresses
    def src_of_proc(self, p):
        if not p.file or not p.line:
            return None
        fp = p.file.lower().replace("/", "\\")
        root = ROOT.lower() + "\\"
        if not fp.startswith(root):
            return None
        rel = fp[len(root):].replace("\\", "/")
        # Several functions can share a line.  Those whose plain name begins the decorated name come first, then the shortest one.
        fits = [f for f in self.src_by_file.get(rel, ()) if f.line <= p.line <= f.end_line]
        return min(fits, key=lambda f: (not p.name.startswith("?%s@" % f.simple), f.end_line - f.line), default=None)

    def link(self):
        self.pairs = []          # dict(orig, ours, name, proc, src)
        self.unlinked = []  # functions of the game source in the listings without an address comment
        seen_orig = {}
        dtor_del = {}  # class name -> original address of the deleting destructor
        for p in self.o.procs:
            if p.name not in self.name_addr:
                continue
            f = self.src_of_proc(p)
            if f is None:
                continue
            addr = self.name_addr[p.name]
            if not f.addrs:
                self.unlinked.append((p, f))
                continue
            # An address outside the original .text, such as a constant mentioned in the comment, is not a function address.
            faddrs = [x for x in f.addrs if 0x401000 <= x < 0x652000]
            if not faddrs:
                self.unlinked.append((p, f))
                continue
            oa = faddrs[-1]
            if len(f.addrs) >= 2 and p.name.startswith("??1"):
                dtor_del[p.name[3:].split("@@")[0]] = f.addrs[0]
            if oa in seen_orig:
                continue  # several instances of a template: take only the first
            seen_orig[oa] = p.name
            self.pairs.append(dict(orig=oa, ours=addr, name=f.name, proc=p, src=f))
        # deleting destructors (made by the compiler, so the listing has no line number for them)
        for cls, oa in dtor_del.items():
            for pre in ("??_G", "??_E"):
                for nm, ad in self.name_addr.items():
                    if nm.startswith(pre + cls + "@@") and oa not in seen_orig:
                        seen_orig[oa] = nm
                        self.pairs.append(dict(orig=oa, ours=ad, name=cls + "::`deleting dtor'",
                                               proc=self.proc_by_name.get(nm), src=None))
        # Member functions that the compiler generates, such as ??0 of a class without a declared constructor.  The source has
        # no definition, so there is no address comment and no line number, and the two steps above miss them.
        # They are paired by fcmp_implicit.tsv: decorated name, original address (hexadecimal) and name to show, tab-separated.
        # Nothing happens if the build lacks the symbol, or a comment has already paired the address.
        ip = os.path.join(HERE, "fcmp_implicit.tsv")
        if not os.path.exists(ip):
            raise SystemExit("missing: %s.  Without it, some functions would stay unpaired." % ip)
        with open(ip, encoding="utf-8") as fh:
            for ln in fh:
                t = ln.rstrip("\r\n").split("\t")
                if len(t) < 3 or ln.startswith("#"):
                    continue
                nm, oa = t[0], int(t[1], 16)
                if nm in self.name_addr and oa not in seen_orig:
                    seen_orig[oa] = nm
                    self.pairs.append(dict(orig=oa, ours=self.name_addr[nm], name=t[2],
                                           proc=self.proc_by_name.get(nm), src=None))
        self.pairs.sort(key=lambda d: d["orig"])
        linked = {d["orig"] for d in self.pairs}
        self.missing = []  # annotated functions without a separate body on our side (inlined or dropped)
        for f in self.src.funcs:
            for ad in f.addrs:
                if ad not in linked and 0x401000 <= ad < 0x652000:
                    self.missing.append((ad, f))
        self.missing.sort(key=lambda t: t[0])

    # ---- extent of functions
    def ours_range(self, addr, proc):
        if proc is not None and proc.size:
            return addr, addr + proc.code_size, addr + proc.size
        i = bisect.bisect_right(self.sym_addrs, addr)
        nxt = self.sym_addrs[i] if i < len(self.sym_addrs) else addr + 16
        return addr, nxt, nxt

    def orig_range(self, addr):
        end = self.fdb.end.get(addr)
        nxt = self.fdb.next_start(addr)
        if end is None:
            end = nxt if nxt else addr + 16
        if nxt is None:
            nxt = end
        return addr, end, max(nxt, end)

    def ours_sym(self, v):
        """Address -> (start of the symbol, offset, name)."""
        if v in self.addr_names:
            return v, 0, self.addr_names[v][0]
        i = bisect.bisect_right(self.sym_addrs, v) - 1
        if i < 0:
            return v, 0, None
        b = self.sym_addrs[i]
        return b, v - b, self.addr_names[b][0]

    def has_reloc(self, a, n):
        i = bisect.bisect_left(self.relocs, a)
        return i < len(self.relocs) and self.relocs[i] < a + n

# ---------------------------------------------------------------- normalising and comparing
def norm(side, ins, fstart, fend_total):
    """Returns (keys, refs).  keys[i] is the text for the loose comparison, refs[i] the address operands of that instruction."""
    keys, refs = [], []
    for (a, n, mn, ops) in ins:
        r = []
        def rep(m):
            if m.group(1):
                return m.group(0)
            v = int(m.group(2), 16)
            if fstart <= v < fend_total:
                return "@+%x" % (v - fstart)
            if side.lo <= v < side.hi:
                r.append(v)
                return "@" + side.cls(v)
            return m.group(0)
        keys.append(mn + " " + HEXRE.sub(rep, ops))
        refs.append(r)
    return keys, refs

def cstr(side, v, wide=False, limit=4096):
    d = side.pe.read(v, limit)
    if d is None:
        return None
    if wide:
        for i in range(0, len(d) - 1, 2):
            if d[i] == 0 and d[i + 1] == 0:
                return d[:i + 2]
        return d
    i = d.find(b"\0")
    return d[:i + 1] if i >= 0 else d

def head_same(w, vo, vn, n=6):
    """Do the first n instructions of both functions agree when constants are ignored?"""
    def head(side, v):
        out = []
        for i in side.insns(v, v + 64)[:n]:
            if not out and i[0] != v:
                return None
            out.append((i[2], _NUM.sub("#", i[3])))
            if i[2] in ("ret", "jmp"):  # the function ends here (another one follows)
                break
        return out
    ho, hn = head(w.orig, vo), head(w.ours, vn)
    return bool(ho) and ho == hn

def find_aliases(w):
    """Two of our symbols were given the same original address.  The table is learned by a vote over what the aligned
    instructions refer to.  So a symbol that occurs only where the original refers to something else is given the
    address of that other thing, and its references would count as equal.
    (Example: TodMalloc called malloc where the original calls operator new[].  The game code used _malloc only there,
    so _malloc was given the address of operator new[], and TodAllocator::Grow and FindGlobalAllocator looked identical.)
    Only groups without address comments are handled (library functions, global data).  For functions, the one whose
    first instructions match the original wins; for data, the one with more votes.  The loser is recorded in alias, and
    references to it count as different.  Groups with annotated functions are left alone, because several instances of
    a template may rightly share one original address."""
    rev = collections.defaultdict(list)
    for b, o in w.s2a.items():
        rev[o].append(b)
    w.alias = {}
    w.endref = {}
    w.ambig = {}
    for o, bs in sorted(rev.items()):
        if len(bs) < 2 or any(b in w.seed for b in bs):
            continue
        votes = {b: sum(w.votes[b].values()) + sum(w.ovotes[b].values()) for b in bs}
        if w.orig.cls(o) == "T":
            good = [b for b in bs if head_same(w, o, b)]
            if len(good) != 1:
                # The owner cannot be found.  All references of this group count as unconfirmed.
                if AMBIG_RULE:
                    for b in bs:
                        w.ambig[b] = o
                continue
            owner = good[0]
        else:
            # First check for the end of an array.  "for (p = gArr; p < gArr + N; p++)" compiles to cmp reg, <end of gArr>.
            # On our side that address is the start of variable B, which follows gArr, so these references look like references
            # to B and vote for it.  If the original has another variable after gArr, B is given the address of that variable and
            # collides with its real owner.
            # (Example: the end of gChallengeDefs is gZombieWaves on our side and gArtChallengeWallnut (6A3260) in the original.
            #   gZombieWaves is really at 6A34E8.)
            # Conditions: all votes of B for o are immediates (not memory operands in [ ]), and o equals the original address of
            # the previous symbol plus the distance of the two symbols on our side.
            # Such a symbol goes into endref.  The other votes then decide its own pair, and an immediate reference to its start with
            # the original value o counts as equal, because it refers to the end of the previous array.
            if END_RULE:
                for b in bs:
                    i = bisect.bisect_left(w.sym_addrs, b)
                    p = w.sym_addrs[i - 1] if i > 0 else None
                    if p is None or w.ours.cls(p) != w.ours.cls(b):
                        continue
                    pexp = w.s2a.get(p)
                    if pexp is not None and pexp + (b - p) == o and w.votes[b][o] > 0 and w.ivotes[b][o] == w.votes[b][o]:
                        w.endref[b] = (p, o)
                        rest = collections.Counter(w.votes[b])
                        del rest[o]
                        if rest:
                            w.s2a[b] = rest.most_common(1)[0][0]
                        else:
                            del w.s2a[b]
                bs = [b for b in bs if b not in w.endref]
                if len(bs) < 2:
                    continue
            owner = max(bs, key=lambda b: votes[b])
            if sum(1 for b in bs if votes[b] == votes[owner]) > 1:
                # Equal votes: the owner is unknown.  All references of this group count as unconfirmed.
                if AMBIG_RULE:
                    for b in bs:
                        w.ambig[b] = o
                continue
        for b in bs:
            if b != owner:
                w.alias[b] = undname(w.addr_names[owner][0]) if owner in w.addr_names else "%x" % owner

# Switches for two rules.  They are normally on; turning one off shows how many functions it affects.
END_RULE = True
AMBIG_RULE = True
A2A_END_RULE = True  # ends of unnamed arrays (find_a2a_ends)

def is_imm_ref(ops, v):
    """Does address v appear in the operands as an immediate (not inside [ ])?"""
    k = ops.find("0x%x" % v)
    if k < 0:
        return False
    return ops.rfind("[", 0, k) <= ops.rfind("]", 0, k)

def find_a2a_ends(w):
    """Ends of unnamed arrays (END_RULE of find_aliases, for data without names).
    "for (p = table; p != table + N; p++)" compiles to cmp reg, <end of table>.  If the table has no name, its end vn
    is just an unnamed address on our side, and the vote per address (avotes) gives it the original end of the table, vo.
    If the original has another variable right after the table and that variable is elsewhere on our side, two different
    addresses are given vo, and find_a2a_dups rejects both.
    (Example: the 72-byte colour table of GameButton::GameButton is at 6A1A00 to 6A1A48 in the original, with
      cmp ebx,6A1A48 at 447DC1.  There, 6A1A48 is also gDefLoadResPaths (DefinitionLoadImage, 443CB0:
      mov eax,[ebp+6A1A48]).  On our side the two are not neighbours.)
    All conditions must hold:
      (1) all votes of vn for vo are immediates of cmp instructions;
      (2) another of our addresses pn < vn has a known pair (unnamed data: one-to-one in a2a without a clash with a
          named symbol; otherwise: the pair of a named symbol plus the offset), and original(pn) + (vn - pn) == vo;
      (3) at least one voting function also refers to pn as an immediate (start and end of the loop in one function).
    Then the pair goes into w.a2a_end.  These votes do not count for vn itself (the other votes decide; without any there
    is no pair), so vn takes no part in the check of find_a2a_dups.  An immediate reference to vn with the original value
    vo counts as equal (see check_ref)."""
    w.a2a_end = {}
    if not A2A_END_RULE:
        return
    rev = collections.Counter(w.a2a.values())
    named = set(w.s2a.values())
    def orig_of(pn):
        if pn in w.avotes:  # unnamed data: must be one-to-one without a clash with a named symbol
            po = w.a2a.get(pn)
            if po is None or rev[po] != 1 or po in named:
                return None
            return po
        base, off, name = w.ours_sym(pn)  # otherwise: the pair of a named symbol plus the offset
        if name is None or base in w.alias or base in w.ambig:
            return None
        exp = w.s2a.get(base)
        return None if exp is None else exp + off
    for vn in sorted(w.avotes):
        for vo, cnt in sorted(w.avotes[vn].items()):
            if cnt <= 0 or w.acmp[vn][vo] != cnt:
                continue  # condition (1)
            fns = sorted(w.avoters[(vn, vo)])
            hit = None
            for fn in fns:  # condition (3): look for pn only among the immediates of the voting functions
                for pn in sorted(w.immrefs.get(fn, ()), reverse=True):
                    if pn < vn:
                        po = orig_of(pn)
                        if po is not None and po + (vn - pn) == vo:  # condition (2)
                            hit = pn
                            break
                if hit is not None:
                    break
            if hit is None:
                continue
            w.a2a_end[vn] = (hit, vo, fns)
            rest = collections.Counter(w.avotes[vn])
            del rest[vo]
            top = rest.most_common(2)
            if top and (len(top) == 1 or top[0][1] > top[1][1]):
                w.a2a[vn] = top[0][0]
            else:
                w.a2a.pop(vn, None)
            break

A2A_PRE_RULE = True  # displacements in front of a table base, for addresses that share an original address (pre_base_of)
_SCALED_IDX = re.compile(r"\[[^\]]*\b[248]\*e[a-z]{2}\b[^\]]*\]|\[[^\]]*\be[a-z]{2}\*[248]\b[^\]]*\]")

def pre_base_of(w, vn, vo, limit=0x100):
    """Displacements in front of a table base, for addresses that share an original address with another one.
    In "table[index - 1].member" the -1 is folded into the displacement, so the address in the instruction is "base of
    the table minus a constant", in front of the table.  In the original this can be the address of another variable,
    while the distance of the two differs on our side because of alignment padding.  Two of our addresses are then given
    the same original address, and find_a2a_dups rejects both.
    (Example: lea r,[8*r + gChallengeDefs - 18h], from the inlined GetCurrentChallengeDef.  In the original,
      6A2BA0 - 18h = 6A2B88 is also the address of the last element of gCreditsTiming, an immediate at 434D23 in
      CreditScreen::GetTiming.  On our side 68CC40 - 18h = 68CC28, while that element is at 68CC20: the padding before
      gChallengeDefs is 4 bytes in the original and 12 bytes on our side.)
    Both conditions must hold (only groups from find_a2a_dups are looked at):
      (1) all votes of vn for vo come from scaled memory operands (factor 2, 4 or 8), none from an immediate;
      (2) the first named symbol s after vn is at most limit bytes away, its pair is certain (not in alias, ambig or
          endref), and original(s) - (s - vn) == vo, so both sides use the same negative displacement from the base.
    Returns s in this case.  vn then goes into w.a2a_pre and leaves the group; if one address remains there, it is paired as
    usual.  A scaled memory operand that refers to vn with the original value vo counts as equal (see check_ref)."""
    c = w.avotes.get(vn)
    if not c or c[vo] <= 0 or w.aidx[vn][vo] != c[vo]:
        return None  # condition (1)
    i = bisect.bisect_right(w.sym_addrs, vn)
    if i >= len(w.sym_addrs):
        return None
    s = w.sym_addrs[i]
    d = s - vn
    if d <= 0 or d > limit or s in w.alias or s in w.ambig or s in w.endref:
        return None
    exp = w.s2a.get(s)
    if exp is None or exp - d != vo:
        return None  # condition (2)
    return s

def find_a2a_dups(w):
    """Checks the pairs of unnamed static data (a2a) for collisions.  a2a is learned by a vote per address: "in aligned
    instructions our address vn stands where the original has vo".  This makes all references to one vn agree with each
    other, but it does not make different vn have different vo.  In two cases the pair is no evidence:
      (1) two of our addresses are given the same original address, so at least one of them stands for something else;
      (2) the original address is also that of a named symbol (a value of s2a): the original refers to that symbol, while
          our side refers to unnamed data after another symbol.
    These addresses are removed from a2a, and their references count as unconfirmed (m), not as equal.  They are recorded
    in w.a2a_dup: our address -> (original address, reason)."""
    w.a2a_dup = {}
    w.a2a_pre = {}
    rev = collections.defaultdict(list)
    for vn, vo in w.a2a.items():
        rev[vo].append(vn)
    for vo, vns in rev.items():
        if len(vns) >= 2:
            # First take displacements in front of a table base out of the group (see pre_base_of).  Only groups with several owners
            # are looked at, so the rule cannot change the result of a build without such groups.
            if A2A_PRE_RULE:
                for vn in list(vns):
                    s = pre_base_of(w, vn, vo)
                    if s is not None:
                        w.a2a_pre[vn] = (s, vo)
                        vns.remove(vn)
            if len(vns) < 2:
                continue
            for vn in vns:
                w.a2a_dup[vn] = (vo, "many-to-one: ours " + ", ".join("%x" % x for x in sorted(vns)))
    for vn in w.a2a_pre:  # a2a_pre decides these addresses, so they are not kept in a2a
        del w.a2a[vn]
    named = collections.defaultdict(list)
    for b, o in w.s2a.items():
        named[o].append(b)
    for vn, vo in w.a2a.items():
        if vo in named and vn not in w.a2a_dup:
            b = named[vo][0]
            w.a2a_dup[vn] = (vo, "orig address belongs to named symbol %s" % (
                undname(w.addr_names[b][0]) if b in w.addr_names else "%x" % b))
    for vn in w.a2a_dup:
        del w.a2a[vn]

def same_tiny_func(w, vo, vn, limit=24):
    """Are both sides identical, instruction by instruction, from vo and vn to the first ret, without jumps, calls or relocated operands?"""
    io = w.orig.insns(vo, vo + limit)
    inn = w.ours.insns(vn, vn + limit)
    if not io or not inn or io[0][0] != vo or inn[0][0] != vn:
        return False
    for k in range(min(len(io), len(inn))):
        a, b = io[k], inn[k]
        if a[1] != b[1] or a[2] != b[2] or a[3] != b[3]:
            return False
        if w.has_reloc(b[0], b[1]) or a[2] == "call" or (a[2].startswith("j")):
            return False
        if a[2] == "ret":
            return True
    return False

FOLDED_RULE = True  # the linker folded functions into one on our side where the original has two identical copies (same_orig_code)

def same_orig_code(w, oa, ob, vn):
    """Our address vn has several names, because the linker folded functions with equal contents into one.  It is already
    paired with the original address oa, but at this place the original refers to ob.  If the original functions at oa and
    ob are identical instruction by instruction, independent of position, this reference means the same code and counts as equal.
    (Example: one body of vector<T*>::erase served three vector types on our side and was paired with 541620, while
      DataSync::ResetPointerTable refers to 442920 in the original.)
    The compared range is our function up to the next symbol; it ends early if both sides reach int3 padding.
    Every instruction must have the same length and mnemonic.  Targets of branches and calls must be the same address, or lie
    inside their own functions at the same offset.  Other operands must have the same text (both copies are in one image, so
    absolute addresses can be compared directly)."""
    if not FOLDED_RULE or oa is None or oa == ob:
        return False
    i = bisect.bisect_right(w.sym_addrs, vn)
    size = (w.sym_addrs[i] - vn) if i < len(w.sym_addrs) else 0
    if size <= 0 or size > 0x4000:
        return False
    ia, ib = w.orig.insns(oa, oa + size), w.orig.insns(ob, ob + size)
    if not ia or not ib or ia[0][0] != oa or ib[0][0] != ob:
        return False
    seen_end = False
    for a, b in zip(ia, ib):
        if a[2] == "int3" and b[2] == "int3":
            return seen_end
        if a[1] != b[1] or a[2] != b[2] or (a[0] - oa) != (b[0] - ob):
            return False
        if BRANCH.match(a[2]) and re.match(r"^0x[0-9a-f]+$", a[3]) and re.match(r"^0x[0-9a-f]+$", b[3]):
            ta, tb = int(a[3], 16), int(b[3], 16)
            if ta != tb and not (oa <= ta < oa + size and ta - oa == tb - ob):
                return False
        elif a[3] != b[3]:
            return False
        if a[2] in ("ret", "jmp"):
            seen_end = True
    return seen_end

NAMED_END_RULE = True  # the start of a named symbol is used as the end of the previous unnamed array (named_end_of)

def named_end_of(w, vn, vo):
    """The start of a named symbol vn is used by cmp reg, <immediate>, and the original value vo is not the pair of vn
    (the case of find_a2a_ends in which the end happens to be a named symbol).
    "for (p = table; p < table + N; p++)" compiles to cmp reg, <end of table>.  If the table has no name (a static array)
    and a named variable follows it on our side, this cmp looks like a reference to that variable.  The original has
    something else after the table, so the reference would count as different.  That is a difference in the order of
    .data, not in the code.
    (Example: gRenderHead[256] of TodDrawStringMatrix is at 6A8568 to 6A8968 in the original, with cmp eax,6A8968 at
      51252F.  On our side its end is the start of gGlobalAllocators; in the original it is gRenderTail.)
    All conditions must hold (checked only in the last pass, without a vote):
      (1) the instruction is cmp and vn appears as an immediate (checked by the caller);
      (2) the same function also refers to another of our addresses pn < vn as an immediate, pn is unnamed data, its pair
          a2a[pn] is one-to-one without a clash with a named symbol, and a2a[pn] + (vn - pn) == vo;
      (3) no other named symbol lies between pn and vn (the nearest named symbol before vn is not after pn).
    Returns pn in this case, otherwise None."""
    if not NAMED_END_RULE:
        return None
    rev = collections.Counter(w.a2a.values())
    named = set(w.s2a.values())
    i = bisect.bisect_left(w.sym_addrs, vn)
    prev_named = w.sym_addrs[i - 1] if i > 0 else None
    for pn in sorted(w.immrefs.get(w.cur_fn, ()), reverse=True):
        if pn >= vn or pn not in w.avotes:
            continue
        if prev_named is not None and prev_named > pn:
            continue  # condition (3)
        po = w.a2a.get(pn)
        if po is None or rev[po] != 1 or po in named:
            continue
        if po + (vn - pn) == vo:  # condition (2)
            return pn
    return None

def check_ref(w, vo, vn, ins_o, ins_n, learn):
    """Strict comparison of one address operand.  vo = value in the original, vn = our value.  Returns 'ok', 'unk' or a description."""
    a, n, mn, ops = ins_n
    is_br = bool(BRANCH.match(mn)) and re.match(r"^0x[0-9a-f]+$", ops) is not None
    if not is_br and not w.has_reloc(a, n):
        return "ok" if vo == vn else "const %x vs %x" % (vo, vn)
    base, off, name = w.ours_sym(vn)
    if name is None:
        return "unk"
    if off != 0 and mn.startswith("f"):
        # Our address is not the start of a symbol: a floating-point constant without a name (a const float variable, or a
        # constant that link-time code generation merged into other read-only data, such as double 1.0 into the aanscalefactor
        # table of libjpeg).  If the instruction has an x87 memory operand with an explicit size and both addresses are in
        # .rdata, the constants are compared by content, as for __real@ below.
        ms = re.search(r"\b(dword|qword) ptr \[", ops)
        if ms and w.orig.cls(vo) == "R" and w.ours.cls(vn) == "R":
            nb = 4 if ms.group(1) == "dword" else 8
            bo = w.orig.pe.read(vo, nb)
            bn = w.ours.pe.read(vn, nb)
            if bo is not None and bo == bn:
                return "ok"
            return "real %s vs %s" % (bo.hex() if bo else "?", bn.hex() if bn else "?")
    if name.startswith("__imp_"):
        imp_o = w.orig.imports.get(vo)
        nm = name[6:].lstrip("_").split("@")[0]
        if imp_o and imp_o[1] == nm:
            return "ok"
        # Functions imported by ordinal (OLEAUT32, WSOCK32) have no name in the import table.  The original only gives
        # "#ordinal", which never equals the name in our map.  If the names differ, the import entries of both images are
        # compared: the same DLL with the same entry ("#ordinal" or name) is the same import.
        imp_n = w.ours.imports.get(vn)
        if imp_o and imp_n and imp_o[0].lower() == imp_n[0].lower() and imp_o[1] == imp_n[1]:
            return "ok"
        return "import %s vs %s" % (imp_o[1] if imp_o else "%x" % vo, nm)
    if name.startswith("??_C@_"):
        wide = name.startswith("??_C@_1")
        so = cstr(w.orig, vo, wide)
        sn = cstr(w.ours, vn, wide)
        if so is not None and so == sn:
            return "ok"
        return "string %r vs %r" % ((so or b"")[:40], (sn or b"")[:40])
    if name.startswith("__real@"):
        nb = 4 if len(name) == 7 + 8 else 8
        bo = w.orig.pe.read(vo, nb)
        bn = w.ours.pe.read(vn, nb)
        if bo == bn:
            return "ok"
        return "real %s vs %s" % (bo.hex() if bo else "?", bn.hex() if bn else "?")
    # Static data without a name (statics in functions, anonymous constant tables) can only be described by the symbol before
    # it, and its order can differ between the images.  If such references voted for the start of that symbol (original value
    # minus offset), they could spoil the pair of the symbol itself.  Therefore:
    #   - only references that hit a symbol start decide the pair of that start; offset votes count only if there are none;
    #   - a data reference that does not hit a start is first compared by its position relative to the symbol (array
    #     elements, members, ends of arrays).  If that differs, the address is treated as a separate unnamed variable, and
    #     its original address is learned from all references to it, which must agree.
    exp = w.s2a.get(base)
    immf = is_imm_ref(ops, vn)  # an immediate, at the start of a symbol or not (used by find_a2a_ends)
    imm = off == 0 and immf
    if learn and immf:
        w.immrefs[w.cur_fn].add(vn)
    if learn and base not in w.seed:
        (w.votes if off == 0 else w.ovotes)[base][vo - off] += 1
        if imm:
            w.ivotes[base][vo] += 1
    if off == 0 and base in w.ambig:
        return "unk"  # shares its original address with another symbol, owner unknown (see find_aliases)
    if imm and base in w.endref and w.endref[base][1] == vo:
        return "ok"  # refers to the end of the previous array on both sides (see find_aliases)
    if exp is not None and exp + off == vo:
        if off == 0 and base in w.alias:
            return "ref %s, but orig %x is %s" % (undname(name), vo, w.alias[base])
        return "ok"
    if off == 0:
        if exp is None:
            return "unk"
        # If the address has several names (equal functions that the linker folded), the pair itself is unreliable: unconfirmed,
        # not an error.  Exception: both targets are small functions that are identical instruction by instruction and
        # independent of position.  The most common case is an empty function with only ret; the original folds all of them into
        # 44F400.  Such references mean the same code and count as equal.
        if len(w.addr_names.get(base, ())) > 1:
            if same_tiny_func(w, vo, vn):
                return "ok"
            if not learn and same_orig_code(w, exp, vo, vn):
                w.folded[(vn, vo)] = (exp, w.cur_fn)
                return "ok"  # the two bodies in the original are identical, and the linker folded them on our side (see same_orig_code)
            return "unk"
        if not learn and immf and mn == "cmp":
            pn = named_end_of(w, vn, vo)
            if pn is not None:
                w.named_end[(vn, vo)] = (pn, w.cur_fn)
                return "ok"  # refers to the end of the previous unnamed array on both sides (see named_end_of)
        return "ref %s -> %x, orig %x" % (undname(name), exp, vo)
    # Not at the start of a symbol: only data is paired per address.  A reference into the middle of a function stays unconfirmed.
    if w.ours.cls(vn) == "T" or w.orig.cls(vo) == "T":
        return "unk"
    if learn:
        w.avotes[vn][vo] += 1
        if immf and mn == "cmp":
            w.acmp[vn][vo] += 1
        w.avoters[(vn, vo)].add(w.cur_fn)
        if not immf and _SCALED_IDX.search(ops):
            w.aidx[vn][vo] += 1
    if immf and vn in w.a2a_end and w.a2a_end[vn][1] == vo:
        return "ok"  # refers to the end of the previous unnamed array on both sides (see find_a2a_ends)
    if not immf and vn in w.a2a_pre and w.a2a_pre[vn][1] == vo and _SCALED_IDX.search(ops):
        return "ok"  # refers to the base of the following table minus a constant on both sides (see pre_base_of)
    if w.a2a.get(vn) == vo:
        return "ok"
    return "unk"

_REG32 = re.compile(r"\b(e[abcd]x|e[sd]i|e[sb]p)\b")
_REG8 = re.compile(r"\b([abcd][lh])\b")
_REG16 = re.compile(r"\b([abcd]x|[sd]i|[sb]p)\b")
_NUM = re.compile(r"(?<![\w@])-?0x[0-9a-f]+|@\+[0-9a-f]+")

def _regnorm(k):
    k = _REG32.sub("R", k)
    k = _REG8.sub("B", k)
    k = _REG16.sub("W", k)
    return _NUM.sub("#", k)

def tables_of(side, lo, hi):
    out = []
    for t in sorted(side.db.jump_tables):
        if lo <= t < hi:
            out.append(("d", t - lo, tuple(e - lo for e in side.db.jump_tables[t])))
    for t in sorted(side.db.byte_tables):
        if lo <= t < hi:
            out.append(("b", t - lo, bytes(side.db.byte_tables[t])))
    return out

def extend_tables(side, code_end, total):
    """The function database of the original does not include jump tables at the end of a function (the code ends at ret).
    Tables of dwords or bytes that follow the code, with at most 3 bytes of padding between, are added to the function.
    Then the operand of jmp [4*reg+table] is normalised and the contents of the table are compared."""
    end = code_end
    tabs = sorted(list(side.db.jump_tables) + list(side.db.byte_tables))
    while True:
        i = bisect.bisect_left(tabs, end)
        if i >= len(tabs) or tabs[i] - end > 3:
            break
        t = tabs[i]
        end = t + (4 * len(side.db.jump_tables[t]) if t in side.db.jump_tables else len(side.db.byte_tables[t]))
    return max(total, end) if end != code_end else total

def extend_catch(w, os_, oe, ot, ns, ne):
    """The function database of the original (funcs.py) treats catch blocks (pointers in the exception tables, kind 'ptr')
    and the places they return to (immediates, kind 'imm') as new starts, so the original function is cut off before its
    catch block.  Our PROC in the listing includes the catch blocks, and the two ranges would have different lengths.
    (Example: ProfileMgr::Load, 46ABC0, would have 369 bytes in the original and 446 bytes on our side; the difference is
    the catch block from 46AD31.)
    The original range is extended over such blocks only if our map has a __catch$ symbol at the same offset, and at most to
    our size."""
    if (ne - ns) <= (oe - os_):
        return oe, ot
    kind = w.fdb.kind
    cur = oe
    last = None
    while (cur - os_) < (ne - ns) and kind.get(cur) in ("ptr", "imm") and not w.fdb.callers.get(cur):
        if last is None:
            names = w.addr_names.get(ns + (cur - os_), ())
            if not any(n.startswith("__catch$") for n in names):
                break
        end = w.fdb.end.get(cur)
        if end is None or end <= cur:
            break
        last = cur
        cur = end
    if last is None:
        return oe, ot
    nxt = w.fdb.next_start(last)
    return cur, max(nxt, cur) if nxt else cur

_PAD_OPS = {("nop", ""), ("int3", ""), ("mov", "edi, edi"), ("lea", "ecx, [ecx]"), ("lea", "esp, [esp]"),
            ("lea", "ebx, [ebx]"), ("lea", "esi, [esi]"), ("lea", "edi, [edi]")}

def strip_pad(ins):
    """Removes padding instructions after the last ret or jmp of a function.  They stand before the jump tables and are not part of its contents."""
    n = len(ins)
    while n > 1 and ((ins[n - 1][2] == "int3") or (
            (ins[n - 1][2], ins[n - 1][3].strip()) in _PAD_OPS and
            (ins[n - 2][2] in ("ret", "jmp") or (ins[n - 2][2], ins[n - 2][3].strip()) in _PAD_OPS))):
        n -= 1  # int3 at the end of a function is always padding (for example after call __CxxThrowException)
    return ins[:n]

# Count through the last retained instruction, before the separately checked trailing tables.  Never change the
# instruction slices, learning, votes, table comparison or verdict to obtain these lengths.
def code_lengths(w, os_, oe, ot, ns, ne, nt, io, inn, to, tn):
    so, sn = oe - os_, ne - ns
    if so == sn:
        return so, sn
    end_o = io[-1][0] + io[-1][1] - os_ if io else -1
    end_n = inn[-1][0] + inn[-1][1] - ns if inn else -1
    top = max(so, sn)
    proof = []
    pad = data = 0

    def finish(reason, sizes):
        log = getattr(w, "length_audit", None)
        if log is not None:
            log.append(("%X" % os_, "%X" % ns, so, sn, *sizes, end_o, end_n, pad, data,
                        reason, ",".join(proof) or "-"))
        return sizes

    def keep(reason):
        return finish("retain-" + reason, (so, sn))

    if end_o <= 0 or end_o != end_n or end_o > min(so, sn):
        return keep("different-code-ends")
    if top > min(ot - os_, nt - ns) or to != tn:
        return keep("extent-or-tables")
    # Every byte between the code end and the longer reported end must
    # be accounted for on BOTH sides. A jump table contains relocated
    # destinations: compare relative entries, not raw absolute addresses.
    slots = {}
    for kind, delta, values in to:
        size = len(values) * (4 if kind == "d" else 1)
        if delta >= top or delta + size <= end_o:
            continue
        if not size or delta < end_o or delta + size > top or delta in slots:
            return keep("split-table")
        slots[delta] = (kind, values, size)
    p = end_o
    while p < top:
        if p in slots:
            kind, values, step = slots.pop(p)
            for side, start in ((w.orig, os_), (w.ours, ns)):
                raw = side.pe.read(start + p, step)
                if not raw or len(raw) != step:
                    return keep("unreadable-table")
                got = (tuple(v[0] - start for v in struct.iter_unpack("<I", raw))
                       if kind == "d" else raw)
                if got != values:
                    return keep("table-bytes")
            proof.append("+%d:%s:%d" % (p, kind, step))
            data += step
        else:
            x = w.orig.db.insns.get(os_ + p)
            y = w.ours.db.insns.get(ns + p)
            if not x or x != y or (x[1], x[2].strip()) not in _PAD_OPS:
                return keep("not-paired-padding")
            step = x[0]
            if not (0 < step <= top - p):
                return keep("split-padding")
            raw = w.orig.pe.read(os_ + p, step)
            if not raw or len(raw) != step or raw != w.ours.pe.read(ns + p, step):
                return keep("padding-bytes")
            proof.append("+%d:%s:%s" % (p, x[1], raw.hex()))
            pad += step
        p += step
    if slots or pad + data != top - end_o:
        return keep("coverage")
    return finish("padding+tables" if data else "padding", (end_o, end_n))


def compare(w, pr, learn=False, want_ops=False):
    oa, na = pr["orig"], pr["ours"]
    w.cur_fn = oa
    os_, oe, ot = w.orig_range(oa)
    ns, ne, nt = w.ours_range(na, pr["proc"])
    oe, ot = extend_catch(w, os_, oe, ot, ns, ne)
    ot = extend_tables(w.orig, oe, ot)
    io = w.orig.insns(os_, oe)
    inn = w.ours.insns(ns, ne)
    if not inn or inn[0][0] != ns:
        inn = bindb_mod.redisasm(OBJDUMP, w.ours.pe_path if hasattr(w.ours, "pe_path") else
                                 os.path.join(w.bdir, "PlantsVsZombies.exe"), ns, ne)
    io = strip_pad(io)
    inn = strip_pad(inn)
    ko, ro = norm(w.orig, io, os_, ot)
    kn, rn = norm(w.ours, inn, ns, nt)
    res = dict(orig=oa, ours=na, name=pr["name"], so=oe - os_, sn=ne - ns, no=len(io), nn=len(inn), notes=[])
    if ko == kn:
        ratio = 1.0
        ops = [("equal", 0, len(ko), 0, len(kn))]
    else:
        sm = difflib.SequenceMatcher(None, ko, kn, autojunk=False)
        ratio = sm.ratio()
        ops = sm.get_opcodes()
    bad, unk = 0, 0
    for tag, i1, i2, j1, j2 in ops:
        if tag != "equal":
            continue
        # Learn symbols only from functions that align as a whole or from long equal runs, so that misaligned pairs do not spoil the votes.
        lrn = learn and (ratio == 1.0 or (i2 - i1) >= 12)
        for k in range(i2 - i1):
            a_, b_ = ro[i1 + k], rn[j1 + k]
            for x in range(min(len(a_), len(b_))):
                r = check_ref(w, a_[x], b_[x], io[i1 + k], inn[j1 + k], lrn)
                if r == "unk":
                    unk += 1
                elif r != "ok":
                    bad += 1
                    if len(res["notes"]) < 6:
                        res["notes"].append("+%x %s" % (inn[j1 + k][0] - ns, r))
    to = tables_of(w.orig, os_, ot)
    tn = tables_of(w.ours, ns, nt)
    tab_ok = (to == tn)
    if not tab_ok:
        res["notes"].append("jump tables differ")
    res["ratio"] = ratio
    res["bad"] = bad
    res["unk"] = unk
    # Kind of difference: L = the same set of instructions in another order or block layout; R = the same set when register
    # names and constants are ignored (register allocation or stack offsets, mostly caused by the calling convention of a
    # called function); S = instructions were really added or removed.
    nd = 0
    for tag, i1, i2, j1, j2 in ops:
        if tag != "equal":
            nd += max(i2 - i1, j2 - j1)
    res["nd"] = nd
    if ratio == 1.0 and len(ko) == len(kn):
        res["cls"] = "-"
    elif collections.Counter(ko) == collections.Counter(kn):
        res["cls"] = "L"
    elif collections.Counter(_regnorm(k) for k in ko) == collections.Counter(_regnorm(k) for k in kn):
        res["cls"] = "R"
    else:
        res["cls"] = "S"
    if ratio == 1.0 and len(ko) == len(kn):
        res["st"] = "M" if (bad == 0 and unk == 0 and tab_ok) else ("m" if bad == 0 and tab_ok else "O")
    else:
        res["st"] = "D"
    if not learn and res["so"] != res["sn"]:
        res["so"], res["sn"] = code_lengths(w, os_, oe, ot, ns, ne, nt, io, inn, to, tn)
    if want_ops:
        res["detail"] = (io, inn, ko, kn, ops, os_, ns)
    return res

def learn_and_run(w):
    """Two passes: the first votes for symbol pairs, the second compares strictly.
    Every aligned reference votes, whether it agrees with the table or not, so one pass of voting is enough and the majority decides."""
    w.votes.clear()
    w.ovotes.clear()
    w.avotes.clear()
    w.ivotes.clear()
    w.acmp.clear()
    w.avoters.clear()
    w.immrefs.clear()
    w.aidx.clear()
    w.named_end = {}
    w.folded = {}
    w.a2a_pre = {}
    w.a2a_end = {}
    w.endref = {}
    w.ambig = {}
    w.s2a = dict(w.seed)
    w.a2a = {}
    for pr in w.pairs:
        compare(w, pr, learn=True)
    for base, c in w.votes.items():  # references that hit the start of a symbol
        w.s2a[base] = c.most_common(1)[0][0]
    for base, c in w.ovotes.items():  # symbols whose start is never referenced: use the offset votes
        if base not in w.s2a:
            w.s2a[base] = c.most_common(1)[0][0]
    for vn, c in w.avotes.items():  # unnamed data: the pair with the most votes; no pair if the votes are equal
        top = c.most_common(2)
        if len(top) == 1 or top[0][1] > top[1][1]:
            w.a2a[vn] = top[0][0]
    find_aliases(w)
    find_a2a_ends(w)
    find_a2a_dups(w)
    return [compare(w, pr) for pr in w.pairs]

def cmd_run(a):
    w = World(a.dir)
    if repo.sha256(os.path.join(w.bdir, "srcdb.pkl")) != repo.sha256(os.path.join(w.odir, "srcdb.pkl")):
        raise SystemExit("The source changed between the steps.  Run verify.py again.")
    t0 = time.time()
    res = learn_and_run(w)
    by = {r["orig"]: r for r in res}
    path = os.path.join(w.bdir, "fcmp.tsv")
    # Keep the previous result, to show which functions stopped matching.
    prev = {}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            f.readline()
            for ln in f:
                q = ln.rstrip("\n").split("\t")
                prev[q[0]] = (q[1], float(q[2]), q[7])
        import shutil
        shutil.copyfile(path, os.path.join(w.bdir, "fcmp_prev.tsv"))
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("orig\tst\tratio\tsize_o\tsize_n\tins_o\tins_n\tname\tours\tsrc\tnote\tcls\tnd\n")
        for pr in w.pairs:
            r = by[pr["orig"]]
            s = pr["src"]
            f.write("%06X\t%s\t%.4f\t%d\t%d\t%d\t%d\t%s\t%08X\t%s\t%s\t%s\t%d\n" % (
                r["orig"], r["st"], r["ratio"], r["so"], r["sn"], r["no"], r["nn"], r["name"], r["ours"],
                ("%s:%d" % (s.file, s.line)) if s else "", "; ".join(r["notes"]), r["cls"], r["nd"]))
        for ad, fn in w.missing:
            f.write("%06X\tX\t0\t0\t0\t0\t0\t%s\t\t%s:%d\t\t-\t0\n" % (ad, fn.name, fn.file, fn.line))
    with open(os.path.join(w.bdir, "s2a.pkl"), "wb") as f:
        pickle.dump(w.s2a, f)
    with open(os.path.join(w.bdir, "a2a.pkl"), "wb") as f:
        pickle.dump(w.a2a, f)
    with open(os.path.join(w.bdir, "alias.pkl"), "wb") as f:
        pickle.dump(w.alias, f)
    for b, nm in sorted(w.alias.items()):
        print("   alias: ours %s is matched to an original address that belongs to %s" % (
            undname(w.addr_names[b][0]) if b in w.addr_names else "%x" % b, nm))
    def _nm(b):
        return undname(w.addr_names[b][0]) if b in w.addr_names else "%x" % b
    for nm_ in ("endref", "ambig"):
        with open(os.path.join(w.bdir, nm_ + ".pkl"), "wb") as f:
            pickle.dump(getattr(w, nm_), f)
    for b, (p, o) in sorted(w.endref.items()):
        print("   s2a: immediate references to the start of ours %s (orig value %x) are the end of %s; %s itself -> %s" % (
            _nm(b), o, _nm(p), _nm(b), ("%x" % w.s2a[b]) if b in w.s2a else "unknown"))
    for b, o in sorted(w.ambig.items()):
        print("   s2a: ours %s shares orig %x with another symbol and the owner cannot be decided; references to it count as unconfirmable" % (
            _nm(b), o))
    with open(os.path.join(w.bdir, "a2a_end.pkl"), "wb") as f:
        pickle.dump(w.a2a_end, f)
    for vn, (pn, vo, fns) in sorted(w.a2a_end.items()):
        print("   a2a: immediate references to unnamed ours %x (orig value %x) are the end of the unnamed array at ours %x; referenced by %s; %x itself -> %s" % (
            vn, vo, pn, ", ".join("%06X %s" % (fn, w.orig_names.get(fn, "?")) for fn in fns),
            vn, ("%x" % w.a2a[vn]) if vn in w.a2a else "unknown"))
    with open(os.path.join(w.bdir, "a2a_pre.pkl"), "wb") as f:
        pickle.dump(w.a2a_pre, f)
    for vn, (s, vo) in sorted(w.a2a_pre.items()):
        print("   a2a: scaled-index references to unnamed ours %x (orig value %x) are %s - 0x%x on both sides (orig base %x); referenced by %s" % (
            vn, vo, _nm(s), s - vn, w.s2a[s],
            ", ".join("%06X %s" % (fn, w.orig_names.get(fn, "?")) for fn in sorted(w.avoters[(vn, vo)]))))
    with open(os.path.join(w.bdir, "a2a_dup.pkl"), "wb") as f:
        pickle.dump(w.a2a_dup, f)
    for vn, (vo, why) in sorted(w.a2a_dup.items()):
        print("   a2a: unnamed data ours %x -> orig %x is not usable (%s); references to it count as unconfirmable" % (
            vn, vo, why))
    for (vn, vo), (pn, fn) in sorted(w.named_end.items()):
        print("   a2a: cmp-immediate reference to named ours %s (%x, orig value %x) is the end of the unnamed array at ours %x (orig %x); referenced by %06X %s" % (
            _nm(vn), vn, vo, pn, w.a2a[pn], fn, w.orig_names.get(fn, "?")))
    for (vn, vo), (exp, fn) in sorted(w.folded.items()):
        print("   s2a: reference to folded ours %s (%x) with orig value %x counts as matching: orig %x and %x are identical code; referenced by %06X %s" % (
            _nm(vn), vn, vo, exp, vo, fn, w.orig_names.get(fn, "?")))
    print("   a2a: %d unnamed-data addresses matched one-to-one, %d rejected" % (len(w.a2a), len(w.a2a_dup)))
    cnt = collections.Counter(r["st"] for r in res)
    ccls = collections.Counter(r["cls"] for r in res if r["st"] == "D")
    tot = len(res) + len(w.missing)
    print("== %s: %d annotated functions: M %d  m %d  O %d  D %d  X(missing) %d   [%.1fs]" % (
        repo.show(a.dir), tot, cnt["M"], cnt["m"], cnt["O"], cnt["D"], len(w.missing), time.time() - t0))
    so = sum(r["so"] for r in res)
    sm = sum(r["so"] for r in res if r["st"] in ("M", "m"))
    wr = sum(r["so"] * r["ratio"] for r in res)
    print("   bytes (orig, linked funcs): %d; in matching funcs: %d (%.1f%%); size-weighted similarity %.1f%%" % (
        so, sm, 100.0 * sm / max(so, 1), 100.0 * wr / max(so, 1)))
    print("   D by kind: layout-only L %d, registers/offsets-only R %d, substantive S %d" % (ccls["L"], ccls["R"], ccls["S"]))
    hist = collections.Counter()
    for r in res:
        if r["st"] == "D":
            hist[min(9, int(r["ratio"] * 10))] += 1
    print("   D by similarity: " + "  ".join("%d0%%+:%d" % (k, hist[k]) for k in range(9, -1, -1) if hist[k]))
    byfile = collections.defaultdict(collections.Counter)
    for pr in w.pairs:
        fn = pr["src"].file if pr["src"] else "(generated)"
        byfile[fn][by[pr["orig"]]["st"]] += 1
    for ad, fn in w.missing:
        byfile[fn.file]["X"] += 1
    if not a.brief:
        print("   %-36s %5s %5s %5s %5s %5s" % ("file", "M", "m", "O", "D", "X"))
        for fn in sorted(byfile):
            c = byfile[fn]
            print("   %-36s %5d %5d %5d %5d %5d" % (fn, c["M"], c["m"], c["O"], c["D"], c["X"]))
    print("   unlinked procs in game sources (no annotation): %d;  wrote %s" % (
        len(w.unlinked), repo.show(path)))
    if prev:
        good = {"M": 2, "m": 2, "O": 1, "D": 0, "X": 0}
        lost, won = [], []
        for r in res:
            k = "%06X" % r["orig"]
            if k in prev:
                g0, g1 = good[prev[k][0]], good[r["st"]]
                if g1 < g0:
                    lost.append("%s %s (%s->%s %.0f%%)" % (k, r["name"], prev[k][0], r["st"], 100 * r["ratio"]))
                elif g1 > g0:
                    won.append(r["name"])
        print("   vs previous run: newly matching %d, no longer matching %d" % (len(won), len(lost)))
        for x in lost[:25]:
            print("      LOST " + x)

# ---------------------------------------------------------------- output
def sym_text_ours(w, ops):
    def rep(m):
        if m.group(1):
            return m.group(0)
        v = int(m.group(2), 16)
        if w.ours.lo <= v < w.ours.hi:
            b, off, nm = w.ours_sym(v)
            if nm:
                s = undname(nm)
                if nm.startswith("??_C@_"):
                    cs = cstr(w.ours, v, nm.startswith("??_C@_1"), 60) or b""
                    s = repr(cs.rstrip(b"\0").decode("latin1", "replace"))
                return "%s%s" % (s, ("+0x%x" % off) if off else "")
        return m.group(0)
    return HEXRE.sub(rep, ops)

def sym_text_orig(w, ops):
    def rep(m):
        if m.group(1):
            return m.group(0)
        v = int(m.group(2), 16)
        if w.orig.lo <= v < w.orig.hi:
            nm = w.orig_names.get(v)
            if nm:
                return "%s{%x}" % (nm, v)
            imp = w.orig.imports.get(v)
            if imp:
                return "__imp_%s" % imp[1]
            if w.orig.cls(v) == "R":
                cs = cstr(w.orig, v, False, 60)
                if cs and len(cs) > 3 and all(32 <= c < 127 or c in (9, 10, 13) for c in cs[:-1]):
                    return "%r{%x}" % (cs.rstrip(b"\0").decode("latin1"), v)
        return m.group(0)
    return HEXRE.sub(rep, ops)

def find_pairs(w, key):
    out = []
    try:
        ad = int(key, 16)
    except ValueError:
        ad = None
    for pr in w.pairs:
        if ad is not None and pr["orig"] == ad:
            return [pr]
    kl = key.lower()
    exact = [pr for pr in w.pairs if pr["name"].lower() == kl]
    if exact:
        return exact
    return [pr for pr in w.pairs if kl in pr["name"].lower()]

def other_bytes(w, io, inn, ops):
    """{number of an equal instruction in the original: its bytes in both images}, if the bytes differ"""
    out = {}
    for tag, i1, i2, j1, j2 in ops:
        if tag == "equal":
            for k in range(i2 - i1):
                (a, n), (b, m) = io[i1 + k][:2], inn[j1 + k][:2]
                x, y = w.orig.pe.read(a, n), w.ours.pe.read(b, m)
                if x != y:
                    out[i1 + k] = x, y
    return out

def show_one(w, pr, a):
    r = compare(w, pr, want_ops=True)
    io, inn, ko, kn, ops, os_, ns = r["detail"]
    p = pr["proc"]
    print("=" * 110)
    print("%s   orig %06X (%d bytes, %d insns)   ours %08X (%d bytes, %d insns)   [%s] %.2f%%" % (
        pr["name"], r["orig"], r["so"], r["no"], r["ours"], r["sn"], r["nn"], r["st"], 100 * r["ratio"]))
    if p is not None:
        print("   ours: %s   regargs: %s" % (undname(p.name, 0), ", ".join(p.regargs) or "-"))
    for nt in r["notes"]:
        print("   note: " + nt)
    raw = other_bytes(w, io, inn, ops)
    print("   %d of the %d equal instructions have other bytes, because they hold an address or a distance%s" % (
        len(raw), sum(i2 - i1 for tag, i1, i2, _, _ in ops if tag == "equal"), "" if a.raw or not raw else "; --raw prints them"))
    # line numbers
    line_at = {}
    if p is not None:
        offs = [x[0] for x in p.lines]
        for (a_, n_, mn_, ops_) in inn:
            i = bisect.bisect_right(offs, a_ - ns) - 1
            if i >= 0:
                line_at[a_] = (p.lines[i][1], p.lines[i][2])
    src_cache = {}
    def src_line(fn, ln):
        if fn not in src_cache:
            try:
                with open(fn, "rb") as f:
                    src_cache[fn] = f.read().decode("utf-8-sig", "replace").split("\n")
            except OSError:
                src_cache[fn] = []
        L = src_cache[fn]
        return L[ln - 1].strip() if 0 < ln <= len(L) else ""
    def fo(i):
        a_, n_, mn_, ops_ = io[i]
        return "%06X +%04x  %-7s %s" % (a_, a_ - os_, mn_, sym_text_orig(w, ops_))
    def fn_(j):
        a_, n_, mn_, ops_ = inn[j]
        la = line_at.get(a_)
        return "       +%04x  %-7s %s%s" % (a_ - ns, mn_, sym_text_ours(w, ops_), ("   ; L%d" % la[1]) if la else "")
    ctx = a.ctx
    for tag, i1, i2, j1, j2 in ops:
        if tag == "equal":
            n = i2 - i1
            last = -1
            for k in range(n):
                other = a.raw and raw.get(i1 + k)
                if not (a.full or other or k < ctx or k >= n - ctx or n <= 2 * ctx):
                    continue
                if k > last + 1:
                    print("   ... %d identical instructions ..." % (k - last - 1))
                last = k
                if other:
                    print(" o %-70s %s" % (fo(i1 + k), other[0].hex(" ")))
                    print(" b %-70s %s" % (fn_(j1 + k), other[1].hex(" ")))
                else:
                    print("   " + fo(i1 + k))
            if last < n - 1:
                print("   ... %d identical instructions ..." % (n - 1 - last))
            continue
        lines = set()
        for i in range(i1, i2):
            print(" - " + fo(i))
        for j in range(j1, j2):
            print(" + " + fn_(j))
            la = line_at.get(inn[j][0])
            if la:
                lines.add(la)
        for fnm, ln in sorted(lines)[:8]:
            print("        > %s:%d: %s" % (os.path.basename(fnm or "?"), ln, src_line(fnm, ln)[:150]))

SHOWPAIR = "    python -I -B -X utf8 tools/verify/fcmp.py showpair --dir %s %s %s"

def without_comment(folder, key):
    """[(original address, our address, name)] of the matching functions that have no address comment, from fpair.tsv"""
    path = os.path.join(bdir_of(folder), "fpair.tsv")
    if not os.path.isfile(path):
        return []
    with open(path, encoding="utf-8", newline="") as f:
        rows = [r for r in csv.DictReader(f, delimiter="\t") if r["annot"] != "Y" and r["orig"].strip("-")]
    return [(r["orig"], r["ours"], r["name"]) for r in rows if r["orig"].lower() == key.lower().removeprefix("0x")] or [
        (r["orig"], r["ours"], r["name"]) for r in rows if key.lower() in r["name"].lower()]

def cmd_show(a):
    w = World(a.dir)
    w.load_tables()
    unknown = 0
    for key in a.names:
        prs = find_pairs(w, key)
        if not prs:
            miss = [m for m in w.missing if key.lower() in m[1].name.lower()]
            other = without_comment(a.dir, key)
            print("no linked function matches %r%s" % (key, (" (missing in ours: %s)" % ", ".join(
                "%X %s" % (m[0], m[1].name) for m in miss[:5])) if miss else "") if miss or not other else
                  "no function with an address comment matches %r.  These have no such comment:" % key)
            for orig, ours, name in other[:a.limit]:
                print(SHOWPAIR % (repo.quoted(repo.show(a.dir)), orig, ours) + "    " + name)
            if len(other) > a.limit:
                print("    and %d more" % (len(other) - a.limit))
            unknown += 1
        for pr in prs[:a.limit]:
            show_one(w, pr, a)
        if len(prs) > a.limit:
            print("%d functions match %r, the first %d are shown.  --limit N shows more." % (len(prs), key, a.limit))
    return 1 if unknown else 0

def cmd_showpair(a):
    if len(a.names) % 2 or not all(re.fullmatch("(0x)?[0-9a-fA-F]+", x) for x in a.names[::2]):
        raise SystemExit("showpair needs two values for each function: its address in the original, and our name or our address")
    w = World(a.dir)
    w.load_tables()
    for i in range(0, len(a.names) - 1, 2):
        oa = int(a.names[i], 16)
        key = a.names[i + 1]
        na = None
        if key in w.name_addr:
            na = w.name_addr[key]
        else:
            try:
                na = int(key, 16)
            except ValueError:
                cands = [n for n in w.name_addr if key.lower() in undname(n).lower() and w.is_func.get(w.name_addr[n])]
                if cands:
                    cands.sort(key=len)
                    na = w.name_addr[cands[0]]
        if na is None:
            print("cannot resolve", key)
            continue
        nm = w.addr_names[na][0] if na in w.addr_names else "%x" % na
        pr = dict(orig=oa, ours=na, name=undname(nm), proc=w.proc_by_name.get(nm), src=None)
        show_one(w, pr, a)

NUMRE = re.compile(r"(?<![\w.@])-?0x[0-9a-f]+|(?<![\w.@+x])\d+")

def cmd_stats(a):
    """Counts instruction pairs in D functions that differ in one constant only (member offset, vtable slot, immediate), to find systematic deviations."""
    w = World(a.dir)
    w.load_tables()
    pat_cnt = collections.Counter()
    pat_fn = collections.defaultdict(set)
    pair_cnt = collections.Counter()  # one-to-one replaced instruction pairs that differ in more than a constant
    pair_fn = collections.defaultdict(set)
    only_const = []  # functions that differ in constants only
    only_reg = []
    kinds = collections.Counter()
    REG = re.compile(r"\b(e?[abcd]x|[abcd][lh]|e?[sd]i|e?[sb]p)\b")
    for pr in w.pairs:
        if a.file and a.file.lower() not in (pr["src"].file.lower() if pr["src"] else ""):
            continue
        r = compare(w, pr, want_ops=True)
        if r["st"] != "D":
            continue
        io, inn, ko, kn, ops, os_, ns = r["detail"]
        nconst = nreg = nother = 0
        for tag, i1, i2, j1, j2 in ops:
            if tag == "equal":
                continue
            if tag != "replace" or (i2 - i1) != (j2 - j1):
                nother += (i2 - i1) + (j2 - j1)
                continue
            for k in range(i2 - i1):
                x, y = ko[i1 + k], kn[j1 + k]
                px, py = NUMRE.sub("#", x), NUMRE.sub("#", y)
                if px == py:
                    cx, cy = NUMRE.findall(x), NUMRE.findall(y)
                    d = [(u, v) for u, v in zip(cx, cy) if u != v]
                    nconst += 1
                    for u, v in d:
                        pat_cnt[(px, u, v)] += 1
                        pat_fn[(px, u, v)].add(pr["name"])
                elif REG.sub("r", x) == REG.sub("r", y):
                    nreg += 1
                    pair_cnt[(px, py)] += 1
                    pair_fn[(px, py)].add(pr["name"])
                else:
                    nother += 1
                    pair_cnt[(px, py)] += 1
                    pair_fn[(px, py)].add(pr["name"])
        if nother == 0 and nreg == 0 and nconst:
            only_const.append((pr, nconst))
        elif nother == 0 and nconst == 0 and nreg:
            only_reg.append((pr, nreg))
        kinds["const-only" if (nother == 0 and nreg == 0) else "reg-only" if (nother == 0 and nconst == 0)
              else "const+reg" if nother == 0 else "structural"] += 1
    print("D functions by kind of difference:", dict(kinds))
    print("\n== functions differing ONLY in constants: %d" % len(only_const))
    for pr, n in sorted(only_const, key=lambda t: t[0]["orig"])[:a.limit]:
        print("   %06X %-48s %d insn(s)" % (pr["orig"], pr["name"], n))
    print("\n== functions differing ONLY in register choice: %d" % len(only_reg))
    for pr, n in sorted(only_reg, key=lambda t: t[0]["orig"])[:a.limit]:
        print("   %06X %-48s %d insn(s)" % (pr["orig"], pr["name"], n))
    if a.pair:
        key = a.pair.lower()
        print("\n== functions containing an instruction pair matching %r" % a.pair)
        hit = collections.Counter()
        for (px, py), fns in pair_fn.items():
            if key in (px + " => " + py).lower():
                for fn in fns:
                    hit[fn] += 1
        for fn, c in sorted(hit.items()):
            print("   %-52s" % fn)
        print("   (%d functions)" % len(hit))
        return
    print("\n== most frequent one-to-one instruction replacements (orig => ours, count, #functions)")
    for (px, py), c in pair_cnt.most_common(a.limit):
        fns = sorted(pair_fn[(px, py)])
        print("   %4d x  %-40s => %-40s in %d fn  e.g. %s" % (c, px[:40], py[:40], len(fns), ", ".join(fns[:2])))
    print("\n== most frequent constant differences (pattern, orig -> ours, count, #functions)")
    for (px, u, v), c in pat_cnt.most_common(a.limit):
        fns = sorted(pat_fn[(px, u, v)])
        print("   %4d x  %-46s %8s -> %-8s  in %d fn  e.g. %s" % (c, px[:46], u, v, len(fns), ", ".join(fns[:2])))

LETTERS = """\
Behind the address in the original: M identical, m a reference is not confirmed, O another target, D different instructions,
X not in the build; then the kind of difference: L order, R registers or constants, S other, - none.
nd: different instructions.  o and n: bytes in the original and in the build."""
NOT_LISTED = """This list has no functions without an address comment.  After check_build.py, this lists all that differ.
FOLDER is the one that its step "pairing" printed for this build, such as work/pair-build:
%s
This shows one of them:
""" + SHOWPAIR

def cmd_list(a):
    path = os.path.join(bdir_of(a.dir), "fcmp.tsv")
    if not os.path.isfile(path):
        raise SystemExit("%s has no fcmp.tsv.  Give the output folder of verify.py, such as work/verify." % repo.show(a.dir))
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        hdr = f.readline()
        for ln in f:
            p = ln.rstrip("\n").split("\t")
            rows.append(p)
    sel = []
    for p in rows:
        if a.st and p[1] not in a.st:
            continue
        if a.file and a.file.lower() not in p[9].lower():
            continue
        if a.name and a.name.lower() not in p[7].lower():
            continue
        ratio = float(p[2])
        if ratio < a.min or ratio > a.max:
            continue
        if len(p) < 13:
            p = p + ["?", "0"]
        if a.cls and p[11] not in a.cls:
            continue
        if int(p[3]) > a.maxsize:
            continue
        sel.append(p)
    if a.sort == "ratio":
        sel.sort(key=lambda p: -float(p[2]))
    elif a.sort == "size":
        sel.sort(key=lambda p: int(p[3]))
    elif a.sort == "nd":
        sel.sort(key=lambda p: (int(p[12]), int(p[3])))
    print("%d functions%s" % (len(sel), ", the first %d are shown (--limit N shows more)" % a.limit if len(sel) > a.limit else ""))
    if sel:
        print(LETTERS)
    for p in sel[:a.limit]:
        print("%s %s%s %6.2f%% nd=%-3s o=%-5s n=%-5s %-44s %-30s %s" % (
            p[0], p[1], p[11], 100 * float(p[2]), p[12], p[3], p[4], p[7][:44], p[9][:30], p[10][:80]))
    print(NOT_LISTED % (repo.compare_command("FOLDER"), repo.quoted(repo.show(a.dir)), "ORIGINAL_ADDRESS", "NAME"))

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for nm in ("prep", "run", "show", "list", "showpair", "stats"):
        p = sub.add_parser(nm)
        p.add_argument("--dir", required=True, help="the output folder of verify.py")
        if nm == "run":
            p.add_argument("--brief", action="store_true", help="no table by source file")
        if nm == "stats":
            p.add_argument("--file", default=None, help="only functions whose source file contains this text")
            p.add_argument("--pair", default=None, help="only list the functions that have this pair of instructions")
            p.add_argument("--limit", type=int, default=60, help="how many lines each part prints")
        if nm in ("show", "showpair"):
            p.add_argument("names", nargs="+", help="part of a name, or an address in the original" if nm == "show" else
                           "an address in the original, then our name or our address")
            p.add_argument("--full", action="store_true", help="print the equal instructions too")
            p.add_argument("--raw", action="store_true", help="also print equal instructions whose bytes differ")
            p.add_argument("--ctx", type=int, default=2, help="how many equal instructions to print around a difference")
            p.add_argument("--limit", type=int, default=4, help="how many functions to print for one name")
        if nm == "list":
            p.add_argument("--st", default=None, help="only these results, for example D or OD")
            p.add_argument("--file", default=None, help="only functions whose source file contains this text")
            p.add_argument("--name", default=None, help="only functions whose name contains this text")
            p.add_argument("--min", type=float, default=0.0, help="the lowest similarity, from 0 to 1")
            p.add_argument("--max", type=float, default=1.0, help="the highest similarity, from 0 to 1")
            p.add_argument("--sort", default="addr", choices=("addr", "ratio", "size", "nd"),
                           help="address, similarity, size, or number of different instructions")
            p.add_argument("--cls", default=None, help="only these kinds of difference: L order, R registers or constants, S other")
            p.add_argument("--maxsize", type=int, default=10**9, help="the largest size in the original, in bytes")
            p.add_argument("--limit", type=int, default=60, help="how many functions to print")
    a = ap.parse_args()
    return {"prep": cmd_prep, "run": cmd_run, "show": cmd_show, "list": cmd_list, "showpair": cmd_showpair,
            "stats": cmd_stats}[a.cmd](a)

if __name__ == "__main__":
    import fcmp as _self  # makes pickle record the module name fcmp instead of __main__
    repo.run(_self.main)
