# -*- coding: utf-8 -*-
r"""Totals of the C++ exception-handling tables of whole images, found without the pairing table: every FuncInfo in .rdata
(magic 1993052x on a 4-byte boundary, plausible fields).  Read-only.

Prints for each image the number of FuncInfo records, unwind-map entries (with and without an action), try blocks and
catch handlers, and the bytes of these tables (36 + 8 * states + 20 * tries + 16 * handlers).  With two images the
difference of every total is printed too.  It shows how much of a size difference of .rdata the tables explain, including
functions that the pairing table does not know.

usage: python -I -B -X utf8 ehtotal.py <exe> [<exe> ...]
"""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import repo  # noqa: E402
from litcmp import Image  # noqa: E402

MAGICS = (0x19930520, 0x19930521, 0x19930522)
KEYS = ('funcinfo', 'states', 'with action', 'without action', 'tries', 'handlers', 'bytes')


def scan(path):
    img = Image(path)
    tot = dict.fromkeys(KEYS, 0)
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
            ok = True
            act = noact = handlers = 0
            for k in range(maxstate):
                t = img.read(punw + 8 * k, 8)
                if t is None:
                    ok = False
                    break
                to, a = struct.unpack('<iI', t)
                if to < -1 or to >= maxstate or (a and img.sec(a) != '.text'):
                    ok = False
                    break
                if a:
                    act += 1
                else:
                    noact += 1
            if not ok:
                continue
            for k in range(ntry):
                t = img.read(ptry + 20 * k, 20)
                if t is None:
                    ok = False
                    break
                lo, hi, ch, nc, ph = struct.unpack('<iiiiI', t)
                if nc > 64 or img.sec(ph) != '.rdata':
                    ok = False
                    break
                handlers += nc
            if not ok:
                continue
            tot['funcinfo'] += 1
            tot['states'] += maxstate
            tot['with action'] += act
            tot['without action'] += noact
            tot['tries'] += ntry
            tot['handlers'] += handlers
            tot['bytes'] += 36 + 8 * maxstate + 20 * ntry + 16 * handlers
    return tot


def main():
    res = [(p, scan(p)) for p in repo.arguments(__doc__, 1)]
    for p, t in res:
        print(p)
        print('   ' + ', '.join('%s %d' % (k, t[k]) for k in KEYS))
    if len(res) >= 2:
        a, b = res[0][1], res[1][1]
        print('first minus second: ' + ', '.join('%s %+d' % (k, a[k] - b[k]) for k in KEYS))


if __name__ == '__main__':
    repo.run(main)
