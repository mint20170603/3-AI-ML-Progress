# -*- coding: utf-8 -*-
r"""The alignment words between the exception-handling tables: where does one image have one that the other has not?
Read-only; the images are read as data and never executed.

The table area of an image (first to last FuncInfo) is a run of groups, one per function (unwind map, try-block map,
handler arrays, FuncInfo).  Here and there a piece that belongs to no table stands between two groups, mostly a 4-byte
zero word.  This tool
  1. finds the function that owns every FuncInfo: a "push <thunk>" in .text whose thunk loads that FuncInfo belongs to
     the function of the pairing table that contains the push;
  2. gives every FuncInfo the object of our side of the pairing table (for the original: the object of the paired
     function) and cuts the FuncInfo sequence of either image into runs of the same object;
  3. lists every piece with the objects in front of and behind it, and marks the pieces whose pair of objects does not
     occur in the other image; for the objects next to such a piece the functions of the runs are compared.

usage: python -I -B -X utf8 ehseg.py <fpair.tsv> <our exe> <original exe> [--out FILE]
In the output, 1051 means the original executable, version 1.0.0.1051.
"""
import bisect
import collections
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import repo  # noqa: E402
from litcmp import Image  # noqa: E402
from ehalign import records  # noqa: E402
from ehcmp import funcinfo_of  # noqa: E402
from ehgaps import pieces  # noqa: E402


def pushes(img):
    """FuncInfo address -> lowest address of a "push <thunk>" whose thunk loads that FuncInfo"""
    out = {}
    for name, va, vsize, raw, rsize in img.secs:
        if name != '.text':
            continue
        data = img.data[raw:raw + min(vsize, rsize)]
        lo, hi = va, va + len(data)
        cache = {}
        # "push <thunk>" (the usual prologue) and "mov eax, <thunk>; call __EH_prolog" (library code built without /GL)
        for op in (b'\x68', b'\xb8'):
            i = data.find(op)
            while i >= 0 and i + 6 <= len(data):
                h = struct.unpack_from('<I', data, i + 1)[0]
                if lo <= h < hi and (op == b'\x68' or data[i + 5] == 0xE8):
                    if h not in cache:
                        cache[h] = funcinfo_of(img, h)
                    fi = cache[h]
                    if fi is not None and (fi not in out or va + i < out[fi]):
                        out[fi] = va + i
                i = data.find(op, i + 1)
    return out


def group_size(img, rec):
    a, maxstate, ntry, punw, ptry = rec
    n = 36 + 8 * maxstate
    for k in range(ntry):
        t = img.read(ptry + 20 * k, 20)
        if t is None:
            continue
        n += 20
        nc = struct.unpack('<iiiiI', t)[3]
        if 0 < nc <= 64:
            n += 16 * nc
    return n


def side(path, starts, rows, col):
    """per FuncInfo in address order: (address, record, row of the pairing table or None)"""
    img = Image(path)
    recs = records(path)
    push = pushes(img)
    out = []
    for rec in recs:
        row = None
        p = push.get(rec[0])
        if p is not None:
            i = bisect.bisect_right(starts, p) - 1
            if i >= 0:
                r = rows[i]
                if p < starts[i] + r[col]:
                    row = r
        out.append((rec[0], rec, row, group_size(img, rec)))
    lo, hi, pcs = pieces(path)
    return img, out, pcs


def runs(seq):
    out = []
    for a, rec, row, size in seq:
        obj = row['obj'] if row else '?'
        if out and out[-1][0] == obj:
            out[-1][1].append((a, rec, row, size))
        else:
            out.append([obj, [(a, rec, row, size)]])
    return out


