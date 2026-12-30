"""Compares the order in which the linker loaded library members with the original.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/ml5/load_order.py                        the archived link
    python -I -B -X utf8 tools/ml5/load_order.py work/build             a build that was made with build.py --link-log.  Its
                                                                        link.log or a folder of link_log.py will do as well
    python -I -B -X utf8 tools/ml5/load_order.py --scan work/build      64 short links with the objects of a finished build
    python -I -B -X utf8 tools/ml5/load_order.py --show data/r464/ml5/scan   an older scan again, here the archived one
options:
    --members       also show what library members and the generated code bring in
    --owners        find the members that another object brings in in the original
    --detail NAME   print the items of every group whose object contains NAME
    --source FILE   (scan) compile this source file again and use the new object, for example Lawn/Board.cpp.
                    Can be given more than once.  The build folder stays as it is.
    --behind        (scan) put the additional object behind the last one instead of in front of the first

The code of the libraries stands in the image in load order.  So this order has to agree before addresses can agree.

Which object brings in an item
  The linker keeps a list of objects: first those on the link line, then the library members in load order.  It searches
  one library after the other.  In each, it goes through the list, loads what the names of one object need, and puts the
  new members at the end of the list.  So an item belongs to the object that was loaded first among those that refer to
  its symbol.  This tool tests the rule on every log: inside a library, the owners must follow each other in load order.
  The first search of the archived log has 757 loads with an owner and no exception.  The same holds for the archived scan,
  with 48,448 loads in 64 links.  One load in each link, the entry point, has no owner.  The link and the
  scan of an older baseline gave the same numbers.  There, the order alone left 23 of the 757 loads open, because the next
  object would fit as well, but in all these cases the same groups differed from the original.
  The later searches look for names that only the generated code needs.  Those form a group of their own.

What is compared
  Items with the same search, owner and library form a group.  Each group is compared with the original.  There, the order
  of members follows from the addresses of their paired functions (table 439, completed columns), and the order of system
  functions from the texts with their names (import_order.py).  Items without a known place are left out, and a group
  counts only with two known places or more.  "items" and "known" show the difference.
  A library member stands where its largest function is, at the lower address if there are two of that size.  Small functions
  can be merged with those of another member.  Functions that create or destroy global objects stand in an area of their own,
  so a member that has only such functions has no known place.
  The objects on the link line are compared as well.  Their order comes from tools/build/units.tsv: a log does not list them.
  Their place is the median of their functions with 16 bytes or more.
  The ML7 build of research/r464-ml7 fits these rules.  Its functions all have the original's addresses.  There, every group
  agrees with the original, and no item would have to move.

What --owners finds
  In the original, the owners must follow each other as well.  So sort the members of a library by their places there and
  look at the objects that own them here: if one member stands between the members of two other objects, then one of these
  two or an object between them brings it in in the original.  It refers to a name of this member, and ours does not.  The
  function with this reference may have been dropped by the linker.  If the owner here is a library member itself, another
  library member that comes earlier in the original can be the reason, without any difference in the sources.

What a scan does
  The linker numbers the names in objects with link-time code generation; name_numbers.py computes these numbers.  It looks
  up the names of one object by (number mod 64) from high to low, and equal remainders from the higher number to the lower.
  So a few new names in one file can change what later files load first, although no instruction changes.
  The scan puts a small object in front of the first one and links once for each of the 64 shifts.  Each link stops
  after the first library search, because another object needs a name that does not exist.  No code is generated, so a
  scan says nothing about the later searches.  An earlier scan of this kind took half a minute.
  name_numbers.py --add finds the order of the framework library for any shift without a link.
  Library members get their numbers after all objects of the link line.  So --behind shifts only their names and leaves the
  groups of the link line as they are.  In the archived scan and in an older one, all 18 of them kept their items and
  their order at every shift.
  Shift 0 is the build itself, with the new objects of --source.  It decides which groups are compared.  For each of them,
  the result lists the shifts at which it has the original's order and the same items as at shift 0.  At other shifts, a
  group can lose an item to another object.  Such a group is not the same question any more, so it is listed separately.
  If a group fits only at other shifts, the number of names in front of its object may be wrong.  If it fits at none, look
  at the names inside the object first, but an item can also have another owner in the original.
  The new folder keeps the logs, the loads of all links (loads.tsv, orders.tsv) and the results (groups.tsv, shifts.tsv).

The archived scan
  data/r464/ml5/scan has the loads of 64 links with the objects of round 464.  At shift 0, 32 groups differ from the
  original, as in the archived link.  name_numbers.py --links compares its rules with it.

A new object of --source refers to the precompiled header of its own folder.  This name would take one more number, so the
tool puts the name of the build's header in its place.  If you change a header, name every file that uses it.  If the
precompiled header includes it, make a complete build instead.
"""
import argparse
import csv
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "build"), str(HERE.parent / "verify"), str(HERE)]
import build  # noqa: E402
import import_order  # noqa: E402
import link_log  # noqa: E402
import repo  # noqa: E402
import sequence  # noqa: E402

