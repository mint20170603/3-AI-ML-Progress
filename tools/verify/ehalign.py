# -*- coding: utf-8 -*-
r"""Where do the exception-handling tables of two images drift apart?  Read-only.

Lists every FuncInfo of both images in address order (found as in ehtotal.py) and walks the two lists side by side.  As
long as the k-th records have the same shape (maxState, tries), the difference of their addresses is the shift at that
point.  Every change of the shift is printed with the records around it.  Where the shapes differ, the two records are
printed and the walk goes on (the lists have the same length when the totals agree).

usage: python -I -B -X utf8 ehalign.py <our exe> <original exe> [--max N]
In the output, 1051 means the original executable, version 1.0.0.1051.
"""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import repo  # noqa: E402
from litcmp import Image  # noqa: E402

MAGICS = (0x19930520, 0x19930521, 0x19930522)


def records(path):
    img = Image(path)
    out = []
    for name, va, vsize, raw, rsize in img.secs:
        if name != '.rdata':
            continue
        data = img.data[raw:raw + min(vsize, rsize)]
        for off in range(0, len(data) - 36, 4):
            magic = struct.unpack_from('<I', data, off)[0]
            if magic not in MAGICS:
                continue
            magic, maxstate, punw, ntry, ptry, nip, pip, pes, flags = struct.unpack_from('<9I', data, off)
            if maxstate > 4096 or ntry > 512 or nip != 0 or pip != 0:
                continue
            if maxstate and img.sec(punw) != '.rdata':
                continue
            if ntry and img.sec(ptry) != '.rdata':
                continue
            if not maxstate and not ntry:
                continue
            out.append((va + off, maxstate, ntry, punw, ptry))
    return out


def main():
    args = repo.arguments(__doc__, 2)
    mx = 40
    if '--max' in args:
        i = args.index('--max')
        mx = int(args[i + 1])
        del args[i:i + 2]
    a, b = records(args[0]), records(args[1])
    print('FuncInfo records: ours %d, 1051 %d' % (len(a), len(b)))
    if a and b:
        print('first: ours %06X / 1051 %06X;  last: ours %06X / 1051 %06X' % (a[0][0], b[0][0], a[-1][0], b[-1][0]))
    shift = None
    shown = 0
    for k, (ra, rb) in enumerate(zip(a, b)):
        if ra[1:3] != rb[1:3]:
            if shown < mx:
                print('  #%d shapes differ: ours %06X states %d tries %d | 1051 %06X states %d tries %d' % (
                    k, ra[0], ra[1], ra[2], rb[0], rb[1], rb[2]))
                shown += 1
            continue
        s = rb[0] - ra[0]
        us = (rb[3] - ra[3]) if ra[1] else None
        if s != shift:
            if shown < mx:
                print('  #%d shift %+d (was %s)  ours %06X / 1051 %06X  states %d tries %d%s' % (
                    k, s, 'none' if shift is None else '%+d' % shift, ra[0], rb[0], ra[1], ra[2],
                    '' if us is None else '  unwind map shift %+d' % us))
                shown += 1
            shift = s
    print('changes / mismatches shown: %d' % shown)


if __name__ == '__main__':
    repo.run(main)
