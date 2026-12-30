"""Checks the address tables against the programs, the MAP file and the source of the regular build.

They are in docs/address-tables/, and those of the builds with other addresses in docs/ of the folders ML4, ML3 and ML1.

usage, from any folder:
    python -I -B -X utf8 tools/check_tables.py            all checks
    python -I -B -X utf8 tools/check_tables.py --write    writes data/source-lines.tsv again after deliberate changes

programs   data/README.md, its Chinese version and the pages of the builds give the SHA-256 of the programs for which the tables
           hold.  expected/samples.tsv names them.
functions  The machine code at the addresses of data/functions.tsv, in each build against the original.  ML7 must have the same
           bytes.  In the others, only addresses in the code may differ, and both must lead to the same row of the tables, or to
           places without a row, see below.  The column 各版本附注 marks the functions of ML1 that have other code, and ML1大小
           has the sizes there.  Where the code or the contents are other ones, the tool can only see whether the size reaches
           into the next row.
data       The contents at the addresses of data/globals.tsv, in the same way.  The import table is compared by names, and the
           table of exception handlers as a set, because it is sorted by address.  The column 说明 marks the data of ML1 with
           other contents.
places     Texts, jump tables and the code for exceptions have no rows.  If the code or the data lead to them, the evidence is
           weaker: the text must be the same, or 16 bytes that differ in addresses only, and each place must have only one
           counterpart.  An empty text has nothing to compare, so the number of these places is given, and also the number of
           places in KNOWN, which are different for a known reason.  The relocation table of the regular build tells where
           addresses lie, so the tool also follows those that are the same in both programs.  It does not follow a call or a
           jump whose distance is the same in both.
names      The MAP file of the regular build must not have a name at one of these addresses that data/function-names.tsv lacks.
columns    data/columns.tsv must explain every column of the tables, and every word in the columns with fixed words.
notes      The descriptions mention addresses.  data/addresses-in-notes.tsv must have each of them, with its place in the builds.
pages      Each table must have its columns, and as many cells in each row, or GitHub does not show it as a table.  As a reader
           sees them, the rows must be the same as in data/, each once and in order.  Of the other text, the tool only reads the
           headings and the lines about a class or an enumeration.  functions.xlsx must have the same text as functions.md.  The
           tool does not look at its colors.  memory-pointers-tree.txt and memory-pointers-tree.md must have the same trees, and
           each line and each heading must agree with data/ and memory-pointers.md.  Every way of data/paths.tsv must be there.
links      Every link of the pages must lead to a file and a heading that exist, also in docs/ of ML7 and ML9.  These two folders
           have copies of functions.md and memory-pointers.md, and tools/level_folders.py checks the rest of them.
lines      The tables name lines of the source.  data/source-lines.tsv has a digest of the text there, and it must still be the
           same.  In the tables and in the output, src/ stands for the folder of the source: ML4/src/, or src/ in a trial copy.
           So this finds lines that were changed or moved.  It does not know whether a note still fits the text.
--write does not correct any line number.  It only records the present text, so look at the reported places first.
"""
import bisect
import csv
import hashlib
import re
import struct
import sys
import zipfile
from collections import Counter
from pathlib import Path
from urllib.parse import unquote
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "verify")]
import repo  # noqa: E402
from fcmp import parse_relocs  # noqa: E402
from pe import PE  # noqa: E402

TOP = repo.ROOT / "docs/address-tables"
DATA = TOP / "data"
DIGESTS = DATA / "source-lines.tsv"
SAMPLES = {"1051": "1051-en", "ML9": "r464-ml9", "ML7": "r464-ml7", "ML4": "r464-regular", "ML3": "r464-ml3", "ML1": "r464-ml1"}
BUILDS = ("ML7", "ML4", "ML3", "ML1")
OTHERS = BUILDS[1:]                                                 # those with addresses and tables of their own
# Columns with places in source files, such as "Lawn/Board.cpp:2452-2474,2485; LawnApp.h:12"
CITING = {"functions.tsv": ["说明依据"], "class-members.tsv": ["源码", "依据"], "classes.tsv": ["源码"], "enums.tsv": ["依据", "源码"]}
CITE = re.compile(r"([A-Za-z_][\w.+-]*(?:/[\w.+-]+)*):(\d+(?:-\d+)?(?:,\d+(?:-\d+)?)*)")
# Files without a folder that lie in the source.  All others, and these folders, are of Visual C++ 2005 SP1 or Windows.
OWN = {"ConstEnums.h", "GameConstants.h", "LawnApp.cpp", "LawnApp.h", "Resources.cpp", "Resources.h"}
EXTERNAL = ("include/", "crt/", "vc/", "VC/", "intel/")
# The places without a row that are known to differ:
# (build, address in the original): (address in the build, the first two numbers in the original, those in the build).
# CreditScreen::Draw has the same code in ML3 and ML1, but its exception data have 6 states instead of 14.
KNOWN = {("ML3", 0x695FB0): (0x695F60, (0x19930522, 14), (0x19930522, 6)),
         ("ML1", 0x695FB0): (0x694DB0, (0x19930522, 14), (0x19930522, 6))}
SHOWN = 6                                                          # so many examples of each problem


def level_pages(level):
    """The two pages in docs/ of a level folder"""
    return [repo.ROOT / level / "docs" / x for x in ("functions.md", "memory-pointers.md")]


def rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def seen(cell):
    """The text of a cell of a page as a reader sees it, with a line feed for <br>"""
    spans = []

    def keep(m):
        inside = m[2][1:-1] if len(m[2]) > 2 and m[2][0] == m[2][-1] == " " else m[2]
        spans.append(inside.replace("\\|", "|"))
        return "\0%d\0" % (len(spans) - 1)
    text = re.sub(r"(?<![`\\])(`+)(?!`)(.+?)(?<!`)\1(?!`)", keep, cell).replace("<br>", "\n")
    text = re.sub(r"(?<!\\)\[([^\[\]]*)\]\([^()\s]*\)", r"\1", text)                     # a link is its text
    return re.sub("\0(\\d+)\0", lambda m: spans[int(m[1])], re.sub(r"\\([!-/:-@\[-`{-~])", r"\1", text))


def page_tables(path):
    """({level: heading above}, [(line number, [its cells])]) for every table of a page.  The first two lines are its head and the
    rule below it"""
    above, table, code = {}, [], False
    for i, line in enumerate(path.read_text(encoding="utf-8").split("\n") + [""], 1):
        code ^= line.startswith("```")
        if line.startswith("|") and not code:
            cells = [x.strip(" ") for x in re.split(r"(?<!\\)\|", line)[1:]]
            table.append((i, cells if cells[-1] else cells[:-1]))
            continue
        if table:
            yield above, table
            table = []
        heading = re.match(r"(#+) (.*)", line)
        if heading and not code:
            above = {k: x for k, x in above.items() if k < len(heading[1])}
            above[len(heading[1])] = seen(heading[2])


def page_rows(path):
    """({level: heading above}, {head: text}) for every row of the tables of a page"""
    for above, table in page_tables(path):
        for _, cells in table[2:]:
            yield above, dict(zip(table[0][1], map(seen, cells)))


def heads(path, above):
    """[the heads that a table can have], from its page and the headings above it.  [] if the tool does not know it"""
    build = path.parent.parent.name                     # ML4 for ML4/docs/functions.md
    if build not in OTHERS and path.name == "functions.md":
        return ["地址|大小|函数|返回值及影响的寄存器|清栈|备注|源码文件"]
    if build not in OTHERS and path.name == "memory-pointers.md":
        kind, part = {"基址与路径": ("路径", above.get(3) == "从主基址出发"), "全局数据": ("数据", "推定" in above.get(4, ""))}.get(
            above.get(2), (above.get(2), 4 in above))
        return {("路径", True): ["对象|类|地址|说明"], ("路径", False): ["名字|地址|类型|说明"],
                ("类和结构", False): ["类|大小|说明"], ("类和结构", True): ["偏移|类型|名字|说明"],
                ("枚举", False): ["枚举|值的个数|说明"], ("枚举", True): ["值|十六进制|名字|说明", "值|十六进制|名字"],
                ("数据", False): ["地址|名字|类型|字节|说明"], ("数据", True): ["ML7 地址|名字|类型|字节|说明"]}.get((kind, part), [])
    if build in OTHERS:
        here = build + " 地址|"
        return [{"全部函数": here + "大小|1051 地址|函数" + "|比较" * (build == "ML1"), "不存在的函数": "1051 地址|1051 大小|函数|说明",
                 "机器码不同的函数": "%s%s 大小|1051 地址|1051 大小|函数|差别" % (here, build),
                 "机器码相同，别的地方不同的函数": here + "1051 地址|函数|说明", "常用的全局数据": "名字|%s1051 地址|类型" % here,
                 "全部全局数据": here + "字节|1051 地址|名字", "不存在的数据": "1051 地址|字节|名字",
                 "内容不同的数据": here + "1051 地址|名字|差别"}.get(above.get(2), "")]
    return []


