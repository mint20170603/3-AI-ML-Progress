# -*- coding: utf-8 -*-
"""Reads the C++ source of the decompilation: function definitions with address comments, enums, constants, and the
offset comments of class members.

usage: python -I -B -X utf8 srcdb.py <source root> <out.pkl>
in other tools: from srcdb import load_src
This is plain text parsing without a compiler.  Conditional code is read as in the original release build: DO_FIX_BUGS,
_DEBUG and similar macros count as undefined.
"""
import sys, os, re, pickle, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ADDR_RE = re.compile(r"0x([0-9A-Fa-f]{6,8})\b")
SRC_DIRS = ["", "Lawn", "Lawn/System", "Lawn/Widget", "Sexy.TodLib", "PakLib", "SexyAppFramework"]
SRC_EXT = (".cpp", ".h", ".inc", ".inl")
DEFINED_MACROS = set()  # original release build: none defined
KEYWORDS = set("""if else for while do switch case default break continue return goto sizeof new delete
try catch throw typedef static const constexpr inline virtual explicit extern volatile register mutable
struct class union enum namespace using template typename public private protected friend operator this
true false nullptr NULL void int char short long float double bool unsigned signed auto
static_cast dynamic_cast const_cast reinterpret_cast __stdcall __cdecl __fastcall __thiscall defined
""".split())


def reads(name):
    """Does this module read a file of the source?  name: its path from the root of the source, with /."""
    folder, _, file = name.rpartition("/")
    return folder in SRC_DIRS and file.lower().endswith(SRC_EXT)


def read_text(path):
    with open(path, "rb") as f:
        b = f.read()
    if b.startswith(b"\xef\xbb\xbf"):
        b = b[3:]
    try:
        return b.decode("utf-8")
    except UnicodeDecodeError:
        return b.decode("gbk", errors="replace")


def preprocess_conditionals(text):
    """Evaluates #if/#ifdef/#ifndef/#else/#elif/#endif with DEFINED_MACROS.  Excluded lines become empty lines, so line
    numbers stay the same.  If an expression cannot be decided (not of the form "defined"), both branches are kept."""
    lines = text.split("\n")
    out = []
    stack = []  # each level: [parent_active, this_active, taken, unknown]
    active = True
    for ln in lines:
        s = ln.strip()
        m = re.match(r"#\s*(ifdef|ifndef|if|elif|else|endif)\b(.*)", s)
        if m:
            d, rest = m.group(1), m.group(2).strip()
            rest = re.sub(r"//.*$", "", rest).strip()
            if d in ("ifdef", "ifndef", "if"):
                unknown = False
                if d == "ifdef":
                    val = rest.split()[0] in DEFINED_MACROS if rest else False
                elif d == "ifndef":
                    val = rest.split()[0] not in DEFINED_MACROS if rest else True
                else:
                    mm = re.match(r"^!?\s*defined\s*\(?\s*(\w+)\s*\)?$", rest)
                    if mm:
                        val = mm.group(1) in DEFINED_MACROS
                        if rest.startswith("!"):
                            val = not val
                    elif rest in ("0",):
                        val = False
                    elif rest in ("1",):
                        val = True
                    else:
                        val = True
                        unknown = True
                stack.append([active, val, val, unknown])
                active = active and val
            elif d == "elif":
                if stack:
                    par, cur, taken, unknown = stack[-1]
                    if unknown:
                        val = True
                    else:
                        val = not taken  # simplified: take this branch if no earlier one was taken
                        stack[-1][2] = True
                    stack[-1][1] = val
                    active = par and val
            elif d == "else":
                if stack:
                    par, cur, taken, unknown = stack[-1]
                    val = True if unknown else (not taken)
                    stack[-1][1] = val
                    active = par and val
            elif d == "endif":
                if stack:
                    par = stack.pop()[0]
                    active = par
            out.append("")
            continue
        out.append(ln if active else "")
    return "\n".join(out)


