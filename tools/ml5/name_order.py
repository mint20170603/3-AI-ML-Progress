"""Finds the place that a name gets in an object's table of names.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/ml5/name_order.py                                test the rule with the archived objects
    python -I -B -X utf8 tools/ml5/name_order.py --build work/build             test it with the objects of a finished build
    python -I -B -X utf8 tools/ml5/name_order.py --object SexyAppBase           print the places in this object
    python -I -B -X utf8 tools/ml5/name_order.py _fopen __imp__GetVersion@0     print the places of these names

The order of the table decides which numbers the names get, and so the load order of library members (name_numbers.py).

The rule holds for the objects that were compiled without a precompiled header: the framework, its C libraries, PopDRMComm,
Resources and the precompiled header itself.
  Such a table has the string literals first, then sections, then the functions that the object defines.  All other names
  follow by their place: declared functions, variables, tables of classes and second names.  The place is a number from 0 to
  1023 that follows from the spelling of the name alone (see place()):
  1. The spelling is the plain name, without a leading underscore, @8 or __imp_.
  2. A namespace or a class of the global scope is one name.  All its members stand together at this place.
  3. For tables of classes, such as ??_7 and ??_R0, and for static variables in functions, it is the whole decorated name.
  4. operator new is new, operator delete is delete, operator new[] is new[] and operator delete[] is delete[].  The functions
     ??_L and ??_M for arrays of objects are __ehvec_ctor and __ehvec_dtor.
  5. A variable with a constructor also has a record that calls it.  The variable stands at its own place or directly in front
     of this record, whichever comes first.  The spelling of the record is the variable's plain name with $initializer$; for a
     member of a class it is the whole decorated name.
  A namespace has a second row of places for its members, from 0 to 255, with the same function:
  6. A class in the namespace is one name.  Its functions stand together, in the order in which the class declares them.
  7. For a class made from a template, the spelling is its decorated name without the last @, such as ?$ctype@D.
  8. For a static variable of a class, it is the whole decorated name.  For operator !=, it is != alone.
  Of several names with the same place, the one that the source file declares last stands first.  The compiler numbers the
  records of the table in the order of the declarations, so this is the one with the higher record number.  The spelling alone
  gives the place, but not this order.  Two names often have the same place.  For the members of a class or a namespace, it
  counts where the class or the namespace was first declared.  The table does not show this, so the test leaves them out.

  Three objects have a variable among the string literals, and the precompiled header has some constants there.  A named
  constant has no scope in the table, so constants are not tested.  In the objects of the game, which use a precompiled
  header, the place does not decide the order.
"""
import argparse
import re
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "build"), str(HERE)]
import build  # noqa: E402
import name_table  # noqa: E402
import repo  # noqa: E402

GLOBAL, INNER, MASK = 1024, 256, 0xFFFFFFFF
NAMESPACES = {"Sexy", "std"}    # and every scope that owns a function or a variable directly
KINDS = {}                      # {object in lower case: kind in tools/build/units.tsv}
SPECIAL = {"??2@YAPAXI@Z": "new", "??3@YAXPAX@Z": "delete", "??_U@YAPAXI@Z": "new[]", "??_V@YAXPAX@Z": "delete[]",
           "??_L@YGXPAXIHP6EX0@Z1@Z": "__ehvec_ctor", "??_M@YGXPAXIHP6EX0@Z@Z": "__ehvec_dtor",
           "__bad_alloc_Message": "std"}            # the header declares it in this namespace, the name does not show it
SPECIAL_INNER = {"__bad_alloc_Message": "_bad_alloc_Message"}
OPERATORS = {"8": "==", "9": "!="}                  # only != has been seen in a namespace
CALLS_CONSTRUCTOR = "$initializer$"
TWICE = {"__stat64i32"}         # also the name of a structure that an earlier header declares, so this name is older
STEP = 1 / 65536                # between the record numbers of names that are added behind the same one


def place(spelling, places=GLOBAL):
    """The place of a name"""
    data, value, at = spelling.encode("latin-1"), 0xB170A1BF, 0
    while at < len(data):
        if len(data) - at >= 4:
            part, at = struct.unpack_from("<I", data, at)[0], at + 4
        else:
            part, at = struct.unpack_from("<b", data, at)[0], at + 1
        value = (value + part) * 1025 & MASK
        value ^= value >> 6
    value = value * 1664525 + 1013904223 & MASK
    return (value >> 16 ^ value) % places