def shapes():
    """(how many tables the pages have, [what GitHub would show in another way, and tables with wrong columns])"""
    count, wrong = 0, []
    for path in [*sorted(TOP.rglob("*.md")), *(p for version in OTHERS for p in level_pages(version))]:
        page = repo.show(path)
        for above, table in page_tables(path):
            (first, head), rule, wide = table[0], table[1][1] if len(table) > 1 else [], heads(path, above)
            count += 1
            if len(rule) != len(head) or not all(re.fullmatch(":?-+:?", x) for x in rule):
                wrong.append("%s:%d is no table, because the line below its head is not the right rule" % (page, first))
            if wide and "|".join(head) not in wide:
                wrong.append("%s:%d has the columns %s, not %s" % (page, first, "|".join(head), " or ".join(wide)))
            for i, cells in table[2:]:
                if len(cells) != len(head) or not any(cells):
                    wrong.append("%s:%d has %d cells, %d of them with text, but the head has %d" % (
                        page, i, len(cells), sum(map(bool, cells)), len(head)))
    return count, wrong


def number(text):
    return None if text == "-" else int(text, 16)


def programs():
    """{version: program}, and [what does not agree]"""
    said = {}                                           # {version: {SHA-256: the pages that name it}}
    guides = DATA / "README.md", DATA / "README.zh-CN.md"
    for page, column in zip(guides, ("Program", "版本")):
        for _, r in page_rows(page):
            for name in re.split("、|, ", r[column]) if "SHA-256" in r else ():
                said.setdefault(name, {}).setdefault(r["SHA-256"], []).append(page)
    for name in OTHERS:
        for page in level_pages(name):
            for x in re.findall("`([0-9a-f]{64})`", page.read_text(encoding="utf-8")):
                said.setdefault(name, {}).setdefault(x, []).append(page)
    samples = rows(repo.ROOT / "expected/samples.tsv")
    out, wrong = {}, []
    for name, sample in SAMPLES.items():
        found = [r for r in samples if r["sample_id"] == sample]
        if len(found) != 1:
            raise SystemExit("expected/samples.tsv must have one row for %s" % sample)
        file, expected = repo.ROOT / found[0]["file"], found[0]["sha256"]
        wrong += ["%s has another SHA-256 for %s than expected/samples.tsv" % (" and ".join(map(repo.show, where)), name)
                  for x, where in said.get(name, {}).items() if x != expected]
        where = said.get(name, {}).get(expected, [])
        wrong += ["%s should have the SHA-256 of %s once, not %d times" % (repo.show(x), name, where.count(x))
                  for x in [*guides, *(level_pages(name) if name in OTHERS else ())] if where.count(x) != 1]
        if repo.sha256(file) != expected:
            wrong.append("%s: %s is another file" % (name, found[0]["file"]))
        out[name] = PE(str(file))
    if set(said) != set(SAMPLES):
        wrong.append("%s or its Chinese version names other programs: %s" % (repo.show(guides[0]), ", ".join(sorted(said))))
    return out, wrong


def contents(pe, va, size):
    """The bytes at an address when the program starts: zeros where the file has none.  None if no section is there."""
    section = pe.section_of_va(va)
    if section is None:
        return None
    at = va - pe.image_base - section.vaddr
    return pe.data[section.raw_off + at:section.raw_off + min(at + size, section.raw_size)][:size].ljust(size, b"\0") \
        if at < section.raw_size else bytes(size)


def handlers(pe):
    """(address of the table of exception handlers, [the places in it]), as the load configuration gives them"""
    table, count = struct.unpack("<2I", contents(pe, pe.image_base + pe.dirs[10][0] + 64, 8))
    return table, [pe.image_base + x for x in struct.unpack("<%dI" % count, contents(pe, table, 4 * count))]


class Places:
    """The rows of both tables in the original (a) and in one build (b)

    marks: the sorted places that hold an address.  For ML4 they lie in ML4, and the comparison collects their counterparts in the
    original in found.  For the other builds, marks are these places in the original."""

    def __init__(self, a, b, version, functions, data, marks):
        self.a, self.b, self.version, self.marks, self.found = a, b, version, marks, set()
        name = "1051" if version == "ML7" else version  # ML7 has the addresses of the original
        there = "ML1" if version == "ML1" else ""       # and only ML1 has other sizes
        self.functions = [(int(r["1051地址"], 16), int(r["大小"], 16), number(r[name + "地址"]), number(r[there + "大小"]), r)
                          for r in functions]
        # Where the original's place is only presumed, it is the one of ML7.
        self.data = [(int(r["ML7地址"] if r["1051地址"] == "-" else r["1051地址"], 16), int(r["字节"]), number(r[version + "地址"]),
                      int(r[there + "字节"].replace("-", "0")), r) for r in data]
        self.all = sorted((x[:3] for x in self.functions + self.data), key=lambda k: k[0])
        self.starts = [x[0] for x in self.all]
        self.seen, self.counterparts, self.empty, self.known = {}, {}, set(), set()       # for the places without a row

    def lead(self, u, v):
        """Do u in the original and v in the build lead to the same place?  2: a row has it, or the header of the program.
        1: no row has it, but both look the same.  0: no"""
        if u == v and 0 <= u - self.a.image_base < self.a.size_headers:
            return 2
        inside = False
        for step in (0, -1, 4, 32):             # also the end of a table, and where it would start if it began with item 0
            k = bisect.bisect_right(self.starts, u + step) - 1
            if k >= 0 and u + step < self.starts[k] + self.all[k][1]:
                if self.all[k][2] is not None and v - u == self.all[k][2] - self.starts[k]:
                    return 2
                inside |= not step
        return int(not inside and self.alike(u, v))

    def alike(self, u, v):
        """Do two places without a row have the same text, or 16 bytes that differ in addresses only?"""
        if (u, v) not in self.seen:
            parts = self.a.section_of_va(u), self.b.section_of_va(v)
            if None in parts or parts[0].name != parts[1].name:
                return False
            self.seen[u, v] = True                      # while it is compared, so that a circle comes to an end
            text, k = b"" if parts[0].name == ".text" else self.a.cstr(u), bisect.bisect_right(self.starts, u)
            self.seen[u, v] = bool(text) and text == self.b.cstr(v) or self.same(
                u, v, min([16] + [x - u for x in self.starts[k:k + 1]]), 3)
            if not self.seen[u, v]:
                first = [struct.unpack("<2I", contents(*x, 8)) for x in ((self.a, u), (self.b, v))]
                if (v, *first) == KNOWN.get((self.version, u)):
                    self.known.add(u)
                    self.seen[u, v] = True
                elif first[0][0] == first[1][0] == 0 and parts[0].name != ".text":
                    self.empty.add(u)
                    self.seen[u, v] = True
        return self.seen[u, v]

    def same(self, at_a, at_b, size, more=0):
        """Are the contents the same, apart from addresses?  An address can also be counted from the next instruction in code,
        and from the start of the image in data."""
        x, y = contents(self.a, at_a, size + more), contents(self.b, at_b, size + more)
        code = self.a.section_of_va(at_a).name == ".text"
        start = at_b if self.version == "ML4" else at_a
        for at in self.marks[bisect.bisect_left(self.marks, start):bisect.bisect_right(self.marks, start + len(x) - 4)]:
            u, v = struct.unpack_from("<I", x, at - start)[0], struct.unpack_from("<I", y, at - start)[0]
            if at < start + size:
                self.found.add(at_a + at - start)
                led = self.lead(u, v)
                if not led:
                    return False
                if led == 1:
                    self.counterparts.setdefault(u, set()).add(v)
        i = end = 0
        while i < size:
            if x[i] == y[i]:
                i += 1
                continue
            for wanted in (2, 1):
                for q in range(min(i, len(x) - 4), max(end, i - 3) - 1, -1):
                    u, v = struct.unpack_from("<I", x, q)[0], struct.unpack_from("<I", y, q)[0]
                    from_a, from_b = (at_a + q + 4, at_b + q + 4) if code else (self.a.image_base, self.b.image_base)
                    for to in ((u, v), ((u + from_a) & 0xFFFFFFFF, (v + from_b) & 0xFFFFFFFF)):
                        if self.lead(*to) == wanted:
                            break
                    else:
                        continue
                    if wanted == 1:
                        self.counterparts.setdefault(to[0], set()).add(to[1])
                    i = end = q + 4
                    break
                else:
                    continue
                break
            else:
                return False
        return True

    def same_handlers(self):
        """Do both tables of exception handlers have the same places?  A handler that has no row, and that compare() did not see,
        counts as unmoved."""
        there = {x: {y} for x, _, y in self.all}
        moved = set().union(*(there.get(u) or self.counterparts.get(u) or {u} for u in handlers(self.a)[1]))
        return moved == set(handlers(self.b)[1])

    def overlaps(self, table):
        """[rows that reach into the next row of the build, but not in the original]"""
        order = sorted((x for x in table if x[2] is not None and x[3]), key=lambda x: x[2])
        return ["%s %06X reaches into the next row at %06X" % (self.version, x[2], y[2])
                for x, y in zip(order, order[1:]) if x[2] + x[3] > y[2] and x[0] + x[1] <= y[0]]

    def compare(self, table, code):
        """(how many places have the same contents, how many have other ones, how many are absent, [what is wrong])"""
        good = other = absent = 0
        wrong, imports = self.overlaps(table), None if code else (self.a.imports(), self.b.imports())
        for at_a, size, at_b, size_b, r in table:
            name = "%s %06X: %s" % (self.version, at_a, r["函数" if code else "名字"][:80])
            marked = self.version + "：机器码不同" in r["各版本附注"] if code else self.version + " 里内容不同" in r["说明"]
            if at_b is None:
                absent += 1
                continue
            if not size_b:
                wrong.append(name + " has no size in its build")
                continue
            x, y = contents(self.a, at_a, size), contents(self.b, at_b, size_b)
            if x is None or y is None:
                wrong.append(name + " is not at %06X" % at_b)
                continue
            if not code and r["类型"] == "IAT slot":
                same = at_a in imports[0] and imports[0][at_a] == imports[1].get(at_b)
            elif not code and r["名字"].startswith("__IMPORT_DESCRIPTOR_"):
                dll = [pe.cstr(pe.image_base + pe.u32(at + 12)) for pe, at in ((self.a, at_a), (self.b, at_b))]
                same = dll[0] == dll[1]
            elif not code and r["名字"] == "__safe_se_handler_table":
                same = self.same_handlers()
                for pe, at, n in ((self.a, at_a, size), (self.b, at_b, size_b)):
                    table_at, there = handlers(pe)
                    if (table_at, 4 * len(there)) != (at, n):
                        wrong.append(name + ": the load configuration has %06X and %d bytes" % (table_at, 4 * len(there)))
            elif self.version == "ML7" or size != size_b:
                same = x == y
            else:
                same = self.same(at_a, at_b, size)
            good, other = good + same, other + (not same)
            if same == marked:
                wrong.append(name + (" has the same contents, but the table says that they are other ones" if same else
                                     " has other contents at %06X" % at_b))
        return good, other, absent, wrong


