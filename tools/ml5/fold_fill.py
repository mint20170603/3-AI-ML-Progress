"""Writes small functions that nobody calls into the sources of a trial copy.

Such a function is a candidate for the folding of identical functions until /OPT:REF discards it.  The sort of the candidates
does not keep the order of equal keys, so these functions decide which member of a group the linker keeps: see docs/folding.md.

usage, in a copy that trial_copy.py has made:
    python -I -B -X utf8 tools/ml5/fold_fill.py clean                    takes all these functions out again
    python -I -B -X utf8 tools/ml5/fold_fill.py list FILE                puts them where a table has them
    python -I -B -X utf8 tools/ml5/fold_fill.py pilot                    puts one at every possible place, for fold_plan.py
    python -I -B -X utf8 tools/ml5/fold_fill.py solution PLAN FILE       puts them where a solution of fold_search has them

FILE of the first use is, for example, research/r464-ml7/functions.tsv.  PLAN is the folder of the plan, work/fold-plan.
The FILE of the last use is solution.txt of fold_search.py.  best.txt works as well, but some groups are still wrong there.
The tool changes src/ of the copy and writes the table of the functions into a new folder below work.  It refuses to work in a
folder without the file TRIAL.txt.  tools/level_folders.py uses its functions to make ML7/src/ and ML9/src/.

Rules that keep everything else in its place:
- A new function stands on the line of the closing brace of the function in front of it, so no line number changes.
- Every function takes 2 numbers of the linker.  Its unit also gets 32 tables with the addresses of the new functions, and every
  table takes 2.  A block of functions has a multiple of 32, so the names behind it keep their numbers modulo 64.  In a framework
  object, a variable stands at a place that follows from its name, so the 32 names are chosen to stand side by side.
- A block ends in front of a function whose own number decides the form of a function (see name_forms.py).
- Only the unused tables refer to the functions, and those of the kind B to themselves.  A function without any reference gets
  no machine code and is not sorted.
"""
import csv
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent / "build")]
import repo  # noqa: E402
import build  # noqa: E402
import name_order  # noqa: E402

TABLES = 32
# Kind: the text of the function, and its address as an int (*)().  In the sort of the archived toolchain and program:
# A stands behind all live candidates, C in front of most other discarded ones, and B, which calls itself, behind nearly all.
KINDS = {"A": ("int {0}() {{ return 0x12345678; }}", "{0}"),
         "B": ("int {0}() {{ return {0}() * 3 + 1; }}", "{0}"),
         "C": ("void {0}() {{}}", "(int (*)()){0}")}
OURS = re.compile(r" (?:int (UnusedE\w+)\(\) \{ return (?:0x12345678|\1\(\) \* 3 \+ 1); \}|void UnusedE\w+\(\) \{\})")
COLUMNS = ("unit", "block", "file", "place", "line", "kind", "name", "behind")
OUR_TABLES = re.compile(r"(?:extern __declspec\(selectany\) int \(\*const gUnusedE\w+\[\]\)\(\) = \{[^}\n]*\};(?:\r?\n|\Z))+")
# Functions of the sources that nobody calls and that must get machine code, too, because they use a constant first
ALSO = {"SexyAppFramework/SexyAppBase.cpp": ("UnusedAppHue", "UnusedAppTime")}
BLOCK_STARTS = {"Lawn/Widget/CreditScreen.cpp": "void CreditScreen::Draw(",
                "Lawn/Widget/GameSelector.cpp": "GameSelector::GameSelector(",
                "SexyAppFramework/SEHCatcher.cpp": "void SEHCatcher::SubmitReportThread(",
                "SexyAppFramework/SexyAppBase.cpp": "bool SexyAppBase::IsScreenSaver("}
# Units without new functions: C code, the precompiled header, the drawing of triangles, the DRM code, the list of the resources
LEAVE = re.compile(r"ImageLib/(jpeg|png|zlib)|/ogg/|SWTri|Precompile|PopDRMComm|^Resources\.cpp|TodList", re.I)
# A function in this place would be taken for the one that the address in a comment names
NOT_HERE = {("Sexy.TodLib/TodCommon.cpp", 2)}
DIRECTIVE = re.compile(r"[ \t]*#[ \t]*(\w+)(?:[^\n]*\\\r?\n)*[^\n]*")
INCLUDED = re.compile(r'^[ \t]*#[ \t]*include[ \t]*"([^"]+\.cpp)"', re.M | re.I)