class Decorated:
    """Reads the qualified name at the beginning of a decorated C++ name.  Types are only skipped."""

    def __init__(self, text):
        self.text, self.at, self.known = text, 0, []

    def char(self):
        self.at += 1
        return self.text[self.at - 1]                   # IndexError: the name is not complete

    def starts(self, text):
        found = self.text.startswith(text, self.at)
        self.at += len(text) if found else 0
        return found

    def word(self):
        end = self.text.index("@", self.at)
        found, self.at = self.text[self.at:end], end + 1
        return found

    def remember(self, name):
        if name not in self.known and len(self.known) < 10:
            self.known.append(name)
        return name

    def part(self, first=False):
        """One name between two @"""
        if self.text[self.at].isdigit():
            return self.known[int(self.char())]
        start = self.at
        if self.starts("?$"):
            outer, self.known = self.known, []          # the arguments have a list of their own
            self.operator() if self.starts("?") else self.remember(self.word())
            while not self.starts("@"):
                self.type()
            self.known = outer
            return self.remember(self.text[start:self.at])
        if first and self.starts("?"):
            return self.operator()
        if self.starts("?"):
            if self.starts("A"):                        # a namespace without a name
                self.word()
                return self.remember(self.text[start:self.at])
            raise Local
        return self.remember(self.word())

    def operator(self):
        code = self.char()
        return "operator " + (code + self.char() if code == "_" else code)

    def qualified(self, first=False):
        """[name, scope, outer scope, ...]"""
        parts = [self.part(first)]
        while not self.starts("@"):
            parts.append(self.part())
        return parts

    def number(self):
        self.starts("?")
        if self.text[self.at].isdigit():
            self.at += 1
        else:
            self.word()

    def type(self):
        c = self.char()
        if c in "PQRSAB":                               # pointers and references
            if self.starts("6"):
                self.function()
            elif self.starts("8"):
                self.qualified()
                self.char()
                self.function()
            else:
                self.char()
                self.type()
        elif c in "VUT":
            self.qualified()
        elif c == "W":
            self.char()
            self.qualified()
        elif c == "Y":
            for _ in range(int(self.char()) + 1):
                self.number()
            self.type()
        elif c == "?":
            self.char()
            self.type()
        elif c == "_":
            self.char()
        elif c == "$":
            if self.starts("0"):
                self.number()
            elif self.starts("1"):
                self.starts("?")
                self.qualified(True)
                self.type_of_symbol()
            elif self.starts("$A6"):
                self.function()
            else:
                raise ValueError
        elif not (c.isdigit() or c in "CDEFGHIJKMNOXZ"):
            raise ValueError

    def function(self):
        self.char()                                     # the calling convention
        if not self.starts("@"):
            self.type()
        if not self.starts("X"):
            while not (self.starts("@") or self.starts("Z")):
                self.type()
        self.char()                                     # exceptions

    def type_of_symbol(self):
        c = self.char()
        if c.isdigit():
            self.type()
            self.char()
        else:
            if c in "ABEFIJMNQRUV":                     # a member function with this
                self.char()
            self.function()


class Local(Exception):
    """The name belongs to a function."""


def scopes(name):
    """([name, scope, outer scope, ...], kind) of a decorated C++ name, or (None, None) for a name inside a function.
    The kind is 0, 1 or 2 for a static variable of a class, 3 for another variable, Y for a function outside of classes."""
    r = Decorated(name)
    try:
        if not r.starts("?"):
            raise ValueError
        return r.qualified(True), r.char()
    except Local:
        return None, None
    except (IndexError, ValueError):
        raise ValueError("%s is not a decorated name that this tool can read" % name) from None


def is_table(name):
    """A table of a class, such as ??_7, or another name without a scope of its own"""
    return re.match(r"\?\?_[789RBS]", name) is not None


def spelling(name, imported=False):
    """What the compiler looks up in its table for this name"""
    if imported or name.startswith("__imp_"):
        name = name.removeprefix("__imp_")
    if name in SPECIAL:
        return SPECIAL[name]
    if CALLS_CONSTRUCTOR in name:
        return name if name.startswith("?") else name[1:]
    if not name.startswith("?"):
        return re.sub(r"@\d+$", "", name[1:] if name[:1] in ("_", "@") else name)
    if is_table(name):
        return name
    parts, _ = scopes(name)
    return name if parts is None else parts[-1]


def has_scope(name):
    return name.startswith("?") and CALLS_CONSTRUCTOR not in name and not is_table(name) and name not in SPECIAL


def namespaces(names):
    """The scopes that own a function or a variable without a class between them"""
    found = set(NAMESPACES)
    for name in names:
        if has_scope(name):
            parts, kind = scopes(name)
            if parts and len(parts) == 2 and kind in "3Y":
                found.add(parts[1])
    return found


def inner(name, spaces):
    """What the compiler looks up in the table of the namespace, or None for a name outside of these namespaces"""
    if not has_scope(name):
        return SPECIAL_INNER.get(name)
    parts, kind = scopes(name)
    if parts is None or len(parts) < 2 or parts[-1] not in spaces:
        return None
    if kind in "012":
        return name
    text = parts[-2]
    if text.startswith("operator "):
        return OPERATORS.get(text[9:], text)
    return text[:-1] if text.startswith("?$") else text


