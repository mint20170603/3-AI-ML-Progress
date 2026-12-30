"""Finds the numbers that the linker gives to names, and with them the order in which it loads library members.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/ml5/name_numbers.py                      the archived tables
    python -I -B -X utf8 tools/ml5/name_numbers.py work/build           the objects of a finished build
options:
    --log LOG               the link log to compare with (default: link.log in the build folder, or the archived log)
    --order                 print the members of the framework library in load order, with their places in the original
    --object NAME           print the names of every object whose name contains NAME, with their numbers
    --export                write the files of data/r464/ml5/names for this build into a new folder
    --links SCAN            test the rules with every link of a scan that load_order.py made with the same objects.  For the
                            archived tables, this is data/r464/ml5/scan
assumptions about the original, to see what they would change.  Give each as often as you need:
    --add OBJECT=COUNT      there are COUNT more numbers in front of this object
    --without OBJECT=TEXT   this object does not have the names that contain TEXT
    --with OBJECT=NAME      this object also uses NAME, a decorated name such as __imp__GetVersion@0.  If it has the name, but
                            does not use it, the name now stays, with all that it refers to.  If it does not have the name,
                            name_order.py finds the place.  This needs an object compiled without a precompiled header.
    --need OBJECT=MEMBER    this object also needs a name from this member of the framework library, after all others
    --names FILE            many changes at once, such as data/r464/ml5/names/imagelib-mbcs.tsv.  Every line has an object, a
                            word and a name: "without" takes out this one name, "declares" adds a name that the object does
                            not use, and "defines" adds an inline function of a header that nothing calls.  "behind" adds
                            nothing: the source has the names of the next lines behind this one, otherwise behind all others.
                            That matters for defined functions and for names with the same place, see name_order.py.
    --original OBJECT       the members of the framework library that this object brings in come in the original's order
    --scan OBJECT           (once) try 64 values of --add for this object

Nothing is compiled or linked.  An object is given by its file name without .obj, or by a part that no other name contains.

Why the numbers matter
  Objects compiled for link-time code generation have no usual symbol table.  The linker reads their tables of names
  (name_table.py) and numbers the names of all objects in one sequence.  When it searches a library for the names that one
  object needs, it goes by (number mod 64) from high to low, and equal remainders from the higher number to the lower.  So the
  numbers decide which library member is loaded first, and with it where the code of the libraries stands in the image.

How the numbers are given
  The objects follow in the order of the link line, then the library members in load order.  In each:
  1. The object takes 2 numbers for its sections of code and debug information, 3 if it was compiled with /Zi.
  2. The names follow in the order of the object's table (name_order.py has the rule for it).  A name takes 1 number, unless
     an earlier object already has it.  Static functions and variables, and some kinds of sections, always take a new one.
  3. A function, or a variable that several objects can define, takes 1 more for a section of its own, unless a name with
     this number already has one.  So most functions and all new string literals take 2.
  4. A name with __declspec(dllimport) takes 1 more in every object, for the same name without __imp_.
  5. A record that calls the constructor of a variable takes nothing if the variable belongs to an earlier object.
  6. The first object that has code and was compiled with /GS takes 1 more for the name of the check function.
  7. After an object has been read, the names that nothing uses are taken out again.  Their numbers stay used, and the next
     object that has such a name gives it a new number.  Unused names are frequent: declarations and inline functions of headers.
  Used is what can be reached from the functions and variables that every object has to define.  If two objects have the same
  inline function, the number stays with the first one, but the references of both count.  Of two class tables with the same
  name, the larger one stays and takes over the number and the section.  If it is taken out, the smaller one gets them back.

How the members are found
  The linker goes through the objects in the order in which it loaded them.  It looks up the names that each one needs in the
  list of the library, in the order given above.  It loads a member that it does not have yet at once, gives numbers to its
  names, and puts it at the end of the objects.  The tool does the same for the framework library and needs no log for it.
  For the other libraries it takes the members from the log: their objects have usual symbol tables, and some are searched more
  than once.  It only explains the order of those that an object with a table of names brings in.

What was tested
  The archived link of an older baseline: the tool finds the same 97 members of the framework library in the same order, each
  for the same name.  In all libraries, the objects with tables bring in 421 members, in 105 groups with the same object and
  library.  The name in the log is always the one that comes first among all names of the object that the member defines, and
  all 316 neighbours in these groups follow the numbers.  The same was tested with 64 shifts for each of 21 older sets of
  objects, 1,344 links in all, and later with 128 new links of that baseline (see docs/ml5-attempts.md).  No constant was
  adjusted.  The tool names cases that none of these objects has; numbers after such a case may be wrong.

What the table shows
  The groups with two or more known places in the original, as in load_order.py.  "shifts" are the numbers (mod 64) that could
  be added to all names of the object so that the group follows the original's order.  If it contains 0, the order is the same.
  At another shift, another name of a member can come first; the tool takes this into account.  It assumes that the object
  still brings in the same members.  If an object has no common shift, its names cannot have the same distances in the original:
  the original's object has more or fewer names somewhere between them.
"""
import argparse
import copy
import csv
import pickle
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "build"), str(HERE.parent / "verify"), str(HERE)]
import build  # noqa: E402
import link_log  # noqa: E402
import load_order  # noqa: E402
import name_order  # noqa: E402
import name_table  # noqa: E402
import repo  # noqa: E402
import sequence  # noqa: E402
from name_table import INLINE, LARGEST, NEEDED, SHARED, STARTS, USED  # noqa: E402

