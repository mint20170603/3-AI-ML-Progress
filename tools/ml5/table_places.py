"""Computes from the load order where the constant tables stand, and compares this with a build and with the original.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/ml5/table_places.py                       the archived build, and the original
    python -I -B -X utf8 tools/ml5/table_places.py --build work/build    a finished build, and the original
options:
    --list       print every table with its address in both files

The tables are the constant arrays and constants of the source, such as those of libjpeg, zlib and Vorbis.  Those of the objects
that were compiled with /GL stand in one area of .rdata.  Not among them are texts, type data, floating point constants and the
like: the listings mark them as COMDAT, because several objects can define the same one, and they have other places.

The rule
  1. The tables follow each other in the reverse order of the objects: the library member that was loaded last comes first, and
     the first object of the link line comes last.  Inside an object, they have the order of its listing.
  2. A table of 64 bytes or more starts at a multiple of 8, a smaller one at a multiple of 4.
  3. If a table ends exactly 4 bytes behind a multiple of 8 and a large one comes next, a small one that repairs this moves in
     between: the next one in the order of point 1 with 4, 12, 20 ... bytes, rounded up to a multiple of 4.  So a small table
     can stand far away from the others of its object.
  Code that needs the constant 1.0 takes it from the first table of this area that begins with it: aanscalefactor of jddctmgr
  or of jcdctmgr, whichever was loaded later.

What the tool does
  The listings show the tables of an object with their contents, but not which of them are constant.  The build tells this: the
  tool follows the rule through the file and leaves out what does not stand there.  Then it computes all addresses again, without
  looking at the file, and compares the bytes.  A table that was left out must not stand anywhere else in .rdata.
  For the original, it takes the same tables, but the load order that follows from the places of the paired functions (table 439).
  If a member with tables has no paired function, the tool tries every place in the load order and prints which ones fit.
  Of a pointer in a table, it only checks that it leads into the image.  jdhuff has the same tables as jdphuff, and jcdctmgr the
  same as jddctmgr.  So the tool does not see it if only these two change places.
"""
import argparse
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "build"), str(HERE.parent / "verify"), str(HERE)]
import build as builder  # noqa: E402
import link_log  # noqa: E402
import load_order  # noqa: E402
import repo  # noqa: E402
from pe import PE  # noqa: E402

SEGMENT = re.compile(r"(\S+)\s+(SEGMENT|ENDS)\b")
DATA = re.compile(r"(\S*)[ \t]+(DB|DW|DD|DQ)[ \t]+(.*)$")
GAP = re.compile(r"\s+ORG \$\+(\d+)")
COMDAT = re.compile(r";\s+COMDAT (\S+)")
VALUE = re.compile(r"(-?)(?:([0-9a-fA-F]+)[Hr]|([0-9]+))$")
WIDTH = {"DB": 1, "DW": 2, "DD": 4, "DQ": 8}
LARGE = 64


class Table:
    """A table of a listing.  data: its bytes, with None for each byte of a pointer"""

    def __init__(self, owner, name):
        self.owner, self.name, self.data, self.filled = owner, name, [], True

    def repairs(self):
        """Does the next table start at a multiple of 8 if this one starts 4 bytes behind one?"""
        return len(self.data) < LARGE and (len(self.data) + 3 & ~3) % 8 == 4

    def fits(self, image, at):
        there = image.read(at, len(self.data))
        if there is None or len(there) != len(self.data) or any(x is not None and x != y for x, y in zip(self.data, there)):
            return False
        return all(image.section_of_va(int.from_bytes(there[i:i + 4], "little")) for i in range(0, len(there), 4)
                   if self.data[i] is None)


def values(kind, text):
    """The bytes of one line, or None if the file has no contents for this memory"""
    if "DUP" in text and "'" not in text:
        return None
    out, width = [], WIDTH[kind]
    for part in re.findall(r"'(?:[^']|'')*'|;.*|[^,;]+", text):
        part = part.strip()
        if part.startswith(";"):
            break
        m = VALUE.match(part)
        if part.startswith("'"):
            out += part[1:-1].replace("''", "'").encode("latin-1")
        elif m:
            number = int(m[2], 16) if m[2] else int(m[3])
            out += ((-number if m[1] else number) & (1 << 8 * width) - 1).to_bytes(width, "little")
        elif part:
            out += [None] * width
    return out


def tables(owner, text):
    """The tables of a listing.  They follow the segments CONST and _DATA, and the last one of these is often not closed."""
    found, table, rest, code = [], None, 0, False
    shared = set(COMDAT.findall(text))
    for line in text.splitlines():
        m = SEGMENT.match(line)
        if m:
            code, table = m[2] == "SEGMENT" and m[1] not in ("CONST", "_DATA"), None
        if m or code or line.startswith(";"):
            continue
        m, gap = DATA.match(line), GAP.match(line)
        if m and (m[1] or table):
            if m[1]:
                table, rest = Table(owner, m[1]), 0
                if m[1] not in shared:
                    found.append(table)
            more = values(m[2], m[3])
            table.data += [0] * rest + (more or [])
            table.filled &= more is not None
            rest = 0
        elif gap and table:                             # zeros at the end of the table, or only the distance to the next one
            rest = int(gap[1])
            if rest >= 8:
                table.data, rest = table.data + [0] * rest, 0
        elif line.strip():
            table = None
    return [t for t in found if t.filled and any(x is None or x for x in t.data)]


