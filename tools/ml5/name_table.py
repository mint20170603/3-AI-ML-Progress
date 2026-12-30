"""Reads the table of names in an object that was compiled for link-time code generation (/GL).

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/ml5/name_table.py work/build/obj/LawnApp.obj             how many records of each kind it has
    python -I -B -X utf8 tools/ml5/name_table.py work/build/obj/LawnApp.obj Music       the records whose name contains Music

Such an object has no usual symbol table.  Its section .cil$gl lists every section, constant, variable and function that the
source file mentions, also the unused ones of the headers.  Every record begins with a byte for its kind:

    11 first record    12 source file        18 state of a warning     0b name of a type
    09 section         08 constant, for example a string literal       01, 02 variable
    0e function that is defined here         04 function that is only declared here       10 second name of a function

The section .cil$fg has the compiler options.  This module reads both and stops at anything that it does not know.
name_numbers.py uses it to find the numbers that the names get in the link.

names/tables.zip in the folder ml5_data of config.json has the same tables for all objects of the archived build, one text file
for each object, and library.tsv, the list of the framework library: which member defines which name.
"""
import csv
import io
import struct
import sys
import zipfile
import zlib
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent)]
import repo  # noqa: E402

SHARED = 0x20                   # more than one object can define this name: inline functions, class tables, templates
USED = 0x40                     # a variable: it stays even if no other name refers to it
USES = 0x80                     # the record of a variable lists the names that its value refers to
IN_SECTION = 0x200              # the record names a section
LARGEST = 0x20000               # of several definitions, the linker takes the largest one
STARTS = 0x400000               # calls the constructor of a variable at the start of the program
NEEDED = 0x20                   # flags of a function: it is used even if no other name refers to it
INLINE = 0x880                  # flags of a function: other objects can define it as well
STORAGE = {"data": {1: "external", 2: "declared", 3: "common", 4: "static", 6: "external", 7: "external", 8: "declared",
                    9: "common"},
           "function": {3: "static", 4: "declared", 5: "external", 7: "external", 9: "external", 10: "declared"}}
IMPORTED = {"data": 8, "function": 10}
OPTIONS = ("debug", "checks", "separate")
COLUMNS = ("kind", "storage", "marks", "bits", "size", "flags", "id", "other", "uses", "name")
MARKS = (("d", "defined"), ("2", "second"), ("i", "imported"))
LIST, MEMBERS = "library.tsv", ("symbol", "member")


class Unknown(ValueError):
    pass


class Name:
    """One record.  kind is "section", "constant", "data" or "function"."""
    __slots__ = ("kind", "name", "id", "storage", "bits", "size", "flags", "uses", "other", "defined", "second", "imported",
                 "kept")

    def __init__(self, kind, name, number):
        self.kind, self.name, self.id = kind, name, number          # other records of the object use this number
        self.storage, self.bits, self.size, self.flags = "", 0, 0, 0
        self.uses = ()          # the names that it refers to
        self.other = None       # the function of a second name, or the variable that a STARTS record belongs to
        self.defined = False    # a function with its code
        self.second = False     # a second name of a function
        self.imported = False   # declared with __declspec(dllimport)
        self.kept = False       # only for an assumption: the object uses it


class Table(list):
    """The names of an object in the order of its table, and the options that change the numbers"""

    def __init__(self, options=()):
        super().__init__()
        self.debug = b"-Zi" in options                  # with debug information
        self.checks = b"-GS" in options                 # with security checks
        self.separate = b"-Gy" in options               # every function in a section of its own


class Reader:
    def __init__(self, data):
        self.data, self.at = data, 0

    def take(self, count):
        self.at += count
        if self.at > len(self.data):
            raise Unknown
        return self.data[self.at - count:self.at]

    def byte(self):
        return self.take(1)[0]

    def packed(self):
        """15 bits in two bytes.  The top bit says that two more bytes with the higher bits follow."""
        value = int.from_bytes(self.take(2), "little")
        return value & 0x7FFF | int.from_bytes(self.take(2), "little") << 15 if value & 0x8000 else value

    def number(self, width):
        """One byte with a sign, or the byte 80 and the value in <width> bytes"""
        value = self.byte()
        if value == 0x80:
            return int.from_bytes(self.take(width), "little")
        return value - 256 if value > 0x80 else value

    def text(self):
        end = self.data.find(b"\0", self.at)
        if end < 0:
            raise Unknown
        return self.take(end + 1 - self.at)[:-1].decode("latin-1")

    def uses(self):
        """The names that a function or a value refers to"""
        out = []
        for _ in range(self.number(4)):
            out.append(self.packed())
            self.number(2)
        return tuple(out)


def sections(data):
    """{name: bytes} for the sections of an object"""
    start = 32 if data[:4] == b"\0\0\xff\xff" else 0    # an object for link-time code generation has a header in front
    machine, count, optional = struct.unpack_from("<HH12xH", data, start)
    if not start and machine != 0x14C:
        raise struct.error
    out = {}
    for at in range(start + 20 + optional, start + 20 + optional + 40 * count, 40):
        name, size, place = struct.unpack_from("<8s8xII", data, at)
        if size and place and place + start + size > len(data):
            raise struct.error
        out.setdefault(name.rstrip(b"\0"), data[place + start:place + start + size])
    return out