KINDS = ("framework members", "C and C++ library members", "system functions")
MEMBERS = 1000                  # the places of library members start here, smaller ones belong to the link line
GENERATED = "(generated code)"  # the owner of names that appear after code generation, at place 0


class Original:
    """Where the items stand in the original."""

    def __init__(self):
        found, objects = {}, {}
        with open(repo.need("pairs"), encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                if r["st_439"] != "M":
                    continue
                if r["group"] == "game" and int(r["size_o_439"]) >= 16:         # smaller ones may be merged
                    objects.setdefault(r["obj"].lower(), []).append(int(r["orig_439"], 16))
                elif r["group"] not in ("game", "funclet") and "`dynamic " not in r["name"]:
                    library, _, member = r["obj"].rpartition(":")
                    found.setdefault(((library or build.LIBRARY).lower(), member.lower()), []).append(
                        (int(r["size_o_439"]), -int(r["orig_439"], 16)))
        self.members = {k: -max(v)[1] for k, v in found.items()}                # the largest function, see the top of this file
        self.objects = {k: statistics.median_low(v) for k, v in objects.items()}
        self.names = {who: i for i, who in enumerate(import_order.read(repo.need("original_exe"))[1])}

    def line(self):
        """The places of the objects on the link line, in the order of the line.  Objects without a known place are left out."""
        return [self.objects[x] for x in link_line() if x in self.objects]

    def item(self, library, member, symbol):
        """(kind, name, place in the original or None)"""
        library = library.lower().removesuffix(".lib")
        if member.lower().endswith(".dll"):
            name = symbol.removeprefix("__imp_").removeprefix("_").split("@")[0]
            return KINDS[2], name, self.names.get((member.lower(), name))
        kind = KINDS[0] if library == build.LIBRARY else KINDS[1]
        return kind, member.rsplit(".", 1)[0], self.members.get((library, member.lower()))


def link_line():
    return [build.object_name(s).lower() + ".obj" for target, _, s in build.load_units() if target == "image"]


def owners(loads):
    """For each load (search, place, object), or None if the log names no object for the symbol, as for the entry point.

    The place is 1, 2, 3 on the link line and MEMBERS + number of the load for a library member.
    """
    position = {name: i for i, name in enumerate(link_line(), 1)}
    first, out = {}, []                                 # library member: (place, search) of its first load
    for number, search, library, member, symbol, references in loads:
        candidates = []
        for r in filter(None, references.split("|")):
            if r.lower() in position:
                candidates.append((position[r.lower()], 1, r))
            elif r in first:
                candidates.append(first[r] + (r,))
            else:
                raise SystemExit("load %d, %s: %s is neither an object of tools/build/units.tsv nor loaded before" % (
                    number, symbol, r))
        first.setdefault("%s(%s)" % (library, member), (MEMBERS + number, search))
        if not candidates:
            out.append(None)
            continue
        place, since, owner = min(candidates)
        out.append((search, 0, GENERATED) if since < search else (search, place, owner))
    return out


def exceptions(loads):
    """Tests the rule for the owners on the first search.  Returns (loads with an owner, loads that break the rule)."""
    count = broken = place = 0
    library = None
    for load, owner in zip(loads, owners(loads)):
        if load[2] != library:
            library, place = load[2], 0
        if load[1] > 1 or owner is None:
            continue
        count += 1
        broken += owner[1] < place
        place = owner[1]
    return count, broken


def known(items):
    return [p for _, p in items if p is not None]


def groups(loads, original, with_members=False):
    """{(search, place, object, library): [(name, place in the original)]} in load order, for groups that can be compared"""
    found = {}
    for load, owner in zip(loads, owners(loads)):
        if owner and (with_members or 0 < owner[1] < MEMBERS):
            found.setdefault(owner + (load[2],), []).append(original.item(*load[2:5])[1:])
    return {k: v for k, v in sorted(found.items()) if len(known(v)) > 1}


def agrees(items):
    places = known(items)
    return places == sorted(places)


def moves(items):
    places = known(items)
    return len(places) - len(sequence.longest_increasing(places))


def whole(loads, original):
    """{kind: (known places, items that would have to move)} for the complete load order"""
    out = {}
    for kind in KINDS:
        places = [p for k, _, p in (original.item(*r[2:5]) for r in loads) if k == kind and p is not None]
        out[kind] = len(places), len(places) - len(sequence.longest_increasing(places))
    return out


def other_owners(loads, original):
    """(number of members compared, [(library, symbol, owner here, owner before it in the original, owner behind it)])"""
    line, count, out = {x: i for i, x in enumerate(link_line())}, 0, []
    places = {"%s.lib(%s)" % k: place for k, place in original.members.items() if k[0] == build.LIBRARY}
    libraries = {}
    for load, owner in zip(loads, owners(loads)):
        place, who = original.item(*load[2:5])[2], owner[2].lower() if owner else ""
        if load[1] == 1 and place is not None and (who in line or who in places):
            rank = (0, line[who]) if who in line else (1, places[who])
            libraries.setdefault(load[2], []).append((place, rank, load[4], owner[2]))
    for library, items in libraries.items():
        items.sort()
        keep = sequence.longest_increasing([(rank, i) for i, (_, rank, _, _) in enumerate(items)])
        count += len(items)
        for i, (_, _, symbol, owner) in enumerate(items):
            if i not in keep:
                before = [items[j][3] for j in sorted(keep) if j < i][-1:]
                behind = [items[j][3] for j in sorted(keep) if j > i][:1]
                out.append((library, symbol, owner, *(before or ["the start"]), *(behind or ["the end"])))
    return count, out


def report_owners(loads, original):
    count, out = other_owners(loads, original)
    print("members of the first search with a known place, brought in by an object with a known place: %d" % count)
    print("brought in by another object in the original: %d" % len(out))
    for library, symbol, owner, before, behind in out:
        print("\n%s of %s\n    here:             %s\n    in the original:  between members of %s\n%s and members of %s" % (
            symbol, library, owner, before, " " * 21, behind))


def detail(items):
    print("          build:    " + " ".join(n + ("" if p is not None else "?") for n, p in items))
    print("          original: " + " ".join(n for n, p in sorted((x for x in items if x[1] is not None), key=lambda x: x[1])))


ROW = "%4s  %-58s %-22s %5s %5s  %s"


def report(loads, original, a):
    found = groups(loads, original, a.members)
    print(ROW % ("", "object", "library", "items", "known", "order"))
    for (_, place, owner, library), items in found.items():
        result = "same" if agrees(items) else "DIFFERENT, %d would have to move" % moves(items)
        print(ROW % (place if 0 < place < MEMBERS else "", owner, library, len(items), len(known(items)), result))
        if a.detail and a.detail.lower() in owner.lower():
            detail(items)
    count, broken = exceptions(loads)
    print("rule for the owners: %d loads of the first search, %d exceptions" % (count, broken))
    for title, part in (("objects on the link line", [v for k, v in found.items() if 0 < k[1] < MEMBERS]),
                        ("library members", [v for k, v in found.items() if k[1] >= MEMBERS]),
                        ("generated code", [v for k, v in found.items() if k[1] == 0])):
        if part or a.members:
            print("groups in the original's order, %s: %d of %d" % (title, sum(map(agrees, part)), len(part)))
    line = original.line()
    print("objects on the link line: %d of %d with a known place, %d would have to move" % (
        len(line), len(link_line()), len(line) - len(sequence.longest_increasing(line))))
    for kind, (n, wrong) in whole(loads, original).items():
        print("whole load order, %s: %d with a known place, %d would have to move" % (kind, n, wrong))


# ---------------------------------------------------------------------------------------------------------
# The scan
STOP = "extern void NobodyDefinesThis(void);\nvoid AsksForIt(void) { NobodyDefinesThis(); }\n"
CAUSE = re.compile(r"stop\.obj : error LNK20(01|19): unresolved external symbol _NobodyDefinesThis"
                   r"( referenced in function _AsksForIt)?")
RESULT = re.compile(r".* : fatal error LNK1120: 1 unresolved externals")
SEARCH = ["Searching libraries", "Finished searching libraries"]
SCAN_LOADS = ("load", "library", "member", "symbol", "referenced_in")
SCAN_ORDERS = ("shift", "loads")
# The game objects name this library in their precompiled header.  A first object without it would change the order of the
# default libraries.
LIBRARY_NAME = '#pragma comment(lib, "libcpmt")\n'
HEADER_NAME = re.compile(rb"__@@_PchSym_@00@[^\0]*@(?=\0)")


def compile_text(name, text, options, out):
    source = out / name
    source.write_text(text, encoding="ascii", newline="\n")
    target = source.with_suffix(".obj")
    command = [str(build.CL), "/nologo", "/c", *options, "/Fo" + str(target), str(source)]
    log = out / (name + ".log")
    code, text = build.run(command, log, out)
    if code:
        build.stop("compiling " + name, text, log)
    return str(target)


def probe(shift, out):
    """An object that takes as many numbers (mod 64) as the shift: 2 for itself, 2 for a function, 1 for a variable.

    Its names must not occur in any other object, and it must not contain a string literal.
    """
    if not shift:
        return []
    n = (shift if shift > 1 else shift + 64) - 2
    text = LIBRARY_NAME + "".join("int ShiftFunction%d(int theValue) { return theValue + %d; }\n" % (i, i) for i in range(n // 2))
    text += "int gShiftVariable = 1;\n" * (n % 2)
    return [compile_text("shift%02d.cpp" % shift, text, ["/O2", "/GL", "/MT", "/GS-", "/Gy", "/EHsc"], out)]


def use_header_of(old, new):
    """Gives a new object the name of the precompiled header in the build's object.  The name is made of the folder's path."""
    data = new.read_bytes()
    here, there = set(HEADER_NAME.findall(data)), set(HEADER_NAME.findall(old.read_bytes()))
    if len(here) != 1 or len(there) != 1 or len(min(here)) != len(min(there)):
        raise SystemExit("%s and %s do not name their precompiled header as expected.  Was the build folder moved or renamed?"
                         % (repo.show(old), repo.show(new)))
    new.write_bytes(data.replace(here.pop(), there.pop()))


def recompile(sources, old):
    """Compiles source files again, in a new folder.  Returns {object or library of the build: the new one}."""
    units = {s: (target, kind) for target, kind, s in old.units}
    header = [s for s in units if units[s][1] == "pch"]
    unknown = [s for s in sources if s not in units]
    if unknown:
        raise SystemExit("not a source file of the build: %s.  See tools/build/units.tsv." % ", ".join(unknown))
    if set(sources) & set(header):
        raise SystemExit("%s only makes the precompiled header.  Name the files that use it, or make a complete build."
                         % header[0])
    game = [s for s in sources if units[s][1] == "game"]
    plan = build.Plan(repo.twin_dir(old.out) if game else repo.new_work_dir("new-objects"))
    print("new objects: %s" % repo.show(plan.out))
    for d in ("obj", "cod", "log"):
        (plan.out / d).mkdir()
    for s in (header if game else []) + sources:
        log = plan.out / "log" / (build.object_name(s) + ".log")
        code, text = build.run(plan.compile(units[s][1], s), log, (build.SRC / s).parent)
        if code:
            build.stop("compiling " + s, text, log)
        print("compiled %s" % s)
    new = {}
    for s in sources:
        name = build.object_name(s) + ".obj"
        if s in game:
            use_header_of(old.obj / name, plan.obj / name)
        new[str(old.obj / name)] = str(plan.obj / name)
    if any(units[s][0] == "library" for s in sources):
        library = build.LIBRARY + ".lib"
        rows = ["/NOLOGO", "/LTCG", "/OUT:" + str(plan.out / library)] + [new.get(x, x) for x in old.objects("library")]
        command = [str(build.LINK), "/LIB", build.response_file(plan.out / "lib.rsp", rows)]
        log = plan.out / "lib.log"
        code, text = build.run(command, log, plan.out)
        if code:
            build.stop("the librarian", text, log)
        new[str(old.out / library)] = str(plan.out / library)
    return new


def problem(code, text):
    """What is wrong with a link that should have stopped after the first library search, or None"""
    lines = [x.strip() for x in text.splitlines()]
    errors = [x for x in lines if re.search(r"\berror [A-Z]+\d+\s*:", x)]
    other = [x for x in errors if not CAUSE.fullmatch(x) and not RESULT.fullmatch(x)]
    if other:
        return other[0]
    if len(errors) != 2 or not CAUSE.fullmatch(errors[0]) or not RESULT.fullmatch(errors[1]):
        return "it did not end with the one missing name"
    if code != 1120:                                    # the linker ends with the number of its error
        return "it ended with code %d instead of 1120" % code
    if [x for x in lines if x in SEARCH] != SEARCH:
        return "it did not finish one library search"
    if "Generating code" in lines:
        return "it generated code"
    return None


def ranges(values):
    """{0, 1, 2, 5} gives '0-2,5'"""
    out = []
    for v in sorted(values):
        if out and out[-1][1] == v - 1:
            out[-1][1] = v
        else:
            out.append([v, v])
    return ",".join("%d" % a if a == b else "%d-%d" % (a, b) for a, b in out) or "none"


def write_scan(result, about, folder):
    """Saves the loads of a scan: every different load once, then the order of the loads for each shift."""
    numbers = {}
    orders = [(shift, " ".join(str(numbers.setdefault(r[2:], len(numbers))) for r in loads)) for shift, loads in result.items()]
    for name, columns, rows in (("loads", SCAN_LOADS, [(n,) + load for load, n in numbers.items()]),
                                ("orders", SCAN_ORDERS, orders)):
        with open(folder / (name + ".tsv"), "w", encoding="utf-8", newline="") as f:
            out = csv.writer(f, delimiter="\t", lineterminator="\n")
            out.writerow(columns)
            out.writerows(rows)
    (folder / "about.txt").write_text(about + "\n", encoding="utf-8", newline="\n")


def read_scan(folder):
    """({shift: loads}, the text about the scan).  Every shift from 0 to 63 has to be there once."""
    missing = [x for x in ("about.txt", "loads.tsv", "orders.tsv") if not (folder / x).is_file()]
    if missing:
        raise SystemExit("%s is not the folder of a finished scan: %s is missing" % (repo.show(folder), missing[0]))
    rows, orders = link_log.rows_of(folder / "loads.tsv", SCAN_LOADS), link_log.rows_of(folder / "orders.tsv", SCAN_ORDERS)
    loads = {n: tuple(load) for n, *load in rows}
    if len(loads) != len(rows):
        raise SystemExit("%s: two loads have the same number" % repo.show(folder / "loads.tsv"))
    if [shift for shift, _ in orders] != [str(s) for s in range(64)]:
        raise SystemExit("%s: expected the shifts from 0 to 63, each of them once" % repo.show(folder / "orders.tsv"))
    unknown = next(((shift, n) for shift, order in orders for n in order.split() if n not in loads), None)
    if unknown:
        raise SystemExit("%s: shift %s has the load %s, which is not in loads.tsv" % (repo.show(folder), *unknown))
    result = {int(shift): [(i, 1) + loads[n] for i, n in enumerate(order.split())] for shift, order in orders}
    return result, (folder / "about.txt").read_text(encoding="utf-8").strip()


def scan(folder, original, a):
    if not build.check():
        return 1
    plan = build.finished(folder)
    objects = plan.objects("image")
    sources = list(dict.fromkeys(s.replace("\\", "/") for s in a.source))
    new = recompile(sources, plan) if sources else {}
    out = repo.new_work_dir("load-scan")
    print("output folder: %s" % repo.show(out))
    line = [x for x in plan.link(False) if not x.startswith(("/OUT:", "/PDB:", "/MAP:", "/VERBOSE"))]
    first, last = line.index(objects[0]), line.index(objects[-1]) + 1
    line = [new.get(x, x) for x in line]
    stop = compile_text("stop.c", STOP, ["/O2", "/MT"], out)
    outputs = ["/VERBOSE"] + ["/%s:%s" % (k, out / ("scan." + e)) for k, e in (("OUT", "exe"), ("PDB", "pdb"), ("MAP", "map"))]
    result = {}
    for shift in range(64):
        more = probe(shift, out)
        front, behind = ([], more) if a.behind else (more, [])
        rows = line[:first] + outputs + front + line[first:last] + behind + [stop] + line[last:]
        log = out / ("link%02d.log" % shift)
        code, text = build.run([str(build.LINK), build.response_file(out / "link.rsp", rows)], log, out)
        wrong = problem(code, text)
        if wrong:
            raise SystemExit("shift %d: the link did not stop as planned: %s.  See %s" % (shift, wrong, repo.show(log)))
        loads = result[shift] = link_log.parse(log)[0]["loads"]
        try:
            wrong = "the loads do not follow the rule for the owners" if exceptions(loads)[1] else None
        except SystemExit as e:
            wrong = e.code
        if wrong:
            raise SystemExit("shift %d: %s.  See %s" % (shift, wrong, repo.show(log)))
    about = "Objects of %s%s.  The additional object stands %s." % (
        repo.show(plan.out), ", new ones for " + ", ".join(sources) if sources else "",
        "behind the last one" if a.behind else "in front of the first one")
    write_scan(result, about, out)
    show_scan(result, about, original, a, out)
    return 0


def show_scan(result, about, original, a, out=None):
    print(about)
    # The place of a member in the load order differs from shift to shift, so it is not a part of the key.
    found = {s: {k[2:]: v for k, v in groups(loads, original, a.members).items()} for s, loads in result.items()}
    start = found[0]
    names = {s: {k: Counter(n for n, _ in items) for k, items in here.items()} for s, here in found.items()}
    keys = list(dict.fromkeys(k for s in [0, *found] for k in found[s]))
    same = {k: {s for s in found if k in start and names[s].get(k) == names[0][k]} for k in keys}
    other = {k: {s for s in found if k in found[s]} - same[k] for k in keys}
    fits = {k: {s for s in found if k in found[s] and agrees(found[s][k])} for k in keys}
    line = "%-58s %-22s %5s %5s  %s"
    print(line % ("object", "library", "items", "known", "shifts with the original's order and the items of shift 0"))
    table = []
    for owner in dict.fromkeys(owner for owner, _ in keys):
        mine = [k for k in keys if k[0] == owner]
        for k in mine:
            size = (len(start[k]), len(known(start[k]))) if k in start else ("-", "-")
            text = ranges(fits[k] & same[k]) if k in start else "not at shift 0"
            if other[k]:
                text += "; %s at %s" % ("other items" if k in start else "appears", ranges(other[k]))
                text += ", in order at %s" % ranges(fits[k] & other[k]) if fits[k] & other[k] else ""
            absent = set(found) - same[k] - other[k]
            if k in start and absent:
                text += "; cannot be compared at %s" % ranges(absent)
            print(line % (*k, *size, text))
            table.append((*k, *size, *map(ranges, (fits[k] & same[k], other[k], fits[k] & other[k], absent))))
            if a.detail and a.detail.lower() in owner.lower():
                detail(start.get(k) or found[min(other[k])][k])
        base = [k for k in mine if k in start]
        if len(base) > 1:
            print(line % ("", "all %d groups" % len(base), "", "", ranges(set.intersection(*(fits[k] & same[k] for k in base)))))
    owned, broken = map(sum, zip(*map(exceptions, result.values())))
    print("\nrule for the owners: %d of %d loads have an owner, %d exceptions" % (owned, sum(map(len, result.values())), broken))
    never = Counter(k[0] for k in start if not fits[k] & same[k])
    print("groups at shift 0: %d, %d of them in the original's order.  %d keep their items at every shift." % (
        len(start), sum(map(agrees, start.values())), sum(same[k] == set(found) for k in start)))
    print("in the original's order at no shift with the same items: %d groups" % sum(never.values()))
    for owner, n in never.most_common():
        print("  %3d  %s" % (n, owner))
    columns = ("shift", "groups", "in order", "same items", "in order", "other items", "missing", "new", *KINDS)
    line = "%5s  %6s %8s  %10s %8s  %11s %7s %3s  %17s %25s %16s"
    print("\nall groups of a shift, the groups of shift 0 (same items to missing), and the items that would have to move")
    print(line % columns)
    rows = []
    for s, loads in result.items():
        kept = [k for k in start if s in same[k]]
        changed = sum(s in other[k] for k in start)
        rows.append((s, len(found[s]), sum(map(agrees, found[s].values())), len(kept), sum(s in fits[k] for k in kept), changed,
                     len(start) - len(kept) - changed, len(found[s].keys() - start.keys()),
                     *(n for _, n in whole(loads, original).values())))
        print(line % rows[-1])
    best = max(r[4] for r in rows)
    print("most groups with the same items and the original's order: %d of %d, at %s" % (
        best, len(start), ranges({r[0] for r in rows if r[4] == best})))
    if out:
        for name, columns, rows in (
                ("groups", ("object", "library", "items", "known", "original_order", "other_items", "other_items_in_order",
                            "not_comparable"), table),
                ("shifts", ("shift", "groups", "in_order", "same_items", "same_items_in_order", "other_items", "missing", "new",
                            "framework_moves", "library_moves", "system_moves"), rows)):
            with open(out / (name + ".tsv"), "w", encoding="utf-8", newline="\n") as f:
                f.writelines("\t".join(map(str, row)) + "\n" for row in [columns, *rows])
        print("written: %s" % repo.show(out))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("log", nargs="?", help="the folder of a build, its link.log or the tables of it (default: the archive)")
    p.add_argument("--scan", metavar="BUILD", help="the folder of a finished build")
    p.add_argument("--show", metavar="SCAN", type=Path, help="the folder of an older scan")
    p.add_argument("--source", action="append", default=[], help="compile this source file again for the scan")
    p.add_argument("--behind", action="store_true", help="put the additional object of the scan behind the last one")
    p.add_argument("--members", action="store_true", help="also show what library members and the generated code bring in")
    p.add_argument("--owners", action="store_true", help="find the members that another object brings in in the original")
    p.add_argument("--detail", default="", metavar="NAME", help="print the items of every group whose object contains NAME")
    a = p.parse_args()
    if a.owners and (a.scan or a.show):
        p.error("--owners needs a single link")
    if sum(map(bool, (a.log, a.scan, a.show))) > 1 or (a.source or a.behind) and not a.scan:
        p.error("give a log, --scan or --show.  --source and --behind belong to --scan")
    original = Original()
    if a.scan:
        return scan(a.scan, original, a)
    if a.show:
        show_scan(*read_scan(a.show), original, a)
        return 0
    path = link_log.source(a.log) if a.log else repo.need("ml5_data") / "link"
    print("%s" % repo.show(path))
    tables, _, wrong = link_log.load(path)
    if wrong:
        print("NOT A COMPLETE LOG: %s.  The figures cover only the loads that it shows." % "; ".join(wrong))
    (report_owners if a.owners else lambda loads, places: report(loads, places, a))(tables["loads"], original)
    return 2 if wrong else 0


if __name__ == "__main__":
    repo.run(main)