def map_code():
    """[(name, address, is it marked as a function?)] for the code in the MAP file of the regular build"""
    return [(m[1], int(m[2], 16), m[3] == "f") for m in re.finditer(
        r"^ 0001:[0-9a-f]{8} +(\S+) +([0-9a-f]{8}) (.)", repo.need("base_map").read_text(encoding="latin-1"), re.M)]


def map_names(functions, names):
    """[names in the MAP file of the regular build that the table lacks]"""
    at = {int(r["ML4地址"], 16): r["1051地址"] for r in functions}
    known = {(r["1051地址"], r["修饰名"]) for r in names}
    found, wrong = set(), []
    for name, there, _ in map_code():
        if there in at and not name.startswith(("$LN", "__unwindfunclet")):
            place = at[there]
            found.add(place)
            if (place, name) not in known:
                wrong.append("%s lacks the name %s" % (place, name[:90]))
    return len(found), wrong


def mentioned(functions, data, builds):
    """(how many addresses the descriptions mention, [what does not agree with data/addresses-in-notes.tsv]).
    builds: {version: Places}"""
    table, wrong = rows(DATA / "addresses-in-notes.tsv"), []
    texts = [r["说明"].replace("\\n", "\n") for r in functions + data + rows(DATA / "class-members.tsv") + rows(DATA / "enums.tsv")]
    address = re.compile(r"(?<![0-9A-Za-z_+#.@×])(?:0x)?([4-7][0-9A-F]{5})(?![0-9A-Za-z_])")
    count = Counter(x for text in texts for x in address.findall(text))
    said = {r["1051地址"]: int(r["出现次数"]) for r in table}
    wrong += ["addresses-in-notes.tsv, %s: the descriptions mention it %d times, not %d" % (x, count[x], said.get(x, 0))
              for x in sorted(set(count) | set(said)) if count[x] != said.get(x, 0)]
    code, there = (sorted(((int(r["1051地址"], 16), int(r[size], base), r) for r in rs if r["1051地址"] != "-"), key=lambda x: x[0])
                   for rs, size, base in ((functions, "大小", 16), (data, "字节", 10)))
    first, last = (int(next(r["1051地址"] for r in data if r["名字"] == x), 16) for x in ("__xc_a", "__xc_z"))
    entries = {"%06X" % at: name[1:] for name, at, function in map_code() if not function and re.fullmatch(r"_\w+", name)}
    for r in table:
        at = int(r["1051地址"], 16)
        in_code = builds["ML1"].a.section_of_va(at).name == ".text"
        k = bisect.bisect_right([x[0] for x in (code if in_code else there)], at) - 1
        start, size, row = (code if in_code else there)[k]
        inside, name = at < start + max(size, 1), plain(row["函数" if in_code else "名字"])
        for version, build in builds.items():
            where = row[version + "地址"]
            if not inside:                              # a text, or a part of a function behind its row: both must look the same
                good = re.fullmatch("[0-9A-F]{6}", r[version + "地址"]) and build.alike(at, int(r[version + "地址"], 16))
            elif where == "-" or in_code and at != start and version + "：机器码不同" in row["各版本附注"]:
                good = r[version + "地址"] == "-"
            else:
                good = r[version + "地址"] == "%06X" % (int(where, 16) + at - start)
            if not good:
                wrong.append("addresses-in-notes.tsv, %s: %s is not its place in %s" % (r["1051地址"], r[version + "地址"], version))
        off = "+%X" % (at - start)
        if in_code:
            entry = entries.get(r["ML4地址"])
            behind = "%s 的入口，距 %s %s" % (entry, name, off) if entry else "%s 的另一段，%s" % (name, off)
            want = name if at == start else "%s 里面，%s" % (name, off) if inside else behind
        elif first < at < last:
            want = "启动时执行的函数指针"
        else:
            want = name + ("，" + off) * (at != start) if inside else "没有名字的常量，例如文字"
        if r["是什么"] != want:
            wrong.append("addresses-in-notes.tsv, %s is something else than %s" % (r["1051地址"], r["是什么"]))
    return len(table), wrong


def plain(text):
    return " ".join(text.replace("`", "").split())


def differences(page, table, what, ordered=False):
    """[rows that only the page or only the table has, or that one of them has more often].  Both are lists of rows.
    ordered: they must also have the same order"""
    page, table = ([tuple(map(plain, r)) for r in rs] for rs in (page, table))
    left, out = {}, []
    for y in (Counter(table) - Counter(page)).elements():
        left.setdefault(y[0], []).append(y)
    for x in (Counter(page) - Counter(table)).elements():
        rest = left.get(x[0], [])                       # the same row with other texts: say only where they differ
        y = min(rest, key=lambda y: sum(a != b for a, b in zip(x, y)), default=None)
        if y is None:
            out.append("%s, not in data/: %s" % (what, " | ".join(x)[:120]))
            continue
        rest.remove(y)
        if len(x) != len(y):
            out.append("%s, %s: the page has %d cells, not %d" % (what, " | ".join(x)[:40], len(x), len(y)))
        for a, b in zip(x, y):
            if a != b:
                at = next((i for i, (s, t) in enumerate(zip(a, b)) if s != t), min(len(a), len(b)))
                a, b = (z[max(0, at - 20):at + 40] for z in (a, b))
                out.append("%s, %s: the page has '%s', data/ has '%s'" % (what, " | ".join(x)[:40], a, b))
    out += ["%s, not on the page: %s" % (what, " | ".join(y)[:120]) for ys in left.values() for y in ys]
    if ordered and not out and page != table:
        x = next(x for x, y in zip(page, table) if x != y)
        out = ["%s: the order is another one from here on: %s" % (what, " | ".join(x)[:80])]
    return out


