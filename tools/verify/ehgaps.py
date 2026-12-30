# -*- coding: utf-8 -*-
r"""What lies between the exception-handling tables?  Read-only.

Inside the range from the first to the last FuncInfo of an image, marks every byte that belongs to a FuncInfo, an unwind
map, a try-block map or a handler array, and lists the remaining pieces (address, length, first words).  With two images
the totals and the numbers of pieces of each length are compared.  A length that occurs more often in one image tells what
kind of record that image has more of (throw information, catchable types and so on).

usage: python -I -B -X utf8 ehgaps.py <exe> [<exe>] [--list N]
  --list N : print the first N pieces of every image (default 0)
"""
import collections
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import repo  # noqa: E402
from litcmp import Image  # noqa: E402
from ehalign import records  # noqa: E402


def pieces(path):
    img = Image(path)
    recs = records(path)
    lo = recs[0][0]
    hi = recs[-1][0] + 36
    cov = bytearray(hi - lo)

    def mark(a, n):
        if lo <= a and a + n <= hi:
            for i in range(a - lo, a - lo + n):
                cov[i] = 1

    for a, maxstate, ntry, punw, ptry in recs:
        mark(a, 36)
        if maxstate:
            mark(punw, 8 * maxstate)
        for k in range(ntry):
            t = img.read(ptry + 20 * k, 20)
            if t is None:
                continue
            mark(ptry + 20 * k, 20)
            l1, h1, ch, nc, ph = struct.unpack('<iiiiI', t)
            if 0 < nc <= 64:
                mark(ph, 16 * nc)
    out = []
    i = 0
    n = len(cov)
    while i < n:
        if cov[i]:
            i += 1
            continue
        j = i
        while j < n and not cov[j]:
            j += 1
        b = img.read(lo + i, min(j - i, 16)) or b''
        out.append((lo + i, j - i, b.hex()))
        i = j
    return lo, hi, out


def main():
    args = repo.arguments(__doc__, 1)
    nlist = 0
    if '--list' in args:
        i = args.index('--list')
        nlist = int(args[i + 1])
        del args[i:i + 2]
    res = []
    for p in args:
        lo, hi, out = pieces(p)
        tot = sum(x[1] for x in out)
        print('%s\n   range %06X..%06X (%d bytes); pieces outside the tables: %d, %d bytes' % (
            p, lo, hi, hi - lo, len(out), tot))
        for a, n, hx in out[:nlist]:
            print('      %06X  %5d  %s' % (a, n, hx))
        res.append(out)
    if len(res) == 2:
        ha = collections.Counter(x[1] for x in res[0])
        hb = collections.Counter(x[1] for x in res[1])
        print('piece lengths that occur a different number of times (length: first image / second image):')
        for k in sorted(set(ha) | set(hb)):
            if ha[k] != hb[k]:
                print('   %5d: %d / %d' % (k, ha[k], hb[k]))


if __name__ == '__main__':
    repo.run(main)
