"""Checks whether the map and the log of a link fit together.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/ml5/map_order.py                                             the archived files
    python -I -B -X utf8 tools/ml5/map_order.py work/try-1/PlantsVsZombies.map work/try-1/link.log

Idea
  In the main part of the code section, the functions stand in the order of their objects: first the objects on the link line,
  then the library members in load order.  Of identical functions, only the kept one has a place in this order.  So in the map
  and the log of one link
    every group of identical functions in the log is one address in the map, with all its names
    where the map names the object of such a function, it is the object of the same member of the group
    the objects never go back along the addresses.  For a group, the object of the kept function counts.
    every kept function could stand at its address.  This is computed from the order alone, without the choice in the log.

What the result means
  The archived files pass.  In a test with an older map and the logs of three other links, there were 67 to 70 steps back.
  A pass shows that the files fit together.  It does not prove that they come from the same link: the order cannot tell two
  members of a group apart if both belong to one object.

"not decided" counts addresses with several names that are no group of the log and have no known reason, and addresses whose
object the log does not name.  Two reasons are known from the archived map: the two deleting destructors of a class (??_E and
??_G), and nine functions of the C library with two names.  A changed build can bring new ones, so these are no contradictions.
But a log that lacks a whole group shows up here as well.  So the tool prints the addresses, and only the rest is checked.
Exit code: 1 if the files contradict each other or have nothing to compare, 2 if the log is not complete.
"""
import argparse
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "build"), str(HERE)]
import build  # noqa: E402
import link_log  # noqa: E402
import load_order  # noqa: E402
import repo  # noqa: E402

MAIN_PART = re.compile(r"^ 0001:([0-9a-f]{8})\s+([0-9a-f]{8})H\s+\.text\s+CODE\s*$", re.M | re.I)
FUNCTION = re.compile(r"^ 0001:([0-9a-f]{8})\s+(\S+)\s+([0-9a-f]{8}) [f ] [i ] (.+?)\s*$", re.M | re.I)
TWO_NAMES = {tuple(sorted(("_" + n, "__" + n))) for n in ("stricmp", "strnicmp", "getcwd", "mkdir", "chdir", "strupr", "rmdir")}
TWO_NAMES |= {("__NLG_Dispatch", "__NLG_Dispatch2"), ("__alloca_probe", "__chkstk")}
GENERATED = ("cil library", "cil module")               # the map assigns some code of the link to no object
CONTRADICTIONS = ("groups_missing", "other_objects", "steps_back", "impossible_kept")


def owner(library, member):
    library = library.strip().lower().removesuffix(".lib")
    return "" if library in ("-", build.LIBRARY) else library, member.strip().lower()


def read(text):
    """{address: [(decorated name, object)]} for the main part of the code section"""
    found = MAIN_PART.findall(text)
    if len(found) != 1:
        raise ValueError("the map does not have one main part of the code section")
    start, length = (int(x, 16) for x in found[0])
    places, bases = defaultdict(list), set()
    for offset, name, address, source in FUNCTION.findall(text):
        if start <= int(offset, 16) < start + length:
            library, _, member = source.rpartition(":")
            bases.add(int(address, 16) - int(offset, 16))
            places[int(address, 16)].append((name, owner(library, member)))
    if len(bases) != 1:
        raise ValueError("the addresses of the map do not fit its offsets")
    return places


def signature(names):
    """The sorted names at one address.  A name can occur more than once.  ??_E counts only if it has no equal ??_G."""
    count = Counter(names)
    for name in list(count):
        if name.startswith("??_E") and count[name] == count["??_G" + name[4:]]:
            del count[name]
    return tuple(sorted(count.elements()))


