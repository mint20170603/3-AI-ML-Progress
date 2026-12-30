"""Finds the least number of changes exactly, by going through cases.  Used by name_gaps.py, which explains the question.

The method
  For a limit of L changes, one pass along the numbers finds for every name and every cost up to L the shifts that can be
  reached.  If none is left at the last name, no solution has L changes or fewer.  Otherwise the way back gives a cheapest
  solution of this simpler question, which does not ask for the original's order.
  If its members do not follow the original's order, there are two of them of which the first must be looked up before the
  second, but the second one has the higher rank.  Take any border between the two ranks.  In every correct solution, either
  the first one and all members behind it stay below the border, or it and all members in front of it do not.  Both cases
  exclude the solution at hand, so the search goes on with smaller sets until it has a correct solution or no case is left.

  The rank of a name is its number mod 64.  Between equal ones, the higher number comes first.  The rank of a member is the
  highest one of its names.  So if a member has several names, the second case is divided further: the first name of it that
  reaches the border.

  A set of shifts is a number with 64 bits.  The sets for all costs stand side by side in one large number, so that a change
  of all of them takes a few operations.
"""
import multiprocessing
import time

M = 64
FULL = (1 << M) - 1             # the set of all shifts


def turn(shifts, k):
    """The set after a change by k"""
    k %= M
    return (shifts << k | shifts >> (M - k)) & FULL if k else shifts