def strip_comments(text):
    """Returns (code, comments).  code has the lines and length of the text, with comments replaced by spaces; comments = [(line, text, col)]."""
    out = []
    comments = []
    i, n = 0, len(text)
    line = 1
    col = 0
    while i < n:
        c = text[i]
        if c == "/" and i + 1 < n and text[i + 1] == "/":
            j = text.find("\n", i)
            if j < 0:
                j = n
            comments.append((line, text[i + 2:j], col))
            out.append(" " * (j - i))
            col += j - i
            i = j
        elif c == "/" and i + 1 < n and text[i + 1] == "*":
            j = text.find("*/", i + 2)
            if j < 0:
                j = n - 2
            body = text[i + 2:j]
            comments.append((line, body, col))
            for ch in text[i:j + 2]:
                if ch == "\n":
                    out.append("\n")
                    line += 1
                    col = 0
                else:
                    out.append(" ")
                    col += 1
            i = j + 2
        elif c == '"':
            j = i + 1
            while j < n and text[j] != '"':
                if text[j] == "\\":
                    j += 1
                if text[j:j + 1] == "\n":
                    break
                j += 1
            out.append(text[i:j + 1])
            col += j + 1 - i
            i = j + 1
        elif c == "'":
            j = i + 1
            while j < n and text[j] != "'" and j - i < 8:
                if text[j] == "\\":
                    j += 1
                j += 1
            if j < n and text[j] == "'":
                out.append(text[i:j + 1])
                col += j + 1 - i
                i = j + 1
            else:
                out.append(c)
                col += 1
                i += 1
        else:
            out.append(c)
            if c == "\n":
                line += 1
                col = 0
            else:
                col += 1
            i += 1
    return "".join(out), comments


class SrcFunc:
    __slots__ = ("name", "cls", "simple", "file", "line", "end_line", "header", "body", "addrs",
                 "inner", "annot_text", "body_line")

    def __repr__(self):
        return "<SrcFunc %s %s:%d %s>" % (self.name, self.file, self.line, ["%X" % a for a in self.addrs])


class SrcDB:
    def __init__(self):
        self.funcs = []
        self.enums = collections.defaultdict(set)  # name of an enum member or constant -> {values}
        self.enum_of = {}  # enum member -> enum type
        self.enum_types = collections.defaultdict(dict)  # enum type -> {member: value}
        self.fconsts = collections.defaultdict(set)  # name of a floating-point constant -> {values}
        self.members = collections.defaultdict(dict)  # member name -> {class: offset}
        self.class_members = collections.defaultdict(dict)  # class -> {member: (offset, declaration text)}
        self.class_bases = {}  # class -> [base classes]
        self.data_annots = []  # (file, line, addr, declaration text)
        self.files = {}  # file -> code text (without comments, same line numbers)
        self.raw_lines = {}  # file -> original lines


def split_top_commas(s):
    parts, depth, cur = [], 0, []
    for ch in s:
        if ch in "([{<" and ch != "<":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    if cur:
        parts.append("".join(cur))
    return parts


NUM_TOKEN = re.compile(r"(?<![\w.])(0[xX][0-9A-Fa-f]+|\d+\.\d*(?:[eE][-+]?\d+)?|\.\d+(?:[eE][-+]?\d+)?|\d+(?:[eE][-+]?\d+)?)([fFuUlL]*)\b")


def safe_eval(expr, db):
    """Evaluates a simple constant expression; None if that fails."""
    e = expr.strip()
    if not e:
        return None
    e = re.sub(r"\b(?:\w+::)+(\w+)", r"\1", e)  # drop qualifiers
    e = re.sub(r"\(\s*(?:unsigned\s+)?(?:int|long|short|char|float|double|DWORD|ulong|uint)\s*\)", "", e)

    def num_sub(m):
        t, suf = m.group(1), m.group(2)
        return t
    e = NUM_TOKEN.sub(num_sub, e)

    def name_sub(m):
        nm = m.group(0)
        if nm in db.enums and len(db.enums[nm]) == 1:
            return repr(next(iter(db.enums[nm])))
        if nm in db.fconsts and len(db.fconsts[nm]) == 1:
            return repr(next(iter(db.fconsts[nm])))
        if nm in ("true",):
            return "1"
        if nm in ("false",):
            return "0"
        return "__UNK__"
    e2 = re.sub(r"\b[A-Za-z_]\w*\b", name_sub, e)
    if "__UNK__" in e2:
        return None
    if not re.match(r"^[\d\s+\-*/%()<>|&^~.xXa-fA-Fe]+$", e2):
        return None
    try:
        e3 = re.sub(r"(?<![\d.])(\d+)\s*/\s*(\d+)(?![\d.])", r"(\1//\2)", e2)
        v = eval(e3, {"__builtins__": {}}, {})
        return v
    except Exception:
        return None


