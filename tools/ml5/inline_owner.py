"""Shows which object of the original refers first to an inline function.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/ml5/inline_owner.py                      the archived regular build
    python -I -B -X utf8 tools/ml5/inline_owner.py --build work/try-2   a finished build, after pair_all.py --build
options:
    --pairs DIR     the output folder of pair_all.py for --build, if several fit
    --all           print every function that was compared, not only the differences

Idea
  Many objects can contain the same inline function or member of a template.  The linker takes it from the first object that
  refers to it, and its code stands with the functions of this object.  This also holds if the reference is in a function that
  nobody calls, or in a call that was replaced by the code itself.  So the place of such a function in the original shows
  which object refers to it first, even where the reference left no machine code.

Method
  The functions that are not inline show where the code of each object begins and ends in the original.  Between the last
  such function of one object and the first of the next, the functions of the first object come first.  The tool looks for
  the border that leaves the fewest functions on the wrong side, and reports these.  If several borders are equally good, a
  function between them can belong to either object.  So this is a test of what is possible: a function that belongs to
  another object in the original can still stand at a possible place.
  Only functions with one name at their address in the map are compared, because identical functions are merged and the kept
  one says nothing about the order.  The original could have merged a function with another one that the build does not have.
  Therefore the tool also compares the callers: calls from the same functions as in the build speak against this.
"""
import argparse
import bisect
import re
import struct
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "verify"), str(HERE)]
import map_order  # noqa: E402
import measure  # noqa: E402
import repo  # noqa: E402
from pe import PE  # noqa: E402

INLINE = re.compile(r"^ 0001:[0-9a-f]{8}\s+(\S+)\s+([0-9a-f]{8}) f i ", re.M | re.I)
OWN_CODE = ("game", "framework", "ImageLib", "PakLib")  # the groups of the pair table with code from CIL modules
CALL = re.compile(rb"[\xe8\xe9]")


def functions(rows, places, inline):
    """[(place in the original, address in the build, object, name, is inline)] for every function with one name"""
    found = []
    for r in rows:
        place, address = r.get("orig_439") or r["orig"], int(r["ours"], 16)
        here = places.get(address, [])
        if place in ("", "-") or r["group"] not in OWN_CODE or len(here) != 1 or here[0][1] == map_order.GENERATED:
            continue
        found.append((int(place, 16), address, here[0][1][1], r["name"], (here[0][0], address) in inline))
    return sorted(found)


def blocks(found):
    """[(first place, last place, object)] in the original, from the functions that are not inline"""
    ends = {}
    for place, _, owner, _, is_inline in found:
        if not is_inline:
            ends[owner] = (min(place, ends.get(owner, (place,))[0]), place)
    return sorted((first, last, owner) for owner, (first, last) in ends.items())


def borders(found, table):
    """{last place of a block: (last place that surely belongs to it, first place that surely belongs to the next block)}"""
    result = {}
    for (_, end, one), (start, _, two) in zip(table, table[1:]):
        here = [(x[0], x[2]) for x in found if x[4] and end < x[0] < start and x[2] in (one, two)]
        wrong = [sum(owner == one for _, owner in here)]  # for the border in front of all functions, then behind the first, ...
        for _, owner in here:
            wrong.append(wrong[-1] + (1 if owner == two else -1))
        best = [i for i, n in enumerate(wrong) if n == min(wrong)]
        result[end] = here[best[0] - 1][0] if best[0] else end, here[best[-1]][0] if best[-1] < len(here) else start
    return result


def stands(place, table, limits):
    """The objects that can own this place: one or more if it is inside a block, one or both neighbours between two blocks"""
    inside = [owner for first, last, owner in table if first <= place <= last]
    if inside:
        return inside
    before, after = [x for x in table if x[1] < place], [x for x in table if x[0] > place]
    around = [x for x in (max(before, key=lambda x: x[1], default=None), min(after, default=None)) if x]
    if len(around) == 2:
        low, high = limits.get(around[0][1], (0, 1 << 32))
        around = around[:1] if place <= low else around[1:] if place >= high else around
    return [x[2] for x in around]


