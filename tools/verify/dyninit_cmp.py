# -*- coding: utf-8 -*-
"""Pairs the static initializers in the CRT tables of both images (__xc_a to __xc_z).  Read-only.

No code calls these functions; only the table refers to them.  So fpair.py cannot pair them, and fcmp.tsv does not list them.
Method:
  1. Our table is found from ___xc_a and ___xc_z in the map.  The table of the original is the run of .text pointers in
     .rdata that contains the address of a known initializer.
  2. The signature of a function is its text without addresses (the loose keys of fcmp.norm).  Equal signatures are
     aligned in order first.  The rest is paired by similarity, with a bonus for references to the same data, without
     regard to the order.
  3. fcmp.compare checks every pair strictly, including references.  The results mean the same as in fcmp.tsv (M, m, O, D).

usage: python -I -B -X utf8 dyninit_cmp.py <folder> <address of any function in the original table (hex)>
           <out.tsv> <summary.txt>
  <folder> : the output folder of verify.py, such as work/verify.  verify.py uses the address 64FF40.
"""
import bisect
import collections
import difflib
import io
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import repo  # noqa: E402
import fcmp                # noqa: E402

args = repo.arguments(__doc__, 4)
tag, seed_o, out_path, sum_path = args[0], int(args[1], 16), args[2], args[3]

w = fcmp.World(tag)
fcmp.learn_and_run(w)
pe_n, pe_o = w.ours.pe, w.orig.pe


def is_text(side, v):
    return side.cls(v) == 'T'


# ---- our table
xa, xz = w.name_addr['___xc_a'], w.name_addr['___xc_z']
tab_n = [struct.unpack('<I', pe_n.read(a, 4))[0] for a in range(xa, xz, 4)]
tab_n = [v for v in tab_n if v]

# ---- table of the original: find the seed address in .rdata or .data and extend to both sides up to a zero
tab_o, tab_o_va = None, None
pat = struct.pack('<I', seed_o)
for s in pe_o.sections:
    if s.name not in ('.rdata', '.data'):
        continue
    d = pe_o.data[s.raw_off:s.raw_off + s.raw_size]
    i = d.find(pat)
    while i >= 0:
        if i % 4 == 0:
            lo = i
            while lo >= 4 and is_text(w.orig, struct.unpack_from('<I', d, lo - 4)[0]):
                lo -= 4
            hi = i
            while hi + 4 <= len(d) - 4 and is_text(w.orig, struct.unpack_from('<I', d, hi + 4)[0]):
                hi += 4
            cand = [struct.unpack_from('<I', d, k)[0] for k in range(lo, hi + 4, 4)]
            if tab_o is None or len(cand) > len(tab_o):
                tab_o, tab_o_va = cand, pe_o.image_base + s.vaddr + lo
        i = d.find(pat, i + 1)
if tab_o is None:
    raise SystemExit('original table not found')


# ---- range and signature of each function
def rng_o(a):
    s, e, t = w.orig_range(a)
    if e <= s or e - s > 0x4000:
        e = s + 0x4000
    return s, e, max(t, e)


def rng_n(a):
    return w.ours_range(a, None)


def body(side, a, rng):
    s, e, t = rng(a)
    ins = side.insns(s, e)
    # up to the first ret or jmp that is followed by int3 or the end (used if the range of the original function is unknown)
    out = []
    for k, x in enumerate(ins):
        out.append(x)
        if x[2] in ('ret', 'jmp') and (k + 1 >= len(ins) or ins[k + 1][2] == 'int3'):
            break
    out = fcmp.strip_pad(out)
    keys, refs = fcmp.norm(side, out, s, t)
    size = (out[-1][0] + out[-1][1] - s) if out else 0
    return keys, refs, size


Info = collections.namedtuple('Info', 'addr keys refs size')
fo = [Info(a, *body(w.orig, a, rng_o)) for a in tab_o]
fn = [Info(a, *body(w.ours, a, rng_n)) for a in tab_n]


def name_n(a):
    return fcmp.undname(w.addr_names[a][0]) if a in w.addr_names else '%x' % a


def datarefs_o(f):
    return set(v for r in f.refs for v in r if w.orig.cls(v) in ('R', 'D'))


