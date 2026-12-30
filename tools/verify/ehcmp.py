# -*- coding: utf-8 -*-
r"""Do paired functions have the same C++ exception-handling tables?  Read-only; nothing is executed.

The instruction comparison (fcmp.py, fpair.py) masks addresses, and the unwind funclets and the handler thunk of a
function are in .text$x at the end of the code, outside the function itself.  So a pair with identical instructions can
still differ in its FuncInfo: which local is destroyed in which state, with which destructor, and which types a try block
catches.  This tool reads both images as data and compares, pair by pair:

  shape     magic, maxState, number of try blocks, EH flags, presence of an exception-specification list
  unwind    the toState of every unwind-map entry and whether it has an action
  funclet   the code of every unwind action, instruction by instruction: same mnemonics, same operands that are no
            addresses (frame offsets and so on); every code address (call or jmp target, pushed destructor) must be a pair
            of the pairing table.  A target that the table does not know on either side is counted separately ("unpaired
            target") and judged by the first bytes of the two targets.
  try       tryLow, tryHigh, catchHigh, number of handlers; per handler: adjectives, the decorated name of the caught
            type, the displacement of the catch object, the offset of the handler from the function start

The handler is found from the bytes of the prologue ("6A FF 68 <handler>" next to "64 A1 00 00 00 00" within the first 96
bytes, or any "68 <address>" whose target is a handler thunk), and FuncInfo from the handler thunk ("B8 <FuncInfo> E9
<rel32>" within 80 bytes).  SEH functions (__SEH_prolog4) are not covered, and a table is only reached through a pair:
the pairs of the archived build reach 884 of the 1,089 FuncInfo records.  ehtotal.py counts all of them without pairs;
ehalign.py and ehgaps.py show where the table areas of two images drift apart.

usage: python -I -B -X utf8 ehcmp.py <fpair.tsv> <our exe> <our raw.dis> <original exe> <original.dis>
        [--out FILE] [--sizes FILE] [--map OUR_MAP]
  --sizes FILE : per pair with such tables on either side, the byte size of the tables on both sides
  --map FILE   : our map, only used to print symbol names of call targets
In the output, 1051 means the original executable, version 1.0.0.1051.
"""
import bisect
import collections
import os
import re
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import repo  # noqa: E402
from litcmp import Image, load_dis  # noqa: E402

MAGICS = (0x19930520, 0x19930521, 0x19930522)
HEXN = re.compile(r'0x[0-9a-f]+')
MAPL = re.compile(r'^\s*[0-9a-f]{4}:[0-9a-f]{8}\s+(\S+)\s+([0-9a-f]{8})\s')


def find_handler(img, a, size):
    n = min(size, 96)
    if n < 13:
        return None
    b = img.read(a, n)
    if b is None:
        return None
    i = b.find(b'\x6a\xff\x68')
    while i >= 0:
        if i + 7 <= len(b):
            h = struct.unpack_from('<I', b, i + 3)[0]
            # 1051 / ours: push -1; push handler; mov eax, fs:[0].  The beta (no /GS): mov eax, fs:[0] comes first
            if img.sec(h) == '.text' and (b.find(b'\x64\xa1\x00\x00\x00\x00', i + 7, i + 7 + 24) >= 0 or
                                          b.find(b'\x64\xa1\x00\x00\x00\x00', max(0, i - 8), i) >= 0 or
                                          b.find(b'\x64\x89\x25\x00\x00\x00\x00', i + 7, i + 7 + 24) >= 0):
                return h
        i = b.find(b'\x6a\xff\x68', i + 1)
    # other prologue shapes: any "push <address>" whose target is a handler thunk that loads a valid FuncInfo
    i = b.find(b'\x68')
    while i >= 0 and i + 5 <= len(b):
        h = struct.unpack_from('<I', b, i + 1)[0]
        if img.sec(h) == '.text' and funcinfo_of(img, h) is not None:
            return h
        i = b.find(b'\x68', i + 1)
    return None