def parse_enums(code, db):
    for m in re.finditer(r"\benum\s+(?:class\s+)?(\w*)\s*(?::\s*[\w\s]+)?\{([^{}]*)\}", code):
        ename, body = m.group(1), m.group(2)
        nxt = 0
        for item in split_top_commas(body):
            item = item.strip()
            if not item:
                continue
            if "=" in item:
                nm, ex = item.split("=", 1)
                nm = nm.strip()
                v = safe_eval(ex, db)
                if v is None:
                    v = None
            else:
                nm, v = item, nxt
            if not re.match(r"^[A-Za-z_]\w*$", nm):
                continue
            if v is not None:
                v = int(v)
                db.enums[nm].add(v)
                db.enum_of[nm] = ename
                db.enum_types[ename][nm] = v
                nxt = v + 1
            else:
                nxt = nxt + 1


def parse_consts(code, db):
    # const int X = 5; / constexpr const float Y = 0.05f; / static const int Z = A + 1;
    for m in re.finditer(r"\b(?:static\s+)?(?:constexpr\s+)?(?:const\s+)(?:static\s+)?(unsigned\s+int|unsigned\s+long|int|long|float|double|short|char|bool|DWORD|ulong|uint)\s+(\w+)\s*=\s*([^;{}]+);", code):
        typ, nm, ex = m.group(1), m.group(2), m.group(3)
        v = safe_eval(ex, db)
        if v is None:
            continue
        if typ in ("float", "double"):
            db.fconsts[nm].add(float(v))
        else:
            db.enums[nm].add(int(v))
    for m in re.finditer(r"^[ \t]*#[ \t]*define[ \t]+(\w+)[ \t]+([^\n]+)$", code, re.M):
        nm, ex = m.group(1), m.group(2).strip()
        if "(" in nm:
            continue
        v = safe_eval(ex, db)
        if v is None:
            continue
        if isinstance(v, float) or re.search(r"\d\.\d*f?\b|\df\b", ex):
            db.fconsts[nm].add(float(v))
        else:
            db.enums[nm].add(int(v))