def table(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def plain(text):
    """The text of a source file without the functions and tables of this tool."""
    if "UnusedE" in text:
        text = OURS.sub("", text)
        tables = OUR_TABLES.search(text)
        if tables:
            front = text[:tables.start()]
            # behind a file without a line break at its end, the tables have one in front of them instead
            text = (front if tables[0].endswith("\n") else re.sub(r"\r?\n\Z", "", front)) + text[tables.end():]
    return text


def read(path):
    """The same for a file."""
    return plain(path.read_bytes().decode("latin-1"))


def is_function(head):
    """Does this text in front of a brace begin a function?"""
    if re.match(r"(struct|class|union|enum|typedef)\b", head):
        return False
    head = re.sub(r"\boperator\s*(\(\)|\[\]|[^\w\s(]+|\w+(\s*\*)?)", "operator", head)
    outside = re.sub(r"\([^()]*\)", "", re.sub(r"\([^()]*\)", "", head))
    return "(" in head and "=" not in outside


def places(text):
    """[(offset behind the closing brace, head, line, namespaces)] of all functions at the outer level that stand in no #if."""
    out, stack, head, i, conditions, line_start = [], [], "", 0, 0, True
    while i < len(text):
        c = text[i]
        directive = DIRECTIVE.match(text, i) if line_start else None
        if directive:
            conditions += (directive[1] in ("if", "ifdef", "ifndef")) - (directive[1] == "endif")
            i, line_start = directive.end(), False
        elif c == "\n":
            i, line_start, head = i + 1, True, head + " "
        elif text.startswith("//", i):
            i = text.find("\n", i) if "\n" in text[i:] else len(text)
        elif text.startswith("/*", i):
            i, line_start = text.index("*/", i) + 2, False
        elif c in "\"'":
            k = i + 1
            while text[k] != c:
                k += 2 if text[k] == "\\" else 1
            i, line_start, head = k + 1, False, head + '""'
        elif c == "{":
            words, kind, name = " ".join(head.split()), "inner", ""
            if all(x[0] == "namespace" for x in stack):
                space = re.search(r"\bnamespace\s*(\w*)$", words)
                kind = "namespace" if space else "function" if is_function(words) and not words.endswith('extern ""') else "other"
                name = space[1] if space else words
            stack.append((kind, name, conditions))
            i, line_start, head = i + 1, False, ""
        elif c == "}":
            kind, name, before = stack.pop()
            i, line_start, head = i + 1, False, ""
            free = before == conditions == 0 and all(x[2] == 0 for x in stack)
            if kind == "function" and free and text[i:].lstrip(" \t")[:1] != ";":
                out.append((i, name, text.count("\n", 0, i) + 1, tuple(x[1] for x in stack)))
        else:
            line_start = line_start and c in " \t\r"
            head = "" if c == ";" else head + c
            i += 1
    if stack or conditions:
        raise SystemExit("the braces or the #if of a file do not match")
    return out


def places_in(src, name):
    """The same for a file.  An error names it"""
    try:
        return places(read(src / name))
    except (IndexError, SystemExit, ValueError):
        raise SystemExit("src/%s: the braces, the quotation marks, the comments or the #if lines do not match" % name) from None


def parts_of(src, unit):
    """The .cpp files that a unit includes, with the offset of the line."""
    out = []
    for m in INCLUDED.finditer(read(src / unit)):
        f = next((p for p in ((src / unit).parent / m[1], src / m[1]) if p.is_file()), None)
        if f is None:
            raise SystemExit("%s includes %s, which is not there" % (unit, m[1]))
        out.append((m.start(), f.resolve().relative_to(src.resolve()).as_posix()))
    return out


def blocks(src, units=None):
    """[(unit, number of the block in it, [(file, number of the place in the file, line, head)])], in the compiler's order"""
    out = []
    for _, kind, unit in units or build.load_units():
        if kind == "pch" or LEAVE.search(unit):
            continue
        found = {f: [(p[0], (f, k, p[2], p[1])) for k, p in enumerate(places_in(src, f))] for _, f in parts_of(src, unit)}
        events = [(offset, [x for _, x in found[f]]) for offset, f in parts_of(src, unit)]
        events += [(p[0], [(unit, k, p[2], p[1])]) for k, p in enumerate(places_in(src, unit))]
        rows = [x for _, xs in sorted(events, key=lambda e: e[0]) for x in xs]
        cuts = [i for i, x in enumerate(rows) if x[0] in BLOCK_STARTS and x[3].startswith(BLOCK_STARTS[x[0]])]
        cuts = [0] + cuts + [len(rows)]
        for k, (a, b) in enumerate(zip(cuts, cuts[1:])):
            if b > a:
                out.append((unit, k, [x for x in rows[a:b] if x[:2] not in NOT_HERE]))
    return out


def stem(unit):
    """The part of all names in a unit"""
    return re.sub(r"\W", "_", Path(unit).stem)


def tables_of(unit, game):
    """32 names for the tables of a unit.  In a framework object, all of them have the same place."""
    base = "gUnusedE%sTable" % stem(unit)
    if game:
        return ["%s%02d" % (base, i) for i in range(TABLES)]
    out, k = [], 0
    while len(out) < TABLES:
        if name_order.place("%s%d" % (base, k)) == name_order.place(base):
            out.append("%s%d" % (base, k))
        k += 1
    return out


def also(src, unit):
    """The functions of ALSO that this unit defines"""
    return [x for x in ALSO.get(unit, ()) if re.search(r"^\w[\w \t*&]*\b%s\([^;{}]*\)\s*\{" % x, read(src / unit), re.M)]


def clean(src):
    """Takes out all functions and tables of this tool.  Returns the number of changed files."""
    changed = 0
    for f in sorted(src.rglob("*.cpp")):
        new = read(f).encode("latin-1")
        if new != f.read_bytes():
            f.write_bytes(new)
            changed += 1
    return changed


def write(src, unit, game, counts):
    """counts: {(file, place): {kind: number}}.  Changes the files and returns [(file, place, kind, name)]."""
    total = sum(sum(x.values()) for x in counts.values())
    if not total or total % TABLES:
        raise SystemExit("%s: %d functions, not a multiple of %d" % (unit, total, TABLES))
    made, listed = [], also(src, unit)
    for f in [x for _, x in parts_of(src, unit)] + [unit]:
        text, done, last = read(src / f), [], 0
        at = places(text)
        for place in sorted(p for g, p in counts if g == f):
            offset, _, _, spaces = at[place]
            done.append(text[last:offset])
            last = offset
            for kind in sorted(counts[f, place], reverse=True):     # the link begins at the end of a file: they come as A, B, C
                for _ in range(counts[f, place][kind]):
                    name = "UnusedE%s%04d" % (stem(unit), len(made) + 1)
                    made.append((f, place, kind, name))
                    listed.append(KINDS[kind][1].format("::".join(spaces + (name,))))
                    done.append(" " + KINDS[kind][0].format(name))
        text = "".join(done) + text[last:]
        if f == unit:
            end = "\r\n" if "\r\n" in text else "\n"
            rows = ["extern __declspec(selectany) int (*const %s[])() = { %s };" % (name, ", ".join(listed[i::TABLES]))
                    for i, name in enumerate(tables_of(unit, game))]
            text += end.join(rows + [""] if text.endswith("\n") else [""] + rows)
        (src / f).write_bytes(text.encode("latin-1"))
    return made


def pilot(found):
    """One function A at every place.  The last place of a block also gets B, C and what is missing to a multiple of 32."""
    counts = {}
    for unit, _, rows in found:
        for x in rows:
            counts.setdefault(unit, {})[x[:2]] = {"A": 1}
        counts[unit][rows[-1][:2]] = {"A": 1 + -(len(rows) + 2) % TABLES, "B": 1, "C": 1}
    return counts


def check_places(rows, path, found):
    """Do the sources have the places that a table names?"""
    here = {x[:2]: (unit, k, x[2]) for unit, k, xs in found for x in xs}
    for r in rows:
        if here.get((r["file"], int(r["place"]))) != (r["unit"], int(r["block"]), int(r["line"])) or r["kind"] not in KINDS:
            raise SystemExit("%s belongs to other sources: %s, line %s" % (path, r["file"], r["line"]))


def count(rows):
    """{unit: {(file, place): {kind: number}}}"""
    counts = {}
    for r in rows:
        counts.setdefault(r["unit"], {}).setdefault((r["file"], int(r["place"])), Counter())[r["kind"]] += 1
    return counts


def tail(head):
    """The end of the head of a function, as functions.tsv has it"""
    return head.encode("ascii", "replace").decode()[-150:]


def table_of(made, found):
    """The text of functions.tsv for the functions that fill() has written"""
    lines, out = {x[:2]: (k, x[2], x[3]) for _, k, xs in found for x in xs}, [COLUMNS]
    for unit, f, place, kind, name in made:
        block, line, head = lines[f, place]
        out.append((unit, block, f, place, line, kind, name, tail(head)))
    return "".join("\t".join(map(str, x)) + "\n" for x in out)


def listed(path, found):
    """The functions of a table with the columns of functions.tsv"""
    rows = table(path)
    check_places(rows, path, found)
    return count(rows)


def solution(folder, path, found):
    """The functions of a solution: the second line of the file has the place of every function, as a number in places.tsv.
    Every segment must have the number of functions that the plan gives it, because the sort keys depend on it."""
    rows = table(folder / "places.tsv")
    if [int(r["number"]) for r in rows] != list(range(len(rows))):
        raise SystemExit("places.tsv is not complete")
    check_places(rows, folder / "places.tsv", found)
    head, at = path.read_text().split("\n")[:2]
    at = list(map(int, at.split()))
    if head != "bad 0":
        print("note: this is no solution.  Its first line says: %s" % head)
    if not all(0 <= i < len(rows) for i in at):
        raise SystemExit("the solution names places that places.tsv does not have")
    have = Counter(rows[i]["segment"] for i in at)
    wrong = [s for s, n in {r["segment"]: int(r["functions"]) for r in rows}.items() if have[s] != n]
    if wrong:
        raise SystemExit("the solution belongs to another plan: segment %s has %d functions" % (wrong[0], have[wrong[0]]))
    return count([rows[i] for i in at])


def fill(src, found, counts, units=None):
    """Takes out the functions that are there and writes others.  counts: {unit: {(file, place): {kind: number}}}.
    Returns (number of files that had functions, [(unit, file, place, kind, name)])."""
    lacking = [u for u in ALSO if u not in counts and also(src, u)]
    if lacking:
        raise SystemExit("%s must get new functions: its tables also need %s" % (lacking[0], " and ".join(also(src, lacking[0]))))
    before, kinds = clean(src), {source: kind for _, kind, source in units or build.load_units()}
    return before, [(unit, *x) for unit in counts for x in write(src, unit, kinds[unit] == "game", counts[unit])]


def main():
    args = repo.arguments(__doc__, 1)
    if len(args) != {"clean": 1, "list": 2, "pilot": 1, "solution": 3}.get(args[0]):
        raise SystemExit(__doc__)
    if not (repo.ROOT / "TRIAL.txt").is_file():
        raise SystemExit("this is not a trial copy.  Make one with tools/ml5/trial_copy.py and work there.")
    src = repo.need("src")
    if args[0] == "clean":
        print("files that had functions of this tool: %d" % clean(src))
        return 0
    found = blocks(src)
    counts = {"pilot": pilot, "list": listed, "solution": solution}[args[0]](*map(Path, args[1:]), found)
    before, made = fill(src, found, counts)
    print("files that had functions of this tool: %d" % before)
    folder = repo.new_work_dir("fold-" + args[0])
    (folder / "functions.tsv").write_text(table_of(made, found), encoding="utf-8", newline="\n")
    total = Counter(kind for _, _, _, kind, _ in made)
    print("units %d, new functions %s" % (len(counts), ", ".join("%s %d" % x for x in sorted(total.items()))))
    print("written to %s" % repo.show(folder))
    return 0


if __name__ == "__main__":
    repo.run(main)