class Cases:
    """numbers: of the needed names, rising.  groups: for each library, the members in the original's order, each as a list of
    indexes into numbers.  less, most, free: for each name, how many numbers there can be fewer or more in front of it, and
    how many fewer cost nothing.  Everything else costs one."""

    def __init__(self, numbers, groups, less, most, free):
        self.numbers, self.groups, self.count = numbers, groups, len(numbers)
        self.less, self.most, self.free = less, most, free
        self.low = [[turn((1 << t) - 1, -n) for t in range(M + 1)] for n in numbers]        # shifts to a remainder below t
        self.limit = None

    def prepare(self, limit):
        """Everything that depends on the limit only"""
        if limit == self.limit:
            return
        self.limit, self.every = limit, sum(1 << M * c for c in range(limit + 1))           # one bit for each cost
        self.all, self.last = self.every * FULL, M * limit
        self.high = [self.every * (FULL ^ (1 << k) - 1) for k in range(M)]
        self.rest = [self.every * ((1 << k) - 1) for k in range(M)]
        self.plans = []
        for less, most, free in zip(self.less, self.most, self.free):
            free = min(free, less, M - 1)
            self.plans.append((self.steps(free), self.steps(min(less - free, limit, M - 1)), self.steps(min(most, limit, M - 1))))

    @staticmethod
    def steps(most):
        """Numbers whose sums give everything from 0 to most"""
        out, sum_ = [], 0
        while sum_ < most:
            out.append(min(sum_ + 1, most - sum_))
            sum_ += out[-1]
        return out

    def turn_all(self, sets, k):
        """turn() for the sets of all costs"""
        k %= M
        return sets << k & self.high[k] | sets >> (M - k) & self.rest[k]

    def pass_on(self, sets, i):
        """The sets for all costs, from the name in front of i to name i"""
        free, down, up = self.plans[i]
        less = more = sets
        for k in free:
            less |= self.turn_all(less, -k)
        for k in down:
            less |= self.turn_all(less, -k) << M * k & self.all
        for k in up:
            more |= self.turn_all(more, k) << M * k & self.all
        return less | more

    def forward(self, allowed):
        """For every name the sets for all costs, or None if the last name cannot be reached"""
        sets = allowed[0] * self.every
        rows = [sets]
        for i in range(1, self.count):
            sets = self.pass_on(sets, i) & allowed[i] * self.every
            if not sets >> self.last:
                return None
            rows.append(sets)
        return rows

    def before(self, sets, i, shift, left):
        """(cost, shift of the name in front of i) of a cheapest change"""
        less, most, free = self.less[i], self.most[i], self.free[i]
        for cost in range(left + 1):
            here = sets >> M * (left - cost)
            if cost <= most and here >> (shift - cost) % M & 1:
                return cost, (shift - cost) % M
            for k in range(1, free + 1) if not cost else (cost + free,):
                if k <= less and here >> (shift + k) % M & 1:
                    return cost, (shift + k) % M
        raise ValueError("no way back")

    def back(self, rows):
        """(cost, shifts) of a cheapest way"""
        cost = next(c for c in range(self.limit + 1) if rows[-1] >> M * c & FULL)
        here = rows[-1] >> M * cost & FULL
        left, shifts = cost, [(here & -here).bit_length() - 1]
        for i in range(self.count - 1, 0, -1):
            k, shift = self.before(rows[i - 1], i, shifts[-1], left)
            left -= k
            shifts.append(shift)
        return cost, shifts[::-1]

    def below(self, i, border):
        """The shifts at which the rank of name i is below the border"""
        return self.low[i][min(max((border - i + self.count - 1) // self.count, 0), M)]

    def ranks(self, group, shifts):
        return [max((self.numbers[i] + shifts[i]) % M * self.count + i for i in member) for member in group]

    def wrong(self, shifts):
        """(group, the first one of two members in the wrong order, border), or None"""
        worst, found = 0, None
        for group in self.groups:
            ranks = self.ranks(group, shifts)
            low, at = ranks[0], 0
            for k, r in enumerate(ranks):
                if r - low > worst:
                    worst, found = r - low, (group, at, (low + r + 1) // 2)
                if r < low:
                    low, at = r, k
        return found

    def divide(self, allowed, found):
        """The cases of allowed sets, of which none contains the solution with this pair"""
        group, at, border = found
        first = allowed[:]
        for member in group[at:]:
            for i in member:
                first[i] &= self.below(i, border)
        out = [first]
        for k, i in enumerate(group[at]):
            case = allowed[:]
            for j in group[at][:k]:
                case[j] &= self.below(j, border)
            for j in [i] + [member[0] for member in group[:at] if len(member) == 1]:
                case[j] &= FULL ^ self.below(j, border)
            out.append(case)
        return [case for case in out if all(case)]

    def search(self, todo, limit, end, most=None):
        """Goes through the open cases, at most so many of them.  A case is a list with the allowed shifts of every name.  Returns
        ((cost, shifts) with at most limit changes or None, the open cases that are left, how many it looked at).  Without a
        solution and without open cases, there is no solution."""
        self.prepare(limit)
        todo, cases = list(todo), 0
        while todo and cases != most and time.time() < end:
            allowed = todo.pop()
            cases += 1
            rows = self.forward(allowed)
            if rows:
                cost, shifts = self.back(rows)
                found = self.wrong(shifts)
                if not found:
                    return (cost, shifts), [], cases
                todo += self.divide(allowed, found)
        return None, todo, cases


WORK = []


def begin(*task):
    WORK[:] = [Cases(*task)]


def part(job):
    return WORK[0].search(*job)


def least(task, low, high, seconds, processes, show=None):
    """Tries low, low + 1, ... high.  Returns (the first number that is not excluded, (cost, shifts) or None).  task: the
    arguments of Cases.  With several processes, the first cases are still looked at here: usually that is enough."""
    began, work, pool = time.time(), Cases(*task), None
    end = began + seconds
    try:
        for limit in range(low, high + 1):
            best, todo, cases = work.search([[FULL] * work.count], limit, end, 300 if processes > 1 else None)
            while todo and not best and time.time() < end and processes > 1:
                pool = pool or multiprocessing.Pool(processes, begin, task)
                size = max(len(todo) // (8 * processes), 1)
                jobs = [(todo[k:k + size], limit, end, 100 * size) for k in range(0, len(todo), size)]
                todo = []
                for result, left, n in pool.imap_unordered(part, jobs):
                    cases += n
                    todo += left
                    best = best or result
            if show:
                show("%6.0f s: %d changes: %s (%d cases)" % (
                    time.time() - began, limit, "a solution" if best else "not all cases" if todo else "no solution", cases))
            if best or todo:
                return limit, best
    finally:
        if pool:
            pool.terminate()
    return high + 1, None