FRAMEWORK = build.LIBRARY + ".lib"
PRIVATE_SECTIONS = {0, 19, 20, 26, 27, 32}      # kinds of sections that objects never have in common, such as code
CHECK = "@__security_check_cookie@4"
OBJECTS = ("object", "first", "last")
NAMES = ("object", "library", "loaded_for", "symbol", "number")    # loaded_for: the symbol in the log
CHANGES = ("object", "change", "name")          # the columns of a file for --names
WORDS = ("without", "declares", "defines", "behind")


class Symbol:
    """A name in the table of the linker"""
    __slots__ = ("kind", "name", "storage", "bits", "size", "flags", "uses", "other", "defined", "second", "imported",
                 "object", "number", "twin", "used", "separate")

    def __init__(self, x, owner):
        for field in ("kind", "name", "storage", "bits", "size", "flags", "uses", "other", "defined", "second", "imported"):
            setattr(self, field, getattr(x, field))
        self.object, self.number = owner, 0
        self.twin = self.separate = False               # separate: it has a section of its own
        self.used = self.kind == "data" and self.storage != "declared" and bool(self.bits & USED)


class Numbers:
    """Gives numbers to the names of one object after the other."""

    def __init__(self):
        self.last = 0           # the last number
        self.table = {}         # (kind, name): [symbols], the newest first
        self.holder = {}        # number: the symbol that has it now
        self.aside = {}         # number: [symbols that share it with a symbol of another object], the newest first
        self.twins = {}         # imported symbol: its twin without __imp_
        self.present = {}       # the symbols that belong to the present object
        self.object, self.check, self.untested = None, False, Counter()

    def load(self, owner, names):
        """Reads the names of an object.  Returns {position in the object's table: (first number, numbers taken, symbol)}."""
        for s in [s for rows in self.aside.values() for s in rows if s.imported]:
            self.remove(self.twins.pop(s))
        self.aside, self.present, self.object = {}, {}, owner
        self.last += 3 if names.debug else 2
        out, numbers, values = {}, {}, []
        for i, x in enumerate(names):
            before = self.last
            s = Symbol(x, owner)
            s.used = s.used or x.kept
            if x.kept and s.defined:
                s.flags |= NEEDED
            if s.defined and names.separate:
                s.bits |= SHARED
            if s.kind == "data" and s.bits & STARTS:
                variable = self.holder.get(numbers.get(s.other))
                if variable and variable.bits & SHARED and variable.object is not owner:
                    continue
            if s.imported:
                self.add_twin(s)
            found = self.add(s)
            numbers[x.id] = found.number
            if s.kind == "data" and s.uses:
                values.insert(0, s)
            if s.kind == "data" or found is s:
                self.give_section(found)
            out[i] = before + 1, self.last - before, found
        if self.mark(numbers, values) and names.checks and not self.check:
            self.check = True
            s = Symbol(name_table.Name("function", CHECK, None), owner)
            s.storage, s.used = "declared", True
            self.add(s)
        for s in list(self.present):
            if s.number and not self.stays(s):
                self.remove(s)
        return out

    def wanted(self):
        """{name: number} of what the present object needs from others, after load()"""
        return {s.name: s.number for s in self.present
                if s.kind != "section" and s.storage == "declared" and s.number and not s.twin}

    # A new symbol
    def add(self, s):
        """Finds the symbol with the same name that an earlier object has, or gives a new number."""
        old = self.shared_with(s)
        if old is not None:
            return old
        self.last += 1
        self.put(s, self.last)
        self.table.setdefault((s.kind, s.name), []).insert(0, s)
        return s

    def put(self, s, number):
        s.number = number
        self.holder[number] = s
        if s.object is self.object:
            self.present[s] = True

    def shared_with(self, new):
        if private(new):
            return None
        for old in self.table.get((new.kind, new.name), []):
            if private(old) or new.twin != old.twin and new.storage == old.storage == "declared":
                continue
            if new.kind == "section" and new.bits != old.bits:
                continue
            if new.kind in ("constant", "section") or new.storage == "declared" or new.second:
                return self.join(new, old)
            larger = bool(new.bits & LARGEST) and new.size > old.size
            if old.storage == "declared" or larger:
                if old.storage != "declared":
                    new.separate, old.separate = old.separate, new.separate
                return self.replace(old, new)
            if new.flags & INLINE and old.flags & INLINE if new.kind == "function" else new.bits & old.bits & SHARED:
                return self.join(new, old)
            self.untested["two definitions of " + new.name] += 1
        return None

    def join(self, new, old):
        if new.object is not old.object:
            new.number = old.number
            self.aside.setdefault(old.number, []).insert(0, new)
        return old

    def replace(self, old, new):
        """The new symbol takes over the number."""
        if old.object is new.object or old.twin or old.imported != new.imported:
            self.untested["a second meaning of " + new.name] += 1
        rows = self.table[new.kind, new.name]
        rows[rows.index(old)] = new
        self.present.pop(old, None)
        self.aside.setdefault(old.number, []).insert(0, old)
        self.put(new, old.number)
        return new

    def add_twin(self, s):
        twin = Symbol(s, s.object)
        twin.name, twin.imported = s.name.removeprefix("__imp_"), False
        if self.add(twin) is not twin:
            self.untested["with and without dllimport: " + twin.name] += 1
        twin.twin = True                                # only from here on: twins of different objects are never the same
        self.twins[s] = twin

    def give_section(self, s):
        if s.bits & SHARED and not s.separate and s.storage != "declared":
            s.separate = True
            self.last += 1

    # What stays after an object has been read
    def mark(self, numbers, values):
        """Marks everything that is used.  Returns whether the object has code of its own."""
        with_code = False
        listed, todo = set(values), []

        def reach(s):
            if s.object is not self.object:             # the present object may have the same name with other references
                own = [x for x in self.aside.get(s.number, []) if x.object is self.object and x.name == s.name]
                if not own or own[0].storage != "external":
                    return
                s = own[0]
            if s.second and not s.used:
                follow_second(s)
            elif s.defined and not s.flags & NEEDED:
                s.flags |= NEEDED
                follow(s)
            elif s.kind == "data" and s.bits & SHARED and not s.used:
                s.used = True
                if s in listed:
                    todo.extend(s.uses)
            elif s.storage == "declared":
                s.used = True

        def follow(function):
            nonlocal with_code
            with_code = True
            todo.extend(function.uses)

        def follow_second(s):
            s.used = True
            function = self.holder.get(numbers.get(s.other))
            if function is None:
                self.untested["second name without a function: " + s.name] += 1
            elif function.object is self.object:
                function.flags |= NEEDED
                follow(function)
            else:
                reach(function)

        def run():
            while todo:
                s = self.holder.get(numbers.get(todo.pop()))
                if s is not None:
                    reach(s)

        for s in values:
            if s.used or not s.bits & SHARED:
                todo.extend(s.uses)
                run()
        for s in list(self.present) + [s for rows in list(self.aside.values()) for s in rows if s.object is self.object]:
            if s.defined and s.flags & NEEDED:
                follow(s)
            elif s.second and s.used:
                follow_second(s)
            run()
        return with_code

    @staticmethod
    def stays(s):
        if s.kind in ("section", "constant") or s.twin or s.storage == "static" and s.kind == "data":
            return True
        if s.defined:
            return bool(s.flags & NEEDED)
        return s.used or s.storage != "declared" and not s.bits & SHARED

    def remove(self, s):
        """Takes a symbol out.  If it had replaced one, that one gets the number back."""
        rows = self.table[s.kind, s.name]
        older = self.aside.get(s.number)
        self.present.pop(s, None)
        if older:
            old = older.pop(0)
            if s.separate and s.storage == old.storage == "external":
                s.separate, old.separate = old.separate, s.separate
            rows[rows.index(s)] = old
            self.put(old, s.number)
        else:
            rows.remove(s)
            if self.holder.get(s.number) is s:
                del self.holder[s.number]
        s.number = 0
        if s.imported:
            self.remove(self.twins.pop(s))