def result(r):
    """The cell 返回值及影响的寄存器 of a function"""
    if r["不返回"]:
        return "不返回"
    m = re.match(r"([a-z]+)(?::([a-z]+))? *=", r["返回值"])
    own = {x if x[-1] == "i" else "e%sx" % x.strip("elx") for x in m.groups() if x} if m else ()             # al, ax -> eax
    others = ", ".join(x for x in r["改变的寄存器"].split(",") if x and x not in own)
    return "; ".join(x for x in (r["返回值"], others) if x) or "不改变任何通用寄存器"


def note(r, merged, names):
    """[the lines of the cell 备注 of a function].  merged: its row in merged-functions.tsv or None.  names: those at its address"""
    places = {}                                         # {name: [its places in virtual tables]}
    for x in filter(None, r["虚函数位置"].split(";")):
        places.setdefault(x.partition("=")[2], []).append(x.partition("=")[0])
    out = r["说明"].split("\\n") + ["不返回：抛出异常或结束程序。" * bool(r["不返回"])]
    if merged and (merged["依据"] != "推断" or merged["原版留下的函数"] != r["函数"]):
        kept = {"推断": "的是 %s（%s）。" % (merged["原版留下的函数"], merged["原版的目标文件"]),
                "只能确定目标文件": "的一份来自 %s，是其中哪一个没有定论。" % merged["原版的目标文件"]}
        out.append("【合并】%s 个相同的函数共用此地址，原版留下%s" % (merged["函数个数"], kept.get(merged["依据"], "哪一份没有定论。")))
    dropped = "、".join(x.strip() for x in r["编译后不传的参数"].split(";"))
    others = sorted(dict.fromkeys(x for x in names if x != r["函数"]), key=lambda x: x not in places)
    first = "、".join(x + ("（虚函数 %s）" % " ".join(places[x]) if x in places else "") for x in others[:5])
    out += ["原表作 %s。" % r["原表的函数名"] if r["原表的函数名"] else "",
            "源码中的参数 %s 在编译后不传递。" % dropped if dropped else "",
            "【虚函数】" + " ".join(places[r["函数"]]) if r["函数"] in places else "",
            "同址的其他函数（%d）：%s%s" % (len(others), first, " 等" * (len(others) > 5)) if others else "",
            "目标文件：" + r["目标文件"].rpartition(":")[2] if r["分组"][:2] in ("10", "11") else ""]
    return "\n".join(x for x in out if x)


def function_page(functions):
    """([the rows of functions.md], [what does not agree with functions.tsv, merged-functions.tsv and function-names.tsv])"""
    page, wrong, names = [], [], {}
    for above, r in page_rows(TOP / "functions.md"):
        page.append(list(r.values()))
        if above[2] != "%s0000～%sFFFF" % (page[-1][0][:2], page[-1][0][:2]) or page[-2:-1] and page[-2][0] >= page[-1][0]:
            wrong.append("functions.md: %s is not in its place" % page[-1][0])
    merged = {r["1051地址"]: r for r in rows(DATA / "merged-functions.tsv")}
    for r in rows(DATA / "function-names.tsv"):
        names.setdefault(r["1051地址"], []).append(r["函数"])
    wanted = []
    for r in functions:
        at, part = r["1051地址"], r["函数"].startswith("（")              # two parts of functions have a remark instead of a name
        wanted.append([at, r["大小"][2:], r["函数" if part else "声明"], result(r), r["调用者清栈"],
                       note(r, merged.get(at), () if part else names[at]), r["源码文件"].rpartition("/")[2]])
    return page, wrong + differences(page, wanted, "functions.md")


def workbook(page):
    """[cells of functions.xlsx whose text is not the one of functions.md]"""
    book, tag = zipfile.ZipFile(TOP / "functions.xlsx"), "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    texts = ["".join(t.text or "" for t in x.iter(tag + "t")) for x in ElementTree.fromstring(book.read("xl/sharedStrings.xml"))]
    cells = {c.get("r"): texts[int(c.find(tag + "v").text)] if c.get("t") == "s" else c.findtext(tag + "v", "")
             for c in ElementTree.fromstring(book.read("xl/worksheets/sheet1.xml")).iter(tag + "c")}
    wanted = {"%s%d" % (column, i): text for i, r in enumerate(page, 3) for column, text in zip("ABCDEFG", r)}
    return ["functions.xlsx, %s has another text: %s" % (at, cells.get(at, "")[:80]) for at in sorted(set(cells) | set(wanted))
            if not re.fullmatch("[A-G][12]", at) and cells.get(at, "") != wanted.get(at, "")]


def bases(r, size):
    """[(offset, size, name)] for the base classes of a class, without GameObject"""
    out = []
    for x in re.split(r",(?![^<]*>)", r["基类"]) if r["基类"] != "-" else ():
        base, _, at = x.rpartition("@")
        out += [(int(at, 16), size.get(base, 0), base)] * (base != "GameObject")
    return out


def class_rows(classes, members):
    """[class, offset, type, name, note] for every row in the sections of the classes"""
    size = {r["类"]: int(r["大小"], 16) for r in classes}
    # The section of a class has its own members.  Of the base classes, it repeats only those of GameObject.
    out = [[r["类"], r["偏移"], r["类型"], r["名字"], r["说明"] + "（继承自 GameObject）" * (r["声明于"] != r["类"])]
           for r in members if r["声明于"] in (r["类"], "GameObject")]
    for r in classes:
        for at, n, base in bases(r, size):
            text = "%X～%X 继承自 %s" % (at, at + n - 1, base) if n > 4 else "继承自 %s（只有虚表指针）" % base
            out.append([r["类"], "%X" % at, "", "", text])
    return out


def item_text(name, size, number):
    """What the text of a class says about its place in a DataArray.  number: the row of the member mID of the items"""
    if name not in size:
        return ""
    total, at, width = int(size[name], 16), int(number["偏移"], 16), int(number["字节"])
    rest = total - at - width
    return "在 DataArray 里每项占 %X，+%X 是 %d 字节的编号" % (total, at, width) + "，后面有 %d 字节的填充" % rest * bool(rest)


def place(r):
    """The address of a piece of global data on the pages.  If the place in the original is only presumed, it is the one in ML7"""
    return r["ML7地址"] if r["1051地址"] == "-" else r["1051地址"]


def data_note(r):
    """The last cell of a piece of global data"""
    inside = "；%s 内的静态变量" % r["函数"] if r["函数"] != "-" else ""
    other = "目标文件 " + r["目标文件"] if r["目标文件"] != "-" else ""
    return (r["说明"] + inside).lstrip("；") or other


def usual_data(data):
    """[(name, its row in data/globals.tsv)] for the table 其他常用的全局数据 of memory-pointers.md, and [what that file lacks]"""
    there = {tuple(map(plain, (r["名字"].rpartition("::")[2], r["1051地址"], r["类型"], r["说明"]))): r for r in data}
    page = [r for above, r in page_rows(TOP / "memory-pointers.md") if above.get(3) == "其他常用的全局数据"]
    found = [(r["名字"], there.get(tuple(map(plain, r.values())))) for r in page]
    return [x for x in found if x[1]], ["memory-pointers.md: data/globals.tsv has no %s" % " | ".join(r.values())
                                       for r, x in zip(page, found) if not x[1]]


