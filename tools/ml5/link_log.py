"""Reads the detailed log of a link and compares it with the archived link.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/ml5/link_log.py                                  totals of the tables in data/r464/ml5/link
    python -I -B -X utf8 tools/ml5/link_log.py work/build/link.log              writes tables, compares them with the archive
    python -I -B -X utf8 tools/ml5/link_log.py work/a/link.log work/b/link.log  writes the tables of the first log, compares both

tools/build/build.py --link-log makes such a log: it adds /VERBOSE to the link of the baseline image and nothing else.
Instead of the log file, you can give the folder of the build, or a folder with the tables.

The tables, in the order of the log
    loads.tsv      members taken from a library: the search round, the symbol that needed the member, and the objects that
                   refer to this symbol (separated by |)
    modules.tsv    every object and library member of the link, in the final list of the linker
    discarded.tsv  functions and data that were dropped because nothing refers to them.  The log names no module for four
                   items of the runtime library.  They have - as library and member
    folds.tsv      groups of functions with identical code: position 0 was kept, the others were replaced by it
    summary.tsv    the bytes saved by this merging, and a row for everything that is wrong with the log

The load order decides where the code of the libraries stands: load_order.py compares it with the original.  The kept
member of a group decides at which address the other members end up.  Both matter for equal addresses (ML5).

A log counts as complete if its parts begin and end in the usual order, it shows no error, and the loads agree with the
final list of modules.  Otherwise the tool says what is wrong, compares only the loads and ends with exit code 2.  The tables
of such a log keep this information.
"""
import argparse
import csv
import ntpath
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
import repo  # noqa: E402
import sequence  # noqa: E402

COLUMNS = {
    "loads": ("order", "search", "library", "member", "symbol", "referenced_in"),
    "modules": ("order", "library", "member"),
    "discarded": ("order", "symbol", "library", "member"),
    "folds": ("group", "position", "symbol", "library", "member"),
}
SUMMARY = ("item", "value")
NUMBERS = ("order", "search", "group", "position")
NAMED = re.compile(r'"(.*)" \((\S+)\)$')
# The lines that begin and end the parts of a log, with a letter for each
MARKS = {"Starting pass 1": "p", "Searching libraries": "s", "Finished searching libraries": "f", "Finished pass 1": "q",
         "Generating code": "g", "Finished generating code": "h", "Starting pass 2": "m", "Finished pass 2": "z"}
SAVINGS = re.compile(r"ICF total savings: (\d+) bytes")               # this line gets the letter i
COMPLETE = re.compile(r"p(sf)+q(gh)?(sf)*imz")


def module(text):
    """'a.lib(b.obj)' gives ('a.lib', 'b.obj'), an object of the command line gives ('-', 'b.obj').  Folders are left out."""
    text = text.strip()
    if text.endswith(")") and "(" in text:
        library, member = text[:-1].rsplit("(", 1)      # a folder can have a parenthesis in its name as well
        return ntpath.basename(library.strip()), ntpath.basename(member.strip())
    return "-", ntpath.basename(text)


def item(text):
    """'<symbol> from <module>' gives (decorated symbol, library, member), a symbol alone gives (decorated symbol, '-', '-')."""
    symbol, known, source = text.strip().rpartition(" from ")
    if not known:
        symbol = source
    found = NAMED.match(symbol)
    return (found.group(2) if found else symbol,) + (module(source) if known else ("-", "-"))


def parse(path):
    """(the four tables of a log, the bytes saved by merging, [what is wrong with the log])"""
    tables = {k: [] for k in COLUMNS}
    search = group = position = 0
    symbol, references = "", []
    part, marks, errors = "", "", []
    savings = None
    for line in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        text = line.strip()
        marks += MARKS.get(text, "")
        if text in MARKS:
            search += text == "Searching libraries"
            part = {"Searching libraries": "search", "Starting pass 2": "modules"}.get(text, "")
        elif re.search(r"\b(error|warning) LNK\d+:", text):
            if " error LNK" in text:
                errors.append(text)
        elif part == "search" and text.startswith("Found "):
            found = NAMED.match(text[6:])
            symbol, references = found.group(2) if found else text[6:], []
        elif part == "search" and text.startswith("Referenced in "):
            library, member = module(text[14:])
            references.append(member if library == "-" else "%s(%s)" % (library, member))
        elif part == "search" and text.startswith("Loaded "):
            library, member = module(text[7:])
            tables["loads"].append((len(tables["loads"]), search, library, member, symbol, "|".join(references)))
        elif line.startswith("    Discarded "):
            tables["discarded"].append((len(tables["discarded"]),) + item(text[10:]))
        elif text == "Selected symbol:":
            part, group, position = "fold", group + 1, 0
        elif text == "Replaced symbol(s):":
            position = 1
        elif part == "fold" and line.startswith("        "):
            tables["folds"].append((group, position) + item(text))
            position += 1
        elif SAVINGS.fullmatch(text):
            savings = int(SAVINGS.fullmatch(text).group(1))
            marks += "i"
            part = ""
        elif part == "modules" and text:
            tables["modules"].append((len(tables["modules"]),) + module(text))
    if not tables["loads"]:
        raise SystemExit("%s is not a detailed link log.  Use build.py --link-log." % repo.show(path))
    return tables, savings, ["it shows an error: " + x for x in errors[:1]] + incomplete(tables, savings, marks)