def alone(name, own):
    """Does the place belong to this name itself, and not to its class or namespace?  own is its spelling in a namespace."""
    if not has_scope(name):
        return True
    parts, kind = scopes(name)
    return parts is None or len(parts) == (1 if own is None else 2) or own is not None and kind in "012"


def is_open(x):
    """Does the record belong to the last part of the table?"""
    return x.kind != "section" and not x.defined and not x.name.startswith("??_C")


def places(table):
    """[(position in the table, place, spelling, place in the namespace, spelling there)] for the names behind the last
    definition, in table order.  The last two are None for names that do not belong to a namespace."""
    start = max((i for i, x in enumerate(table) if x.defined), default=-1) + 1
    spaces, rows = namespaces(x.name for x in table[start:]), []
    for i in range(start, len(table)):
        x = table[i]
        if is_open(x) and x.name:
            text, own = spelling(x.name, x.imported), inner(x.name, spaces)
            rows.append((i, place(text), text, None if own is None else place(own, INNER), own))
    return rows


def moved_up(table, rows):
    """The positions of variables that stand in front of their constructor record because it comes before their own place"""
    where = {r[0]: r[1] for r in rows}
    ids = {x.id: i for i, x in enumerate(table)}
    out = set()
    for i, b in where.items():
        x = table[i]
        if x.kind == "data" and x.bits & name_table.STARTS and ids.get(x.other) == i - 1 and where.get(i - 1, -1) > b:
            out.add(i - 1)
    return out


def new_name(text, number):
    """A record for a name that an object refers to, as far as its decoration shows it"""
    kind, storage, bits = "function", "declared", 0
    if text.startswith("??_C"):
        raise ValueError("%s: a string literal has no place that follows from its name" % text)
    if is_table(text):
        if not re.match(r"\?\?_.[^@]*.*@@[\w@]*$", text):
            raise ValueError("%s is not a decorated name that this tool can read" % text)
        kind, storage, bits = "data", "external", name_table.SHARED
    elif text.startswith("?"):
        parts, code = scopes(text)
        if parts is None:                               # it belongs to a function
            code = "4" if re.search(r"@4[^@]*A$|@4.*@@?[A-D]$", text) else "Y"
        if code == "4":
            kind, storage, bits = "data", "static", name_table.SHARED
        elif code.isdigit():
            kind = "data"
    x = name_table.Name(kind, text, number)
    x.storage, x.bits, x.imported, x.kept = storage, bits, text.startswith("__imp_"), True
    return x


def new_number(table, behind):
    """The record number of a new name: next to the number behind and those that were added there before, or the last one"""
    if behind is None:
        return max((x.id for x in table), default=0) + 1
    return max((x.id for x in table if behind <= x.id < behind + 1), default=behind) + STEP


def next_row(table, rows, at, where, number):
    """The position of the first name behind a new one with this place and record number, or None.  at is 1 for the place and 3
    for the place in a namespace.  Names with the same spelling are the members of one class or namespace."""
    lowest = {}
    for r in rows:
        lowest[r[at + 1]] = min(lowest.get(r[at + 1], number), table[r[0]].id)
    return next((r[0] for r in rows if r[at] is not None and (
        r[at] > where or r[at] == where and lowest[r[at + 1]] < number)), None)


def insert(table, text, behind=None):
    """Adds a name that the object does not have, at its place.  Returns the position.  behind is the record number of another
    name: the new one is declared behind it, and behind those that were added there before.  Without it, the new name is
    declared last.  This only decides between names with the same place.  A function of a class that is already there goes
    behind the other functions of this class, because the name does not show where the class declares it."""
    if any(x.name == text for x in table):
        raise ValueError("the object already has %s" % text)
    x = new_name(text, new_number(table, behind))
    rows, outer = places(table), spelling(text)
    skip, where = moved_up(table, rows), place(outer)
    rows = [r for r in rows if r[0] not in skip and table[r[0]].kind != "constant"]
    same = [r for r in rows if r[2] == outer]
    if same:
        own = inner(text, namespaces([table[r[0]].name for r in rows] + [text]))
        group = [r for r in same if own is not None and r[4] == own]
        at = group[-1][0] + 1 if group else None if own is None else next_row(table, same, 3, place(own, INNER), x.id)
        at = same[-1][0] + 1 if at is None else at
    else:
        at = next_row(table, rows, 1, where, x.id)
        at = len(table) if at is None else at
    if at - 1 in skip:                                  # a variable stays directly in front of its constructor record
        at -= 1
    table.insert(at, x)
    return at


