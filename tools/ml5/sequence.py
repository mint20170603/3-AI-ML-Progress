"""Helpers for comparing two orders of the same items, used by the other tools in this folder."""
import bisect
import difflib
from collections import Counter


def longest_increasing(values):
    """The positions of one longest strictly increasing subsequence."""
    tails, last, previous = [], [], []
    for i, x in enumerate(values):
        k = bisect.bisect_left(tails, x)
        previous.append(last[k - 1] if k else -1)
        tails[k:k + 1] = [x]
        last[k:k + 1] = [i]
    found = []
    i = last[-1] if last else -1
    while i >= 0:
        found.append(i)
        i = previous[i]
    return set(found)


def moves(a, b):
    """How many of the common items would have to move to turn the order of a into that of b.

    No list may hold an item twice, see numbered().  Items of only one list do not count: report common() beside the result.
    """
    place = {k: i for i, k in enumerate(b)}
    if len(place) != len(b) or len(set(a)) != len(a):
        raise ValueError("an item stands twice in one list")
    shared = [place[k] for k in a if k in place]
    return len(shared) - len(longest_increasing(shared))


def common(a, b):
    """How many items both lists have."""
    return len(set(a) & set(b))


def numbered(keys):
    """Makes equal keys different: the first, second, third occurrence of a key."""
    seen = Counter()
    for k in keys:
        seen[k] += 1
        yield k, seen[k]


def differences(a, b):
    """The places where two lists differ: (start in a, items of a, start in b, items of b)."""
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag != "equal":
            yield i1, a[i1:i2], j1, b[j1:j2]


def short(items, width=70):
    """A list of names for one line of output."""
    text = " ".join(items)
    if len(text) <= width:
        return text or "-"
    shown = text[:width].rsplit(" ", 1)[0]
    return "%s ... (%d)" % (shown, len(items))
