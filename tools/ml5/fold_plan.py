"""Prepares a search for the places of unused functions, so that the linker keeps the wanted members of identical functions.

usage, in a trial copy:
    python -I -B -X utf8 tools/ml5/fold_fill.py pilot
    python -I -B -X utf8 tools/build/build.py --name pilot --link-log
    python -I -B -X utf8 tools/ml5/fold_capture.py work/pilot
    python -I -B -X utf8 tools/ml5/fold_export.py work/fold-capture
    python -I -B -X utf8 tools/ml5/fold_plan.py --wanted research/r464-ml7/kept.tsv

The pilot has a new function at every place where one can stand, so its list of candidates shows for every place how many other
candidates stand in front of it.  The pilot does not have to match the original.

--wanted   the table of the wanted members: group, original address, decorated name, object.  A group with several rows may keep
           any of them.  The last column has the names of other rows that must not be chosen together with this one.
--blocks   how many functions a block gets, by its number of places: "64:10 128:50" gives 64 to a block with 10 places or more,
           and 128 from 50 on.  Always multiples of 32.
--like     a table of functions with the columns file, place and kind, such as functions.tsv of fold_fill.py.  They become
           start-0.txt, and they decide the number of functions in every segment (see below).
--seed     without --like: another seed shares the functions of a block out to its segments in another way.
--mix      the shares of the kinds A, B and C in the random starts, for example 20:75:5.
--starts   how many random starts to write.
--pilot, --capture, --export   the folders, if they are not work/fold-pilot, work/fold-capture and work/fold-export.  --pilot is
           the folder with the list of the functions that fold_fill.py has written, not the one of the build.  The other
           tools never write into an existing folder, so after a second pilot, give the names that they have printed.

It writes a new folder work/fold-plan: search.in, places.tsv and start-1.txt and so on.  fold_search.py goes on from there.

The sort keys.  A key contains a hash of the references.  A reference to generated data counts with the number of its section, and
that number depends on the new functions: first come the data of all objects, among them the 32 tables of every unit with new
functions, and then the code, in the order in which it is generated, with the data that belong to it.  So the keys of the pilot
are not those of the finished build, and this tool computes them.  It also cuts a block into segments, at every such section that
stands inside the block.  Each segment keeps its number of functions, so no step of the search changes a key.
"""
import argparse
import bisect
import csv
import dataclasses
import mmap
import random
import re
import struct
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent / "build")]
import fold_check  # noqa: E402
import fold_export  # noqa: E402
import fold_fill  # noqa: E402
import fold_replay  # noqa: E402
import repo  # noqa: E402

LIVE = 0x2000
GENERATED = 1                               # the number of the module with the code that the link generates
REFERENCE_KINDS = {"candidate": 0, "assoc_skip": 0, "special": 1, "name": 2, "identity": 3}
TABLE_NAME = re.compile(r"\?gUnusedE(\w+)Table\d+@@")


