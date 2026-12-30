"""Finds how many numbers an object of the original must have more or fewer, and where.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/ml5/name_gaps.py GraphicsBuild                           an object of the archived build
    python -I -B -X utf8 tools/ml5/name_gaps.py GraphicsBuild --build work/build        of a finished build
options:
    --seconds N             the time limit of each step (default: 300): the least number, the column "possible", --shifts, and
                            each group or pair of --absent and --pairs.  So all steps together can take much longer
    --shifts                also print the possible shifts of every needed name
    --absent                then test for each group of names that belong together: what if the original does not have them?
    --pairs                 the same for every two of these groups
    --most NAME=COUNT       allow at most COUNT changes directly in front of this needed name
    --free NAME=COUNT       up to COUNT numbers fewer in front of this needed name do not count, for example because you assume
                            that an earlier object of the original already has the names there
    --library NAME          only use the members of the libraries whose name contains NAME.  Give it as often as you need.
    --skip NAME             do not use the library member that this name brings in
    --log LOG               as for name_numbers.py
assumptions about the original, as for name_numbers.py: --add, --without, --with, --need, --names, --original

The question
  An object looks up the names that it needs by (number mod 64), see name_numbers.py.  If its library members come in another
  order in the original at every common shift, the numbers inside the object must have other distances there.  Every number
  that the original has more or fewer changes the shift of all names behind it by one.  How many such changes are needed at
  least?  A name takes one or two numbers, so this is not yet the number of names.  The original needs the same names.  So
  between two of them, it can have fewer numbers only as far as other names stand there.

The answer
  name_cases.py excludes 0 changes, then 1, then 2 and so on, until there is a solution.  So the number is exact.  If the time
  is over first, all smaller numbers are excluded, but the answer is only a bound: the exact number can be higher.  Then use
  --seconds to give it more time.  If no change is needed, the tool prints all shifts at which the order is
  right.  Otherwise there are usually many solutions with this number, and the tool prints one.
  The column "possible" has all changes in this place that any of them has.  Neighbouring places can often take over changes
  from each other.  Then --shifts tells more: if the shift of all names in a long part of the table is the same, the original
  has the same number of names there.  To test whether the original must differ in one place, use --most: if the number rises,
  the changes in other places cannot replace it.

How to use it
  If the original does not have a name with 2 numbers, the least number falls by 2 as soon as you take the name out.  If the
  original has it, the least number usually rises.  In one place, this cannot tell the names apart.  But the names of a group
  stand in several places, so for a group the answer is much clearer: -6 for a group with 6 numbers in 3 places means that
  each of its places has 2 numbers too many here.  Either the original does not have these names at all, or an earlier object
  has them already.  Values in between leave the question open.  A good value can also be a coincidence, above all in an
  object with few needed names.  So look how many of the other groups have such a value.  Everything depends on the assumption
  that the object brings in the same members in the original.  See load_order.py --owners.
"""
import argparse
import itertools
import multiprocessing
import os
import re
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "build"), str(HERE.parent / "verify"), str(HERE)]
import build  # noqa: E402
import name_cases  # noqa: E402
import name_numbers  # noqa: E402
import name_order  # noqa: E402
import repo  # noqa: E402
from name_cases import FULL, M  # noqa: E402

PROCESSES = max((os.cpu_count() or 2) - 1, 1)
HIGHEST = 40                    # times the number of needed names: more changes than this are never needed


class Progress:
    """Prints a line, but not more than one in a second"""

    def __init__(self):
        self.last = time.time()

    def __call__(self, text):
        if time.time() > self.last + 1:
            print(text, flush=True)
            self.last = time.time()


