# -*- coding: utf-8 -*-
r"""How large is the part of .text that holds the exception-handling code (unwind funclets, catch blocks, handler thunks),
and how large is the rest?  Read-only.

For every image: the lowest and the highest address that an unwind map or a handler array of any FuncInfo points to, the
start and the end of .text, and from these the size of the code in front of the funclet area and of the area itself.  With
two images the differences are printed.  A difference of the whole section that is in the funclet area comes from the order
or alignment of the funclets, not from missing or extra functions.

usage: python -I -B -X utf8 ehtext.py <exe> [<exe>]
"""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import repo  # noqa: E402
from litcmp import Image  # noqa: E402
from ehalign import records  # noqa: E402


def measure(path):
    img = Image(path)
    lo, hi = None, None
    n = 0
    for a, maxstate, ntry, punw, ptry in records(path):
        for k in range(maxstate):
            b = img.read(punw + 8 * k, 8)
            if b is None:
                continue
            act = struct.unpack('<iI', b)[1]
            if act and img.sec(act) == '.text':
                n += 1
                lo = act if lo is None or act < lo else lo
                hi = act if hi is None or act > hi else hi
        for k in range(ntry):
            t = img.read(ptry + 20 * k, 20)
            if t is None:
                continue
            l1, h1, ch, nc, ph = struct.unpack('<iiiiI', t)
            for j in range(nc if 0 < nc <= 64 else 0):
                h = img.read(ph + 16 * j, 16)
                if h is None:
                    continue
                addr = struct.unpack('<IIiI', h)[3]
                if addr and img.sec(addr) == '.text':
                    n += 1              # catch blocks stand inside their function, not in the funclet area:
                    #                     they are counted but do not move the limits of the area
    for name, va, vsize, raw, rsize in img.secs:
        if name == '.text':
            return dict(path=path, start=va, end=va + vsize, lo=lo, hi=hi, n=n)
    return None


def main():
    res = [measure(p) for p in repo.arguments(__doc__, 1)]
    for r in res:
        print('%s' % r['path'])
        print('   .text %06X..%06X (%d bytes); funclets / catch blocks referenced: %d, lowest %06X, highest %06X' % (
            r['start'], r['end'], r['end'] - r['start'], r['n'], r['lo'], r['hi']))
        print('   in front of the lowest funclet: %d bytes;  from the lowest funclet to the end: %d bytes' % (
            r['lo'] - r['start'], r['end'] - r['lo']))
    if len(res) == 2:
        a, b = res
        print('first minus second: whole section %+d, in front of the funclets %+d, funclet area %+d' % (
            (a['end'] - a['start']) - (b['end'] - b['start']), (a['lo'] - a['start']) - (b['lo'] - b['start']),
            (a['end'] - a['lo']) - (b['end'] - b['lo'])))


if __name__ == '__main__':
    repo.run(main)