def private(s):
    if s.kind == "section":
        return s.storage in PRIVATE_SECTIONS or s.storage == 4 and bool(s.bits & 0xA00)
    return s.storage == "static" or not s.name


def order(number, shift=0):
    """Names with a higher value are looked up first."""
    return (number + shift) % 64, number


def key(library, member):
    return "%s(%s)" % (library, member)


# ---------------------------------------------------------------------------------------------------------
# The search of the framework library
class Assumptions:
    """What the options --add, --without, --with, --need, --names and --original say.  Objects are file names in lower case."""

    def __init__(self, a, library):
        self.members = {m.lower(): m for m in library.values()}
        self.names = load_order.link_line() + sorted(self.members)
        self.add, self.without, self.need, self.more = {}, {}, {}, {}
        for x in a.add:
            who, count = self.pair("--add", x)
            if not count.isdecimal():
                raise SystemExit("--add %s: this is not a number of names" % x)
            self.add[who] = self.add.get(who, 0) + int(count)
        for x in a.without:
            who, text = self.pair("--without", x)
            self.without.setdefault(who, []).append(text)
        for x in a.more:
            who, text = self.pair("--with", x)
            self.more.setdefault(who, []).append(text)
        for x in a.need:
            who, member = self.pair("--need", x)
            self.need.setdefault(who, []).append(self.members[self.find(member, self.members)])
        self.listed = {}
        for path in a.names:
            for who, what, text in link_log.rows_of(path, CHANGES):
                if what not in WORDS:
                    raise SystemExit("%s: %s is none of %s" % (repo.show(path), what, ", ".join(WORDS)))
                self.listed.setdefault(self.find(who, self.names), []).append((what, text))
        self.original = {self.find(x, self.names) for x in a.original}
        self.unused = {(who, text) for who, texts in self.without.items() for text in texts}

    def __bool__(self):
        return bool(self.add or self.without or self.need or self.more or self.listed or self.original)

    @staticmethod
    def find(text, names):
        name = text.lower().removesuffix(".obj")
        found = [x for x in names if x == name + ".obj"] or [x for x in names if name and name in x]
        if len(found) != 1:
            raise SystemExit("%s: %s" % (text, "more than one object: %s" % ", ".join(found[:5]) if found else "no such object"))
        return found[0]

    def pair(self, option, text):
        name, sign, value = text.partition("=")
        if not sign or not value:
            raise SystemExit("%s %s: expected OBJECT=..." % (option, text))
        return self.find(name, self.names), value

    @staticmethod
    def known(there, option, name, text):
        if not there and not name_order.follows(name):
            raise SystemExit("%s %s=%s: this object uses a precompiled header, so the place of a new name is not known"
                             % (option, name.removesuffix(".obj"), text))

    def change(self, name, table):
        """Takes the names that the object shall not have out of its table, and adds those that it shall have."""
        behind = None                                   # the record number of the name in front of the next declarations
        for what, text in self.listed.get(name, ()):
            there = [x for x in table if x.name == text]
            if bool(there) != (what in ("without", "behind")):
                raise SystemExit("--names: %s %s %s" % (name, "already has" if there else "does not have", text))
            self.known(bool(there), "--names", name, text)
            try:
                if what == "behind":
                    behind = there[0].id
                elif there:
                    table[:] = [x for x in table if x.name != text]
                elif what == "defines":
                    name_order.define(table, text, behind)
                else:
                    table[name_order.insert(table, text, behind)].kept = False
            except ValueError as e:
                raise SystemExit("--names: %s: %s" % (name, e)) from None
        for text in self.without.get(name, ()):
            left = [x for x in table if text not in x.name]
            if len(left) < len(table):
                self.unused.discard((name, text))
            table[:] = left
        for text in self.more.get(name, ()):
            there = [x for x in table if x.name == text]
            for x in there:
                x.kept = True
            self.known(there, "--with", name, text)
            try:
                if not there:
                    name_order.insert(table, text)
            except ValueError as e:
                raise SystemExit("--with %s: %s" % (name, e)) from None
        return table


