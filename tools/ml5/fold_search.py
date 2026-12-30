"""Searches places for unused functions, so that the linker keeps the wanted members of identical functions.

usage, after fold_plan.py:
    python -I -B -X utf8 tools/ml5/fold_search.py work/fold-plan
    python -I -B -X utf8 tools/ml5/fold_fill.py solution work/fold-plan work/fold-search/solution.txt

It compiles fold_search.cpp with the compiler of this repository and starts the program once for every process.  Three steps:
1. Every process looks for a branch in which every group can be right (see fold_search.cpp).  All go on with the best one.
2. They measure how often each group is right there.  A group that is seldom right gets a higher weight.
3. Every process makes random steps at its own temperature.  Neighbours exchange their temperatures by the usual rule of parallel
   tempering.  So an arrangement that is stuck at a low temperature gets warm again, and good ones cool down.
The search ends when an arrangement has no wrong group and no forbidden pair, or when the time is over.  In every number of wrong
groups that it prints, a forbidden pair counts like a group.

--program     a fold_search.exe that you have compiled yourself, for example with a newer compiler
--processes   how many, at least 2, by default one less than the processors.  Each begins with another start file, in the order
              of their names.  If there are more files than processes, the last ones are not used
--large       a part of the sort is large, and keeps its pivot, if it has more runs of equal elements than this
--branch      seconds for step 1
--minutes     the time for step 3
--hot, --cold the highest and the lowest temperature
--start       a file with an arrangement, instead of start-N.txt of the plan.  Repeat it for more
--seed        a number that decides the random steps, 1 by default.  The first process uses it, the second one uses the next
              number, and so on.  So for other steps, give a number far enough away, for example --seed 101
--again       skip step 1 and go on from one arrangement.  It needs one --start, for example --start work/fold-search/best.txt

It writes a new folder work/fold-search with branch.txt and best.txt, the best arrangement so far.  If the search succeeds,
best.txt becomes solution.txt and the exit code is 0, else 1.

If the time is over before every group is right, there are two ways to go on:
    Only a few groups are wrong       --again --start work/fold-search/best.txt.  This can be repeated with the new best.txt.
    That finds nothing better         a new search with another --seed.  --again never leaves the branch of its arrangement, and
                                      in some branches there is no solution.  A new search without --seed would begin with the
                                      same random numbers as the first one.
In step 2, the program estimates how often each group is right and each forbidden pair is avoided, and prints the lowest shares.
The groups are numbered from 0, and the pairs come behind them.  One that was never right also gets a small share.  If a share is
below 0.001, a new search is better than --again.
"""
import argparse
import csv
import math
import os
import random
import shutil
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent / "build")]
import repo  # noqa: E402
import build  # noqa: E402

SLICE = 0.5                                 # seconds between two exchanges


class Search:
    """One process of fold_search.  It works in the output folder, so the names of files need no quotes."""

    def __init__(self, program, folder, plan, start, seed):
        self.p = subprocess.Popen([str(program), str(plan / "search.in"), start, str(seed)], cwd=folder,
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)

    def tell(self, *words):
        self.p.stdin.write(" ".join(map(str, words)) + "\n")
        self.p.stdin.flush()

    def answer(self):
        line = self.p.stdout.readline()
        if not line:
            raise SystemExit("a search has ended with the exit code %s" % self.p.wait())
        return list(map(float, line.split()))


def compiled(folder):
    """The search program, made with the compiler of this repository."""
    exe, source, log = folder / "fold_search.exe", HERE / "fold_search.cpp", folder / "compile.log"
    code, text = build.run([str(build.CL), "/nologo", "/O2", "/EHsc", "/Fe" + str(exe), str(source)], log, folder)
    if code:
        build.stop("compiling fold_search.cpp", text, log)
    return exe


def check_arrangement(path, plan):
    """The sort keys only hold if every segment has the planned number of functions.  Returns the number of wrong groups."""
    with open(plan / "places.tsv", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))
    lines = path.read_text(encoding="ascii").split("\n")
    numbers = list(map(int, lines[1].split()))
    if not all(0 <= x < len(rows) for x in numbers):
        raise SystemExit("%s names places that the plan does not have" % repo.show(path))
    at = Counter(rows[x]["segment"] for x in numbers)
    if any(at[s] != n for s, n in {r["segment"]: int(r["functions"]) for r in rows}.items()):
        raise SystemExit("%s has other numbers of functions in the segments than the plan" % repo.show(path))
    return int(lines[0].split()[1])


def ask(searches, *words):
    """Gives all processes the same command.  They work at the same time."""
    for s in searches:
        s.tell(*words)
    return [s.answer() for s in searches]


def keep(search, wrong, folder, plan):
    """Writes the best arrangement of a search to best.txt.  The older file stays until the new one has passed all checks."""
    search.tell("save", "next.txt")
    counted = int(search.answer()[0])
    if counted != wrong or check_arrangement(folder / "next.txt", plan) != wrong:
        raise SystemExit("the search has %d wrong groups, but the simple way counts %d" % (wrong, counted))
    (folder / "next.txt").replace(folder / "best.txt")