def table(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def crc_of_section(number):
    return fold_replay.sig(struct.pack("<II", GENERATED, number))


class Pilot:
    """The candidates of the pilot, and what decides the numbers of the generated sections"""

    def __init__(self, functions, capture, export):
        self.made = {r["name"]: r for r in table(functions / "functions.tsv")}
        self.data = fold_replay.parse({n: (export / n).read_bytes() for n in ("candidates.tsv", "references.tsv")})
        self.buckets, self.units, self.refs = self.data
        self.first = self.buckets[0]
        self.read_names(capture)
        self.new = {v: self.made[self.names[v][0]] for v in self.first if self.names[v][0] in self.made}
        if len(self.new) != len(self.made):
            raise SystemExit("%d of the %d functions of the pilot are no candidates.  Does the capture belong to it?" % (
                len(self.made) - len(self.new), len(self.made)))
        self.rest = [v for v in self.first if v not in self.new]
        self.find_places()
        self.find_sections()

    def read_names(self, folder):
        """names: {candidate: (decorated name, object in lower case)};  tables: [(section, unit)] of the tables of fold_fill.py"""
        units = {fold_fill.stem(r["unit"]): r["unit"] for r in self.made.values()}
        with open(folder / "snap_001_pre_hash.bin", "rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as data:
            memory = fold_export.Capture(folder, data)
            found = [fold_check.origin(memory, p) for bucket in memory.buckets.values() for p in bucket]
            module = memory.modules[memory.generated]
            start, count = fold_export.u(module, 156), fold_export.u(module, 188)
            names = [fold_check.entry(memory, fold_check.NAMES, start + 64 * i) for i in range(count)]
            tables = [(n, TABLE_NAME.match(memory.string(p).decode("latin-1"))) for n, p in enumerate(names, 1) if p]
        self.names = {}
        for v, (name, _, obj) in enumerate(found, 1):
            self.names[v] = name.split("@")[0].lstrip("?") if "UnusedE" in name else name, obj.lower()
        self.tables = [(n, units[m[1]]) for n, m in tables if m]
        if Counter(u for _, u in self.tables) != {u: fold_fill.TABLES for u in units.values()}:
            raise SystemExit("the capture does not have %d tables for each unit of the pilot" % fold_fill.TABLES)

    def find_places(self):
        """front: {(file, place): number of other candidates in front}"""
        front, count = defaultdict(set), 0
        for v in self.first:
            if v in self.new:
                front[self.new[v]["file"], int(self.new[v]["place"])].add(count)
            else:
                count += 1
        apart = [k for k, x in front.items() if len(x) > 1]
        if apart:
            raise SystemExit("the functions of one place do not stand together: %s" % (apart[0],))
        self.front = {k: min(x) for k, x in front.items()}

    def find_sections(self):
        """weight: {unit: number of sections of a new function}
        links: [(candidate, number of the reference, section)] for all references that count with the number of a section
        inside: {section behind the first function: (other candidates in front, its number without the new functions,
                 does it stand behind the new functions at the same place)}"""
        own = [v for v in self.first if self.units[v].module == GENERATED]
        number = [self.units[v].section for v in own]
        steps = defaultdict(set)
        for v, a, b in zip(own, number, number[1:]):
            if v in self.new:
                steps[self.new[v]["unit"]].add(b - a)
        if any(a >= b for a, b in zip(number, number[1:])) or any(len(x) != 1 for x in steps.values()):
            raise SystemExit("the sections of the functions are not in the expected order")
        self.weight = {u: min(x) for u, x in steps.items()}
        self.first_function = number[0]
        section_of = {crc_of_section(n): n for n in range(1, number[-1] + 10000)}
        self.links = [(v, i, section_of[r.crc]) for v, refs in self.refs.items() for i, r in enumerate(refs)
                      if r.kind == "identity" and r.length == 8 and r.crc in section_of]
        others, taken, last = [self.first.index(own[0])], [0], {}
        for v, n in zip(own, number):
            new = v in self.new
            others.append(others[-1] + (not new))
            taken.append(taken[-1] + (self.weight[self.new[v]["unit"]] if new else 0))
            if new:
                last[others[-1]] = n
        self.inside = {}
        for t in {t for _, _, t in self.links if t >= self.first_function}:
            k = bisect.bisect_right(number, t)
            self.inside[t] = others[k], t - taken[k], others[k] in last and t > last[others[k]]

    def references(self, functions):
        """The references of a build with these new functions: [(unit, other candidates in front)]"""
        units = {u for u, _ in functions}
        gone = [n for n, u in self.tables if u not in units]
        weight = Counter()
        for unit, front in functions:
            weight[front] += self.weight[unit]
        gaps, sums = sorted(weight), [0]
        for g in gaps:
            sums.append(sums[-1] + weight[g])
        out = {v: list(refs) for v, refs in self.refs.items()}
        for v, i, t in self.links:
            if t < self.first_function:
                n = t - bisect.bisect_left(gone, t)
            else:
                front, others, behind = self.inside[t]
                n = others - len(gone) + sums[(bisect.bisect_right if behind else bisect.bisect_left)(gaps, front)]
            if n != t:
                out[v][i] = dataclasses.replace(out[v][i], crc=crc_of_section(n))
        return out

    def ranks(self, refs):
        """The place of every candidate's key among all keys of the sort"""
        initial, cyclic = fold_replay.reference_keys(self.buckets, refs)
        keys = {v: (int(not c.flags & LIVE), int(v in cyclic), c.nrel, c.size, initial[v], c.crc) for v, c in self.units.items()}
        order = {k: i for i, k in enumerate(sorted(set(keys.values())), 1)}
        return {v: order[k] for v, k in keys.items()}


class Plan:
    """The rows of places.tsv: (other candidates in front, -block, kind, [file, place, line]), and the segments"""

    def __init__(self, pilot, steps):
        self.blocks, found = [], []                 # (unit, number of the block in the unit, number of places)
        for unit, block, rows in fold_fill.blocks(repo.need("src")):
            first = {}                              # two places without a candidate between them are the same one
            for file, place, line, _ in rows:
                first.setdefault(pilot.front[file, place], (file, place, line))
            found += [(front, len(self.blocks), *x) for front, x in first.items()]
            self.blocks.append((unit, block, len(first)))
        self.functions = [max((n for n, least in steps if have >= least), default=0) for _, _, have in self.blocks]
        if any(n % fold_fill.TABLES for n in self.functions):
            raise SystemExit("--blocks needs multiples of %d" % fold_fill.TABLES)
        # between the same two candidates, a later block stands in front: the link goes through the objects from the end
        self.rows = sorted((front, -k, kind, x) for front, k, *x in found if self.functions[k] for kind in fold_fill.KINDS)
        # a new function at a place below an edge stands in front of the section that belongs to the edge
        edges = {front + behind for front, _, behind in pilot.inside.values()}
        span = defaultdict(list)
        for front, k, _, _ in self.rows:
            span[k].append(front)
        cuts = {k: sorted(e for e in edges if min(x) < e <= max(x)) for k, x in span.items()}
        number = {}
        self.segment = [number.setdefault((k, bisect.bisect_right(cuts[k], front)), len(number)) for front, k, _, _ in self.rows]
        self.block_of = {s: -k for (k, _), s in number.items()}
        self.places = defaultdict(lambda: defaultdict(list))        # {segment: {kind: [rows]}}
        for i, s in enumerate(self.segment):
            self.places[s][self.rows[i][2]].append(i)

    def share_out(self, seed):
        """{segment: number of functions}, about as many as its share of the places of the block"""
        rnd, have = random.Random(seed), Counter()
        for k, n in enumerate(self.functions):
            mine = [s for s, b in self.block_of.items() if b == k]
            if n:
                have.update(rnd.choices(mine, [len(self.places[s]["A"]) for s in mine], k=n))
        return have

    def numbers(self, path):
        """The rows of the functions in a table"""
        row = {(file, place, kind): i for i, (_, _, kind, (file, place, _)) in enumerate(self.rows)}
        at = [row.get((r["file"], int(r["place"]), r["kind"])) for r in table(path)]
        if None in at:
            raise SystemExit("%d functions of %s stand at places that this plan does not have" % (at.count(None), path))
        have = Counter(self.segment[i] for i in at)
        in_blocks = Counter()
        for s, n in have.items():
            in_blocks[self.block_of[s]] += n
        if any(in_blocks[k] != n for k, n in enumerate(self.functions)):
            raise SystemExit("%s has other numbers of functions in the blocks than --blocks" % path)
        return sorted(at), have


def wanted_groups(path, names, groups):
    """[(members of the group, those that fit)] and the pairs that must not come together.  Every row has to be found."""
    rows, number = table(path), defaultdict(list)
    for v, key in names.items():
        number[key].append(v)
    group = {v: i for i, g in enumerate(groups) for v in g}
    fit, by_name, actual, pairs = defaultdict(set), defaultdict(list), {}, set()
    for r in rows:
        found = [v for v in number[r["name"], r["object"].lower()] if v in group]
        if len(found) != 1:
            raise SystemExit("%d members of groups are %s in %s" % (len(found), r["name"], r["object"]))
        if actual.setdefault(r["group"], group[found[0]]) != group[found[0]]:
            raise SystemExit("the members of the group %s are not identical in this build" % r["group"])
        fit[r["group"]].add(found[0])
        by_name[r["name"]].append(found[0])
    if len(set(actual.values())) != len(actual):
        raise SystemExit("two groups of the table are the same one in this build")
    for r in rows:
        for other in r["not_with"].split() if r["not_with"] != "-" else ():
            if len(by_name[other]) != 1 or len(by_name[r["name"]]) != 1:
                raise SystemExit("%s must not come with %s, but these are not two rows" % (r["name"], other))
            pairs.add(tuple(sorted(by_name[r["name"]] + by_name[other])))
    return [(sorted(groups[actual[k]]), fit[k]) for k in sorted(fit, key=int)], sorted(pairs)


def search_input(pilot, plan, refs, rank, wanted, pairs):
    """The text of search.in"""
    contents, units, rank_of = {}, pilot.units, {}
    for v, r in pilot.new.items():                  # functions of the framework and of the game refer to other debug sections
        if rank_of.setdefault((r["unit"], r["kind"]), rank[v]) != rank[v]:
            raise SystemExit("the new functions of %s have several sort keys" % r["unit"])
    lines = ["%d %d" % (len(pilot.rest), len(units))]
    for v in range(1, len(units) + 1):
        c = units[v]
        content = contents.setdefault(c.content, len(contents))
        row = [rank[v], int(bool(c.flags & LIVE)), c.area, content, c.flags & 0x7FFFFFFF, len(refs[v])]
        for r in refs[v]:
            row += [r.pos, r.flags, REFERENCE_KINDS[r.kind], r.target, r.storage, min(r.value, 0x7FFFFFFF)]
        lines.append(" ".join(map(str, row)))
    lines += [" ".join(map(str, pilot.rest)), str(len(plan.rows))]
    for (front, k, kind, _), s in zip(plan.rows, plan.segment):
        lines.append("%d %d %d" % (front, s, rank_of[plan.blocks[-k][0], kind]))
    lines.append(str(len(wanted)))
    lines += ["%d %s" % (len(g), " ".join("%d %d" % (v, v in fit) for v in g)) for g, fit in wanted]
    return "\n".join(lines + [str(sum(plan.functions)), str(len(pairs))] + ["%d %d" % p for p in pairs]) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    shown = "default: %(default)s"
    ap.add_argument("--wanted", required=True, metavar="TABLE", help="needed.  In the trial copy: research/r464-ml7/kept.tsv")
    ap.add_argument("--blocks", default="64:10 128:50", metavar="COUNT:PLACES", help=shown)
    ap.add_argument("--like", metavar="TABLE", help="such as research/r464-ml7/functions.tsv")
    ap.add_argument("--seed", type=int, default=1, metavar="N", help=shown)
    ap.add_argument("--mix", default="20:75:5", metavar="A:B:C", help=shown)
    ap.add_argument("--starts", type=int, default=16, metavar="N", help=shown)
    for x in ("pilot", "capture", "export"):
        ap.add_argument("--" + x, default=str(repo.path("work") / ("fold-" + x)), metavar="FOLDER",
                        help="default: work/fold-" + x)
    a = ap.parse_args()
    pilot = Pilot(Path(a.pilot), Path(a.capture), Path(a.export))
    plan = Plan(pilot, [tuple(map(int, x.split(":"))) for x in a.blocks.split()])
    starts = {}
    if a.like:
        starts[0], have = plan.numbers(Path(a.like))
    else:
        have = plan.share_out(a.seed)
    # the keys only depend on the numbers of the segments, so any place in them will do here
    refs = pilot.references([(plan.blocks[plan.block_of[s]][0], plan.rows[plan.places[s]["A"][0]][0]) for s in have.elements()])
    *_, groups = fold_replay.simulate(pilot.data)
    wanted, pairs = wanted_groups(a.wanted, pilot.names, [g for g in groups if pilot.units[g[0]].area == 1])
    text = search_input(pilot, plan, refs, pilot.ranks(refs), wanted, pairs)

    out = repo.new_work_dir("fold-plan")
    (out / "search.in").write_text(text, encoding="ascii", newline="\n")
    with open(out / "places.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("number\tunit\tblock\tfile\tplace\tline\tkind\tsegment\tfunctions\n")
        for i, ((_, k, kind, x), s) in enumerate(zip(plan.rows, plan.segment)):
            f.write("\t".join(map(str, (i, *plan.blocks[-k][:2], *x, kind, s, have[s]))) + "\n")
    shares, kinds = list(map(float, a.mix.split(":"))), list(fold_fill.KINDS)
    for number in range(1, a.starts + 1):
        rnd = random.Random(number)
        chosen = [(s, kind) for s in sorted(have) for kind in rnd.choices(kinds, shares, k=have[s])]
        starts[number] = sorted(rnd.choice(plan.places[s][kind]) for s, kind in chosen)
    for number, at in starts.items():
        (out / ("start-%d.txt" % number)).write_text("bad 999\n%s\n" % " ".join(map(str, at)), encoding="ascii", newline="\n")
    print("candidates %d, blocks %d of %d, segments %d, new functions %d, places %d for each kind" % (len(pilot.rest), sum(
        n > 0 for n in plan.functions), len(plan.blocks), len(plan.places), sum(plan.functions), len(plan.rows) // len(kinds)))
    print("groups %d with %d wanted members, pairs %d" % (len(wanted), sum(len(fit) for _, fit in wanted), len(pairs)))
    print("written to %s" % repo.show(out))
    return 0


if __name__ == "__main__":
    repo.run(main)