class Search:
    """Loads the objects of the link line and then the members of the framework library that they need."""

    def __init__(self, objects, library, assumed, places, names_of=None):
        self.objects, self.library, self.assumed, self.places, self.names_of = objects, library, assumed, places, names_of
        self.numbers, self.queue = Numbers(), []
        self.spans = []         # [(object, first number, last number)]
        self.wanted = {}        # {object: {name: number}}
        self.loaded = []        # [(member, object that brings it in, name)]

    def load(self, who, name):
        small = name.lower()
        if small not in self.objects:
            raise SystemExit("%s is missing" % name)
        self.numbers.last += self.assumed.add.get(small, 0)
        table = self.objects.read(small)
        if table is not None:
            table = self.assumed.change(small, table)
            first = self.numbers.last + 1
            result = self.numbers.load(who, table)
            self.spans.append((who, first, self.numbers.last))
            self.wanted[who] = self.numbers.wanted()
            if self.names_of:
                self.names_of(who, table, result)
        self.queue.append((who, small))

    def line(self):
        for name in load_order.link_line():
            self.load(name, name)
        return self

    def members(self):
        seen = set()
        for who, name in self.queue:                    # the queue grows in this loop
            need, found = self.wanted.get(who, {}), {}
            for s in sorted((s for s in need if s in self.library), key=lambda s: order(need[s]), reverse=True):
                found.setdefault(self.library[s], s)
            for m in self.assumed.need.get(name, ()):
                found.setdefault(m, "(assumed)")
            if name in self.assumed.original:
                found = dict(sorted(found.items(), key=lambda x: self.places.get(x[0].lower(), float("inf"))))
            for m, s in found.items():
                if m not in seen:
                    seen.add(m)
                    self.loaded.append((m, who, s))
                    self.load(key(FRAMEWORK, m), m)
        return self

    def state(self):
        return self.numbers, self.queue, self.spans, self.wanted

    def go_on(self, state):
        self.numbers, self.queue, self.spans, self.wanted = state
        return self

    def moves(self):
        """(members with a known place in the original, members that would have to move)"""
        known = [self.places[m.lower()] for m, _, _ in self.loaded if m.lower() in self.places]
        return len(known), len(known) - len(sequence.longest_increasing(known))