def temper(searches, temperatures, end, folder, plan):
    """Parallel tempering.  Returns the lowest number of wrong groups."""
    n, order = len(searches), list(range(len(searches)))        # order[i]: the search that has temperature i
    rnd, lowest, shown, turn = random.Random(1), 999, time.monotonic(), 0
    swaps, rounds, sums = [0] * n, 0, [0.0] * n
    while time.monotonic() < end:
        for i, s in enumerate(order):
            searches[s].tell("run", "%.5f" % temperatures[i], SLICE)
        got = [searches[s].answer() for s in order]
        best = min(range(n), key=lambda i: got[i][2])
        if got[best][2] < lowest:
            lowest = int(got[best][2])
            keep(searches[order[best]], lowest, folder, plan)
            print("%s  %d wrong" % (time.strftime("%H:%M:%S"), lowest), flush=True)
            if not lowest:
                break
        rounds += 1
        for i in range(n):
            sums[i] += got[i][1]
        for i in range(turn % 2, n - 1, 2):
            x = (1 / temperatures[i] - 1 / temperatures[i + 1]) * (got[i][0] - got[i + 1][0])
            if x >= 0 or rnd.random() < math.exp(x):
                order[i], order[i + 1] = order[i + 1], order[i]
                swaps[i] += 1
        turn += 1
        if time.monotonic() - shown > 300:
            shown = time.monotonic()
            print("wrong on average, from hot to cold: " + " ".join("%.1f" % (x / rounds) for x in sums))
            print("share of exchanges with the next: " + " ".join("%.2f" % (2 * x / rounds) for x in swaps[:-1]), flush=True)
            swaps, rounds, sums = [0] * n, 0, [0.0] * n
    return lowest


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    shown = "default: %(default)s"
    ap.add_argument("plan", type=Path, help="the output folder of fold_plan.py")
    ap.add_argument("--program", type=Path, metavar="FILE", help="a fold_search.exe of your own")
    ap.add_argument("--processes", type=int, default=max(2, (os.cpu_count() or 2) - 1), metavar="N", help=shown)
    ap.add_argument("--large", type=int, default=20, metavar="RUNS", help=shown)
    ap.add_argument("--branch", type=float, default=120, metavar="SECONDS", help=shown)
    ap.add_argument("--minutes", type=float, default=60, metavar="N", help=shown)
    ap.add_argument("--hot", type=float, default=1.2, metavar="T", help=shown)
    ap.add_argument("--cold", type=float, default=0.17, metavar="T", help=shown)
    ap.add_argument("--start", type=Path, action="append", metavar="FILE", help="default: start-N.txt of the plan")
    ap.add_argument("--seed", type=int, default=1, metavar="N", help=shown)
    ap.add_argument("--again", action="store_true", help="go on from the arrangement of --start")
    a = ap.parse_args()
    if a.processes < 2:
        ap.error("--processes must be at least 2")
    if a.again and len(a.start or ()) != 1:
        ap.error("--again needs one --start")
    plan = a.plan.resolve()
    for x in (plan / "search.in", plan / "places.tsv", *([a.program] if a.program else [])):
        if not x.is_file():
            raise SystemExit("missing: %s" % x)
    starts = a.start or sorted(plan.glob("start-*.txt"))
    if not starts:
        raise SystemExit("no start-*.txt in %s" % repo.show(plan))
    for x in starts:
        check_arrangement(x, plan)
    folder = repo.new_work_dir("fold-search")
    program = a.program.resolve() if a.program else compiled(folder)
    for i, x in enumerate(starts):
        shutil.copyfile(x, folder / ("start-%d.txt" % (i + 1)))
    searches = [Search(program, folder, plan, "start-%d.txt" % (i % len(starts) + 1), a.seed + i) for i in range(a.processes)]
    try:
        ask(searches, "large", a.large)
        energy = [0.0] * len(searches)
        if not a.again:
            found = ask(searches, "branch", a.branch)
            energy = [x[0] for x in found]
            print("%s  tried %d branches.  The best energies: %s" % (
                time.strftime("%H:%M:%S"), sum(x[1] for x in found), " ".join("%.2f" % x for x in sorted(energy))), flush=True)
        first = searches[energy.index(min(energy))]
        first.tell("save", "branch.txt")
        first.answer()
        ask(searches, "load", "branch.txt")
        right = [sum(x) / len(x) for x in zip(*ask(searches, "measure", 10))]
        weights = [min(4.0, max(0.6, 1 + 0.25 * math.log((1 - p) / p))) for p in (min(max(p, 1e-6), 0.9999) for p in right)]
        seldom = sorted((p, g) for g, p in enumerate(right))[:12]
        print("the groups that are seldom right: " + " ".join("%d:%.2g" % (g, p) for p, g in seldom), flush=True)
        hard = seldom[0][0] < 0.001
        if hard:
            print("Number %d was hardly ever right, perhaps never.  A solution in this branch is hard to find or impossible." %
                  seldom[0][1], flush=True)
        ask(searches, "weights", *("%.4f" % w for w in weights))
        n = len(searches)
        temperatures = [a.hot * (a.cold / a.hot) ** (i / (n - 1)) for i in range(n)]
        lowest = temper(searches, temperatures, time.monotonic() + 60 * a.minutes, folder, plan)
    finally:
        for s in searches:
            s.p.kill()
    if lowest:
        print("the best arrangement has %d wrong groups: %s" % (lowest, repo.show(folder / "best.txt")))
        if hard:
            print("Do not go on from there.  Begin again without --again, for example with --seed %d." % (a.seed + 100))
        else:
            print("To go on from there: --again --start %s  If that finds nothing better, begin again with another --seed." %
                  repo.quoted(repo.show(folder / "best.txt")))
        return 1
    (folder / "best.txt").replace(folder / "solution.txt")
    print("written: %s" % repo.show(folder / "solution.txt"))
    return 0


if __name__ == "__main__":
    repo.run(main)
