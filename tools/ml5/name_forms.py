"""Predicts which functions the compiler writes in another form because names get other numbers.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/ml5/name_forms.py                    the archived tables
    python -I -B -X utf8 tools/ml5/name_forms.py work/build         the objects of a build, before or after the link
options:
    --objects FOLDER    take the objects in this folder instead of those with the same names in the build
    --scan OBJECT       also try 64 values of --add for this object: with how many more numbers in front of it do the functions
                        still get the original's form?
assumptions about the original or about a change, as for name_numbers.py: --add, --without, --with, --need, --names, --original

Nothing is compiled or linked.  The exit code is 1 if a function gets another form than the original's, 0 otherwise.

What this is about
  With /GL, the machine code is written during the link.  Some functions come out in two or more forms although their own
  source stays the same: the numbers of the names that they use decide (see name_numbers.py for the numbers).  So a change in
  one file can change functions of other files, and such a build does not reach ML3.

The rule
  Only the place of a name counts, that is its number mod 64.  The setting "forms" names a record of older links,
  data/r464/ml5/forms.tsv.  Its columns:
  names       the names that decide.  Other names of the same object do as well, as long as their distances stay the same.
  links       so many links have been compared
  exceptions  so many of them had another form than this row says
  original    the places with the original's form
  another     the places with any other form
              For one name, places or ranges of places, such as 32-46.
              For two names, every piece begins with the place of the second name, such as 60:36-41,44-47.
              "first": the function has the original's form if the first name comes before all others.  The order goes by
              place, and from the higher number to the lower if two names have the same place.
  This is what happened in these links, not a rule of the compiler that we understand.  "Not known" means that no link had
  these places.  With two names, most combinations have never been seen.  Then the tool prints the forms in the links that had
  only the first of the two places.  That is a hint, not a prediction.

How to use it
  Run it before a build that changes names, for example with a file for --names, or with newly compiled objects
  (load_order.py --scan --source FILE compiles only the changed files).  If a function gets another form, the build cannot
  reach ML3 as it is.
  The original has the original's form everywhere, so the rows are also conditions for the numbers of the original.  --scan
  shows them.  It assumes that the original's objects have the same names as here, from the given object on.
"""
import argparse
import csv
import pickle
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "build"), str(HERE.parent / "verify"), str(HERE)]
import load_order  # noqa: E402
import name_numbers  # noqa: E402
import name_table  # noqa: E402
import repo  # noqa: E402

COLUMNS = ["address", "function", "object", "names", "links", "exceptions", "original", "another"]
FIRST = "first"


def places(text):
    """'32-46 48' gives {(32,), (33,), ...}, and '60:36-41,44' for two names gives {(36, 60), (37, 60), ...}"""
    out = set()
    for piece in text.split():
        second, colon, ranges = piece.rpartition(":")
        for x in ranges.split(","):
            low, _, high = x.partition("-")
            out |= {(n, int(second)) if colon else (n,) for n in range(int(low), int(high or low) + 1)}
    return out


class Function:
    def __init__(self, address, name, owner, names, links, exceptions, original, another):
        self.address, self.name, self.owner, self.names = address, name, owner, names.split()
        self.links, self.exceptions, self.first = int(links), int(exceptions), original == FIRST
        self.original, self.another = (set(), set()) if self.first else (places(original), places(another))
        wrong = [p for p in self.original | self.another if len(p) != len(self.names) or not all(0 <= x < 64 for x in p)]
        if not self.names or wrong or self.original & self.another or not (self.first or self.original):
            raise ValueError(address)

    def same(self, numbers):
        """Does it get the original's form?  None if no link had these places."""
        n = [numbers.get(x) for x in self.names]
        if None in n:
            return None
        if self.first:
            a, *others = [(x % 64, -x) for x in n]
            return all(a < b for b in others)
        p = tuple(x % 64 for x in n)
        return True if p in self.original else False if p in self.another else None

    def hint(self, numbers):
        """The forms in links with the same place of the first name but another place of the second one"""
        first = numbers[self.names[0]] % 64
        seen = [any(p[0] == first for p in x) for x in (self.original, self.another)]
        return {(True, False): "the original's", (False, True): "another one", (True, True): "both"}.get(tuple(seen), "no link")


def functions(path):
    try:
        with open(path, encoding="utf-8", newline="") as f:
            rows = csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
            if next(rows) != COLUMNS:
                raise ValueError("columns")
            return [Function(*row) for row in rows]
    except (ValueError, TypeError, StopIteration) as e:
        raise SystemExit("%s is damaged: %s" % (repo.show(path), e)) from None


