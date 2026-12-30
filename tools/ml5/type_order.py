"""Compares the order of the type data of the classes with the original.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/ml5/type_order.py [<executable>] [--max N]

The default is the archived regular build.  Give work/build/final/PlantsVsZombies.exe to look at your own build.
--max limits the number of records that are printed for each place (default 12).

For every class with virtual functions, the compiler writes a type descriptor (R0) to .data, and to .rdata its table of
functions (7) with the records R1 to R4 about its base classes.  Many objects have the same ones, and the file has each of them
once.  So a record that stands between other records in the original was probably written there because another object had it.
This works even if no code of this object is left that uses the class.  The place does not name the object: compare the
neighbours on both sides.
"""
import argparse
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "build"), str(HERE.parent / "verify"), str(HERE)]
import name_order  # noqa: E402
import repo  # noqa: E402
import sequence  # noqa: E402
from pe import PE  # noqa: E402

DESCRIPTOR = b".?A"
R0, OTHERS = "type descriptors in .data", "other records in .rdata"


def class_name(text):
    """Sexy::DescParser for the text VDescParser@Sexy@@ of a type descriptor"""
    try:
        return "::".join(reversed(name_order.Decorated(text[1:]).qualified()))
    except (IndexError, ValueError, name_order.Local):
        return text


class Records:
    """The type data of one executable: {R0: [(address, record)], OTHERS: the same}, in the order of the addresses"""

    def __init__(self, path):
        self.image = PE(str(path))
        self.r0, self.others, locators = {}, {}, {}
        section, words = self.section(".data")
        data, at = self.image.data[section.raw_off:section.raw_off + section.raw_size], -1
        while (at := data.find(DESCRIPTOR, at + 1)) >= 0:
            name = data[at + len(DESCRIPTOR):data.index(b"\0", at)].decode("latin-1")
            self.r0[self.image.image_base + section.vaddr + at - 8] = class_name(name)
        section, words = self.section(".rdata")
        start = self.image.image_base + section.vaddr
        for i in range(len(words) - 4):                 # R4: 0, offset, offset, R0, R3
            zero, offset, _, r0, r3 = words[i:i + 5]
            if not zero and offset < 0x10000 and r0 in self.r0 and self.is_hierarchy(r3):
                locators[start + 4 * i] = r0, offset
                self.others[start + 4 * i] = "R4 %s%s" % (self.r0[r0], " +%d" % offset if offset else "")
                self.hierarchy(r3, self.r0[r0])
        for i, x in enumerate(words):                   # the function table stands behind a pointer to R4
            if x in locators and start + 4 * i not in self.others:
                self.others[start + 4 * i + 4] = self.others[x].replace("R4", "7 ", 1)

    def section(self, name):
        s = next(s for s in self.image.sections if s.name == name)
        return s, struct.unpack_from("<%dI" % (s.raw_size // 4), self.image.data, s.raw_off)

    def is_hierarchy(self, r3):
        """R3: 0, attributes, number of classes, R2.  R2: addresses of R1.  R1: R0, ..."""
        u32 = self.image.u32
        return u32(r3) == 0 and u32(r3 + 12) and u32(u32(r3 + 12)) and u32(u32(u32(r3 + 12))) in self.r0

    def hierarchy(self, r3, name):
        u32 = self.image.u32
        if r3 in self.others:
            return
        r2 = u32(r3 + 12)
        self.others[r3], self.others[r2] = "R3 " + name, "R2 " + name
        for k in range(u32(r3 + 8)):
            r1 = u32(r2 + 4 * k)
            base, where = self.r0[u32(r1)], [struct.unpack("<i", self.image.read(r1 + 8 + 4 * j, 4))[0] for j in range(3)]
            self.others[r1] = "R1 %s%s" % (base, "" if where == [0, -1, 0] else " " + ",".join(map(str, where)))
            if self.is_hierarchy(u32(r1 + 24)):         # the base class has records of its own
                self.hierarchy(u32(r1 + 24), base)

    def rows(self):
        return {R0: sorted((va, "R0 " + name) for va, name in self.r0.items()), OTHERS: sorted(self.others.items())}


def compare(title, build, original, most):
    names, others = [[x for x, _ in sequence.numbered(n for _, n in side)] for side in (build, original)]
    if len(set(names)) < len(names) or len(set(others)) < len(others):
        names, others = [["%s (%d)" % x for x in sequence.numbered(n for _, n in side)] for side in (build, original)]
    where = [dict(zip(n, (va for va, _ in side))) for n, side in ((names, build), (others, original))]
    print("\n%s: %d in the build, %d in the original.  %d of the common ones would have to move." % (
        title, len(names), len(others), sequence.moves(names, others)))
    for text, one, two in (("build", names, where[1]), ("original", others, where[0])):
        only = [x for x in one if x not in two]
        if only:
            print("only in the %s: %s" % (text, ", ".join(only)))
    both = [[x for x in one if x in two] for one, two in ((names, where[1]), (others, where[0]))]
    place = {x: i for i, x in enumerate(both[0])}
    for i, _, j, there in sequence.differences(*both):
        if not there:
            continue
        print("in the original at %06X, behind %s:" % (where[1][there[0]], both[1][j - 1] if j else "the start"))
        for x in there[:most]:
            k = place[x]
            print("    %-54s in the build at %06X, behind %s" % (x, where[0][x], both[0][k - 1] if k else "the start"))
        if len(there) > most:
            print("    ... %d more, see --max" % (len(there) - most))


def main():
    p = argparse.ArgumentParser(description="Compares the order of the type data of classes with the original.")
    p.add_argument("executable", nargs="?", type=Path, help="the program file of a build (default: the archived regular build)")
    p.add_argument("--max", type=int, default=12, metavar="N", help="print at most so many records for each place (default: 12)")
    a = p.parse_args()
    path = a.executable or repo.need("product_exe")
    print("build: %s" % repo.show(path))
    build, original = Records(path).rows(), Records(repo.need("original_exe")).rows()
    for title in (R0, OTHERS):
        compare(title, build[title], original[title], a.max)
    return 0


if __name__ == "__main__":
    repo.run(main)