def memory_page(data):
    """(what is on memory-pointers.md, [what does not agree with the files in data/])"""
    page, wrong = {}, usual_data(data)[1]
    for above, r in page_rows(TOP / "memory-pointers.md"):
        page.setdefault(above[2], []).append((above.get(3), above.get(4), r))
    # {heading: the first line of text below it}, for the classes and the enumerations, and {chapter: [(group, heading)]}
    text = (TOP / "memory-pointers.md").read_text(encoding="utf-8")
    first = {seen(name): plain(seen(line)) for name, line in re.findall(r"^#### (.*)\n\n(.*)", text, re.M)}
    sections, above = {}, {}
    for marks, name in re.findall(r"^(##+) (.*)$", text, re.M):
        above[len(marks)] = seen(name)
        if len(marks) == 4:
            sections.setdefault(above[2], []).append((above[3], above[4]))
    place_of = {name: i for i, (_, name) in enumerate(sections["类和结构"] + sections["枚举"])}

    def check(what, part, wanted, order=None):
        """order: gives the place of a row on the page, if data/ has the rows in another order"""
        wanted = sorted(wanted, key=order) if order else wanted
        wrong.extend(differences(part, wanted, "memory-pointers.md, " + what, True))

    def by_name(r):
        return place_of.get(r[0], -1)
    paths, classes, members, enums = (rows(DATA / ("%s.tsv" % x)) for x in ("paths", "classes", "class-members", "enums"))

    base = next(r["1051地址"] for r in data if r["名字"].rpartition("::")[2] == "gLawnApp")
    ways = [["gLawnApp", "LawnApp", "[%s]" % base, "应用程序对象"]]
    for r in paths:                                     # behind the address of the block of an array is the number of its places
        m = re.match(r"\[(.+)\+(\w+)\]\+i×", r["1051地址"])
        most = "；用过的最大项数在 %s+%X" % (m[1], int(m[2], 16) + 4) if m else ""
        ways.append(["　" * (int(r["层"]) - 1) + r["成员"], r["类"], r["1051地址"], r["说明"] + most])
    check("paths", [[x.replace("　", "- ") for x in r.values()] for title, _, r in page["基址与路径"] if title == "从主基址出发"],
          [[x.replace("　", "- ") for x in r] for r in ways])

    for chapter in ("类和结构", "枚举"):
        check("the sections of " + chapter, sections[chapter],
              [(group, next(iter(r.values()))) for group, name, r in page[chapter] if not name])
    check("classes", [r.values() for _, name, r in page["类和结构"] if not name],
          [[r["类"], r["大小"], r["说明"]] for r in classes], by_name)
    check("members", [[name, *r.values()] for _, name, r in page["类和结构"] if name], class_rows(classes, members),
          lambda r: (by_name(r), int(r[1], 16), r[2] != ""))
    size = {r["类"]: r["大小"] for r in classes}
    numbers = {r["类"]: r for r in members if r["名字"] == "mID"}
    for r in classes:
        item = "DataArray<%s>::DataArrayItem" % r["类"]
        want = [r["说明"], "大小 %s（%d 字节）" % (r["大小"], int(r["大小"], 16)),
                item_text(item, size, numbers.get(item)), "源码 " + r["源码"] if r["源码"] != "-" else ""]
        if first.get(r["类"], "") != plain("；".join(filter(None, want)) + "。"):
            wrong.append("memory-pointers.md, the text of %s: %s" % (r["类"], first.get(r["类"], "")[:120]))

    count, source = Counter(r["枚举"] for r in enums), {r["枚举"]: r["源码"] for r in reversed(enums)}
    index = [r for _, name, r in page["枚举"] if not name]
    said = {r["枚举"]: r["说明"] for r in index}
    check("enumerations", [[r["枚举"], r["值的个数"], first.get(r["枚举"], "")] for r in index],
          [[k, str(n), "%s。源码 %s。" % (said.get(k, ""), source[k])] for k, n in count.items()], by_name)
    check("values", [[name, r["值"], r["十六进制"], r["名字"], r.get("说明", "")] for _, name, r in page["枚举"] if name],
          [[r["枚举"], r["值"], "%X" % int(r["值"]), r["名字"], r["说明"]] for r in enums], by_name)

    wanted = [["ML7 " * (r["1051地址"] == "-") + "地址", place(r), r["名字"], r["类型"], r["字节"], data_note(r)] for r in data]
    group_of = {(next(iter(r)), next(iter(r.values())), plain(r["名字"])): i for i, (_, _, r) in enumerate(page["全局数据"])}
    check("global data", [[next(iter(r)), *r.values()] for _, _, r in page["全局数据"]], wanted,
          lambda r: group_of.get((r[0], r[1], plain(r[2])), -1))
    for (group, name, r), (*other, s) in zip(page["全局数据"], page["全局数据"][1:]):
        if [group, name] == other and next(iter(r.values())) > next(iter(s.values())):
            wrong.append("memory-pointers.md: %s is not in its place" % " | ".join(s.values())[:80])
    return "%d paths, %d classes, %d enumerations with %d values, %d pieces of global data" % (
        len(paths), len(classes), len(count), len(enums), len(data)), wrong


# a remark that only the trees have
MARK = r"(?:就在这里|\+[0-9A-F]+ 下一个|见 ┌[^，（）]+|就是主基址指向的那个对象|\d+ 字节)"
# Data of these types have no size in the trees.
SIMPLE = {"bool": 1, "char": 1, "unsigned char": 1, "short": 2, "double": 8,
          **dict.fromkeys(("int", "float", "long", "unsigned int", "unsigned long", "IAT slot"), 4)}


def trees(lines):
    """([(text, [the same for the lines below it])], [lines that are not drawn as their place asks])"""
    out, above, depths, wrong, more = [], [], [], [], {}
    for line in lines:
        m = re.fullmatch(r"((?:│ |  )*)(┌|[├└]─[─┬])(.*)", line)
        depth = len(m[1]) // 2 + 1 if m and m[2] != "┌" else 0
        node = (m[3] if m else line, [])
        del above[depth:]
        (above[-1][1] if above else out).append(node)
        above.append(node)
        depths.append(depth)
    # Whether another line of the same level follows decides how a line begins.  So go from the last line to the first.
    for line, depth, after in reversed(list(zip(lines, depths, depths[1:] + [0]))):
        start = "".join("│ " if more.get(k) else "  " for k in range(1, depth))
        start += ("├─" if more.get(depth) else "└─") + ("┬" if after > depth else "─") if depth else "┌"
        if not line.startswith(start):
            wrong.append("memory-pointers-tree.txt, the lines are not drawn right at " + line[:60])
        more = {**{k: x for k, x in more.items() if k < depth}, depth: True}
    return out, wrong