def funcinfo_of(img, h):
    b = img.read(h, 80) or img.read(h, 24)
    if b is None:
        return None
    i = b.find(b'\xb8')
    while i >= 0 and i + 6 <= len(b):
        fi = struct.unpack_from('<I', b, i + 1)[0]
        if b[i + 5] == 0xE9 and img.sec(fi) == '.rdata':
            m = img.read(fi, 4)
            if m is not None and struct.unpack('<I', m)[0] in MAGICS:
                return fi
        i = b.find(b'\xb8', i + 1)
    return None


def parse(img, fi):
    raw = img.read(fi, 36)
    if raw is None:
        return None
    magic, maxstate, punw, ntry, ptry, nip, pip, pes, flags = struct.unpack('<9I', raw)
    if magic < 0x19930521:
        pes = 0
    if magic < 0x19930522:
        flags = 0
    if maxstate > 4096 or ntry > 512:
        return None
    unw = []
    for k in range(maxstate):
        t = img.read(punw + 8 * k, 8)
        if t is None:
            return None
        unw.append(struct.unpack('<iI', t))
    tries = []
    for k in range(ntry):
        t = img.read(ptry + 20 * k, 20)
        if t is None:
            return None
        lo, hi, ch, nc, ph = struct.unpack('<iiiiI', t)
        if nc > 64:
            return None
        hs = []
        for j in range(nc):
            t = img.read(ph + 16 * j, 16)
            if t is None:
                return None
            adj, ptype, disp, addr = struct.unpack('<IIiI', t)
            tname = (img.cstr(ptype + 8) or b'') if ptype else b'...'
            hs.append((adj, tname.decode('latin-1'), disp, addr))
        tries.append((lo, hi, ch, hs))
    size = 36 + 8 * maxstate + 20 * ntry + 16 * sum(len(t[3]) for t in tries)
    return dict(magic=magic, maxstate=maxstate, unw=unw, tries=tries, pes=pes, flags=flags, size=size)


def walk(tx, order, a, limit=40):
    i = bisect.bisect_left(order, a)
    if i >= len(order) or order[i] != a:
        return None
    out = []
    while i < len(order) and len(out) < limit:
        t = ' '.join(tx[order[i]].split())
        out.append(t)
        mn = t.split(' ')[0] if t else ''
        if mn.startswith('ret') or mn == 'jmp':
            break
        i += 1
    return out