def decorated(kind, name, bits):
    """The name as the linker knows it"""
    if name.startswith("?") or not name:
        return name
    if kind == "function":
        call = bits & 28
        if call in (4, 20):                             # __fastcall
            return "@" + name
        if call in (8, 12, 24) or bits & 0x100000:
            return name
    return "_" + name


def variable(r):
    r.byte()
    number, _, name = r.packed(), r.byte(), r.text()
    head, size, bits = r.take(5), r.number(4), r.packed()
    if bits & IN_SECTION:
        r.packed()
    r.number(4)
    return number, name, head[4] & 15, size, bits


def function(r):
    number, _, name = r.packed(), r.byte(), r.text()
    return number, name, r.take(4)[2] & 15, r.packed()


def named(kind, number, name, storage, bits):
    x = Name(kind, decorated(kind, name, bits), number)
    if storage not in STORAGE[kind]:
        raise Unknown
    x.storage, x.bits = STORAGE[kind][storage], bits
    if storage == IMPORTED[kind]:
        x.imported, x.name = True, "__imp_" + x.name
    return x


def record(r, tag):
    """The next record as a Name, or None if it is of a kind without a number"""
    if tag == 0x11:
        r.take(24)
    elif tag == 0x18:
        r.number(2), r.byte(), r.number(2)
    elif tag == 0x12:
        r.packed(), r.text()
        r.take(r.byte() + 1)
    elif tag == 0x0B:
        r.byte(), r.packed(), r.text(), r.byte(), r.number(4)
    elif tag == 0x09:
        x = Name("section", None, r.packed())
        x.name, x.storage = r.text(), r.byte()          # the kind of the section
        r.text()
        x.bits = int.from_bytes(r.take(4), "little")
        return x
    elif tag == 0x08:
        r.byte()
        number, name = r.packed(), r.text()
        r.number(4), r.take(4)
        r.take(r.byte())
        return Name("constant", decorated("constant", name, 0), number)
    elif tag in (0x01, 0x02):
        number, name, storage, size, bits = variable(r)
        x = named("data", number, name, storage, bits)
        x.size = size
        if bits & STARTS:
            x.other = r.packed()
        if tag == 0x02:
            r.number(4)                                 # the size of one element
        if bits & USES:
            x.uses = r.uses()
        return x
    elif tag == 0x0E:
        number, name, storage, bits = function(r)
        x = named("function", number, name, storage, bits)
        if bits & IN_SECTION:
            r.packed()
        r.number(4), r.number(4), r.number(4), r.number(2)
        x.flags = r.packed() & ~4
        r.byte()
        x.defined, x.uses = True, r.uses()
        return x
    elif tag in (0x04, 0x10):
        number, name, storage, bits = function(r)
        x = named("function", number, name, storage, bits)
        r.number(4)
        if tag == 0x10:
            x.second, x.other = True, r.packed()
        return x
    else:
        raise Unknown
    return None


def read(path):
    """The names of an object, or None if it was compiled without /GL"""
    path = Path(path)
    data = path.read_bytes()
    try:
        found = sections(data)
    except struct.error:
        raise SystemExit("%s is not a complete object file" % repo.show(path)) from None
    if not {b".cil$gl", b".cil$fg"} <= found.keys():
        return None
    names, options = found[b".cil$gl"], found[b".cil$fg"]
    table = Table(options[4:].split(b"\0")[:int.from_bytes(options[:4], "little")])
    r = Reader(names)
    end = int.from_bytes(names[21:25], "little")        # after it, there are only a few bytes about the file as a whole
    while r.at < end:
        start = r.at
        try:
            tag = r.byte()
            if (tag == 0x11) != (start == 0):
                raise Unknown
            x = record(r, tag)
        except Unknown:
            raise SystemExit("%s: unknown record at byte %d of .cil$gl: %s" % (
                repo.show(path), start, names[start:start + 24].hex(" "))) from None
        if x is not None:
            table.append(x)
    if r.at != end:
        raise SystemExit("%s: the table of names does not end where it should" % repo.show(path))
    return table


# ---------------------------------------------------------------------------------------------------------
# Libraries.  Every library begins with a list of the names that its members define.
def symbols(path):
    """{name: place of the member that defines it}"""
    data = path.read_bytes()
    try:
        if data[:8] != b"!<arch>\n" or data[8:24].rstrip() != b"/":
            raise ValueError
        size, count = int(data[56:66]), int.from_bytes(data[68:72], "big")
        places = struct.unpack_from(">%dI" % count, data, 72)
        names = data[72 + 4 * count:68 + size].split(b"\0")[:count]
        if len(names) != count:
            raise ValueError
    except (struct.error, ValueError):
        raise SystemExit("%s is not a complete library" % repo.show(path)) from None
    out = {}
    for name, place in zip(names, places):
        out.setdefault(name.decode("latin-1"), place)
    return out