class Cache:
    """Keeps the tables of the objects, so that a second search does not have to read them again."""

    def __init__(self, objects):
        self.objects, self.tables = objects, {}

    def __contains__(self, name):
        return name in self.objects

    def read(self, name):
        if name not in self.tables:
            self.tables[name] = self.objects.read(name)
        table = self.tables[name]
        return None if table is None else copy.copy(table)


def scan(objects, library, assumed, places, who):
    """Tries 64 values of --add for this object and prints the numbers of members that would have to move."""
    objects, given, found = Cache(objects), assumed.add.get(who, 0), {}
    line = None                                         # the state after the link line, if this object comes later
    if who not in load_order.link_line():
        line = pickle.dumps(Search(objects, library, assumed, places).line().state())
    for count in range(given, given + 64):
        assumed.add[who] = count
        s = Search(objects, library, assumed, places)
        s = s.go_on(pickle.loads(line)) if line else s.line()
        found.setdefault(s.members().moves()[1], []).append(count)
    print("\n%-40s %s" % ("members that would have to move", "more numbers in front of %s" % who.removesuffix(".obj")))
    for moves, counts in sorted(found.items()):
        print("%-40d %s" % (moves, load_order.ranges(counts)))


def compare_links(link, folder):
    """Computes the load order of the framework library for every link of a scan.  It must be the one that the link had."""
    links, about = load_order.read_scan(folder)
    print("scan: %s\n      %s" % (repo.show(folder), about))
    if "new ones for" in about:
        raise SystemExit("This scan was made with new objects, so the names of the build do not belong to it.")
    objects, assumed, members, wrong = Cache(link.objects), copy.copy(link.assumed), 0, []
    # the additional object takes its numbers before the first object, or between the last one and the first library member
    behind = "stands behind the last one" in about
    target = link.found.loaded[0][0].lower() if behind else load_order.link_line()[0]
    line = pickle.dumps(Search(objects, link.library, assumed, link.members).line().state()) if behind else None
    for shift, loads in links.items():
        assumed.add = {target: shift}
        s = Search(objects, link.library, assumed, link.members)
        got = [(m.lower(), name) for m, _, name in (s.go_on(pickle.loads(line)) if behind else s.line()).members().loaded]
        there = [(r[3].lower(), r[4]) for r in loads if r[2].lower() == FRAMEWORK]
        members += len(there)
        if got != there:
            wrong.append(shift)
    print("%d links with %d loads from the framework library.  The computed order, with the same names, fits %d links%s" % (
        len(links), members, len(links) - len(wrong), ", wrong at the shifts " + load_order.ranges(wrong) if wrong else ""))
    return 1 if wrong else 0


