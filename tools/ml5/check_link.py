"""Measures how far a link is from the original: load order, imports, texts and kept functions.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/ml5/check_link.py               repeats the archived figures (link_figures in config.json)
    python -I -B -X utf8 tools/ml5/check_link.py work/build    the figures of a build with --link-log, beside the archived ones

First the tool checks whether the log, the map, the baseline image and the product belong together:
    the files are still the ones that the build wrote.  build.py records them in outputs.tsv when a build is finished.
    map and baseline image have the same time stamp
    baseline image and product have the same code and data
    in the map, the functions follow the order of the objects in the log (map_order.py)
Only the first check shows that the files come from one build.  The others show that they fit together, and a file of another
link can pass if it is close enough.  The archived files have no such record: the log comes from the recorded link of
docs/folding.md, the map and the images come from the archived regular build.
A log that is not complete is refused.  load_order.py can still read its loads.

These tools show the details behind each figure:
    loaded_members, modules, discarded, fold_groups, fold_members   link_log.py
    kept_as_archive      groups of identical functions that keep the same member as in the archived link (link_log.py)
    owner_exceptions     loads that break the rule for the owners of library items (load_order.py)
    line_objects_moves   objects on the link line that would have to move.  This follows from units.tsv, not from the log.
    line_groups_same     groups of library items brought in by one object of the link line, in the original's order
    member_groups_same   the same for the groups brought in by library members (load_order.py --members)
    generated_moves      library items for the generated code that would have to move (load_order.py --members)
    ..._loads_moves      library items that would have to move to give the original's load order (load_order.py)
    import_...           import_order.py
    text_...             string_order.py

"sample" is the number of items that both sides have.  Fewer moves and more equal items are better, but compare the samples
first.  None of the figures awards a level.
Exit code: without a folder, 1 if a figure or a check differs.  With a folder, 1 if the files do not belong together, and 2 if
the log is not complete.
"""
import argparse
import contextlib
import csv
import io
import re
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "build"), str(HERE)]
import build  # noqa: E402
import final_image  # noqa: E402
import import_order  # noqa: E402
import link_log  # noqa: E402
import load_order  # noqa: E402
import map_order  # noqa: E402
import repo  # noqa: E402
import sequence  # noqa: E402
import string_order  # noqa: E402

COLUMNS = ["metric", "value", "sample"]
KINDS = dict(zip(load_order.KINDS, ("framework", "library", "system")))
MAP_TIME = re.compile(r"^ Timestamp is ([0-9a-f]{8}) ", re.M)


def unchanged(folder):
    """Checks the files of a build against its record.  Prints the result."""
    changed = build.changed_outputs(folder)
    if changed is None:
        print("--       there is no %s, so the tool cannot tell whether the files come from one build" % build.OUTPUTS)
    elif changed:
        print("PROBLEM  " + build.NOT_THE_BUILD % (len(changed), changed[0]))
    else:
        print("ok       the files are the ones that the build wrote")
    return not changed


def fit_together(tables, base, map_file, product):
    """Checks whether a log, a map and two images fit together.  Prints the results."""
    text = map_file.read_text(encoding="latin-1")
    stamp = MAP_TIME.search(text)
    image = final_image.Image(base)
    same_time = bool(stamp) and int(stamp.group(1), 16) == struct.unpack_from("<I", image.data, image.pe + 8)[0]
    with contextlib.redirect_stdout(io.StringIO()):
        same_code = final_image.same_code_and_data(base, product)
    try:
        order = map_order.compare(map_order.read(text), tables)
        fits, what = not map_order.contradicts(order), map_order.show(order)
    except (ValueError, KeyError) as e:
        fits, what = False, "%s: %s" % (type(e).__name__, e)
    for ok, what in ((same_time, "the map and the baseline image have the same time stamp"),
                     (same_code, "the baseline image and the product have the same code and data"),
                     (fits, "the map follows the log: " + what)):
        print(("ok       " if ok else "PROBLEM  ") + what)
    if fits and order["not_decided"]:
        print("--       " + map_order.show_open(order))
    return same_time and same_code and fits


