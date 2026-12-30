"""Compares the order of the text constants with the original.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/ml5/string_order.py [<executable>] [--max N] [--write]

The default is the archived regular build.  Give work/build/final/PlantsVsZombies.exe to look at your own build.
--max limits the number of differences that are printed (default 40).  --write saves both orders to work/string-order.

With link-time code generation, the place of a text belongs to the first object that uses it.  A function counts even if the
linker drops it, but a text only stays in the file if remaining code or data uses it.  So a text that stands too early can be a
trace of code that left no instructions.  string_users.py has the complete rule, tests it and shows the users of each text.
constant_data.py finds the place of all data, also of constants and tables.  The texts of the C and C++ libraries stand in the
load order of the library members.
Only texts in .rdata that have at least four characters and occur exactly once in each file are compared, with printable ASCII
characters between two zero bytes.  So short texts, wide texts and texts with a line break are left out.  Names of imported
functions are left out as well, because import_order.py compares them.
"""
import argparse
import re
import struct
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "verify"), str(HERE)]
import repo  # noqa: E402
import sequence  # noqa: E402
from pe import PE  # noqa: E402

TEXT = re.compile(rb"(?<=\x00)[\x20-\x7e]{4,}(?=\x00)")


def import_names(image):
    """The addresses of the names in the import directory."""
    found = set()
    at = image.rva2off(image.dirs[1][0])
    while True:
        lookup, _, _, name, slots = struct.unpack_from("<5I", image.data, at)
        if not name:
            return found
        found.add(image.image_base + name)
        k = image.image_base + (lookup or slots)
        while image.u32(k):
            if not image.u32(k) >> 31:
                found.add(image.image_base + image.u32(k) + 2)
            k += 4
        at += 20


def texts(path):
    """[(address, text)] of .rdata, in order."""
    image = PE(str(path))
    skip = import_names(image)
    section = next(s for s in image.sections if s.name == ".rdata")
    data = image.data[section.raw_off:section.raw_off + section.raw_size]
    start = image.image_base + section.vaddr
    return [(start + m.start(), m.group().decode("ascii")) for m in TEXT.finditer(data) if start + m.start() not in skip]


def common(build, original):
    """The texts that occur exactly once in each file: a list of (address, text) for each file"""
    count = [Counter(t for _, t in side) for side in (build, original)]
    both = {t for t, n in count[0].items() if n == 1 and count[1].get(t) == 1}
    return [[(va, t) for va, t in side if t in both] for side in (build, original)]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("executable", nargs="?", type=Path, help="the program file of a build (default: the archived regular build)")
    p.add_argument("--max", type=int, default=40, metavar="N", help="print at most so many differences (default: 40)")
    p.add_argument("--write", action="store_true", help="save both orders to work/string-order")
    a = p.parse_args()
    path = a.executable or repo.need("product_exe")
    build, original = texts(path), texts(repo.need("original_exe"))
    x, y = common(build, original)
    names, others = [t for _, t in x], [t for _, t in y]
    print("build: %s, %d texts.  Original: %d texts.  Exactly once in each: %d." % (
        repo.show(path), len(build), len(original), len(x)))
    print("%d of them would have to move, %d stand at the same address." % (
        sequence.moves(names, others), len(set(x) & set(y))))
    here, there = [dict.fromkeys(t for _, t in side) for side in (build, original)]
    gone = [t for t in here if t not in there], [t for t in there if t not in here]
    if any(gone):
        print("only in the build: %s; only in the original: %s" % (sequence.short(gone[0]), sequence.short(gone[1])))

    def side(items, start, rows):
        where = "%06X" % rows[start][0] if start < len(rows) else "end"
        return "%s %s" % (where, sequence.short([t.strip()[:24] for t in items]))

    found = list(sequence.differences(names, others))
    print("\nplaces with a difference: %d" % len(found))
    for i, u, j, v in found[:a.max]:
        print("  build %-88s original %s" % (side(u, i, x), side(v, j, y)))
    if len(found) > a.max:
        print("  ... %d more, see --max" % (len(found) - a.max))
    if a.write:
        out = repo.new_work_dir("string-order")
        place = {t: (n, va) for n, (va, t) in enumerate(y)}
        stay = sequence.longest_increasing([place[t][0] for t in names])
        with open(out / "strings.tsv", "w", encoding="utf-8", newline="\n") as f:
            f.write("build_order\tbuild_va\toriginal_order\toriginal_va\tstays\ttext\n")
            for n, (va, t) in enumerate(x):
                f.write("%d\t%06X\t%d\t%06X\t%d\t%s\n" % (n, va, place[t][0], place[t][1], n in stay, t))
        print("written: %s" % repo.show(out / "strings.tsv"))
    return 0


if __name__ == "__main__":
    repo.run(main)