# ---------------------------------------------------------------------------------------------------------
# All libraries: the items that the log shows
def owned(loads):
    """[(load, object that brings it in)] for the first search, without items that only a member without a table needs"""
    out = []
    for r, owner in zip(loads, load_order.owners(loads)):
        if r[1] == 1 and owner and owner[1]:
            out.append((r, owner[2].lower() if owner[1] < load_order.MEMBERS else owner[2]))
    return out


class Lists:
    """Which names does a member of a library define?  Reads the lists at the beginning of the libraries."""

    def __init__(self, folder):
        self.folders = [folder] + [Path(x) for x in build.environment()["LIB"].split(";") if x]
        self.lists = {}

    def same(self, library, symbol, names):
        """Those of the names that the member with this symbol defines"""
        if library not in self.lists:
            found = [x / library for x in self.folders if (x / library).is_file()]
            if not found:
                raise SystemExit("missing: %s" % library)
            self.lists[library] = name_table.symbols(found[0])
        places = self.lists[library]
        if symbol not in places:
            raise SystemExit("%s does not define %s, but the log shows it.  Do the log and the libraries belong together?" % (
                library, symbol))
        return [x for x in names if places.get(x) == places[symbol]]


def looked_up(loads, wanted, lists):
    """Which numbers belong to the members that the objects bring in?

    Returns [(object, library, symbol in the log, symbol, number)] in load order and [(object, library, symbol in the log)] for
    the members that the object of the log does not need.  Every member has one row for each name of the object that it defines.
    The name in the log comes first.
    """
    out, others = [], []
    for r, who in owned(loads):
        if who in wanted:
            need = wanted[who]
            names = sorted(lists.same(r[2], r[4], need), key=lambda x: (x != r[4], need[x]))
            out += [(who, r[2], r[4], x, need[x]) for x in names]
            if not names:
                others.append((who, r[2], r[4]))
    return out, others


def grouped(rows):
    """{(object, library): {symbol in the log: [numbers of all names of this member]}}"""
    groups = {}
    for who, library, item, _, number in rows:
        groups.setdefault((who, library), {}).setdefault(item, []).append(number)
    return groups


def value(numbers, shift=0):
    """The place of a member: that of the name that is looked up first"""
    return max(order(n, shift) for n in numbers)


def check(rows):
    """Do the numbers explain the log?  Returns (members named by their first name, others, neighbours in order, others)."""
    first = {}
    for who, library, item, symbol, number in rows:
        old = first.setdefault((who, library, item), (order(number), symbol))
        first[who, library, item] = max(old, (order(number), symbol))
    named = sum(item == symbol for (_, _, item), (_, symbol) in first.items())
    groups = [list(g.values()) for g in grouped(rows).values()]
    pairs = [value(a) > value(b) for g in groups for a, b in zip(g, g[1:])]
    return named, len(first) - named, sum(pairs), len(pairs) - sum(pairs)


def shifts(items):
    """The shifts at which the members follow the original's order.  items: [(place in the original, numbers of its names)]"""
    members = [numbers for _, numbers in sorted(items)]
    return {s for s in range(64) if all(value(a, s) > value(b, s) for a, b in zip(members, members[1:]))}


def report(spans, rows, places):
    """Prints the groups of all libraries that have two or more known places in the original."""
    line = "%-55s %7s %7s  %-20s %5s  %s"
    print("\n" + line % ("object", "first", "last", "library", "known", "shifts with the original's order"))
    groups = grouped(rows)
    total = same = alone = 0
    for who, first, last in spans:
        both, count = set(range(64)), 0
        for (owner, library), items in groups.items():
            known = [(places[who, library, s], n) for s, n in items.items()
                     if owner == who and places[who, library, s] is not None]
            if len(known) > 1:
                fits = shifts(known)
                print(line % (who if not count else "", *((first, last) if not count else ("", "")), library, len(known),
                              load_order.ranges(fits)))
                both &= fits
                count, total, same = count + 1, total + 1, same + (0 in fits)
        if count > 1:
            print(line % ("", "", "", "all %d groups" % count, "", load_order.ranges(both)))
        alone += bool(count) and not both
    print("\ngroups in the original's order: %d of %d.  Objects without a common shift: %d" % (same, total, alone))