def link_figures(tables, archive):
    folds = link_log.groups(tables)
    known = link_log.groups(archive)
    common = [g for g in folds if g in known]
    yield "loaded_members", len(tables["loads"]), "-"
    yield "modules", len(tables["modules"]), "-"
    yield "discarded", len(tables["discarded"]), "-"
    yield "fold_groups", len(folds), "-"
    yield "fold_members", len(tables["folds"]), "-"
    yield "kept_as_archive", sum(folds[g] == known[g] for g in common), len(common)
    count, broken = load_order.exceptions(tables["loads"])
    yield "owner_exceptions", broken, count
    original = load_order.Original()
    line = original.line()
    yield "line_objects_moves", len(line) - len(sequence.longest_increasing(line)), len(line)
    found = load_order.groups(tables["loads"], original, True)
    for name, part in (("line_groups_same", [v for k, v in found.items() if 0 < k[1] < load_order.MEMBERS]),
                       ("member_groups_same", [v for k, v in found.items() if k[1] >= load_order.MEMBERS])):
        yield name, sum(map(load_order.agrees, part)), len(part)
    generated = [v for k, v in found.items() if k[1] == 0]
    yield "generated_moves", sum(map(load_order.moves, generated)), sum(len(load_order.known(v)) for v in generated)
    for kind, (n, moves) in load_order.whole(tables["loads"], original).items():
        yield KINDS[kind] + "_loads_moves", moves, n


def program_figures(path):
    original = repo.need("original_exe")
    (x, x_names), (y, y_names) = import_order.read(path), import_order.read(original)
    functions = [[(library, name) for library, rows in side.items() for _, name in rows] for side in (x, y)]
    slots = sequence.common(*functions)
    yield "import_slots_same", len(import_order.places(x) & import_order.places(y)), slots
    yield "import_slots_moves", import_order.slot_moves(x, y), slots
    yield "import_names_moves", sequence.moves(x_names, y_names), sequence.common(x_names, y_names)
    x, y = string_order.common(string_order.texts(path), string_order.texts(original))
    yield "text_same", len(set(x) & set(y)), len(x)
    yield "text_moves", sequence.moves([t for _, t in x], [t for _, t in y]), len(x)


def recorded_figures(path):
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f, delimiter="\t"))
    if not rows or rows[0] != COLUMNS or any(len(r) != 3 for r in rows) or len({r[0] for r in rows}) != len(rows):
        raise SystemExit("%s must have the columns %s and one row for each metric" % (repo.show(path), ", ".join(COLUMNS)))
    return {r[0]: r[1:] for r in rows[1:]}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("build", nargs="?", type=Path, help="the folder of a build that was made with --link-log")
    a = p.parse_args()
    archive = link_log.load(repo.need("ml5_data") / "link")[0]
    recorded = recorded_figures(repo.archived("link_figures"))
    if a.build:
        name = build.NAME
        files = [a.build / "link.log", a.build / (name + ".exe"), a.build / (name + ".map"), a.build / "final" / (name + ".exe")]
        for path in files:
            if not path.is_file():
                raise SystemExit("%s is missing.  Build with tools/build/build.py --link-log." % repo.show(path))
        tables, _, wrong = link_log.load(files[0])
        if wrong:
            print("%s is not a complete log: %s.  Nothing is measured." % (repo.show(files[0]), "; ".join(wrong)))
            return 2
        good = unchanged(a.build)
    else:
        tables, good = archive, True
        files = [None, repo.need("base_exe"), repo.need("base_map"), repo.need("product_exe")]
    if not (fit_together(tables, *files[1:]) and good):
        print("These files do not belong together.  Nothing is measured.")
        return 1
    found = [(m, str(v), str(n)) for m, v, n in (*link_figures(tables, archive), *program_figures(files[3]))]
    print("%-22s %8s %8s   %s" % (*COLUMNS, repo.baseline()))
    different = 0
    for metric, value, sample in found:
        known = recorded.get(metric, ["?", "?"])
        same = known == [value, sample]
        different += not same
        print("%-22s %8s %8s   %s" % (metric, value, sample, "same" if same else " of ".join(x for x in known if x != "-")))
    if a.build:
        print("%d figures, %d differ from %s" % (len(found), different, repo.baseline()))
        return 0
    missing = sorted(set(recorded) - {m for m, _, _ in found})
    if missing:
        print("not measured: %s" % ", ".join(missing))
    print("%d figures, %d differ from %s" % (len(found), different, repo.show(repo.need("link_figures"))))
    return 1 if different or missing else 0


if __name__ == "__main__":
    repo.run(main)