def compare(places, tables):
    """Counts how the map fits the log.  The keys in CONTRADICTIONS must be 0."""
    objects = [owner("-", x) for x in load_order.link_line()]
    objects += [owner(library, member) for _, _, library, member, _, _ in tables["loads"] if not member.lower().endswith(".dll")]
    if len(set(objects)) != len(objects):
        raise ValueError("two objects of the link have the same name")
    rank = {who: i for i, who in enumerate(objects)}
    groups = defaultdict(list)
    for members, kept in link_log.groups(tables).items():
        groups[tuple(sorted(symbol for symbol, _, _ in members))].append((members, kept))
    steps, count, not_decided = [], Counter(), []       # a step: (object that must stand here, objects that could, is a group)
    seen = set()
    for address, here in sorted(places.items()):
        names, owners = tuple(sorted(name for name, _ in here)), {who for _, who in here}
        if names not in groups:
            names = signature(names)
        if names in groups:
            if len(groups[names]) > 1 or names in seen:
                raise ValueError("two groups of identical functions have the same names")
            seen.add(names)
            members, kept = groups[names][0]
            known = {(symbol, owner(*who)) for symbol, *who in members}
            count["other_objects"] += any(who != GENERATED and (name, who) not in known
                                          and (name in names or ("??_G" + name[4:], who) not in known) for name, who in here)
            steps.append((rank[owner(*kept[1:])], [rank[owner(*who)] for _, *who in members], True))
        elif len(names) > 1 and not (names in TWO_NAMES and len(owners) == 1 and min(owners)[0] == "libcmt"):
            not_decided.append(address)
        elif owners & rank.keys():
            if len(owners & rank.keys()) > 1:
                raise ValueError("%s belongs to two objects" % names[0])
            i = rank[(owners & rank.keys()).pop()]
            steps.append((i, [i], False))
        elif any(member.endswith(".dll") for _, member in owners) or owners == {GENERATED}:
            count["without_object"] += 1                # import thunks, and generated code
        else:
            not_decided.append(address)
    if not steps:
        raise ValueError("no address of the map can be compared with the log")
    result = {"groups": len(seen), "groups_missing": sum(map(len, groups.values())) - len(seen), "addresses": len(steps),
              "other_objects": count["other_objects"], "steps_back": sum(a[0] > b[0] for a, b in zip(steps, steps[1:])),
              "impossible_kept": 0, "without_object": count["without_object"],
              "not_decided": len(not_decided), "open": not_decided}
    # What could stand at each address if the objects never go back: from below, then from above
    floor, bottom = 0, []
    for _, options, _ in steps:
        bottom.append(floor)
        floor = min((x for x in options if x >= floor), default=floor)
    top = len(objects)
    for (chosen, options, group), low in zip(reversed(steps), reversed(bottom)):
        possible = [x for x in options if low <= x <= top]
        top = max(possible, default=top)
        result["impossible_kept"] += group and chosen not in possible
    return result


def show(result):
    """One line for the result"""
    return ("%d groups, %d of them missing in the map, %d with a function of another object; %d addresses, %d steps back; "
            "%d kept functions cannot stand there; %d addresses not decided" % (
                result["groups"] + result["groups_missing"], result["groups_missing"], result["other_objects"],
                result["addresses"], result["steps_back"], result["impossible_kept"], result["not_decided"]))


def show_open(result):
    """The addresses that are not decided"""
    found = result["open"]
    more = " and %d more" % (len(found) - 6) if len(found) > 6 else ""
    return ("Only the rest is checked.  Not decided: %s%s.  The build can have a new kind of address, or the log lacks a group.  "
            "See map_order.py." % (", ".join("%X" % x for x in found[:6]), more))


def contradicts(result):
    return any(result[x] for x in CONTRADICTIONS)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("map", nargs="?", type=Path, help="a link map (default: the archived one)")
    p.add_argument("log", nargs="?", type=Path, help="a link log, or a folder with its tables (default: the archived tables)")
    a = p.parse_args()
    map_file, log = a.map or repo.need("base_map"), a.log or repo.need("ml5_data") / "link"
    tables, _, wrong = link_log.load(log)
    if wrong:
        print("%s is not a complete log: %s." % (repo.show(log), "; ".join(wrong)))
        return 2
    try:
        result = compare(read(map_file.read_text(encoding="latin-1")), tables)
    except (ValueError, KeyError) as e:
        print("%s and %s cannot be compared: %s" % (repo.show(map_file), repo.show(log), e))
        return 1
    print(show(result))
    if result["not_decided"]:
        print(show_open(result))
    if contradicts(result):
        print("the map and the log CONTRADICT each other")
        return 1
    print("the map and the log %s" % ("do not contradict each other in the part that was checked" if result["not_decided"]
                                      else "fit together"))
    return 0


if __name__ == "__main__":
    repo.run(main)