def callers(image, starts, wanted):
    """{wanted address: Counter(start of the function with a call or jump to it)}"""
    text = next(s for s in image.sections if s.name == ".text")
    data = image.data[text.raw_off:text.raw_off + text.raw_size]
    base, found = image.image_base + text.vaddr, defaultdict(Counter)
    for m in CALL.finditer(data, 0, len(data) - 4):
        at = base + m.start()
        target = at + 5 + struct.unpack_from("<i", data, m.start() + 1)[0]
        if target in wanted:
            i = bisect.bisect_right(starts, at) - 1
            found[target][starts[i] if i >= 0 else 0] += 1
    return found


def compare_callers(rows, build_exe, moved):
    """{place: text} that says whether the same functions call it in both files"""
    pairs = [(r.get("orig_439") or r["orig"], int(r["ours"], 16)) for r in rows]
    pairs = [(int(place, 16), address) for place, address in pairs if place not in ("", "-")]
    to_original = {address: place for place, address in pairs}
    there = callers(PE(str(repo.need("original_exe"))), sorted(place for place, _ in pairs), {x[0] for x in moved})
    here = callers(PE(str(build_exe)), sorted(to_original), {x[1] for x in moved})
    result = {}
    for place, address, *_ in moved:
        a, b = there[place], Counter()
        for start, n in here[address].items():
            b[to_original.get(start, -start)] += n
        result[place] = "%d calls and jumps in the original, %d here, %s" % (
            sum(a.values()), sum(b.values()), "from the same functions" if a == b else "NOT from the same functions")
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--build", type=Path, metavar="FOLDER", help="a finished build, after pair_all.py --build")
    p.add_argument("--pairs", type=Path, metavar="DIR", help="the output folder of pair_all.py for --build, if several fit")
    p.add_argument("--all", action="store_true", help="print every function that was compared, not only the differences")
    a = p.parse_args()
    if a.pairs and not a.build:
        p.error("--pairs requires --build")
    if a.build:
        exe, map_file = a.build / "PlantsVsZombies.exe", a.build / "PlantsVsZombies.map"
        inputs = {"baseline": exe, "product": a.build / "final" / exe.name, "map": map_file,
                  "original": repo.need("original_exe")}
        folder, _ = measure.select_run(a.pairs, {k: repo.sha256(v) for k, v in inputs.items()})
        table = folder / "fpair_extended.tsv"
        table = table if table.is_file() else folder / "fpair.tsv"
    else:
        exe, map_file, table = repo.need("base_exe"), repo.need("base_map"), repo.need("pairs")
    text = map_file.read_text(encoding="latin-1")
    rows = list(measure.table(table.read_bytes()))
    inline = {(name, int(address, 16)) for name, address in INLINE.findall(text)}
    found = functions(rows, map_order.read(text), inline)
    order = blocks(found)
    if not order or not inline:
        raise SystemExit("%s and %s have no functions to compare" % (repo.show(map_file), repo.show(table)))
    limits = borders(found, order)
    checked = [(x, stands(x[0], order, limits)) for x in found if x[4]]
    moved = [(x, where) for x, where in checked if x[2] not in where]
    inside = [x for x, _ in checked if any(first <= x[0] <= last and owner == x[2] for first, last, owner in order)]
    print("%s: %d functions that are not inline show the places of %d objects in the original, %d of them overlap." % (
        repo.show(table), len(found) - len(checked), len(order), sum(x[1] >= y[0] for x, y in zip(order, order[1:]))))
    print("%d of %d inline functions and members of templates were compared.  %d stand inside the code of the same object,"
          " %d at\nits border, where they can belong to it, and %d elsewhere." % (
              len(checked), len({address for _, address in inline}), len(inside),
              len(checked) - len(moved) - len(inside), len(moved)))
    said = compare_callers(rows, exe, [x for x, _ in moved]) if moved else {}
    for x, where in checked if a.all else moved:
        differs = x[2] not in where
        print("%s%06X  %s\n    here with %s, in the original %s %s" % (
            "* " if differs and a.all else "", x[0], x[3], x[2], "with" if len(where) == 1 else "between", " and ".join(where)))
        if differs:
            print("    " + said[x[0]])
    return 0


if __name__ == "__main__":
    try:
        repo.run(main)
    except (ValueError, KeyError) as e:
        sys.exit("the files do not fit together: %s" % e)