def incomplete(tables, savings, marks):
    """What is wrong with the parts of a log"""
    out = []
    if marks.count("s") > marks.count("f"):
        out.append("library search %d does not end" % marks.count("s"))
    if "i" not in marks:
        out.append("the merging of identical functions is missing")
    if not re.search("m.*z", marks) or not tables["modules"]:
        out.append("the final list of modules is missing")
    if out:
        return out
    if not COMPLETE.fullmatch(marks):
        out.append("its parts do not follow in the usual order")
    # Members whose code is generated in the link, like those of the framework, do not stand in the final list.
    loads = Counter((library, member) for _, _, library, member, _, _ in tables["loads"])
    listed = Counter((library, member) for _, library, member in tables["modules"] if library not in ("-", "CIL library"))
    whole = {library for library, _ in listed}
    alone = [who for who in loads - listed if who[0] in whole] + list(listed - loads)
    if alone:
        out.append("the loads and the final list of modules differ in %d members, such as %s(%s)" % (len(alone), *alone[0]))
    return out + wrong_savings(tables, savings)


def wrong_savings(tables, savings):
    """The number of saved bytes must fit the list of replaced functions.  A single missing group does not show here."""
    replaced = len(tables["folds"]) - len({r[0] for r in tables["folds"]})
    if savings is None or savings >= replaced and bool(savings) == bool(replaced):
        return []
    return ["it says that merging saved %d bytes, but it lists %d replaced functions" % (savings, replaced)]


def rows_of(path, columns):
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f, delimiter="\t"))
    if not rows or tuple(rows[0]) != columns:
        raise SystemExit("unexpected columns in %s" % repo.show(path))
    for number, row in enumerate(rows[1:]):
        if len(row) != len(columns):
            raise SystemExit("%s: row %d has %d fields instead of %d" % (repo.show(path), number + 2, len(row), len(columns)))
    return rows[1:]


def read(folder):
    """The same for a folder with the tables."""
    missing = [name for name in (*COLUMNS, "summary") if not (folder / (name + ".tsv")).is_file()]
    if missing:
        raise SystemExit("%s has no link.log and no %s.tsv.\nGive the folder of a build that was made with build.py --link-log, "
                         "its link.log, or a folder with the tables of link_log.py." % (repo.show(folder), missing[0]))
    tables = {}
    for name, columns in COLUMNS.items():
        path = folder / (name + ".tsv")
        tables[name] = [tuple(int(x) if c in NUMBERS else x for c, x in zip(columns, row)) for row in rows_of(path, columns)]
        for number, row in enumerate(tables[name]):
            if columns[0] == "order" and row[0] != number:
                raise SystemExit("%s: row %d has the number %d" % (repo.show(path), number + 2, row[0]))
    summary = rows_of(folder / "summary.tsv", SUMMARY)
    savings = [int(value) for name, value in summary if name == "bytes_saved"]
    if len(savings) > 1 or any(name not in ("bytes_saved", "wrong") for name, _ in summary):
        raise SystemExit("unexpected rows in %s" % repo.show(folder / "summary.tsv"))
    savings = savings[0] if savings else None
    wrong = [value for name, value in summary if name == "wrong"]
    return tables, savings, wrong + [x for x in wrong_savings(tables, savings) if x not in wrong]


def source(path):
    """The log or the folder with the tables that is meant: in the folder of a build, this is its log."""
    log = Path(path) / "link.log"
    return log if log.is_file() else Path(path)


def load(path):
    path = source(path)
    return read(path) if path.is_dir() else parse(path)