def groups_of(who, found, rows, places, libraries, skip):
    """{library: [[(name, number), ...] for each member with a known place, in the original's order]}"""
    groups = {}
    for m, by, _ in found.loaded:
        if by == who and m.lower() in found.places:
            need = found.wanted[who]
            groups.setdefault(name_numbers.FRAMEWORK, []).append(
                (found.places[m.lower()], [(s, n) for s, n in need.items() if found.library.get(s) == m]))
    members = {}
    for owner, library, item, symbol, number in rows:
        if owner == who and library.lower() != name_numbers.FRAMEWORK and places.get((who, library, item)) is not None:
            members.setdefault((library, item), []).append((symbol, number))
    for (library, item), names in members.items():
        groups.setdefault(library, []).append((places[who, library, item], names))
    used, out = set(), {}
    for g, items in groups.items():
        left = [names for _, names in sorted(items, key=lambda x: x[0]) if not any(s in skip for s, _ in names)]
        used |= {s for _, names in items for s, _ in names if s in skip}
        if len(left) > 1 and (not libraries or any(x.lower() in g.lower() for x in libraries)):
            out[g] = left
    if set(skip) - used:
        raise SystemExit("--skip: %s does not bring in a member with a known place" % ", ".join(sorted(set(skip) - used)))
    return out


class Question:
    """names: [(number, name)] that the object needs, rising.  order: for each library, the members in the original's order, each
    as a list of indexes into names.  most, free: see the options."""

    def __init__(self, names, order, most, free):
        self.names, self.order, self.most, self.free = names, order, most, free

    def task(self, gone=None):
        """The arguments of name_cases.Cases.  gone: {index of a needed name: numbers that are missing in front of it}"""
        numbers, less, sum_ = [], [], 0
        for i, (n, s) in enumerate(self.names):
            sum_ += (gone or {}).get(i, 0)
            numbers.append(n - sum_)
            other = numbers[i] - numbers[i - 1] - (2 if s.startswith("__imp_") else 1) if i else 0  # numbers of other names
            less.append(min(other, self.most[i], M - 1))
        return numbers, self.order, less, self.most, self.free

    def cost(self, i, change):
        """Of a change in front of name i"""
        return change if change >= 0 else max(-change - self.free[i], 0)

    def changes(self, shifts):
        """The change in front of every name.  The shifts are known modulo 64, so take the cheaper one of more and fewer."""
        less, out = self.task()[2], [0]
        for i in range(1, len(shifts)):
            up = (shifts[i] - shifts[i - 1]) % M
            both = [v for v in (up - M, up) if -less[i] <= v <= self.most[i]]
            out.append(min(both, key=lambda v: self.cost(i, v)))
        return out


def answer(job):
    """(key, a solution with at most so many changes or None, is it certain?)"""
    key, task, start, limit, end = job
    result, left, _ = name_cases.Cases(*task).search([start], limit, end)
    return key, result, not left


def exact(job):
    key, task, low, high, seconds = job
    return key, name_cases.least(task, low, high, seconds, 1)


def possible(q, limit, places, seconds):
    """{index: all changes in front of this name that a solution with at most so many changes has}, or None if time is over"""
    task, end = q.task(), time.time() + seconds
    numbers, order, less, most, free = task
    jobs = []
    for i in places:
        for v in range(-less[i], min(limit, most[i]) + 1):
            left = limit - q.cost(i, v)
            if left >= 0:
                fixed = [n + (v if k >= i else 0) for k, n in enumerate(numbers)]
                here = [[0 if k == i else x for k, x in enumerate(row)] for row in (less, most, free)]
                jobs.append(((i, v), (fixed, order, *here), [FULL] * len(numbers), left, end))
    return collect(jobs)


