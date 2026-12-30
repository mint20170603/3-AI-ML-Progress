# -*- coding: utf-8 -*-
r"""The order of the exception-handling tables in two images, side by side.  Read-only.

Every FuncInfo of either image, in address order, gets its owner function (ehseg.py: a "push <thunk>" or "mov eax,
<thunk>; call" in .text whose thunk loads the FuncInfo) and, through the pairing table, a common name.  The two name
sequences are compared with difflib.  Every block that is not equal is printed with the names of both sides, and the
whole side-by-side list goes to --out.

usage: python -I -B -X utf8 ehorder.py <fpair.tsv> <our exe> <original exe> [--out FILE] [--max N]
In the output, 1051 means the original executable, version 1.0.0.1051.
"""
import difflib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import repo  # noqa: E402
import ehseg  # noqa: E402


def load(fpair):
    rows_n, rows_o = [], []
    with open(fpair, encoding='utf-8') as f:
        head = f.readline().rstrip('\n').split('\t')
        for line in f:
            d = dict(zip(head, line.rstrip('\n').split('\t')))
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
    return rows_n, rows_o


def main():
    args = repo.arguments(__doc__, 3)
    outp, mx = None, 60
    for opt in ('--out', '--max'):
        if opt in args:
            i = args.index(opt)
            if opt == '--out':
                outp = args[i + 1]
            else:
                mx = int(args[i + 1])
            del args[i:i + 2]
    fpair, ours, orig = args[:3]
    rows_n, rows_o = load(fpair)
    sides = []
    for path, rows, key, col in ((ours, rows_n, 'a_n', 's_n'), (orig, rows_o, 'a_o', 's_o')):
        img, seq, pcs = ehseg.side(path, [d[key] for d in rows], rows, col)
        sides.append((seq, pcs))
    names = []
    for k, (seq, pcs) in enumerate(sides):
        lst = []
        for a, rec, row, size in seq:
            if row and row.get('ours') and row.get('orig'):
                lst.append('%s @%s' % (row['name'], row['ours']))      # our address makes equal names distinct
            elif row:
                lst.append('(%s only) %s' % ('ours' if k == 0 else '1051', row['name']))
            else:
                lst.append('?%d/%d' % (rec[1], rec[2]))                 # no owner: only the shape is known
        names.append(lst)
    print('FuncInfo: ours %d (owner %d), 1051 %d (owner %d)' % (
        len(names[0]), sum(1 for x in sides[0][0] if x[2]), len(names[1]), sum(1 for x in sides[1][0] if x[2])))
    sm = difflib.SequenceMatcher(None, names[0], names[1], autojunk=False)
    ops = [o for o in sm.get_opcodes() if o[0] != 'equal']
    same = sum(j2 - j1 for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag == 'equal')
    print('in the same order: %d of %d; blocks that differ: %d' % (same, len(names[0]), len(ops)))
    lines = []
    for n, (tag, i1, i2, j1, j2) in enumerate(ops):
        lines.append('-- %s  ours #%d..%d (%d) | 1051 #%d..%d (%d)' % (tag, i1, i2, i2 - i1, j1, j2, j2 - j1))
        for i in range(i1, i2):
            a, rec, row, size = sides[0][0][i]
            lines.append('     ours %06X %2d/%d %-30s %s' % (a, rec[1], rec[2], (row['obj'] if row else '?')[:30],
                                                             names[0][i][:110]))
        for j in range(j1, j2):
            a, rec, row, size = sides[1][0][j]
            lines.append('     1051 %06X %2d/%d %-30s %s' % (a, rec[1], rec[2], (row['obj'] if row else '?')[:30],
                                                             names[1][j][:110]))
    shown = 0
    for s in lines:
        if s.startswith('-- '):
            shown += 1
            if shown > mx:
                break
        print(s)
    if outp:
        with open(outp, 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(lines) + '\n')
            f.write('\n== side by side (index, ours | 1051)\n')
            pads = [set(), set()]
            for k in (0, 1):
                addrs = [x[0] for x in sides[k][0]]
                import bisect
                for a, n, hx in sides[k][1]:
                    pads[k].add(bisect.bisect_left(addrs, a))
            for i in range(max(len(names[0]), len(names[1]))):
                a = sides[0][0][i] if i < len(names[0]) else None
                b = sides[1][0][i] if i < len(names[1]) else None
                f.write('%4d %s%s %06X %-28s %-60s | %s %06X %s\n' % (
                    i, '=' if a and b and names[0][i] == names[1][i] else ' ',
                    'P' if i in pads[0] else ' ', a[0] if a else 0, ((a[2]['obj'] if a and a[2] else '?'))[:28],
                    names[0][i][:60] if a else '', 'P' if i in pads[1] else ' ', b[0] if b else 0,
                    names[1][i][:60] if b else ''))
        print('written to %s' % outp)


if __name__ == '__main__':
    repo.run(main)