def tree_files():
    """([(chapter, group or None, [the lines of its trees])] of memory-pointers-tree.txt, [(heading, [the lines below it])] of
    memory-pointers-tree.md, [what differs between the lines of both])"""
    parts, blocks, code = [("", None, [])], [("", [])], False
    for line in (TOP / "memory-pointers-tree.txt").read_text(encoding="utf-8").splitlines():
        chapter, group = re.fullmatch("=+ (.*) =+", line), re.fullmatch("【(.*)】", line)
        if chapter or group:
            parts.append((chapter[1] if chapter else parts[-1][0], group and group[1], []))
        elif re.match("[│ ]*[┌├└]", line):
            parts[-1][2].append(line)
    for line in (TOP / "memory-pointers-tree.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("```"):
            code = not code
        elif code:
            blocks[-1][1].extend([line] * bool(line))
        elif re.match("##+ ", line):
            blocks.append((seen(line.lstrip("# ")), []))
    page, text = ([(x,) for _, lines in part for x in lines] for part in (blocks, [x[1:] for x in parts]))
    names = (("not on the page", "only in memory-pointers-tree.txt"), ("not in data/", "only in memory-pointers-tree.md"))
    wrong = differences(page, text, "the trees", True)
    for old, new in names:
        wrong = [x.replace(old, new) for x in wrong]
    wrong += ["there is a tree above the first heading: " + x[-1][0][:80] for x in (parts[0], blocks[0]) if x[-1]]
    return parts[1:], blocks[1:], wrong


def split_marks(text):
    """(the text without the remarks at its end, [these remarks])"""
    m = re.search("（(%s(?:，%s)*)）$" % (MARK, MARK), text)
    return (text[:m.start()], m[1].split("，")) if m else (text, [])


def tree_line(at, kind, name, note):
    return plain("%s//[%s] %s %s" % (at, kind, name, note))


class Trees:
    """Compares the trees with the files in data/, and their order with memory-pointers.md.  wrong gets what does not agree"""
    CHAPTERS = ("从主基址出发", "其他常用的全局数据", "类和结构", "枚举", "全局数据")

    def __init__(self, data):
        self.data = data
        self.classes, self.members, self.enums = {r["类"]: r for r in rows(DATA / "classes.tsv")}, {}, {}
        for r in rows(DATA / "class-members.tsv"):
            self.members.setdefault(r["类"], []).append(r)
        for r in rows(DATA / "enums.tsv"):
            self.enums.setdefault(r["枚举"], []).append(r)
        self.size = {k: int(r["大小"], 16) for k, r in self.classes.items()}
        self.ways = {(r["类"], r["1051地址"]) for r in rows(DATA / "paths.tsv")}
        # {chapter of memory-pointers.md: {group: [its rows]}}, without the sections of the single classes and enumerations
        self.groups = {}
        for above, r in page_rows(TOP / "memory-pointers.md"):
            if above[2] == "全局数据" or 4 not in above:
                self.groups.setdefault(above[2], {}).setdefault(above.get(4, above[3]), []).append(r)
        self.parts, self.blocks, self.wrong = tree_files()
        self.count, self.found = sum(len(lines) for *_, lines in self.parts), {x: [] for x in self.CHAPTERS}
        for chapter, _, lines in self.parts:
            nodes, bad = trees(lines)
            self.wrong += bad
            self.found.setdefault(chapter, []).extend(nodes)
        self.opened, self.there = {}, set()     # {class: the offsets on the way to it}, {(class, address) that the tree has}

    def check(self, what, part, wanted, ordered=True, file="memory-pointers-tree.txt"):
        self.wrong += differences([[x] for x in part], [[x] for x in wanted], file + ", " + what, ordered)

    def leaves(self, nodes):
        """[the text of each line].  Nothing can stand below them"""
        self.wrong += ["memory-pointers-tree.txt, nothing can stand below " + text[:60] for text, below in nodes if below]
        return [text for text, _ in nodes]

    def known(self, kind):
        """The class that this type is, points to, or has an array of"""
        kind = re.sub(r"\[\d+\]$|\*$", "", kind)
        return next((x for x in (kind, "Sexy::" + kind) if x in self.classes), None)

    def lines_of(self, cls, own=False, base=0, before=""):
        """[the text of each line for the members of a class].  Behind a structure inside it, the members of that one follow,
        with the whole offset.  own: without those of the base classes, except GameObject"""
        out, array = [], re.fullmatch("DataArray<(.+)>", cls)
        for r in self.members.get(cls, ()):
            if own and r["声明于"] not in (cls, "GameObject"):
                continue
            at, kind, name, note = base + int(r["偏移"], 16), r["类型"], before + r["名字"], r["说明"]
            if array and before and r["名字"] == "mBlock":              # inside an object, the block is shown as the items
                kind, note = array[1] + "*", self.classes[array[1]]["说明"]
            out.append(tree_line("%X" % at, kind, name, note))
            inner = self.known(kind) if kind[-1] not in "*]" and not kind.startswith("std::") else None
            if inner and not cls.endswith("::DataArrayItem"):
                out += self.lines_of(inner, False, at, name + ".")
        return out

    def item(self, cls):
        return "DataArray<%s>::DataArrayItem" % cls

    def look(self, cls, text, below, address=None, way=()):
        """Compares the remarks of a line for a member of cls, and the lines below it.  address: where the object is, if known"""
        text, marks = split_marks(text)
        m = re.match(r"(\w+)//\[(.+?)\] (\S+)", text)
        if not m or not self.known(m[2]):
            self.leaves([(text, below)])
            self.wrong += ["memory-pointers-tree.txt, %s: %s" % (text[:60], x) for x in marks]
            return
        at, kind, name = m.groups()
        other, wanted, here = self.known(kind), [], ""
        if kind[-1] == "]":
            wanted, here = ["就在这里", "+%X 下一个" % self.size[other]], "%s+%s+i×%X" % (address, at, self.size[other])
        elif kind[-1] == "*" and name.endswith(".mBlock"):
            step = self.size[self.item(other)]
            wanted, here = ["+%X 下一个" % step], "[%s+%s]+i×%X" % (address, at, step)
        elif kind[-1] == "*":
            here = "[%s+%s]" % (address, at)
        if not below and (wanted or (other, here) in self.ways or cls.endswith("::DataArrayItem")):
            wanted.append("见 ┌" + other)
        if marks != wanted:
            self.wrong.append("memory-pointers-tree.txt, %s: the remarks are %s, not %s" % (text[:60], marks, wanted))
        self.there.add((other, here))
        if below:
            if (other, here) not in self.ways:
                self.wrong.append("memory-pointers-tree.txt: data/paths.tsv has no %s at %s" % (other, here))
            self.follow(other, below, here, [*way, at])

    def follow(self, cls, nodes, address, way=()):
        """Compares the lines below an object of a class at this address, and below those to which it leads"""
        if cls in self.opened:
            self.wrong.append("memory-pointers-tree.txt has the members of %s twice" % cls)
        self.opened[cls] = " → ".join(way) or address.strip("[]")
        wanted = self.lines_of(cls)
        if re.search(r"\]\+i×\w+$", address):                          # an item of a DataArray has its ID behind the object
            wanted += [tree_line(r["偏移"], r["类型"], r["名字"], r["说明"]) for r in self.members[self.item(cls)]
                       if r["名字"] == "mID"]
        self.check(cls, [split_marks(text)[0] for text, _ in nodes], wanted)
        for text, below in nodes:
            self.look(cls, text, below, address, way)

    def objects(self):
        base = next(r["1051地址"] for r in self.data if r["名字"].rpartition("::")[2] == "gLawnApp")
        (root, nodes), *rest = self.found["从主基址出发"] or [("", [])]
        size = self.classes["LawnApp"]["大小"]
        self.check("the main base", [root, *(x for x, _ in rest)],
                   ["%s//[LawnApp*] gLawnApp 主基址：应用程序对象（大小 %s）" % (base, size)])
        self.follow("LawnApp", nodes, "[%s]" % base)
        self.check("ways", [" ".join(x) for x in self.there & self.ways], [" ".join(x) for x in self.ways], False)

        # The other objects behind global data.  A type with a star is a pointer to one object, or to the first of an array.
        nodes = self.found["其他常用的全局数据"]
        self.check("usual data", [split_marks(text)[0] for text, _ in nodes],
                   [tree_line(r["1051地址"], r["类型"], name, r["说明"]) for name, r in usual_data(self.data)[0]], False)
        for text, below in nodes:
            text, marks = split_marks(text)
            m = re.match(r"(\w+)//\[(.+?)\] (\S+)", text)
            other, wanted = self.known(m[2]) if m else None, []
            if m and m[2] in ("SexyApp*", "SexyAppBase*"):
                wanted = ["就是主基址指向的那个对象"]
            elif other and m[3] != "gLawnApp":
                array = m[2][-1] == "]" or m[3].endswith("Array")
                wanted = ["就在这里"] * (m[2][-1] != "*") + ["+%X 下一个" % self.size[other]] * array + ["见 ┌" + other] * (not below)
            if marks != wanted or below and not other:
                self.wrong.append("memory-pointers-tree.txt, %s: the remarks are %s, not %s" % (text[:60], marks, wanted))
            elif below:
                self.follow(other, below, m[1])

    def names(self, chapter):
        """[(group, [classes or enumerations whose members stand above], [the others])], as memory-pointers.md has them"""
        out = [(group, [next(iter(r.values())) for r in rs]) for group, rs in self.groups.get(chapter, {}).items()]
        return [(group, [x for x in xs if x in self.opened], [x for x in xs if x not in self.opened]) for group, xs in out]

    def structures(self):
        wanted = []
        for cls in (x for _, first, rest in self.names("类和结构") for x in first + rest if x in self.classes):
            r = self.classes[cls]
            words = [plain(r["说明"]), "源码 " + r["源码"] if r["源码"] != "-" else ""]
            words.append("成员在上面的 " + self.opened[cls] if cls in self.opened else "")
            wanted.append("%s（大小 %s）%s" % (cls, r["大小"], "；".join(filter(None, words))))
        self.check("classes", [text for text, _ in self.found["类和结构"]], wanted)
        for text, below in self.found["类和结构"]:
            cls = text.partition("（大小")[0]
            if cls not in self.classes or cls in self.opened:
                self.leaves([(text, below)])
                continue
            wanted = self.lines_of(cls, True)
            for at, n, base in bases(self.classes[cls], self.size):
                wanted.append("%X～%X//继承自 %s" % (at, at + n - 1, base) if n > 4 else "%X//继承自 %s，只有虚表指针" % (at, base))
            wanted.sort(key=lambda x: int(re.match("[0-9A-F]+", x)[0], 16))
            self.check(cls, [split_marks(x)[0] for x, _ in below], wanted)
            for x, deeper in below:
                self.look(cls, x, deeper)

    def values(self):
        # The words about an enumeration are only on the page.
        page = {r["枚举"]: r["说明"] for rs in self.groups["枚举"].values() for r in rs}
        self.check("enumerations", [text for text, _ in self.found["枚举"]], [
            "%s（%d 个值）%s；源码 %s" % (k, len(self.enums[k]), page[k], self.enums[k][0]["源码"]) for k in page if k in self.enums])
        for text, below in self.found["枚举"]:
            name = text.partition("（")[0]
            self.check(name, self.leaves(below), [
                "%s%s//%s %s" % (r["值"], "(%X)" % int(r["值"]) if int(r["值"]) > 9 else "", r["名字"], r["说明"])
                for r in self.enums.get(name, ())])

    def global_data(self):
        there, wanted = {(place(r), plain(r["名字"])): r for r in self.data}, []
        for group, rs in self.groups["全局数据"].items():
            title = re.sub("（.*", "", group).replace("：", "，")
            wanted.append(("%s（%d 个%s）" % (title, len(rs), "，下面是 ML7 的地址" * ("推定" in group)), []))
            for r in rs:
                r = there.get((next(iter(r.values())), plain(r["名字"])))
                if not r:
                    continue
                line, known = tree_line(place(r), r["类型"], r["名字"], data_note(r)), SIMPLE.get(r["类型"], 4 * (r["类型"][-1] == "*"))
                wanted[-1][1].append(line if known else "%s（%s 字节）" % (line, r["字节"]))
                if known not in (0, int(r["字节"])):
                    self.wrong.append("memory-pointers-tree.txt does not say that %s has %s bytes" % (r["名字"], r["字节"]))
        self.check("global data", [text for text, _ in self.found["全局数据"]], [text for text, _ in wanted])
        for (text, below), (_, lines) in zip(self.found["全局数据"], wanted):
            self.check(text, self.leaves(below), lines)

    def titles(self):
        """The chapters and groups of both files are those of memory-pointers.md.  The other headings of memory-pointers-tree.md
        name a class or an enumeration, or the offsets on the way to a class"""
        text, page = [], []
        for chapter in self.CHAPTERS:
            text.append(chapter)
            page.append("%s: " % chapter)
            for group, first, rest in self.names(chapter):
                text.append(group)
                if chapter == "全局数据":
                    page.append("%s: %s" % (group, re.sub("（.*", "", group).replace("：", "，")))
                else:
                    page += ["%s: %s" % (group, " ".join(first))] + ["%s: %s" % (x, x) for x in rest]
        self.check("headings", [group or chapter for chapter, group, _ in self.parts], text)

        named, opened = [], []
        for heading, lines in self.blocks:
            m = re.fullmatch(r"((?:\w+ → )*)([0-9A-F]+)(?:～([0-9A-F]+))? ([^ ：]+)(?:：(.+)| 的其他成员)?", heading)
            if not m:
                roots = [x[1:].partition("（")[0] for x in lines if x[0] == "┌"]
                named.append("%s: %s" % (heading, " ".join(roots) if heading not in self.CHAPTERS else ""))
                continue
            deep = [len(re.match("[│ ]*", x)[0]) for x in lines]
            level = [x.strip("│┌├└─┬ ") for x, n in zip(lines, deep) if n == deep[0]]              # those as far in as the first
            if heading.endswith(" 的其他成员"):
                way = m[1][:-3] or self.opened["LawnApp"]
                good = lines and way == self.opened.get(m[4])
                good = good and [x.split("//")[0] for x in (level[0], level[-1])] == [m[2], m[3] or m[2]]
            else:
                opened.append(m[4])
                short = re.split("[：，；（。]", self.classes[m[4]]["说明"])[0] if m[4] in self.classes else None
                good = lines and self.opened.get(m[4]) == m[1] + m[2] and (m[5] or "") == short
                good = good and level[0].startswith(m[2] + "//")
                if good and lines[0][0] != "┌":         # only the member that leads to the class, and its parts
                    member = re.search(r"\] (\S+)", level[0])[1]
                    good = all(re.search(r"\] (\S+)", x)[1].startswith(member + ".") for x in level[1:])
            if not good:
                self.wrong.append("memory-pointers-tree.md, the heading '%s' does not fit the lines below it" % heading)
        self.check("headings", named, page, True, "memory-pointers-tree.md")
        self.check("headings", opened, self.opened, True, "memory-pointers-tree.md")


def tree_pages(data):
    """(what is in the two files, [what does not agree with data/, with memory-pointers.md or between them])"""
    there = Trees(data)
    for part in (there.objects, there.structures, there.values, there.global_data, there.titles):
        part()
    return "memory-pointers-tree.txt, memory-pointers-tree.md: %d lines, %d of the %d classes below an object" % (
        there.count, len(there.opened), len(there.classes)), there.wrong


def build_pages(version, functions, data):
    """(what is on the two pages of a build, [what does not agree with data/])"""
    size, wrong, parts = "ML1" if version == "ML1" else "", [], {}
    for page in level_pages(version):
        for above, r in page_rows(page):
            parts.setdefault(above[2], []).append(list(r.values()))

    def check(part, wanted, by_address=True):
        wanted = sorted(wanted, key=lambda r: r[0]) if by_address else wanted
        wrong.extend(differences(parts.pop(part, []), wanted, "%s, %s" % (version, part), True))
    remarks = {"机器码不同。": [], "不存在。": [], "": []}
    for r in functions:
        for x in r["各版本附注"].split("\\n"):
            if x.startswith(version + "："):
                kind, text = re.match("(机器码不同。|不存在。|)(.*)", x.partition("：")[2]).groups()
                there = [r[version + "地址"]] + [r[size + "大小"][2:]] * (kind == "机器码不同。") if kind != "不存在。" else []
                remarks[kind].append(there + [r["1051地址"]] + [r["大小"][2:]] * bool(kind) + [r["函数"], text])
    check("机器码不同的函数", remarks["机器码不同。"])
    check("不存在的函数", remarks["不存在。"])
    check("机器码相同，别的地方不同的函数", remarks[""])
    other = {r[2] for r in remarks["机器码不同。"]}
    here = [r for r in functions if r[version + "地址"] != "-"]
    check("全部函数", [[r[version + "地址"], r[size + "大小"][2:], r["1051地址"], r["函数"]] +
                   ["不同" * (r["1051地址"] in other)] * bool(other) for r in here])

    there, absent = ([r for r in data if (r[version + "地址"] == "-") == x] for x in (False, True))
    check("全部全局数据", [[r[version + "地址"], r[size + "字节"], r["1051地址"].replace("-", "未定（ML7：%s）" % r["ML7地址"]), r["名字"]]
                     for r in there])
    check("不存在的数据", [[r["1051地址"], r["字节"], r["名字"]] for r in absent])
    mark = version + " 里内容不同："
    check("内容不同的数据", [[r[version + "地址"], r["1051地址"], r["名字"], r["说明"].partition(mark)[2]] for r in data if mark in r["说明"]])
    usual = [[name, r[version + "地址"], r["1051地址"], r["类型"]] for name, r in usual_data(data)[0]]
    check("常用的全局数据", usual, False)
    wrong += ["%s: the tool does not know the table %s" % (version, x) for x in parts]
    base = next(r[1] for r in usual if r[0] == "gLawnApp")
    if "主基址是 `%s`" % base not in page.read_text(encoding="utf-8"):      # still the second one, memory-pointers.md
        wrong.append("%s: the main base is not %s" % (repo.show(page), base))
    return "%d functions, %d pieces of global data" % (len(here), len(there)), wrong


def columns():
    """(how many columns the tables have, [what data/columns.tsv lacks or has in addition])"""
    said, words, wrong = {}, {}, []
    for r in rows(DATA / "columns.tsv"):
        if r["word"]:
            words.setdefault((r["file"], r["column"]), set()).add(r["word"])
        else:
            said.setdefault(r["file"], []).append(r["column"])
    files = {p.name: rows(p) for p in sorted(DATA.glob("*.tsv"))}
    for name in sorted(set(said) | set(files)):
        there = list(files[name][0]) if files.get(name) else []
        if there != said.get(name, []):
            wrong.append("%s has the columns %s, but columns.tsv has %s" % (name, " ".join(there), " ".join(said.get(name, []))))
    for (name, column), known in words.items():
        cells = {r[column] for r in files.get(name, ()) if r.get(column)}
        used = {x for cell in cells for x in ([cell] if cell in known else re.split("[、（）]", cell)) if x}
        wrong += ["%s: %s: %s in columns.tsv" % (name, column, what + " ".join(sorted(x))) for what, x in (
            ("missing ", used - known), ("not used ", known - used)) if x]
    return sum(map(len, said.values())), wrong


def slug(text):
    return re.sub(r"[^\w\- ]", "", re.sub(r"[`*\\]", "", text.strip().lower())).replace(" ", "-")


