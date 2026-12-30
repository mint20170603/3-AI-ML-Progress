# -*- coding: utf-8 -*-
"""Shared helpers for symbols and constants: turns addresses and constants of the binary into readable text."""
import sys, os, re, struct, math, bisect
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pe import PE
from srcdb import load_src, SrcDB, SrcFunc
from bindb import load_db, BinDB
from funcs import load_funcs, FuncDB

HEX_RE = re.compile(r"0x([0-9a-f]+)")
MEM_RE = re.compile(r"(byte|word|dword|qword|xword|tbyte|xmmword|fword)? ?(?:ptr )?(?:(\w\w):)?\[([^\]]*)\]")


class Ctx:
    def __init__(self, outdir, exe):
        self.pe = PE(exe)
        self.src = load_src(os.path.join(outdir, "srcdb.pkl"))
        self.db = load_db(os.path.join(outdir, "bindb.pkl"))
        self.fdb = load_funcs(os.path.join(outdir, "funcs.pkl"))
        self.imports = self.pe.imports()
        self.addr2func = {}
        for f in self.src.funcs:
            for a in f.addrs:
                self.addr2func.setdefault(a, []).append(f)
        self.data_names = {}
        for (rel, ln, a, txt) in self.src.data_annots:
            nm = self._guess_data_name(txt)
            if nm:
                self.data_names.setdefault(a, nm)
        sec = {s.name: s for s in self.pe.sections}
        ib = self.pe.image_base
        self.rdata = (ib + sec[".rdata"].vaddr, ib + sec[".rdata"].vaddr + sec[".rdata"].vsize)
        self.data = (ib + sec[".data"].vaddr, ib + sec[".data"].vaddr + sec[".data"].vsize)
        self.data_init_hi = ib + sec[".data"].vaddr + sec[".data"].raw_size
        self._str_cache = {}

    @staticmethod
    def _guess_data_name(txt):
        t = re.sub(r"//.*$", "", txt).strip()
        t = re.sub(r"=.*$", "", t).strip().rstrip(";").strip()
        t = re.sub(r"\[[^\]]*\]", "", t).strip()
        m = re.search(r"([A-Za-z_]\w*)\s*$", t)
        return m.group(1) if m else None

    def func_name(self, a):
        fs = self.addr2func.get(a)
        if fs:
            return "/".join(sorted({f.name for f in fs}))
        return None

    def in_rdata(self, a):
        return self.rdata[0] <= a < self.rdata[1]

    def in_data(self, a):
        return self.data[0] <= a < self.data[1]

    def in_text(self, a):
        return self.db.text_lo <= a < self.db.text_hi

    def string_at(self, a, minlen=1):
        """Returns the printable ASCII C string at a, otherwise None."""
        if a in self._str_cache:
            return self._str_cache[a]
        res = None
        if self.in_rdata(a) or (self.data[0] <= a < self.data_init_hi):
            b = self.pe.cstr(a, 512)
            if b is not None and len(b) >= minlen:
                if all((32 <= c < 127) or c in (9, 10, 13) or c >= 0xA0 for c in b):
                    try:
                        res = b.decode("latin1")
                    except Exception:
                        res = None
            elif b is not None and len(b) == 0:
                res = ""
        self._str_cache[a] = res
        return res

    def wstring_at(self, a):
        if not (self.in_rdata(a) or (self.data[0] <= a < self.data_init_hi)):
            return None
        out = []
        for i in range(256):
            c = self.pe.u16(a + i * 2)
            if c is None:
                return None
            if c == 0:
                break
            if not (32 <= c < 127 or c in (9, 10, 13)):
                return None
            out.append(chr(c))
        return "".join(out) if len(out) >= 2 else None

    def float_at(self, a, size):
        if size == 4:
            return self.pe.f32(a)
        if size == 8:
            return self.pe.f64(a)
        return None

    def describe_operand_addr(self, a, size=None, mn=""):
        """Describes an absolute address."""
        if a in self.imports:
            return "%s!%s" % self.imports[a]
        fn = self.func_name(a)
        if fn:
            return fn
        if a in self.data_names:
            return self.data_names[a]
        if self.in_rdata(a):
            if mn.startswith("f") and size in (4, 8):
                v = self.float_at(a, size)
                if v is not None:
                    return ("%.9g" % v) + ("f" if size == 4 else "")
            s = self.string_at(a, 2)
            if s is not None and len(s) >= 2:
                return '"%s"' % s[:60].replace("\n", "\\n")
        if self.in_data(a):
            s = self.string_at(a, 3) if a < self.data_init_hi else None
            if s and len(s) >= 3 and mn in ("push", "mov", "lea"):
                return '"%s"' % s[:60].replace("\n", "\\n")
        return None

    def annotate(self, a, mn, ops):
        notes = []
        size = None
        mm = MEM_RE.search(ops)
        if mm:
            size = {"byte": 1, "word": 2, "dword": 4, "qword": 8}.get(mm.group(1) or "", None)
        for hm in HEX_RE.finditer(ops):
            v = int(hm.group(1), 16)
            if v < 0x400000 or v >= 0x800000:
                continue
            d = self.describe_operand_addr(v, size, mn)
            if d:
                notes.append(d)
        return "; ".join(notes)

    def func_range(self, start):
        """Returns (start, end).  end is the start of the next function or the end of the code."""
        return start, self.fdb.end.get(start, start)

    def dump(self, lo, hi, out=None, mark=None):
        lines = []
        for (a, n, mn, ops) in self.db.iter_range(lo, hi):
            note = self.annotate(a, mn, ops)
            tag = ""
            if a in self.fdb.end:
                nm = self.func_name(a)
                lines.append("")
                lines.append("; ---- func %X %s [%s] ----" % (a, nm or "", self.fdb.kind.get(a, "")))
            lines.append("%8X  %-7s %-46s %s" % (a, mn, ops, ("; " + note) if note else ""))
        return "\n".join(lines)