def write(tables, savings, wrong, folder):
    summary = [("bytes_saved", savings)] * (savings is not None) + [("wrong", x) for x in wrong]
    for name, columns, rows in [(n, c, tables[n]) for n, c in COLUMNS.items()] + [("summary", SUMMARY, summary)]:
        with open(folder / (name + ".tsv"), "w", encoding="utf-8", newline="") as f:
            out = csv.writer(f, delimiter="\t", lineterminator="\n")
            out.writerow(columns)
            out.writerows(rows)


def groups(tables):
    """{all members of a group: its kept member}"""
    members, out, seen = {}, {}, set()
    for number, position, *who in tables["folds"]:
        members.setdefault(number, []).append((position, tuple(who)))
    if sorted(members) != list(range(1, len(members) + 1)):
        raise SystemExit("the numbers of the groups of identical functions do not run from 1 without a gap")
    for number, rows in members.items():
        rows.sort()
        key = frozenset(who for _, who in rows)
        if [position for position, _ in rows] != list(range(len(rows))) or len(rows) < 2:
            raise SystemExit("group %d of identical functions is not complete" % number)
        if len(key) != len(rows) or key & seen:
            raise SystemExit("group %d of identical functions has a member twice, or shares one with another group" % number)
        seen |= key
        out[key] = rows[0][1]
    return out


def totals(name, tables, savings, wrong):
    folds = tables["folds"]
    count = len({r[0] for r in folds})
    print("%s: %d loads from libraries, %d modules, %d items discarded, %d groups of identical functions with %d members%s" % (
        name, len(tables["loads"]), len(tables["modules"]), len(tables["discarded"]), count, len(folds),
        "" if savings is None else ", %d bytes saved" % savings))
    if wrong:
        print("NOT A COMPLETE LOG: %s." % "; ".join(wrong))


def order(title, a, b):
    """Compares two sequences: what is missing, and how many of the common items would have to move."""
    a, b = list(sequence.numbered(a)), list(sequence.numbered(b))
    common = sequence.common(a, b)
    same = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    print("%-10s %d in both, %d only in the first, %d only in the second; %d of the common ones would have to move; %s" % (
        title, common, len(a) - common, len(b) - common, sequence.moves(a, b),
        "the lists are identical" if a == b else "first difference at position %d" % same))


def compare(a, b, complete=True):
    order("loads", [r[2:5] for r in a["loads"]], [r[2:5] for r in b["loads"]])
    if not complete:
        print("The other tables are not compared, because a log is not complete.")
        return
    order("modules", [r[1:] for r in a["modules"]], [r[1:] for r in b["modules"]])
    x, y = Counter(r[1:] for r in a["discarded"]), Counter(r[1:] for r in b["discarded"])
    print("%-10s %d in both, %d only in the first, %d only in the second" % (
        "discarded", sum((x & y).values()), sum((x - y).values()), sum((y - x).values())))
    for sign, rest in (("first ", x - y), ("second", y - x)):
        for (symbol, library, member) in sorted(rest)[:10]:
            where = member if library == "-" else "%s(%s)" % (library, member)
            print("           only in the %s  %s  %s" % (sign, where, symbol))
    ga, gb = groups(a), groups(b)
    common = [g for g in ga if g in gb]
    same = sum(ga[g] == gb[g] for g in common)
    print("%-10s %d groups with the same members, %d only in the first, %d only in the second" % (
        "folds", len(common), len(ga) - len(common), len(gb) - len(common)))
    if common:
        print("           %d of the %d common groups keep the same member (independent random choices would give about %.1f)" % (
            same, len(common), sum(1 / len(g) for g in common)))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("log", nargs="?", help="a link log, the folder of its build, or a folder with its tables")
    p.add_argument("other", nargs="?", help="a second one (default: the archived tables)")
    a = p.parse_args()
    archive = repo.path("ml5_data") / "link"
    if not a.log:
        totals(repo.show(archive), *load(archive))
        return 0
    tables, savings, wrong = load(a.log)
    totals("first ", tables, savings, wrong)
    if not source(a.log).is_dir():
        out = repo.new_work_dir("link-log")
        write(tables, savings, wrong, out)
        print("tables: %s" % repo.show(out))
    second = Path(a.other) if a.other else archive
    if not second.exists():
        print("nothing to compare with: %s is missing" % repo.show(second))
        return 2 if wrong else 0
    others, savings, wrong_too = load(second)
    totals("second", others, savings, wrong_too)
    compare(tables, others, not wrong and not wrong_too)
    return 2 if wrong or wrong_too else 0


if __name__ == "__main__":
    repo.run(main)