def links():
    """(how many links the pages have, [links that lead nowhere])"""
    pages = [*TOP.rglob("*.md"), *(p for level in repo.LEVELS for p in level_pages(level) if p.is_file())]
    texts = {p.resolve(): p.read_text(encoding="utf-8").replace("\r\n", "\n") for p in sorted(pages)}
    anchors = {p: {slug(x) for x in re.findall(r"^#+ (.*)$", text, re.M)} | set(re.findall(r'<a id="([^"]+)">', text))
               for p, text in texts.items()}
    count, wrong = 0, []
    for page, text in texts.items():
        lines = text.split("\n")
        for i, start, end in repo.page_links(lines, repo.show(page)):
            target = unquote(lines[i][start:end])
            if re.match(r"https?:", target):
                continue
            count += 1
            path, _, anchor = target.partition("#")
            to = (page.parent / path).resolve() if path else page
            if not to.exists() or anchor and to in texts and anchor not in anchors[to]:
                wrong.append("%s:%d leads nowhere: %s" % (repo.show(page), i + 1, target))
    return count, wrong


def cited():
    """({(file, lines)} of all places in src/, how many places lie in the sources of Visual C++ or Windows)"""
    places, external = set(), 0
    for name, columns in CITING.items():
        for r in rows(DATA / name):
            found = CITE.findall("; ".join(r[c] for c in columns))
            if name == "functions.tsv" and r["源码行"]:
                found.append((r["源码文件"], r["源码行"]))
            for path, spans in found:
                if path.startswith(EXTERNAL) or "/" not in path and path not in OWN:
                    external += 1
                else:                                   # 0: the compiler made the function, so no line says it
                    places.update((re.sub("^src/", "", path), span) for span in spans.split(",") if span != "0")
    return places, external