def follow(line, image, at, constant=None):
    """Follows the rule from the address at.  line: all tables in the order of point 1.  constant: the ones that count, or None to
    find them: then a table that does not stand where it should is left out.  Returns [(address, Table, does it stand there)]"""
    if constant is not None:
        line = [t for t in line if t in constant]
    rows, used = [], set()

    def put(t, place):
        good = t.fits(image, place)
        if good or constant is not None:
            rows.append((place, t, good))
            used.add(t)
        return good or constant is not None

    for i, t in enumerate(line):
        if t in used:
            continue
        place = at
        if len(t.data) >= LARGE and at % 8 == 4:
            for x in line[i + 1:]:                      # the first small one that can stand there, and that is constant
                if x not in used and x.repairs() and put(x, at):
                    place = at + len(x.data)
                    break
        place = place + 7 & ~7 if len(t.data) >= LARGE else place + 3 & ~3
        if put(t, place):
            at = place + len(t.data)
        elif rows:                                      # if a small one was put there, it counts
            at = rows[-1][0] + len(rows[-1][1].data)
    return rows


def constants_of(image):
    """The bytes of .rdata, and their address"""
    section = next(s for s in image.sections if s.name == ".rdata")
    return image.data[section.raw_off:section.raw_off + section.raw_size], image.image_base + section.vaddr


def first_place(line, image):
    """The address of the first large table without pointers"""
    data, base = constants_of(image)
    t = next(t for t in line if len(t.data) >= 1024 and None not in t.data)
    if data.count(bytes(t.data)) != 1:
        raise SystemExit("the first table, %s of %s, does not stand once in the file" % (t.name, t.owner))
    return base + data.index(bytes(t.data))


def elsewhere(line, constant, image):
    """Tables that were left out, but stand in .rdata nevertheless.  Short ones and those with pointers cannot be searched."""
    data, base = constants_of(image)
    known = {bytes(t.data) for t in constant if None not in t.data}
    left = [(bytes(t.data), t) for t in line if t not in constant and len(t.data) >= 16 and None not in t.data]
    return [(base + data.index(x), t, False) for x, t in left if x in data and x not in known]


def place_of(there, best):
    """A readable name for places in the load order that fit equally well"""
    low, high = best[0], best[-1]
    if high - low + 1 != len(best):
        return "at %d different places" % len(best)
    return " and ".join(["behind " + there[low - 1]] * (low > 0) + ["before " + x for x in there[high:high + 1]]) or "anywhere"


def show(title, rows):
    """Returns how many tables do not stand at the computed address."""
    bad = [r for r in rows if not r[2]]
    first, last = min(at for at, _, _ in rows), max(at + len(t.data) for at, t, _ in rows)
    print("%-9s %d tables of %d objects, %06X to %06X.  %d stand at the computed address, %d do not" % (
        title, len(rows), len({t.owner for _, t, _ in rows}), first, last, len(rows) - len(bad), len(bad)))
    for at, t, _ in bad[:20]:
        print("  %06X %6d  %-36s %s" % (at, len(t.data), t.owner, t.name[:60]))
    return len(bad)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--build", type=Path, metavar="BUILD", help="the folder of a finished build")
    p.add_argument("--list", action="store_true", help="print every table with its address in both files")
    a = p.parse_args()
    if a.build:
        product, log = a.build / "final" / repo.path("product_exe").name, a.build / "link.log"
        listings = {x.stem.lower(): x.read_text("latin-1") for x in (a.build / "cod").glob("*.cod")}
    else:
        product, log = repo.need("product_exe"), repo.need("ml5_data") / "link"
        with zipfile.ZipFile(repo.need("base_listings")) as z:
            listings = {Path(x).stem.lower(): z.read(x).decode("latin-1") for x in z.namelist()}
    print("build: %s" % repo.show(product))
    loads, _, wrong = link_log.load(log)
    if wrong:
        raise SystemExit("not a complete log: %s" % "; ".join(wrong))
    members = [r[3].removesuffix(".obj") for r in loads["loads"] if r[2].lower().removesuffix(".lib") == builder.LIBRARY]
    objects = [x.removesuffix(".obj") for x in load_order.link_line()]
    missing = [x for x in members + objects if x.lower() not in listings]
    if missing or not members:
        raise SystemExit("no listing for %d of %d objects, such as %s" % (len(missing), len(members + objects), missing[:1]))
    contents = {x: tables(x, listings[x.lower()]) for x in members + objects}

    def line(names):
        return [t for x in reversed(objects + names) for t in contents[x]]

    build, original = PE(str(product)), PE(str(repo.need("original_exe")))
    start = first_place(line(members), build)
    constant = {t for _, t, _ in follow(line(members), build, start)}
    rows, left = follow(line(members), build, start, constant), elsewhere(line(members), constant, build)
    bad = show("build", rows) + (show("elsewhere", left) if left else 0)

    known = load_order.Original()
    places = {x: known.item(builder.LIBRARY, x + ".obj", "")[2] for x in members}
    there = sorted((x for x in members if places[x] is not None), key=places.get)
    start = first_place(line(there), original)
    for x in members:
        if places[x] is None and any(t in constant for t in contents[x]):
            tries = [sum(r[2] for r in follow(line(there[:i] + [x] + there[i:]), original, start, constant))
                     for i in range(len(there) + 1)]
            best = [i for i, n in enumerate(tries) if n == max(tries)]
            print("%s has no paired function.  In the original, its tables fit if it was loaded %s" % (x, place_of(there, best)))
            there.insert(best[0], x)
    result = follow(line(there), original, start, constant)
    bad += show("original", result)
    if a.list:
        at_original = {t: at for at, t, _ in result}
        print("\n%-8s %-8s %6s  %-36s %s" % ("build", "original", "bytes", "object", "table"))
        for at, t, _ in rows:
            print("%06X   %06X   %6d  %-36s %s" % (at, at_original[t], len(t.data), t.owner, t.name[:60]))
    return 1 if bad else 0


if __name__ == "__main__":
    repo.run(main)