class Names:
    """The numbers of all names in the objects that have functions of the table: found = {object: {name: number}}"""

    def __init__(self, objects, library, assumed, table):
        self.found, self.owners = {}, {x.owner.lower() for x in table}
        self.search = name_numbers.Search(objects, library, assumed, {}, self.remember)

    def remember(self, who, table, result):
        name = who.split("(")[-1].rstrip(")").lower().removesuffix(".obj")
        if name in self.owners:
            self.found[name] = {table[i].name: s.number for i, (_, _, s) in result.items() if s.number}

    def of(self, function):
        return self.found.get(function.owner.lower(), {})


def scan(objects, library, assumed, table, who):
    """Tries 64 values of --add for this object and prints at which ones the functions do not get a known other form."""
    objects, given, fits = name_numbers.Cache(objects), assumed.add.get(who, 0), {x: set() for x in table}
    line = None                                         # the state after the link line, if this object comes later
    if who not in load_order.link_line():
        names = Names(objects, library, assumed, table)
        line = pickle.dumps((names.search.line().state(), names.found))
    for count in range(given, given + 64):
        assumed.add[who] = count
        names = Names(objects, library, assumed, table)
        if line:
            state, names.found = pickle.loads(line)
            names.search.go_on(state).members()
        else:
            names.search.line().members()
        for x in table:
            if x.same(names.of(x)) is not False:
                fits[x].add(count)
    print("\nmore numbers in front of %s, from %d to %d, at which no other form is known:" % (
        who.removesuffix(".obj"), given, given + 63))
    for x, counts in fits.items():
        if len(counts) < 64:
            note = "   (%d exceptions in %d links)" % (x.exceptions, x.links) if x.exceptions else ""
            print("  %-8s %-36s %s%s" % (x.address, x.name, load_order.ranges(counts), note))
    all_fit = set.intersection(*(counts for x, counts in fits.items() if not x.exceptions))
    print("  %-45s %s" % ("all functions without exceptions", load_order.ranges(all_fit)))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("build", nargs="?", type=Path, help="the folder of a build (default: the archived tables)")
    p.add_argument("--objects", type=Path, metavar="FOLDER", help="take the objects in this folder instead of those in the build")
    p.add_argument("--scan", metavar="OBJECT", help="also try 64 values of --add for this object")
    name_numbers.add_assumptions(p)
    a = p.parse_args()
    archive = repo.need("ml5_data")
    if a.build:
        objects = name_table.Build(a.build, name_numbers.FRAMEWORK)
        print("objects: %s" % repo.show(a.build / "obj"))
    else:
        objects = name_table.Archive(archive / "names" / "tables.zip")
        print("objects: %s" % repo.show(archive / "names"))
    library = objects.library()
    if a.objects:
        if not a.build:
            p.error("--objects needs the folder of a build")
        new = {x.name.lower(): x for x in a.objects.glob("*.obj")}
        unknown = sorted(set(new) - set(objects.paths))
        if not new or unknown:
            raise SystemExit("%s: %s" % (repo.show(a.objects), "not in the build: %s" % unknown[0] if new else "no objects"))
        objects.paths.update(new)
        print("instead of those of the build: %s" % ", ".join(sorted(x.name for x in new.values())))
    table = functions(repo.need("forms"))
    assumed = name_numbers.Assumptions(a, library)
    tried = assumed.find(a.scan, assumed.names) if a.scan else None
    names = Names(objects, library, assumed, table)
    names.search.line().members()
    for who, text in sorted(assumed.unused):
        print("no name of %s contains %s" % (who, text))
    for text, n in names.search.numbers.untested.most_common(5):
        print("NOT TESTED, numbers after it may be wrong: %s (%d times)" % (text, n))

    line = "%-8s %-36s %-32s %-9s %s"
    print("\n" + line % ("address", "function", "object", "places", "form"))
    words, count = {True: "the original's", False: "ANOTHER ONE", None: "not known"}, Counter()
    for x in table:
        have = names.of(x)
        same, missing = x.same(have), [n for n in x.names if n not in have]
        count[same] += 1
        note = ", the object does not have %s" % missing[0] if missing else (
            ". In links with the same first place: %s" % x.hint(have) if same is None else
            " (%d exceptions in %d links)" % (x.exceptions, x.links) if x.exceptions else "")
        print(line % (x.address, x.name, x.owner, " ".join(str(have[n] % 64) if n in have else "-" for n in x.names),
                      words[same] + note))
    print("\n%d functions: %d get the original's form, %d another one, %d not known" % (
        len(table), count[True], count[False], count[None]))
    if tried:
        scan(objects, library, assumed, table, tried)
    return 1 if count[False] else 0


if __name__ == "__main__":
    repo.run(main)
