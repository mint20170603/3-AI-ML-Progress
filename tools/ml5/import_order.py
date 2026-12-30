"""Compares the order of the imported functions with the original.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/ml5/import_order.py [<executable>] [--dll NAME] [--names | --full]

The default is the archived regular build.  Give work/build/final/PlantsVsZombies.exe to see whether a change in the
source moved an import.  --dll limits the output to one library.

An executable holds two orders of its imports
    slots   the import address table.  It decides the address of every slot, so it has to agree for ML5.  This is the default.
    names   the texts with the names of the functions.  They run through all libraries, exactly in the order in which the
            linker loaded the records of the import libraries: all 259 names of the regular build stand in the order of its
            link log (data/r464/ml5/link/loads.tsv).  --names compares this order.  Functions imported by number have no name.

The linker loads a record as soon as an object refers to it, also from a function that is dropped later.  So the order of
the names in the original is evidence about references in its source, even in code that left no other trace.
--full prints both orders of the slots side by side.
"""
import argparse
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "verify"), str(HERE)]
import repo  # noqa: E402
import sequence  # noqa: E402
from pe import PE  # noqa: E402


def read(path):
    """({library: [(slot address, function)]}, [(library, function) in the order of the names])"""
    image = PE(str(path))

    def text(rva):
        return image.cstr(image.image_base + rva).decode("ascii")

    slots, names = {}, []
    at = image.rva2off(image.dirs[1][0])
    while True:
        lookup, _, _, name, table = struct.unpack_from("<5I", image.data, at)
        if not name:
            return slots, [who for _, who in sorted(names)]
        library = text(name).lower()
        rows = slots.setdefault(library, [])
        i = 0                                           # every descriptor has a table of its own
        while True:
            entry = image.u32(image.image_base + (lookup or table) + 4 * i)
            if not entry:
                break
            function = "#%d" % (entry & 0xFFFF) if entry >> 31 else text(entry + 2)
            rows.append((image.image_base + table + 4 * i, function))
            if not entry >> 31:
                names.append((entry, (library, function)))
            i += 1
        at += 20


def places(slots):
    """{(library, slot address, function)}"""
    return {(library, va, function) for library, rows in slots.items() for va, function in rows}


def slot_moves(build, original):
    """how many slots would have to move inside their libraries"""
    return sum(sequence.moves([n for _, n in rows], [n for _, n in original.get(dll, [])]) for dll, rows in build.items())


def show(x, y):
    for i, u, j, v in sequence.differences(x, y):
        print("  build %3d: %-72s original %3d: %s" % (i, sequence.short(u), j, sequence.short(v)))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("executable", nargs="?", type=Path, help="the program file of a build (default: the archived regular build)")
    p.add_argument("--dll", default="", help="only libraries whose name contains this text")
    p.add_argument("--names", action="store_true", help="compare the order of the names instead of the slots")
    p.add_argument("--full", action="store_true", help="print both orders of the slots side by side")
    a = p.parse_args()
    path = a.executable or repo.need("product_exe")
    (build, names), (original, original_names) = read(path), read(repo.need("original_exe"))
    count = [sum(map(len, side.values())) for side in (build, original)]
    functions = [[(dll, n) for dll, rows in side.items() for _, n in rows] for side in (build, original)]
    print("build: %s, %d functions from %d libraries.  Original: %d functions from %d libraries.  In both: %d functions." % (
        repo.show(path), count[0], len(build), count[1], len(original), sequence.common(*functions)))
    print("slots with the same library, address and function: %d.  Order of the libraries: %s." % (
        len(places(build) & places(original)), "the same" if list(build) == list(original) else "different"))
    print("order of the names: %d in both files, %d only in the build, %d only in the original, %d would have to move." % (
        sequence.common(names, original_names), len(set(names) - set(original_names)), len(set(original_names) - set(names)),
        sequence.moves(names, original_names)))
    chosen = {d for d in [*build, *original] if a.dll.lower() in d}
    if not chosen:
        raise SystemExit("no library in either file has %r in its name" % a.dll)
    if a.names:
        show(*[[n if len(chosen) == 1 else "%s:%s" % (d, n) for d, n in side if d in chosen] for side in (names, original_names)])
        return 0
    for dll in list(build) + [d for d in original if d not in build]:
        x, y = [[n for _, n in side.get(dll, [])] for side in (build, original)]
        if dll not in chosen:
            continue
        only = "" if set(x) == set(y) else "; only in the build: %s; only in the original: %s" % (
            sequence.short(sorted(set(x) - set(y))), sequence.short(sorted(set(y) - set(x))))
        print("\n%s: %d slots, %d in both files, %d would have to move%s" % (
            dll, len(x), sequence.common(x, y), sequence.moves(x, y), only))
        if a.full:
            for i in range(max(len(x), len(y))):
                u, v = (x[i] if i < len(x) else "-"), (y[i] if i < len(y) else "-")
                print("  %3d  %-34s %-34s %s" % (i, u, v, "" if u == v else "*"))
        else:
            show(x, y)
    print("\nall libraries: %d slots would have to move" % slot_moves(build, original))
    return 0


if __name__ == "__main__":
    repo.run(main)