def define(table, text, behind=None):
    """Adds an inline function that nothing calls.  Returns the position.  The functions stand in the order of their code in the
    source.  So if behind is the record number of a function of this object, the new one follows it and those that were added
    there before.  Otherwise it goes behind all functions of the object."""
    x = new_name(text, new_number(table, behind))
    if x.kind != "function" or x.imported:
        raise ValueError("%s is not a function that an object can define" % text)
    x.storage, x.bits, x.flags, x.defined, x.kept = "external", name_table.SHARED, name_table.INLINE, True, False
    own = [i for i, y in enumerate(table) if y.defined]
    there = [i for i in own if behind is not None and behind <= table[i].id < x.id]
    at = (there or own or [-1])[-1] + 1
    table.insert(at, x)
    return at


def follows(name):
    """Was this object compiled without a precompiled header?"""
    if not KINDS:
        KINDS.update((build.object_name(source).lower() + ".obj", kind) for _, kind, source in build.load_units())
    return KINDS.get(name.lower()) != "game"


def same_place(table, rows):
    """(neighbours with the same place, [the first ones of those with the lower record number in front])"""
    count, wrong, last = 0, [], {}
    for r in rows:
        i, b, text, c, own = r
        if not alone(table[i].name, own) or table[i].name in TWICE:
            continue
        key = b if own is None else (text, c)
        if key in last:
            count += 1
            if table[last[key][0]].id < table[i].id:
                wrong.append(last[key])
        last[key] = r
    return count, wrong


def test(table):
    """(names, names in namespaces, [names that stand in front of one with a lower place], [the same inside a namespace],
    neighbours with the same place, [the first ones of those in the wrong order])"""
    rows = places(table)
    skip = moved_up(table, rows)
    rows = [r for r in rows if r[0] not in skip and table[r[0]].kind != "constant"]
    own = [r for r in rows if r[3] is not None]
    return (len(rows), len(own), [a for a, b in zip(rows, rows[1:]) if a[1] > b[1]],
            [a for a, b in zip(own, own[1:]) if a[2] == b[2] and a[3] > b[3]], *same_place(table, rows))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("names", nargs="*", help="print the places of these names, for example _fopen")
    p.add_argument("--build", type=Path, help="the folder of a finished build (default: the archived tables)")
    p.add_argument("--object", metavar="NAME", help="print the places in this object")
    a = p.parse_args()
    if a.names:
        for name in a.names:
            try:
                text = spelling(name)
            except ValueError as e:
                raise SystemExit(str(e)) from None
            own = inner(name, namespaces(a.names))
            print("%5d %5s  %-40s %s%s" % (place(text), "" if own is None else place(own, INNER), name,
                                           text if text != name else "", "" if own is None else ", " + own))
        return 0
    objects = name_table.Build(a.build, "") if a.build else name_table.Archive(repo.need("ml5_data") / "names" / "tables.zip")
    names = sorted(objects.paths if a.build else objects.names)
    if not names:
        raise SystemExit("no objects in %s" % repo.show(a.build / "obj"))
    if a.object:
        names = [x for x in names if a.object.lower() in x]
        if not names:
            raise SystemExit("no object contains %s in its name" % a.object)
    tested = total = inside = bad = bad_inside = others = pairs = bad_pairs = 0
    for name in names:
        table = objects.read(name)
        if table is None or not follows(name):
            others += 1
            if a.object:
                print("\n%s: %s" % (name, "no table of names" if table is None else "it uses a precompiled header"))
            continue
        count, members, wrong, wrong_inside, same, wrong_same = test(table)
        tested, total, inside = tested + 1, total + count, inside + members
        bad, bad_inside = bad + len(wrong), bad_inside + len(wrong_inside)
        pairs, bad_pairs = pairs + same, bad_pairs + len(wrong_same)
        if a.object:
            print("\n%s: %d names behind the definitions, %d in front of one with a lower place" % (
                name, count, len(wrong) + len(wrong_inside)))
            print("%8s %5s %5s  %s" % ("position", "place", "inner", "name"))
            for i, b, text, c, own in places(table):
                print("%8d %5d %5s  %s%s" % (i, b, "" if c is None else c, table[i].name,
                                             "" if text == table[i].name else "   (%s)" % text[:60]))
        else:
            for r in (wrong + wrong_inside)[:3]:
                print("%s: in front of a name with a lower place: %s" % (name, table[r[0]].name))
            for r in wrong_same[:3]:
                print("%s: in front of a name with the same place that is declared later: %s" % (name, table[r[0]].name))
    print("\nobjects without a precompiled header: %d with %d names, %d of them in front of one with a lower place" % (
        tested, total, bad))
    print("names in a namespace: %d, %d of them in front of one with a lower place there" % (inside, bad_inside))
    print("neighbours with the same place: %d pairs, %d of them with the earlier declaration in front" % (pairs, bad_pairs))
    print("other objects: %d" % others)
    return 1 if bad or bad_inside or bad_pairs else 0


if __name__ == "__main__":
    repo.run(main)