def show_names(listing, rows):
    libraries = {(who, symbol): library for who, library, _, symbol, _ in rows}
    line = "%8s %5s %6s  %-20s %-20s %s"
    for who, table, result in listing:
        print("\n%s\n%s" % (who, line % ("number", "taken", "mod 64", "kind", "library", "name")))
        for i, (first, taken, s) in sorted(result.items()):
            kind = "%s %s" % (s.kind, s.storage) if s.kind in ("data", "function") else s.kind
            name = s.name if s.number else s.name + "   (taken out)"
            print(line % (s.number or first, taken, (s.number or first) % 64, kind, libraries.get((who, s.name), ""), name))


def show_order(found):
    ranks = {m: i for i, m in enumerate(sorted(found.places, key=found.places.get), 1)}
    line = "%5s %8s  %-45s %-58s %s"
    print("\n" + line % ("load", "original", "member", "object that brings it in", "for the name"))
    for i, (m, who, s) in enumerate(found.loaded, 1):
        print(line % (i, ranks.get(m.lower(), "?"), m, who, s))


def write(folder, objects, spans, rows):
    for name, columns, table in (("objects", OBJECTS, spans), ("names", NAMES, rows)):
        with open(folder / (name + ".tsv"), "w", encoding="utf-8", newline="") as f:
            out = csv.writer(f, delimiter="\t", lineterminator="\n")
            out.writerow(columns)
            out.writerows(table)
    objects.save(folder / "tables.zip")


class Archived:
    """The same as Lists for the archived numbers, from names.tsv, and the check that the archive fits its tables"""

    def __init__(self, folder):
        try:
            self.spans = [(who, int(x), int(y)) for who, x, y in link_log.rows_of(folder / "objects.tsv", OBJECTS)]
            self.rows = [(*r[:4], int(r[4])) for r in link_log.rows_of(folder / "names.tsv", NAMES)]
        except ValueError:
            raise SystemExit("the tables in %s are damaged" % repo.show(folder)) from None
        self.names = {}
        for _, library, item, symbol, _ in self.rows:
            self.names.setdefault((library, item), set()).add(symbol)

    def same(self, library, symbol, names):
        return [x for x in names if x in self.names.get((library, symbol), ())]


def add_assumptions(p):
    for option, value_name, text in (
            ("--add", "OBJECT=COUNT", "assume COUNT more numbers in front of this object"),
            ("--without", "OBJECT=TEXT", "assume that this object does not have the names that contain TEXT"),
            ("--need", "OBJECT=MEMBER", "assume that this object also needs a name from this member of the framework library"),
            ("--original", "OBJECT", "assume that the framework members of this object come in the original's order")):
        p.add_argument(option, metavar=value_name, action="append", default=[], help=text)
    p.add_argument("--with", metavar="OBJECT=NAME", action="append", default=[], dest="more",
                   help="assume that this object also uses NAME")
    p.add_argument("--names", metavar="FILE", type=Path, action="append", default=[], help="many such changes in one file")


def no_assumptions(build=None, log=None):
    """What Link needs to know when nothing is assumed"""
    p = argparse.ArgumentParser()
    add_assumptions(p)
    return p.parse_args([], argparse.Namespace(build=build, log=log))