def main():
    args = repo.arguments(__doc__, 5)
    opt = {'--out': None, '--sizes': None, '--map': None}
    for k in list(opt):
        if k in args:
            i = args.index(k)
            opt[k] = args[i + 1]
            del args[i:i + 2]
    fpair, exe_n, dis_n, exe_o, dis_o = args[:5]
    im_n, im_o = Image(exe_n), Image(exe_o)
    tx_n, od_n = load_dis(dis_n)
    tx_o, od_o = load_dis(dis_o)
    names = {}
    if opt['--map']:
        for ln in open(opt['--map'], encoding='utf-8', errors='replace'):
            m = MAPL.match(ln)
            if m:
                names.setdefault(int(m.group(2), 16), m.group(1))
    rows = []
    n2o = collections.defaultdict(set)
    o2n = collections.defaultdict(set)
    rowname = {}
    with open(fpair, encoding='utf-8') as f:
        head = f.readline().rstrip('\n').split('\t')
        ix = {h: i for i, h in enumerate(head)}
        for ln in f:
            p = ln.rstrip('\n').split('\t')
            if len(p) < len(head) or not p[ix['ours']] or not p[ix['orig']]:
                continue
            try:
                r = (int(p[ix['ours']], 16), int(p[ix['size_n']]), int(p[ix['orig']], 16), int(p[ix['size_o']]),
                     p[ix['st']], p[ix['obj']], p[ix['name']])
            except ValueError:
                continue
            rows.append(r)
            n2o[r[0]].add(r[2])
            o2n[r[2]].add(r[0])
            rowname.setdefault(r[0], r[6])

    def nm(a):
        return rowname.get(a) or names.get(a) or '?'

    stat = collections.Counter()
    found = []          # (st, name, obj, an, ao, kind, detail)
    unpaired = collections.Counter()
    sizes = []

    def same_target(vn, vo):
        """True / False / None (the table knows neither address)"""
        if vo in n2o.get(vn, ()):
            return True
        if vn not in n2o and vo not in o2n:
            return None
        return False

    for an, sn, ao, so, st, obj, name in rows:
        stat['pairs'] += 1
        hn, ho = find_handler(im_n, an, sn), find_handler(im_o, ao, so)
        fn = funcinfo_of(im_n, hn) if hn else None
        fo = funcinfo_of(im_o, ho) if ho else None
        if fn is None and fo is None:
            stat['no EH tables'] += 1
            continue
        key = 'M' if st == 'M' else 'other'
        if fn is None or fo is None:
            stat['%s: EH tables on one side only' % key] += 1
            found.append((st, name, obj, an, ao, 'one side', 'ours %s, 1051 %s' % (
                'none' if fn is None else '%06X' % fn, 'none' if fo is None else '%06X' % fo)))
            p = parse(im_n, fn) if fn else parse(im_o, fo)
            if p:
                sizes.append((an, ao, st, p['size'] if fn else 0, p['size'] if fo else 0, obj, name))
            continue
        pn, po = parse(im_n, fn), parse(im_o, fo)
        if pn is None or po is None:
            stat['%s: unparsable' % key] += 1
            continue
        if pn['size'] != po['size'] or st != 'M':
            sizes.append((an, ao, st, pn['size'], po['size'], obj, name))
        diffs = []
        if (pn['magic'], pn['maxstate'], len(pn['tries']), pn['flags'], bool(pn['pes'])) != \
                (po['magic'], po['maxstate'], len(po['tries']), po['flags'], bool(po['pes'])):
            diffs.append(('shape', 'ours magic %X maxState %d tries %d flags %X es %d | 1051 magic %X maxState %d '
                          'tries %d flags %X es %d' % (pn['magic'], pn['maxstate'], len(pn['tries']), pn['flags'],
                                                       bool(pn['pes']), po['magic'], po['maxstate'],
                                                       len(po['tries']), po['flags'], bool(po['pes']))))
        else:
            for k, ((tn_, acn), (to_, aco)) in enumerate(zip(pn['unw'], po['unw'])):
                if tn_ != to_ or bool(acn) != bool(aco):
                    diffs.append(('unwind', 'state %d: ours toState %d action %s | 1051 toState %d action %s' % (
                        k, tn_, 'yes' if acn else 'no', to_, 'yes' if aco else 'no')))
                    continue
                if not acn:
                    continue
                wn, wo = walk(tx_n, od_n, acn), walk(tx_o, od_o, aco)
                stat['funclets'] += 1
                if wn is None or wo is None:
                    stat['funclets not decodable'] += 1
                    continue
                if len(wn) != len(wo):
                    diffs.append(('funclet', 'state %d: ours %s | 1051 %s' % (k, ' ; '.join(wn), ' ; '.join(wo))))
                    continue
                for xn, xo in zip(wn, wo):
                    if HEXN.sub('#', xn) != HEXN.sub('#', xo):
                        diffs.append(('funclet', 'state %d: ours %s | 1051 %s' % (k, xn, xo)))
                        break
                    bad = False
                    for a, b in zip(HEXN.findall(xn), HEXN.findall(xo)):
                        vn, vo = int(a, 16), int(b, 16)
                        if im_n.sec(vn) == '.text' and im_o.sec(vo) == '.text':
                            stat['code targets'] += 1
                            r = same_target(vn, vo)
                            if r is None:
                                unpaired[(vn, vo)] += 1
                            elif r is False:
                                diffs.append(('target', 'state %d: %s | ours -> %06X %s | 1051 -> %06X (paired with '
                                              'ours %s)' % (k, xn, vn, nm(vn), vo, ', '.join(
                                                  '%06X %s' % (x, nm(x)) for x in sorted(o2n.get(vo, ()))) or 'nothing')))
                                bad = True
                        elif im_n.inside(vn) and im_o.inside(vo):
                            continue
                        elif vn != vo:
                            diffs.append(('operand', 'state %d: ours %s | 1051 %s' % (k, xn, xo)))
                            bad = True
                    if bad:
                        break
            for k, (tn_, to_) in enumerate(zip(pn['tries'], po['tries'])):
                if tn_[:3] != to_[:3] or len(tn_[3]) != len(to_[3]):
                    diffs.append(('try', 'block %d: ours %s handlers %d | 1051 %s handlers %d' % (
                        k, tn_[:3], len(tn_[3]), to_[:3], len(to_[3]))))
                    continue
                for j, (hn_, ho_) in enumerate(zip(tn_[3], to_[3])):
                    stat['catch handlers'] += 1
                    if hn_[:3] != ho_[:3]:
                        diffs.append(('catch', 'block %d handler %d: ours adj %X type %s disp %d | 1051 adj %X '
                                      'type %s disp %d' % (k, j, hn_[0], hn_[1], hn_[2], ho_[0], ho_[1], ho_[2])))
                    elif hn_[3] - an != ho_[3] - ao:
                        diffs.append(('catch address', 'block %d handler %d: ours +%X | 1051 +%X' % (
                            k, j, hn_[3] - an, ho_[3] - ao)))
        if diffs:
            stat['%s: tables DIFFER' % key] += 1
            for kind, detail in diffs[:6]:
                found.append((st, name, obj, an, ao, kind, detail))
        else:
            stat['%s: tables equal' % key] += 1

    # unpaired targets: judge by the first bytes of the two targets (relative operands differ, so compare loosely)
    unp_lines = []
    for (vn, vo), c in sorted(unpaired.items(), key=lambda kv: -kv[1]):
        bn, bo = im_n.read(vn, 8), im_o.read(vo, 8)
        unp_lines.append('   %4d x  ours %06X %-60s | 1051 %06X | first bytes %s / %s' % (
            c, vn, nm(vn)[:60], vo, bn.hex() if bn else '?', bo.hex() if bo else '?'))
    lines = ['pairs %d' % stat['pairs']]
    for k in sorted(stat):
        if k != 'pairs':
            lines.append('   %-40s %d' % (k, stat[k]))
    lines.append('unpaired targets (the pairing table knows neither address): %d distinct' % len(unpaired))
    lines += unp_lines[:60]
    lines.append('')
    order = {'M': 0}
    for st, name, obj, an, ao, kind, detail in sorted(found, key=lambda r: (order.get(r[0], 1), r[3])):
        lines.append('%-2s ours %06X / 1051 %06X  %s  [%s]' % (st, an, ao, name[:80], obj[:40]))
        lines.append('      %-13s %s' % (kind, detail[:600]))
    text = '\n'.join(lines) + '\n'
    if opt['--sizes']:
        with open(opt['--sizes'], 'w', encoding='utf-8', newline='\n') as f:
            f.write('ours\torig\tst\tsize_n\tsize_o\tdiff\tobj\tname\n')
            for an, ao, st, a, b, obj, name in sizes:
                f.write('%06X\t%06X\t%s\t%d\t%d\t%d\t%s\t%s\n' % (an, ao, st, a, b, a - b, obj, name))
    if opt['--out']:
        open(opt['--out'], 'w', encoding='utf-8', newline='\n').write(text)
        print('\n'.join(lines[:14 + min(len(unp_lines), 0)]))
        print('written to', opt['--out'])
    else:
        sys.stdout.write(text)


if __name__ == '__main__':
    repo.run(main)