def member_name(path, place):
    """The file name of the member at this place"""
    data = path.read_bytes()
    name = data[place:place + 16].rstrip()
    if name[:1] == b"/":                                # the place of a long name in the member //
        at = 8
        while data[at:at + 16].rstrip() != b"//":
            size = int(data[at + 48:at + 58])
            at += 60 + size + size % 2
        at += 60 + int(name[1:])
        name = data[at:data.index(b"\0", at)]
    return name.rstrip(b"/").decode("latin-1").replace("\\", "/").rpartition("/")[2]


# ---------------------------------------------------------------------------------------------------------
# All objects of a build.  Both classes have the same functions.
class Build:
    def __init__(self, folder, library):
        self.paths = {p.name.lower(): p for p in (folder / "obj").glob("*.obj")}
        self.library_file, self.folder = folder / library, folder

    def __contains__(self, name):
        return name.lower() in self.paths

    def read(self, name):
        return read(self.paths[name.lower()])

    def library(self):
        """{name: member of the framework library that defines it}"""
        if not self.library_file.is_file():
            raise SystemExit("missing: %s" % repo.show(self.library_file))
        places = symbols(self.library_file)
        names = {place: member_name(self.library_file, place) for place in set(places.values())}
        return {symbol: names[place] for symbol, place in places.items()}

    def save(self, path):
        """Writes the archive.  The same tables always give the same bytes."""
        with zipfile.ZipFile(path, "w") as z:
            def add(name, rows):
                text = io.StringIO(newline="")
                csv.writer(text, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, quotechar=None).writerows(rows)
                info = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, text.getvalue().encode("latin-1"), compresslevel=9)
            for name, p in sorted(self.paths.items()):
                table = read(p)
                if table is not None:
                    rows = [[x if getattr(table, x) else "" for x in OPTIONS], COLUMNS]
                    for x in table:
                        marks = "".join(m for m, field in MARKS if getattr(x, field))
                        rows.append((x.kind, x.storage, marks, "%x" % x.bits, x.size, "%x" % x.flags, x.id,
                                     "" if x.other is None else x.other, " ".join(map(str, x.uses)), x.name))
                    add(p.stem + ".tsv", rows)
            add(LIST, [MEMBERS, *sorted(self.library().items())])


class Archive:
    def __init__(self, path):
        self.path = path
        try:
            self.zip = zipfile.ZipFile(path)
        except zipfile.BadZipFile:
            raise SystemExit("%s is not a complete zip file" % repo.show(path)) from None
        self.names = {x.removesuffix(".tsv").lower() + ".obj": x for x in self.zip.namelist() if x != LIST}

    def __contains__(self, name):
        return name.lower() in self.names

    def rows(self, name):
        text = io.StringIO(self.zip.read(name).decode("latin-1"), newline="")
        return list(csv.reader(text, delimiter="\t", quoting=csv.QUOTE_NONE))

    def damaged(self, name):
        raise SystemExit("%s: %s is damaged" % (repo.show(self.path), name)) from None

    def read(self, name):
        name, table = self.names[name.lower()], Table()
        try:
            options, columns, *rows = self.rows(name)
            if tuple(columns) != COLUMNS or len(options) != len(OPTIONS):
                raise ValueError
            for field, value in zip(OPTIONS, options):
                setattr(table, field, bool(value))
            for kind, storage, marks, bits, size, flags, number, other, uses, text in rows:
                x = Name(kind, text, int(number))
                x.storage = int(storage) if kind == "section" else storage
                x.bits, x.size, x.flags = int(bits, 16), int(size), int(flags, 16)
                x.other, x.uses = int(other) if other else None, tuple(map(int, uses.split()))
                for m, field in MARKS:
                    setattr(x, field, m in marks)
                table.append(x)
        except (ValueError, zipfile.BadZipFile, zlib.error):
            self.damaged(name)
        return table

    def library(self):
        try:
            columns, *rows = self.rows(LIST)
            if tuple(columns) != MEMBERS:
                raise ValueError
            return {symbol: member for symbol, member in rows}
        except (KeyError, ValueError, zipfile.BadZipFile, zlib.error):
            self.damaged(LIST)


def main():
    args = repo.arguments(__doc__, 1)
    table = read(args[0])
    if table is None:
        raise SystemExit("%s was compiled without /GL, so it has no table of names" % repo.show(args[0]))
    if len(args) > 1:
        for i, x in enumerate(table):
            if args[1].lower() in x.name.lower():
                more = x.imported and "imported", x.second and "second name", x.bits & SHARED and "shared"
                print("%6d  %-28s %s" % (i, " ".join(filter(None, (x.kind, str(x.storage), *more))), x.name))
        return 0
    print("%s: %d names" % (repo.show(args[0]), len(table)))
    for (kind, storage), n in sorted(Counter((x.kind, "" if x.kind == "section" else x.storage) for x in table).items()):
        print("%7d  %s %s" % (n, kind, storage))
    return 0


if __name__ == "__main__":
    repo.run(main)