def digest(path, span):
    """The first 16 digits of the SHA-256 of some lines of a file in src/, or what is wrong"""
    file = repo.path("src") / path
    if file not in digest.files:
        digest.files[file] = file.read_bytes().replace(b"\r\n", b"\n").split(b"\n") if file.is_file() else None
    text = digest.files[file]
    first, last = (int(x) for x in (span.split("-") * 2)[:2])
    if text is None:
        return "is missing"
    if not 1 <= first <= last <= len(text):
        return "has only %d lines" % len(text)
    return hashlib.sha256(b"\n".join(x.rstrip(b" \t") for x in text[first - 1:last])).hexdigest()[:16]


digest.files = {}


def lines(places):
    """[places whose text is not the recorded one]"""
    table = rows(DIGESTS)
    recorded = {(r["file"], r["lines"]): r["sha256_16"] for r in table}
    wrong = [] if len(recorded) == len(table) else ["%s names a place twice" % repo.show(DIGESTS)]
    for path, span in sorted(places):
        now = digest(path, span)
        if len(now) != 16:
            wrong.append("src/%s:%s: the file %s" % (path, span, now))
        elif (path, span) not in recorded:
            wrong.append("src/%s:%s has no row in %s" % (path, span, repo.show(DIGESTS)))
        elif recorded[path, span] != now:
            wrong.append("src/%s:%s has another text now" % (path, span))
    return wrong + ["src/%s:%s: no table names it any more" % x for x in sorted(set(recorded) - places)]


def write(places):
    bad = [x for x in sorted(places) if len(digest(*x)) != 16]
    for path, span in bad[:SHOWN]:
        print("src/%s:%s: the file %s" % (path, span, digest(path, span)))
    if bad:
        raise SystemExit("%d places do not exist, nothing written" % len(bad))
    with open(DIGESTS, "w", encoding="utf-8", newline="\n") as f:
        f.write("file\tlines\tsha256_16\n")
        for path, span in sorted(places, key=lambda x: (x[0].lower(), x[0], [int(n) for n in x[1].split("-")])):
            f.write("%s\t%s\t%s\n" % (path, span, digest(path, span)))
    print("%s: %d places" % (repo.show(DIGESTS), len(places)))
    return 0


def main():
    args = repo.arguments(__doc__, 0)
    if args not in ([], ["--write"]):
        sys.exit(__doc__)
    for p in (TOP, *(p for version in OTHERS for p in level_pages(version))):
        if not p.exists():
            sys.exit("missing: %s.  No tool here can make it, so take it from another copy of this repository" % repo.show(p))
    places, external = cited()
    if args:
        return write(places)
    failed = 0

    def say(name, text, wrong):
        nonlocal failed
        failed += bool(wrong)
        print("%-6s %-10s %s" % ("FAILED" if wrong else "ok", name, text), flush=True)
        for x in wrong[:SHOWN]:
            print("                  " + x)
        if len(wrong) > SHOWN:
            print("                  and %d more" % (len(wrong) - SHOWN))

    functions, data = rows(DATA / "functions.tsv"), rows(DATA / "globals.tsv")
    images, wrong = programs()
    say("programs", "%d files with the SHA-256 that the tables name" % len(images), wrong)
    regular, original, builds = parse_relocs(PE(str(repo.need("base_exe")))), [], {}        # the places that hold an address
    for version in BUILDS:
        there = Places(images["1051"], images[version], version, functions, data, regular if version == "ML4" else original)
        for name, table, code in (("functions", there.functions, True), ("data", there.data, False)):
            good, other, absent, wrong = there.compare(table, code)
            say(name, "%s: %d of %d as in the original, %d with other %s, %d not in this build" % (
                version, good, len(table), other, "code" if code else "contents", absent), wrong)
        if version == "ML4":
            original = sorted(there.found)
        if version != "ML7":
            builds[version] = there
            wrong = ["%06X has several counterparts: %s" % (u, ", ".join("%06X" % v for v in sorted(vs)))
                     for u, vs in sorted(there.counterparts.items()) if len(vs) > 1]
            wrong += ["%06X does not differ in the known way" % u for v, u in sorted(KNOWN)
                      if v == version and u not in there.known]
            say("places", "%s: %d places without a row have a counterpart, %d are empty texts, %d are known to differ" % (
                version, len(there.counterparts), len(there.empty), len(there.known)), wrong)
    count, wrong = map_names(functions, rows(DATA / "function-names.tsv"))
    say("names", "%d functions of the regular build have a name in its MAP file" % count, wrong)
    count, wrong = columns()
    say("columns", "%d columns of the tables are explained in English" % count, wrong)
    count, wrong = mentioned(functions, data, builds)
    say("notes", "%d addresses that the descriptions mention" % count, wrong)
    count, wrong = shapes()
    say("pages", "%d tables have the columns and cells that they should have" % count, wrong)
    page, wrong = function_page(functions)
    say("pages", "functions.md, functions.xlsx: %d functions" % len(page), wrong + workbook(page))
    text, wrong = memory_page(data)
    say("pages", "memory-pointers.md: " + text, wrong)
    text, wrong = tree_pages(data)
    say("pages", text, wrong)
    for version in OTHERS:
        text, wrong = build_pages(version, functions, data)
        say("pages", "%s: %s" % (version, text), wrong)
    count, wrong = links()
    say("links", "%d links on the pages" % count, wrong)
    say("lines", "%d places in src/ (%d others are in the sources of Visual C++ and Windows)" % (len(places), external),
        lines(places))
    return 1 if failed else 0


if __name__ == "__main__":
    repo.run(main)