def datarefs_n(f):
    out = set()
    for r in f.refs:
        for v in r:
            if w.ours.cls(v) not in ('R', 'D'):
                continue
            if v in w.a2a:
                out.add(w.a2a[v])
                continue
            base, off, nm = w.ours_sym(v)
            if nm is not None and base in w.s2a:
                out.add(w.s2a[base] + off)
    return out


# ---- alignment
sig_o = [hash(tuple(f.keys)) for f in fo]
sig_n = [hash(tuple(f.keys)) for f in fn]
pair = {}  # index in the original -> our index
sm = difflib.SequenceMatcher(None, sig_o, sig_n, autojunk=False)
for tg, i1, i2, j1, j2 in sm.get_opcodes():
    if tg == 'equal':
        for k in range(i2 - i1):
            pair[i1 + k] = j1 + k
used = set(pair.values())
dro = [datarefs_o(f) for f in fo]
drn = [datarefs_n(f) for f in fn]
cands = []
for i, f in enumerate(fo):
    if i in pair:
        continue
    for j, g in enumerate(fn):
        if j in used:
            continue
        r = difflib.SequenceMatcher(None, f.keys, g.keys, autojunk=False).ratio()
        shared = len(dro[i] & drn[j])
        if shared or r >= 0.6:
            cands.append((min(2, shared) + r, r, shared, i, j))
how = {i: 'same' for i in pair}
for score, r, shared, i, j in sorted(cands, reverse=True):
    if i in pair or j in used:
        continue
    pair[i] = j
    used.add(j)
    how[i] = 'data' if shared else 'similar'

# ---- strict comparison
rows = []
cnt = collections.Counter()
for i, f in enumerate(fo):
    j = pair.get(i)
    if j is None:
        rows.append((i, f.addr, f.size, -1, 0, 0, '-', 0.0, '-', '(ours: none)', ''))
        cnt['orig only'] += 1
        continue
    g = fn[j]
    nm = name_n(g.addr)
    res = fcmp.compare(w, dict(orig=f.addr, ours=g.addr, name=nm, proc=None, src=None))
    rows.append((i, f.addr, f.size, j, g.addr, g.size, res['st'], res['ratio'], how[i], nm, '; '.join(res['notes'])))
    cnt[res['st']] += 1
only_n = [j for j in range(len(fn)) if j not in used]
cnt['ours only'] = len(only_n)

with io.open(out_path, 'w', encoding='utf-8', newline='\n') as g:
    g.write('idx_o\torig\tsize_o\tidx_n\tours\tsize_n\tst\tratio\thow\tname\tnotes\n')
    for r in rows:
        g.write('%d\t%X\t%d\t%d\t%X\t%d\t%s\t%.4f\t%s\t%s\t%s\n' % r)
    for j in only_n:
        g.write('-1\t0\t0\t%d\t%X\t%d\t-\t0.0000\t-\t%s\t(orig: none)\n' % (j, fn[j].addr, fn[j].size, name_n(fn[j].addr)))

with io.open(sum_path, 'w', encoding='utf-8', newline='\n') as g:
    g.write('dyninit_cmp.py  %s\n' % repo.show(tag))
    g.write('original table: from %X, %d entries; our table: %X to %X, %d entries\n' % (tab_o_va, len(tab_o), xa, xz, len(tab_n)))
    g.write('results: %s\n\n' % ', '.join('%s %d' % (k, cnt[k]) for k in sorted(cnt)))
    g.write('== in the order of the original (columns: index in the original, our index; * = our index is lower than that of the previous pair, so the order differs)\n')
    last = -1
    for i, oa, so, j, na, sn, st, ratio, hw, nm, note in rows:
        flag = ' '
        if j >= 0:
            if j < last:
                flag = '*'
            last = j
        g.write('%s%3d %X %5d | %3d %-6s %5d | %s %.2f %-7s %s\n' % (
            flag, i, oa, so, j, ('%X' % na) if na else '', sn, st, ratio, hw, nm[:70]))
        if note and st != 'M':
            g.write('          %s\n' % note[:200])
    g.write('\n== only on our side\n')
    for j in only_n:
        g.write('    %3d %X %5d %s\n' % (j, fn[j].addr, fn[j].size, name_n(fn[j].addr)[:90]))
print('orig', len(tab_o), 'ours', len(tab_n), dict(cnt))