def main():
    args = repo.arguments(__doc__, 3)
    outp = None
    if '--out' in args:
        i = args.index('--out')
        outp = args[i + 1]
        del args[i:i + 2]
    fpair, ours, orig = args[:3]
    rows_n, rows_o = [], []
    with open(fpair, encoding='utf-8') as f:
        head = f.readline().rstrip('\n').split('\t')
        for line in f:
            p = line.rstrip('\n').split('\t')
            d = dict(zip(head, p))
            try:
                d['a_n'] = int(d['ours'], 16) if d['ours'] else None
                d['a_o'] = int(d['orig'], 16) if d['orig'] else None
                d['s_n'] = int(d['size_n']) if d['size_n'] else 0
                d['s_o'] = int(d['size_o']) if d['size_o'] else 0
            except ValueError:
                continue
            if d['a_n'] is not None:
                rows_n.append(d)
            if d['a_o'] is not None:
                rows_o.append(d)
    rows_n.sort(key=lambda d: d['a_n'])
    rows_o.sort(key=lambda d: d['a_o'])
    lines = []

    def say(s=''):
        lines.append(s)

    res = []
    for label, path, rows, key, col in (('ours', ours, rows_n, 'a_n', 's_n'), ('1051', orig, rows_o, 'a_o', 's_o')):
        starts = [d[key] for d in rows]
        img, seq, pcs = side(path, starts, rows, col)
        owned = sum(1 for x in seq if x[2])
        say('%s: FuncInfo %d, owner found for %d; pieces between the tables %d (4-byte ones %d)' % (
            label, len(seq), owned, len(pcs), sum(1 for x in pcs if x[1] == 4)))
        res.append((label, img, seq, pcs, runs(seq)))

    # the pieces: object in front of / behind every piece
    info = []
    for label, img, seq, pcs, rr in res:
        addrs = [x[0] for x in seq]
        lst = []
        for a, n, hx in pcs:
            i = bisect.bisect_left(addrs, a)
            before = seq[i - 1] if i > 0 else None
            after = seq[i] if i < len(seq) else None
            ob = before[2]['obj'] if before and before[2] else '?'
            oa = after[2]['obj'] if after and after[2] else '?'
            nb = before[2]['name'] if before and before[2] else '?'
            na = after[2]['name'] if after and after[2] else '?'
            lst.append((a, n, ob, oa, nb, na))
        info.append(lst)
    keys = [collections.Counter((x[2], x[3]) for x in lst) for lst in info]
    for k, (label, img, seq, pcs, rr) in enumerate(res):
        other = keys[1 - k]
        mine = collections.Counter()
        say()
        say('== %s: pieces whose pair of objects does not occur (as often) in the other image' % label)
        for a, n, ob, oa, nb, na in info[k]:
            mine[(ob, oa)] += 1
            if mine[(ob, oa)] > other[(ob, oa)]:
                say('   %06X  %3d bytes  %s | %s' % (a, n, ob, oa))
                say('            behind  %s' % nb[:110])
                say('            before  %s' % na[:110])
    # runs: objects that are cut into several runs
    for label, img, seq, pcs, rr in res:
        cnt = collections.Counter(r[0] for r in rr)
        say()
        say('== %s: %d runs of the same object; objects in more than one run: %d' % (
            label, len(rr), sum(1 for o in cnt if cnt[o] > 1)))
        pos = 0
        for obj, items in rr:
            if cnt[obj] > 1 or obj == '?':
                ntry = sum(x[1][2] for x in items)
                size = sum(x[3] for x in items)
                nm = items[0][2]['name'] if items[0][2] else '?'
                say('   #%-4d %06X  %-44s  FuncInfo %3d  tries %2d  bytes %5d  first: %s' % (
                    pos, items[0][0], obj[:44], len(items), ntry, size, nm[:70]))
            pos += len(items)
    # per object: FuncInfo + tries (the parity decides whether an alignment word follows), ours against 1051
    say()
    say('== objects whose runs differ: number of FuncInfo / tries / bytes (ours | 1051), first run of the object')
    first = []
    for label, img, seq, pcs, rr in res:
        d = collections.OrderedDict()
        for obj, items in rr:
            if obj not in d:
                d[obj] = items
        first.append(d)
    for obj in first[0]:
        a = first[0][obj]
        b = first[1].get(obj)
        if b is None:
            say('   %-44s only in ours' % obj[:44])
            continue
        ka = (len(a), sum(x[1][2] for x in a), sum(x[3] for x in a))
        kb = (len(b), sum(x[1][2] for x in b), sum(x[3] for x in b))
        if ka != kb:
            na = set(x[2]['name'] for x in a if x[2])
            nb = set(x[2]['name'] for x in b if x[2])
            say('   %-44s %3d / %2d / %5d | %3d / %2d / %5d' % ((obj[:44],) + ka + kb))
            for nm in sorted(na - nb):
                say('        only in our run:   %s' % nm[:100])
            for nm in sorted(nb - na):
                say('        only in 1051 run:  %s' % nm[:100])
    text = '\n'.join(lines) + '\n'
    if outp:
        with open(outp, 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
        print('\n'.join(lines[:3]))
        print('written to %s (%d lines)' % (outp, len(lines)))
    else:
        sys.stdout.write(text)


if __name__ == '__main__':
    repo.run(main)