def find_functions(code, comments, fname, raw_lines, db):
    """Finds function definitions by the nesting of braces."""
    n = len(code)
    # line index
    line_starts = [0]
    for i, ch in enumerate(code):
        if ch == "\n":
            line_starts.append(i + 1)
    import bisect

    def line_of(pos):
        return bisect.bisect_right(line_starts, pos)

    com_by_line = collections.defaultdict(list)
    for (ln, txt, col) in comments:
        com_by_line[ln].append((txt, col))

    stack = []        # (kind, name, start_pos)
    stmt_start = 0  # start of the current statement
    i = 0
    funcs = []
    last_item_end_line = 0
    while i < n:
        c = code[i]
        if c == '"':
            j = i + 1
            while j < n and code[j] != '"':
                if code[j] == "\\":
                    j += 1
                if code[j:j + 1] == "\n":
                    break
                j += 1
            i = j + 1
            continue
        if c == "'":
            j = i + 1
            while j < n and code[j] != "'" and j - i < 8:
                if code[j] == "\\":
                    j += 1
                j += 1
            i = j + 1 if (j < n and code[j] == "'") else i + 1
            continue
        if c == ";":
            if not any(k == "func" for k, _, _ in stack):
                last_item_end_line = line_of(i)
            stmt_start = i + 1
        elif c == "{":
            in_func = any(k == "func" for k, _, _ in stack)
            header = code[stmt_start:i]
            hclean = re.sub(r"^[ \t]*#.*$", "", header, flags=re.M)
            hclean = re.sub(r"\b(public|private|protected)\s*:", "", hclean).strip()
            kind, name = "other", None
            if in_func:
                kind = "block"
            else:
                hl = " ".join(hclean.split())
                if re.search(r"\bnamespace\b", hl) and "(" not in hl:
                    kind = "ns"
                    mm = re.search(r"\bnamespace\s+(\w+)", hl)
                    name = mm.group(1) if mm else ""
                elif re.search(r'\bextern\s+"C"', hl):
                    kind = "ns"
                    name = ""
                elif re.search(r"\benum\b", hl) and "(" not in hl:
                    kind = "enum"
                elif re.search(r"\b(class|struct|union)\b", hl) and "(" not in hl.split(":")[0] and not hl.endswith("="):
                    kind = "class"
                    mm = re.search(r"\b(?:class|struct|union)\s+(?:\w+\s+)*?(\w+)\s*(?::|$)", hl)
                    name = mm.group(1) if mm else ""
                    bm = re.search(r":\s*(.+)$", hl)
                    if bm and name:
                        bases = [re.sub(r"\b(public|private|protected|virtual)\b", "", b).strip() for b in bm.group(1).split(",")]
                        db.class_bases[name] = bases
                elif hl.endswith("=") or hl.endswith("= ") or re.search(r"=\s*$", hl):
                    kind = "init"
                elif "(" in hl:
                    # function definition: take the qualified name in front of the first top-level '('
                    depth = 0
                    p = None
                    for k, ch in enumerate(hl):
                        if ch == "(":
                            if depth == 0:
                                p = k
                                break
                        elif ch == "<":
                            pass
                    if p is not None:
                        before = hl[:p].rstrip()
                        mm = re.search(r"((?:[A-Za-z_]\w*(?:<[^<>]*>)?\s*::\s*)*(?:~\s*)?(?:operator\s*(?:\(\)|\[\]|[^\s\w(]+|\w+)|[A-Za-z_]\w*))$", before)
                        if mm:
                            nm = re.sub(r"\s+", "", mm.group(1))
                            first = re.split(r"\W", nm.lstrip("~"))[0]
                            if first not in ("if", "for", "while", "switch", "catch", "return", "else", "do", "sizeof"):
                                kind = "func"
                                name = nm
                else:
                    kind = "other"
            if kind == "func":
                # find the line where the head really starts (skip blank space before it)
                hs = stmt_start
                while hs < i and code[hs] in " \t\r\n":
                    hs += 1
                # skip preprocessor lines
                while code[hs:hs + 1] == "#":
                    nl = code.find("\n", hs)
                    hs = nl + 1
                    while hs < i and code[hs] in " \t\r\n":
                        hs += 1
                cls_ctx = [nm_ for k_, nm_, _ in stack if k_ == "class" and nm_]
                stack.append(("func", (name, hs, i, cls_ctx[-1] if cls_ctx else None, last_item_end_line), i))
            else:
                stack.append((kind, name, i))
            stmt_start = i + 1
        elif c == "}":
            if stack:
                kind, name, spos = stack.pop()
                if kind == "func":
                    fname_q, hs, bpos, cls_ctx, prev_end = name
                    f = SrcFunc()
                    q = fname_q
                    if "::" not in q and cls_ctx:
                        q = cls_ctx + "::" + q
                    f.name = q
                    f.cls = q.rsplit("::", 1)[0] if "::" in q else None
                    f.simple = q.rsplit("::", 1)[-1]
                    f.file = fname
                    f.line = line_of(hs)
                    f.end_line = line_of(i)
                    f.header = " ".join(code[hs:bpos].split())
                    f.body = code[bpos:i + 1]
                    f.body_line = line_of(bpos)
                    # address comments: comment lines before the head (after the previous top-level item) and at the ends of the head's lines
                    addrs = []
                    atext = []
                    lo = max(prev_end, f.line - 12)
                    body_first_line = line_of(bpos)
                    for ln in range(lo, body_first_line + 1):
                        for (txt, col) in com_by_line.get(ln, []):
                            if ln == prev_end and ln < f.line:
                                # a comment at the end of the previous declaration's line belongs to that declaration
                                rawl = raw_lines[ln - 1] if ln - 1 < len(raw_lines) else ""
                                if rawl[:col].strip():
                                    continue
                            if ln == body_first_line and ln > f.line:
                                # comment on the line of '{': not used if '{' stands alone on its line
                                pass
                            for am in ADDR_RE.finditer(txt):
                                a = int(am.group(1), 16)
                                if 0x400000 <= a < 0x800000:
                                    addrs.append(a)
                                    atext.append(txt.strip())
                    f.addrs = []
                    for a in addrs:
                        if a not in f.addrs:
                            f.addrs.append(a)
                    f.annot_text = " | ".join(dict.fromkeys(atext))
                    # address comments inside the body
                    inner = []
                    for ln in range(body_first_line + 1, f.end_line + 1):
                        for (txt, col) in com_by_line.get(ln, []):
                            for am in ADDR_RE.finditer(txt):
                                a = int(am.group(1), 16)
                                if 0x400000 <= a < 0x800000:
                                    inner.append((ln, a, raw_lines[ln - 1].strip() if ln - 1 < len(raw_lines) else ""))
                    f.inner = inner
                    funcs.append(f)
                if not any(k == "func" for k, _, _ in stack):
                    last_item_end_line = line_of(i)
            stmt_start = i + 1
        i += 1
    return funcs


MEMBER_OFF_RE = re.compile(r"\+\s*0x([0-9A-Fa-f]+)")