def possible_shifts(q, limit, seconds):
    """The same for the shifts of every name"""
    task, end, jobs = q.task(), time.time() + seconds, []
    for i in range(len(q.names)):
        for s in range(M):
            allowed = [FULL] * len(q.names)
            allowed[i] = 1 << s
            jobs.append(((i, s if s < M // 2 else s - M), task, allowed, limit, end))
    return collect(jobs)


def common_shifts(q):
    """All shifts at which the order is right if every name has the same one"""
    cases = name_cases.Cases(*q.task())
    return [s for s in range(M) if not cases.wrong([s] * len(q.names))]


def spread(function, jobs):
    """The results of all jobs, in any order"""
    if PROCESSES < 2 or not jobs:
        yield from map(function, jobs)
        return
    with multiprocessing.Pool(PROCESSES) as pool:
        yield from pool.imap_unordered(function, jobs, 4)


def collect(jobs):
    out = {}
    for (i, v), result, certain in spread(answer, jobs):
        if not result and not certain:
            return None
        if result:
            out.setdefault(i, []).append(v)
    return {i: sorted(values) for i, values in out.items()}


def ranges(values):
    """-3..-1, 2"""
    out = []
    for v in values:
        if out and out[-1][1] == v - 1:
            out[-1][1] = v
        else:
            out.append([v, v])
    return ", ".join("%+d" % a if a == b else "%+d..%+d" % (a, b) for a, b in out).replace("+0", "0")


NUMBER = r"\??(?:\d|[A-P]+@)"
TABLE = re.compile(r"\?\?_(?:R0\?A[UVTW]\d?|R1(?:%s){4}|R[234]|[78])(.*)" % NUMBER)


def group_name(name):
    """What a name belongs to: the function of a static variable or the class of a table"""
    try:
        m = TABLE.match(name)
        if m:
            return "tables of " + "::".join(reversed(name_order.Decorated(m[1]).qualified()))
        m = re.match(r"\?[$\w]+@\?%s\?(\?.*)" % NUMBER, name)
        if m:
            return "static variables of " + "::".join(reversed(name_order.scopes(m[1])[0]))
    except (IndexError, ValueError, name_order.Local, TypeError):
        pass
    return None


def together(rows, names):
    """{group: {index of the next needed name: numbers}} and {group: number of names}, for new names between the needed ones"""
    needed, places, count = {s for _, s in names}, {}, {}
    for number, taken, s in rows:
        what = group_name(s.name) if taken and s.name and s.name not in needed else None
        behind = next((i for i, (n, _) in enumerate(names) if n > number), None) if what else None
        if behind:                                      # not in front of the first or behind the last needed name
            p = places.setdefault(what, {})
            p[behind] = p.get(behind, 0) + taken
            count[what] = count.get(what, 0) + 1
    return places, count


def absent(q, rows, limit, seconds, several):
    """Prints how the least number changes without each group of names, or without several of them."""
    places, count = together(rows, q.names)
    jobs = []
    for groups in itertools.combinations([what for what in places if len(places[what]) > 1], several):
        gone = {i: sum(places[what].get(i, 0) for what in groups) for i in range(len(q.names))}
        sum_ = sum(gone.values())
        jobs.append((groups, q.task(gone), max(limit - sum_, 0), limit + sum_, seconds))
    print("\nwhat if the original does not have these names?  Without a change, the least number is %d" % limit)
    print("%8s %8s %6s %7s  %s" % ("change", "numbers", "names", "places", "names in more than one place"), flush=True)
    results = sorted(spread(exact, jobs), key=lambda x: (x[1][0], x[0]))
    for groups, (n, best) in results[:len(results) if several == 1 else 20]:
        print("%8s %8d %6d %7d  %s%s" % (
            "%+d" % (n - limit) if n != limit else "0", sum(sum(places[what].values()) for what in groups),
            sum(count[what] for what in groups), len({i for what in groups for i in places[what]}), " + ".join(groups),
            "" if best else " (at least)"))
    if not all(best for _, (_, best) in results):
        print('The time was over for the rows with "(at least)", so these numbers are only bounds.  --seconds gives more time.')
    if several > 1:
        count = Counter(n - limit for _, (n, _) in results)
        print("all %d pairs, change and number of pairs: %s" % (
            len(results), ", ".join("%+d: %d" % x for x in sorted(count.items()))))


def main():
    p = argparse.ArgumentParser(description="Finds how many numbers an object of the original must have more or fewer.")
    p.add_argument("object", help="its file name without .obj, or a part that no other name contains")
    p.add_argument("--build", type=Path, metavar="FOLDER", help="a finished build (default: the objects of the archived build)")
    p.add_argument("--log", type=Path, help="as for name_numbers.py")
    p.add_argument("--seconds", type=float, default=300, metavar="N", help="time limit of each step (default: 300)")
    p.add_argument("--shifts", action="store_true", help="also print the possible shifts of every needed name")
    p.add_argument("--absent", action="store_true", help="then test each group of names: what if the original does not have it?")
    p.add_argument("--pairs", action="store_true", help="the same for every two of these groups")
    p.add_argument("--library", metavar="NAME", action="append", default=[], help="only use libraries whose name contains NAME")
    p.add_argument("--skip", metavar="NAME", action="append", default=[], help="not the library member that this name brings in")
    p.add_argument("--most", metavar="NAME=COUNT", action="append", default=[],
                   help="allow at most COUNT changes directly in front of this name")
    p.add_argument("--free", metavar="NAME=COUNT", action="append", default=[],
                   help="up to COUNT numbers fewer in front of this name do not count")
    name_numbers.add_assumptions(p)
    a = p.parse_args()
    if a.log and not a.build:
        p.error("--log needs the folder of a build")
    tables = {}
    link = name_numbers.Link(a, lambda who, table, result: tables.__setitem__(who, [result[i] for i in sorted(result)]))
    who = [x for x, _, _ in link.found.spans if a.object.lower() in x.lower()]
    if len(who) != 1:
        raise SystemExit("%s: %s" % (a.object, "more than one object: %s" % ", ".join(who[:5]) if who else "no such object"))
    who, first = who[0], next(n for x, n, _ in link.found.spans if x == who[0])
    groups = groups_of(who, link.found, link.rows, link.places(), a.library, a.skip)
    if not groups:
        raise SystemExit("%s does not bring in two members of a library with known places in the original" % who)
    names = sorted((n, s) for members in groups.values() for member in members for s, n in member)
    index = {s: i for i, (_, s) in enumerate(names)}
    print("%s: %d members of %d libraries, %d names" % (who, sum(map(len, groups.values())), len(groups), len(names)))
    most, free = [M] * len(names), [0] * len(names)
    for option, values, limits in (("--most", a.most, most), ("--free", a.free, free)):
        for x in values:
            name, _, count = x.rpartition("=")
            if not index.get(name) or not count.isdigit() or int(count) >= M:
                raise SystemExit("%s %s: give a needed name, not the first one, and a number below %d" % (option, x, M))
            limits[index[name]] = int(count)
    q = Question(names, [[[index[s] for s, _ in member] for member in members] for members in groups.values()], most, free)
    number, best = name_cases.least(q.task(), 0, HIGHEST * len(names), a.seconds, PROCESSES, Progress())
    print("numbers that the original has more or fewer: %s %d%s" % (
        "exactly" if best else "at least", number, " (without the free ones)" if a.free else ""))
    if not best:
        print("The time is over, so this is only a bound: all smaller numbers are excluded, and the exact number can be higher.\n"
              "Repeat the command with more time, for example --seconds %d." % max(5 * a.seconds, 1500))
        return 0
    cost, shifts = best
    if not cost and not a.free:
        print("a common shift is enough: %s.  The order of these members is already right if 0 is one of them."
              % ranges(common_shifts(q)).replace("+", ""))
    changes = q.changes(shifts)
    places = [i for i in range(1, len(names)) if changes[i]]
    if places:
        values = possible(q, cost, places, a.seconds)
        print("one solution, with the shift %d in front of the first name:" % shifts[0])
        print("%8s %-14s %-20s %s" % ("change", "  possible", "between the numbers", "between the names"))
        for i in places:
            (before, last), (n, name) = names[i - 1], names[i]
            print("%+8d   %-12s +%-8d +%-8d  %s .. %s" % (
                changes[i], ranges(values[i]) if values else "?", before - first, n - first, last, name))
        if not values:
            print('The time for the column "possible" was over, so it is unknown.  --seconds gives it more time.')
        if a.shifts:
            print("\nthe possible shifts of the names, if the original has at most %d numbers more or fewer:" % cost)
            values = possible_shifts(q, cost, a.seconds)
            for i, (n, name) in enumerate(names) if values else ():
                print("  +%-6d %-40s %s" % (n - first, ranges(values[i]), name))
            if not values:
                print("The time for the possible shifts was over, so they are unknown.  --seconds gives them more time.")
    for several, wanted in ((1, a.absent), (2, a.pairs)):
        if wanted:
            absent(q, tables[who], cost, a.seconds, several)
    return 0


if __name__ == "__main__":
    repo.run(main)