class Link:
    """The objects of a finished build (a.build) or of the archive, the log of their link, and the numbers of all names"""

    def __init__(self, a, names_of=None):
        archive = repo.need("ml5_data")
        own = a.build / "link.log" if a.build else None
        log = a.log or (own if own and own.is_file() else archive / "link")
        tables, _, wrong = link_log.load(log)
        if wrong:
            raise SystemExit("not a complete log: %s" % "; ".join(wrong))
        self.loads = [r for r in tables["loads"] if r[1] == 1]
        if a.build:
            self.objects, self.lists = name_table.Build(a.build, FRAMEWORK), Lists(a.build)
            print("objects: %s" % repo.show(a.build / "obj"))
        else:
            self.objects, self.lists = name_table.Archive(archive / "names" / "tables.zip"), Archived(archive / "names")
            print("objects: %s" % repo.show(archive / "names"))
        print("log: %s" % repo.show(log))
        self.library, self.original = self.objects.library(), load_order.Original()
        self.assumed = Assumptions(a, self.library)
        self.members = {m: place for (name, m), place in self.original.members.items() if name == build.LIBRARY}
        self.found = Search(self.objects, self.library, self.assumed, self.members, names_of).line().members()
        for who, text in sorted(self.assumed.unused):
            print("no name of %s contains %s" % (who, text))
        for text, n in self.found.numbers.untested.most_common(5):
            print("NOT TESTED, numbers after it may be wrong: %s (%d times)" % (text, n))
        self.rows, self.others = looked_up(self.loads, self.found.wanted, self.lists)

    def places(self):
        """{(object, library, symbol in the log): place of this member in the original or None}"""
        return {(who, r[2], r[4]): self.original.item(*r[2:5])[2] for r, who in owned(self.loads)}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("build", nargs="?", type=Path, help="the folder of a finished build (default: the archived tables)")
    p.add_argument("--log", type=Path, help="the link log to compare with (default: link.log of the build, or the archived log)")
    p.add_argument("--object", metavar="NAME", help="print the names of every object whose name contains NAME")
    p.add_argument("--order", action="store_true", help="print the members of the framework library in load order")
    p.add_argument("--export", action="store_true", help="write the files of data/r464/ml5/names for this build to a new folder")
    add_assumptions(p)
    p.add_argument("--scan", metavar="OBJECT", help="try 64 values of --add for this object")
    p.add_argument("--links", metavar="SCAN", type=Path, help="test the rules with every link of a scan of load_order.py")
    a = p.parse_args()
    if not a.build and (a.log or a.export):
        p.error("--log and --export need the folder of a build")
    if a.export and (a.add or a.without or a.need or a.more or a.names or a.original):
        p.error("--export writes the tables of a build as they are, without assumptions")
    listing = []

    def remember(who, table, result):
        if a.object and a.object.lower() in who.lower():
            listing.append((who, table, result))

    link = Link(a, remember)
    objects, lists, found, assumed = link.objects, link.lists, link.found, link.assumed
    if a.links:
        if assumed:
            p.error("--links tests the rules for the objects as they are, without assumptions")
        return compare_links(link, a.links)
    rows, others, bad = link.rows, link.others, 0
    tried = assumed.find(a.scan, assumed.names) if a.scan else None
    known, moves = found.moves()
    print("\nframework library: %d members loaded.  %d of them have a known place in the original, %d would have to move" % (
        len(found.loaded), known, moves))
    if others:
        print("%d members in the log are not needed by the object that brings them in there, such as %s: %s from %s" % (
            len(others), *others[0][::2], others[0][1]))
    if not assumed:
        logged = [(r[3], r[4]) for r in link.loads if r[2].lower() == FRAMEWORK]
        got = [(m, s) for m, _, s in found.loaded]
        same = next((i for i, (x, y) in enumerate(zip(got, logged)) if x != y), min(len(got), len(logged)))
        bad = len(others) + len(logged) - same + len(got) - same
        if got == logged:
            print("the log: the same members in the same order, for the same names")
        else:
            here, there = (" for ".join(x[same]) if same < len(x) else "none" for x in (got, logged))
            print("the log: not the same from member %d on: computed %s, in the log %s" % (same + 1, here, there))
        named, not_named, good, wrong = check(rows)
        print("all libraries: %d members in %d groups for %d names of %d objects with %d numbers" % (
            named + not_named, len(grouped(rows)), len(rows), len(found.spans), found.spans[-1][2]))
        print("names in the log: %d are the first of their member, %d are not" % (named, not_named))
        print("order in the log: %d neighbours follow their numbers, %d do not" % (good, wrong))
        bad += not_named + wrong
        if not a.build and (found.spans, rows) != (lists.spans, lists.rows):
            print("PROBLEM  objects.tsv and names.tsv do not have the numbers that follow from tables.zip")
            bad += 1
    if a.order:
        show_order(found)
    if tried:
        scan(objects, link.library, assumed, link.members, tried)
    else:
        report(found.spans, rows, link.places())
    show_names(listing, rows)
    if a.export:
        out = repo.new_work_dir("name-numbers")
        write(out, objects, found.spans, rows)
        print("written: %s" % repo.show(out))
    return 1 if bad else 0


if __name__ == "__main__":
    repo.run(main)