def parse_class_members(code, comments, fname, raw_lines, db):
    """Reads member declarations with a //+0xNN comment.  The class is tracked roughly by the nesting of braces."""
    com_by_line = collections.defaultdict(list)
    for (ln, txt, col) in comments:
        com_by_line[ln].append(txt)
    lines = code.split("\n")
    stack = []
    pending = None
    depth = 0
    cls_at_depth = {}
    buf = ""
    for idx, ln in enumerate(lines):
        lnno = idx + 1
        s = ln.strip()
        m = re.match(r"^(?:template\s*<[^>]*>\s*)?(class|struct|union)\s+(\w+)\b(?!.*;)", s)
        if m and "(" not in s:
            pending = m.group(2)
        for ch in ln:
            if ch == "{":
                depth += 1
                if pending:
                    cls_at_depth[depth] = pending
                    pending = None
            elif ch == "}":
                cls_at_depth.pop(depth, None)
                depth -= 1
        cur = None
        for d in sorted(cls_at_depth, reverse=True):
            if d <= depth:
                cur = cls_at_depth[d]
                break
        if cur and lnno in com_by_line:
            for txt in com_by_line[lnno]:
                mm = MEMBER_OFF_RE.match(txt.strip())
                if mm and ";" in s and "(" not in s.split(";")[0]:
                    off = int(mm.group(1), 16)
                    decl = s.split(";")[0].strip()
                    dm = re.search(r"([A-Za-z_]\w*)\s*(?:\[[^\]]*\]\s*)*(?::\s*\d+)?$", decl)
                    if dm:
                        nm = dm.group(1)
                        db.members[nm][cur] = off
                        db.class_members[cur][nm] = (off, decl)


def build(root, out):
    db = SrcDB()
    files = []
    for d in SRC_DIRS:
        dp = os.path.join(root, d)
        if not os.path.isdir(dp):
            continue
        for f in sorted(os.listdir(dp)):
            if f.lower().endswith(SRC_EXT):
                files.append((d + "/" + f) if d else f)
    if not files:
        sys.exit("no source files in " + root)
    parsed = []
    for rel in files:
        text = read_text(os.path.join(root, rel)).replace("\r\n", "\n").replace("\r", "\n")
        raw_lines = text.split("\n")
        pp = preprocess_conditionals(text)
        code, comments = strip_comments(pp)
        db.files[rel] = code
        db.raw_lines[rel] = raw_lines
        parsed.append((rel, code, comments, raw_lines))
    # enums and constants need several passes, because they refer to each other
    for _ in range(3):
        for rel, code, comments, raw_lines in parsed:
            parse_enums(code, db)
            parse_consts(code, db)
    for rel, code, comments, raw_lines in parsed:
        parse_class_members(code, comments, rel, raw_lines, db)
        fs = find_functions(code, comments, rel, raw_lines, db)
        db.funcs.extend(fs)
        # address comments of data: outside all functions and not part of a function head
        func_lines = set()
        for f in fs:
            lo = f.line - 12
            for ln in range(lo, f.end_line + 1):
                func_lines.add(ln)
        claimed = set()
        for f in fs:
            claimed.update(f.addrs)
        for (ln, txt, col) in comments:
            for am in ADDR_RE.finditer(txt):
                a = int(am.group(1), 16)
                if not (0x400000 <= a < 0x800000):
                    continue
                inside = any(f.line <= ln <= f.end_line for f in fs)
                if inside:
                    continue
                if a in claimed and any(a in f.addrs and f.line - 12 <= ln <= f.line + 3 for f in fs):
                    continue
                db.data_annots.append((rel, ln, a, raw_lines[ln - 1].strip()[:200]))
    with open(out, "wb") as f:
        pickle.dump(db, f, protocol=pickle.HIGHEST_PROTOCOL)
    n_addr = sum(1 for f in db.funcs if f.addrs)
    print("files parsed:", len(files))
    print("functions found:", len(db.funcs), " with address annotation:", n_addr)
    print("enum/const names:", len(db.enums), " float consts:", len(db.fconsts))
    print("annotated members:", sum(len(v) for v in db.class_members.values()), "in", len(db.class_members), "classes")
    print("data/other annotations:", len(db.data_annots))
    return db


def load_src(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def main():
    import srcdb as _self  # makes pickle record the module name instead of __main__
    _self.build(*repo.arguments(__doc__, 2)[:2])


if __name__ == "__main__":
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import repo
    repo.run(main)
