# -*- coding: utf-8 -*-
"""Pairs every function of our build with an address in the original, without relying on address comments.  Read-only.

How a pair was found (column "how"):
  annot   the function has an address comment and is in fcmp.tsv (taken from there)
  bytes   the whole function, with addresses masked, occurs exactly once in the original .text
  call    the target of the call or jmp at the same place in a function that is paired and byte-identical (strong vote)
  vtab    the same slot of a virtual table that such a function refers to (strong vote)
  weak    the target of an aligned call in a function that is paired but not identical (weak vote: at least 2 votes, and
          at least twice as many as the second candidate)
Result (column "st"): M = byte-identical after relocated addresses and rel32 displacements are masked; D = different
  (ratio is the similarity of mnemonics and masked operands, only an estimate); - = not paired.

usage: python -I -B -X utf8 fpair.py <our exe> <our map> <our disassembly with bytes> <original exe>
           <original disassembly without bytes> <funcmap.txt> <fcmp.tsv> <out.tsv> <summary.txt>
Option --unpaired-starts <new file.tsv>: also lists the starts of unpaired pieces with candidates and evidence.  It
  changes neither the pairs nor the summary.  It needs the full map and the disassembly with bytes, and works only if the
  whole section can be divided into verified pieces.  It judges by what the code does.  A start does not prove the
  original symbol name or the length of a function.

Resynchronisation: both disassemblies run linearly through .text.  After data in the code section (jump tables at the end
  of a function) they get out of step, and the next function may have no instruction at its start.  Such a function of
  ours is disassembled again with llvm-objdump, from its start to the next symbol, and replaces that part.  The original
  side does the same when the instructions of a function are taken (orig_slice).  The summary gives the number of these
  functions and of failures.  Functions that fail are missing from the result.
Continuation addresses: if a relocated "push imm32" pushes the return address of a direct call in the same function, and
  an earlier branch leads to that address or to an instruction after it, the code continues there.  The address is still
  compared as a reference, but no table is split off at it.
"""
import bisect
import collections
import difflib
import io
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import repo  # noqa: E402
from pe import PE          # noqa: E402
import fcmp                # noqa: E402

our_exe, our_map, our_dis, orig_exe, orig_dis, funcmap_path, fcmp_path, out_path, sum_path = repo.arguments(__doc__, 9)[:9]


def _extras(values, protected):
    # Keep historical trailing hex debug arguments in their original order.
    args = iter(values)
    starts, debug = None, []
    for token in args:
        if token != '--unpaired-starts':
            debug.append(token)
            continue
        if starts is not None:
            raise SystemExit('duplicate --unpaired-starts')
        starts = next(args, None)
        if not starts or starts.startswith('--'):
            raise SystemExit('--unpaired-starts requires a new path')
        path = os.path.normcase(os.path.realpath(starts))
        if (any(path == os.path.normcase(os.path.realpath(p)) for p in protected)
                or os.path.lexists(starts) or not os.path.isdir(os.path.dirname(path))):
            raise SystemExit('use a separate, new output file for --unpaired-starts')
    return starts, debug


starts_path, debug_values = _extras(sys.argv[10:], sys.argv[1:10])
MINLEN = 24

pe_n, pe_o = PE(our_exe), PE(orig_exe)
relocs = set(fcmp.parse_relocs(pe_n))


def text_of(pe):
    for s in pe.sections:
        if s.name.startswith('.text'):
            return pe.image_base + s.vaddr, pe.data[s.raw_off:s.raw_off + min(s.raw_size, s.vsize)]
    raise SystemExit('no .text')


tva_o, text_o = text_of(pe_o)
tva_n, text_n = text_of(pe_n)
tend_o, tend_n = tva_o + len(text_o), tva_n + len(text_n)

# ---- our symbols
syms = sorted(set(fcmp.parse_map(our_map)))
addrs = sorted(set(a for a, _, _, _ in syms))
funcs, datas = {}, {}
for a, name, is_f, obj in syms:
    if is_f and tva_n <= a < tend_n:
        funcs.setdefault(a, (name, obj))
    elif not is_f:
        datas.setdefault(a, name)
nxt = {a: (addrs[i + 1] if i + 1 < len(addrs) else a + 16) for i, a in enumerate(addrs)}

# ---- our disassembly
LINE = re.compile(r'^\s*([0-9a-f]+):\s+((?:[0-9a-f]{2}[ \t])+)\s*(.*)$')  # an instruction of 10 or more bytes has a tab directly after its last byte
insns, order = {}, []
for ln in io.open(our_dis, encoding='utf-8', errors='replace'):
    m = LINE.match(ln)
    if not m:
        continue
    a = int(m.group(1), 16)
    if a in insns:
        continue
    insns[a] = (bytes.fromhex(m.group(2).replace(' ', '')), re.sub(r'\s+', ' ', re.sub(r' <[^>]*>', '', m.group(3).strip())))
    order.append(a)
order.sort()

# ---- resynchronisation: disassemble [start, next symbol) again if there is no instruction at the start
OBJDUMP = str(repo.path('llvm_bin') / 'llvm-objdump.exe')


def redis(exe, lo, hi, raw):
    """Disassembles [lo, hi) of exe with llvm-objdump; None if that fails.  raw: with instruction bytes."""
    args = [OBJDUMP, '-d', '--x86-asm-syntax=intel', '--print-imm-hex', '--section=.text',
            '--start-address=0x%x' % lo, '--stop-address=0x%x' % hi]
    if not raw:
        args.append('--no-show-raw-insn')
    try:
        p = subprocess.run(args + [exe], capture_output=True)
    except OSError:
        return None
    if p.returncode != 0:
        return None
    return p.stdout.decode('utf-8', 'replace').splitlines()


resync_n, resync_n_fail = [], []
for a in sorted(funcs):
    if a in insns:
        continue
    end = nxt[a]
    new = {}
    for ln in redis(our_exe, a, end, True) or []:
        m = LINE.match(ln)
        if m:
            ia = int(m.group(1), 16)
            if a <= ia < end and ia not in new:
                new[ia] = (bytes.fromhex(m.group(2).replace(' ', '')),
                           re.sub(r'\s+', ' ', re.sub(r' <[^>]*>', '', m.group(3).strip())))
    if a not in new:
        resync_n_fail.append(a)
        continue
    i, j = bisect.bisect_left(order, a), bisect.bisect_left(order, end)
    for ia in order[i:j]:  # replace the instructions that are out of step with the new ones
        del insns[ia]
    insns.update(new)
    order[i:j] = sorted(new)
    resync_n.append(a)
pos = {a: i for i, a in enumerate(order)}
PAD = re.compile(r'^(int3|nop.*|lea (e\w\w), \[\2(?: \+ 0x0)?\]|lea esp, \[esp(?: \+ 0x0)?\]|mov (e\w\w), \3|xchg \w+, \w+)$')
BR = re.compile(r'^(call|jmp|j[a-z]+) 0x[0-9a-f]+$')
GADDR = re.compile(r'0x[4-7][0-9a-f]{5}\b')


class Fn(object):
    __slots__ = ('a', 'n', 'nint', 'mint', 'refs', 'txt', 'fixed', 'tab_k', 'tint', 'tmint', 'tn')


def pieces(a):
    """The instructions from symbol a to the next symbol, cut where code starts again at a 16-byte boundary after int3 padding.
    The first piece is a itself; the others are static functions, which the map does not list."""
    if a not in pos:
        return []
    end = nxt[a]
    out, items = [], []
    i = pos[a]
    while i < len(order) and order[i] < end:
        ia = order[i]
        b, t = insns[ia]
        if items and items[-1][2] == 'int3' and t != 'int3' and ia % 16 == 0:
            out.append(items)
            items = []
        items.append((ia, b, t))
        i += 1
    if items:
        out.append(items)
    res = []
    for items in out:
        while items and PAD.match(items[-1][2]):
            items.pop()
        if items:
            res.append(items)
    return res


def pushed_continuation(ia, b, k, v, end, code, peer=None):
    if k != 1 or len(b) != 5 or b[0] != 0x68 or v - 5 < ia + len(b):
        return False
    call = insns.get(v - 5)
    if v not in pos or not call or len(call[0]) != 5 or call[0][0] != 0xE8:
        return False
    for _, op in code:
        if op.startswith('j') and BR.match(op):
            dest = int(op.split()[1], 16)
            if v <= dest < end and dest in pos:
                return True
    # After pairing, a branch is not required for an exact return epilogue.
    # The two relocated pushes must identify the respective post-call PCs,
    # the calls must target an independently paired M entry, and the entire
    # suffix through the paired boundary must be identical, decoded code.
    if peer is None:
        return False
    start, orig, length = peer
    delta = orig - start
    if end != start + length or v >= end or odword(ia + k + delta) != v + delta:
        return False
    if text_o[ia + delta - tva_o] != 0x68 or text_o[v + delta - 5 - tva_o] != 0xE8:
        return False
    callee_n = (v + int.from_bytes(call[0][1:], 'little')) & 0xffffffff
    callee_o = (v + delta + odword(v + delta - 4)) & 0xffffffff
    if pair.get(callee_n) != callee_o or callee_n == start or not same_at(F[callee_n], callee_o):
        return False
    cur = v
    while cur < end:
        raw, op = insns.get(cur, (b'', ''))
        if not raw or raw != text_o[cur + delta - tva_o:cur + delta - tva_o + len(raw)]:
            return False
        cur += len(raw)
        if cur == end:
            return op.split(' ', 1)[0] == 'ret'
        if not (op.startswith('pop ') or op in ('leave', 'mov esp, ebp')):
            return False
    return False


def build(items, end, peer=None):
    a = items[0][0]
    f = Fn()
    f.a = a
    total = max(end, items[-1][0] + len(items[-1][1])) - a
    bs, ms, refs, txt, code = bytearray(), bytearray(), [], [], []
    tab, tab_k = None, None  # tables at the end: the lowest address in the function that its code uses as an absolute address
    tab_cont = False  # tab is the continuation address of a catch block (only cuts, not compared as a table)
    for idx, (ia, b, t) in enumerate(items):
        if ia != a + len(bs):
            break  # gap in the disassembly (very rare): stop here
        mask = bytearray(b'\xff' * len(b))
        if tab is None or ia < tab:
            for k in range(len(b) - 3):
                if ia + k in relocs:
                    v = int.from_bytes(b[k:k + 4], 'little')
                    refs.append((len(bs) + k, 'abs', v))
                    if ia < v < a + total and (tab is None or v < tab):
                        # a branch already leads into the code at the pushed continuation address, so no table starts here
                        if pushed_continuation(ia, b, k, v, a + total, code, peer):
                            continue
                        tab, tab_k = v, len(bs) + k
                        # a catch block ends with mov eax, <continuation>; ret.  The continuation often follows directly: code, not a table
                        tab_cont = (len(b) == 5 and b[0] == 0xB8 and idx + 1 < len(items)
                                    and bytes(items[idx + 1][1]) == b'\xc3')
            if BR.match(t) and len(b) in (5, 6) and b[0] in (0xE8, 0xE9, 0x0F):
                k = len(b) - 4
                mask[k:k + 4] = b'\0\0\0\0'
                rel = int.from_bytes(b[k:k + 4], 'little', signed=True)
                refs.append((len(bs) + k, 'rel', (ia + len(b) + rel) & 0xFFFFFFFF))
            code.append((len(bs) + len(b), t))
        bs += b
        ms += mask
    for off in range(len(bs) - 3):  # mask every relocated dword (also in tables; by address, not by instruction)
        if a + off in relocs:
            ms[off:off + 4] = b'\0\0\0\0'
    if tab is not None:
        code = [c for c in code if c[0] <= tab - a]
    while code and PAD.match(code[-1][1]):
        code.pop()
    n = code[-1][0] if code else len(bs)
    f.n = n
    f.nint = int.from_bytes(bytes(x & y for x, y in zip(bs[:n], ms[:n])), 'little')
    f.mint = int.from_bytes(bytes(ms[:n]), 'little')
    f.fixed = sum(1 for x in ms[:n] if x)
    f.refs = [r for r in refs if r[0] < n]
    f.txt = [GADDR.sub('A', t) for _, t in code]
    f.tab_k = tab_k
    if tab is not None and not tab_cont:
        # read the table from the exe, up to the next symbol (the disassembly shortens long runs of zeros to "...")
        tb = bytearray(text_n[tab - tva_n:max(tab, end) - tva_n])
        tm = bytearray(b'\xff' * len(tb))
        for off in range(-3, len(tb) - 3):               # an address may begin up to three bytes in front of the table
            if tab + off in relocs:
                tm[max(off, 0):off + 4] = bytes(min(4, off + 4))
        e = len(tb)
        while e > 0 and tb[e - 1] == 0xCC and tm[e - 1]:  # int3 padding after the table depends on alignment and does not count
            e -= 1
        f.tint = int.from_bytes(bytes(x & y for x, y in zip(tb[:e], tm[:e])), 'little')
        f.tmint = int.from_bytes(bytes(tm[:e]), 'little')
        f.tn = e
    else:
        f.tint = f.tmint = f.tn = 0
    return f


F = {}
nstatic = 0
for a in sorted(funcs):
    name0, obj0 = funcs[a]
    pcs = pieces(a)
    for k, items in enumerate(pcs):
        f = build(items, pcs[k + 1][0][0] if k + 1 < len(pcs) else nxt[a])
        if k > 0:
            if f.a in funcs:
                continue
            funcs[f.a] = ('(static after %s)' % name0, obj0)
            nstatic += 1
        F[f.a] = f

# ---- function table and disassembly of the original
osize = {}
okind = {}
for ln in io.open(funcmap_path, encoding='utf-8', errors='replace'):
    p = ln.split()
    if len(p) >= 2 and re.match(r'^[0-9A-Fa-f]{8}$', p[0]) and p[1].isdigit():
        osize[int(p[0], 16)] = int(p[1])
        okind[int(p[0], 16)] = p[2] if len(p) > 2 else "unknown"
ostarts = sorted(osize)
OL = re.compile(r'^\s*([0-9a-f]+):\s+(.*?)\s*$')
oaddr, otxt = [], []
for ln in io.open(orig_dis, encoding='utf-8', errors='replace'):
    m = OL.match(ln)
    if m:
        oaddr.append(int(m.group(1), 16))
        otxt.append(re.sub(r'\s+', ' ', re.sub(r' <[^>]*>', '', m.group(2))))


oaddr_set = set(oaddr)
resync_o = {}  # original: start without an instruction -> (addresses, texts) disassembled again; empty if that failed


def orig_slice(oa, n):
    if oa not in oaddr_set and n > 0 and tva_o <= oa < tend_o:
        if oa not in resync_o:
            aa, tt = [], []
            for ln in redis(orig_exe, oa, oa + n, False) or []:
                m = OL.match(ln)
                if m and oa <= int(m.group(1), 16) < oa + n:
                    aa.append(int(m.group(1), 16))
                    tt.append(re.sub(r'\s+', ' ', re.sub(r' <[^>]*>', '', m.group(2))))
            resync_o[oa] = (aa, tt)
        if resync_o[oa][0]:
            return resync_o[oa]
    i = bisect.bisect_left(oaddr, oa)
    j = bisect.bisect_left(oaddr, oa + n)
    return oaddr[i:j], otxt[i:j]


def same_at(f, oa):
    """Is our function f, after masking, byte-identical with the same length of the original from oa?"""
    off = oa - tva_o
    if off < 0 or off + f.n > len(text_o):
        return False
    if (int.from_bytes(text_o[off:off + f.n], 'little') & f.mint) != f.nint:
        return False
    if f.tn:  # table at the end: it must be where the same operand of the original points, with equal contents (relocations masked)
        to = odword(oa + f.tab_k) - tva_o
        if to < 0 or to + f.tn > len(text_o):
            return False
        return (int.from_bytes(text_o[to:to + f.tn], 'little') & f.tmint) == f.tint
    return True


def odword(oa):
    off = oa - tva_o
    return int.from_bytes(text_o[off:off + 4], 'little')


# ---- seeds
pair, how = {}, {}
annot = {}
for i, ln in enumerate(io.open(fcmp_path, encoding='utf-8', errors='replace')):
    c = ln.rstrip('\n').split('\t')
    if i == 0 or len(c) < 12 or c[1] == 'X':
        continue
    try:
        oa, na = int(c[0], 16), int(c[8], 16)
    except ValueError:
        continue
    annot[na] = (oa, c[1], float(c[2]))
    if na in F:
        pair[na], how[na] = oa, 'annot'
used = collections.Counter(pair.values())
nbytes = 0
for a, f in F.items():
    if a in pair or f.n < MINLEN or f.fixed < MINLEN * 2 // 3:
        continue
    raw = f.nint.to_bytes(f.n, 'little')
    msk = f.mint.to_bytes(f.n, 'little')
    pat = b''.join((re.escape(raw[k:k + 1]) if msk[k] else b'.') for k in range(f.n))
    hits = []
    for m in re.finditer(pat, text_o, re.S):
        hits.append(tva_o + m.start())
        if len(hits) > 1:
            break
    if len(hits) == 1:
        pair[a], how[a] = hits[0], 'bytes'
        nbytes += 1

# ---- propagation
strong = collections.defaultdict(collections.Counter)
weak = collections.defaultdict(collections.Counter)
done_strong, done_weak = set(), set()


def vote_from_equal(na, oa):
    f = F[na]
    for k, kind, vn in f.refs:
        if kind == 'rel':
            rel = int.from_bytes(text_o[oa - tva_o + k:oa - tva_o + k + 4], 'little', signed=True)
            vo = (oa + k + 4 + rel) & 0xFFFFFFFF
        else:
            vo = odword(oa + k)
        if vn in F and tva_o <= vo < tend_o:
            if not (na <= vn < na + f.n):
                strong[vn][vo] += 1
        elif kind == 'abs' and datas.get(vn, '').startswith('??_7'):
            end = nxt.get(vn, vn + 4)
            s = 0
            while vn + s < end:
                try:
                    sn, so = pe_n.u32(vn + s), pe_o.u32(vo + s)
                except Exception:
                    break
                if sn not in F or not (tva_o <= so < tend_o):
                    break
                strong[sn][so] += 1
                s += 4


def vote_from_diff(na, oa):
    f = F[na]
    n_o = osize.get(oa)
    if not n_o:
        return
    oa_list, ot_list = orig_slice(oa, n_o)
    if not ot_list:
        return
    mo = [GADDR.sub('A', t) for t in ot_list]
    sm = difflib.SequenceMatcher(None, [t.split(' ')[0] for t in mo], [t.split(' ')[0] for t in f.txt], autojunk=False)
    # address of each of our instructions
    ia_list = []
    i = pos[na]
    for _ in f.txt:
        ia_list.append(order[i])
        i += 1
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != 'equal':
            continue
        for d in range(i2 - i1):
            to, tn = ot_list[i1 + d], insns[ia_list[j1 + d]][1]
            if not (to.startswith('call 0x') and tn.startswith('call 0x')):
                continue
            vo, vn = int(to[5:], 16), int(tn[5:], 16)
            if vn in F and tva_o <= vo < tend_o:
                weak[vn][vo] += 1


changed = True
rounds = 0
while changed:
    changed = False
    rounds += 1
    for na in sorted(pair):
        oa = pair[na]
        if na in done_strong or na in done_weak:
            continue
        if same_at(F[na], oa):
            vote_from_equal(na, oa)
            done_strong.add(na)
        else:
            vote_from_diff(na, oa)
            done_weak.add(na)
    taken = set(pair.values())
    for vn in sorted(strong):
        if vn in pair:
            continue
        top = strong[vn].most_common(2)
        if len(top) == 1 or top[0][1] > top[1][1]:
            pair[vn], how[vn] = top[0][0], 'call'
            changed = True
    for vn in sorted(weak):
        if vn in pair:
            continue
        top = weak[vn].most_common(2)
        if top[0][1] >= 2 and (len(top) == 1 or top[0][1] >= 2 * top[1][1]):
            pair[vn], how[vn] = top[0][0], 'weak'
            changed = True


# A length is a contiguous comparison span, not a claim of exclusive ownership.  Keep the search, votes and M/D test
# independent of inferred extents.
length_audit = []
paired_starts = sorted(pair)
f_starts = sorted(F)


def interior(seq, start, end):
    return seq[bisect.bisect_right(seq, start):bisect.bisect_left(seq, end)]


def indexed_runs(a, oa, size, raw, peer):
    """Split only proved in-line indexed jump tables. A biased base may
    refer to the adjacent slot. Keep the byte checks on the whole region."""
    def word(p):
        return int.from_bytes(raw[p:p+4], 'little')

    def local(p):
        return 0 <= p <= size - 4 and a + p in relocs and a <= word(p) < a + size

    groups = set()
    for i in range(3, size - 3):
        if a + i not in relocs or raw[i-3:i-1] != b'\xff\x24' or raw[i-1] & 0xc7 != 0x85:
            continue
        base = word(i) - a
        if not 0 <= base < size:
            continue
        if peer[i-3:i] != raw[i-3:i] or odword(oa + i) != oa + base:
            raise ValueError('table-base')
        j = next((t for t in (base, base+4, base-4) if local(t)), None)
        if j is None:
            raise ValueError('no-local-table')
        lo, hi = j, j+4
        while local(lo-4):
            lo -= 4
        while local(hi):
            hi += 4
        if any(odword(oa + t) - oa != word(t) - a for t in range(lo, hi, 4)):
            raise ValueError('table-target')
        groups.add((lo, hi))
    return sorted(groups)


def raw_code(exe, start, lo, hi, raw):
    cur = lo
    for ln in redis(exe, start + lo, start + hi, True) or ():
        hit = LINE.match(ln)
        if not hit:
            continue
        p = int(hit[1], 16) - start
        code = bytes.fromhex(hit[2])
        op = re.sub(r'\s+', ' ', hit[3].strip())
        if (p != cur or not op or '<unknown>' in op or p + len(code) > hi or
                code != raw[p:p+len(code)]):
            raise ValueError('decode-or-file')
        yield p, len(code), op.split(' ', 1)[0]
        cur += len(code)
    if cur != hi:
        raise ValueError('decode-end')


def paired_code(a, oa, size, raw, peer, runs):
    code = []
    pos_ = 0
    for lo, hi in runs + [(size, size)]:
        if lo <= pos_ or hi > size:
            raise ValueError('table-boundary')
        left = list(raw_code(our_exe, a, pos_, lo, raw))
        right = list(raw_code(orig_exe, oa, pos_, lo, peer))
        if left != right:
            raise ValueError('instruction-offset-width-or-mnemonic')
        code.extend(left)
        pos_ = hi
    offsets = {p for p, _, _ in code}
    for lo, hi in runs:
        for t in range(lo, hi, 4):
            if odword(oa + t) - oa not in offsets:
                raise ValueError('not-instruction-target')
    return code


def suffix_check(a, oa, n, size, raw, peer, nested, code, runs):
    """Admit matching local addresses only at a verified jump-table
    cell or the corresponding indexed jump operand. A call or a jump out of
    the span may have another distance if it leads to the partner of the
    function that it leads to in the original. Other differences
    require a fully contained, independently paired M entry."""
    diff = {i for i in range(n, size) if raw[i] != peer[i]}
    if not diff:
        return 'literal'
    cells = {p for lo, hi in runs for p in range(lo, hi, 4)}
    # paired_code has checked the start, width and mnemonic on both
    # sides, and each table cell's destination is an instruction start.
    sites = set(cells)
    for i, width, op in code:
        if (op == 'jmp' and width == 7 and raw[i:i+2] == b'\xff\x24'
                and raw[i+2] & 0xc7 == 0x85 and raw[i:i+3] == peer[i:i+3]):
            base = int.from_bytes(raw[i+3:i+7], 'little') - a
            if any(t in cells for t in (base, base+4, base-4)):
                sites.add(i+3)
    for p in sites:
        if n <= p <= size - 4 and a + p in relocs:
            k = int.from_bytes(raw[p:p+4], 'little') - a
            if 0 <= k < size and int.from_bytes(peer[p:p+4], 'little') == oa + k:
                diff.difference_update(range(p, p + 4))
    if not diff:
        return 'local-targets'
    for t in nested:
        child = F[t]
        target = oa + t - a
        if (t >= a + n and t + child.n <= a + size and pair.get(t) == target
                and same_at(child, target)):
            diff.difference_update(range(t-a, t-a+child.n))
    if not diff:
        return 'nested-M'
    led = []
    for i, width, op in code:
        # E8 and E9 with a distance of four bytes; paired_code has checked start, width and mnemonic on both sides
        if op not in ('call', 'jmp') or width != 5 or i < n or raw[i] != peer[i] or raw[i] not in (0xe8, 0xe9):
            continue
        t, u = ((start + i + 5 + int.from_bytes(side[i+1:i+5], 'little')) & 0xffffffff
                for start, side in ((a, raw), (oa, peer)))
        if (t in F and pair.get(t) == u and same_at(F[t], u)
                and not a <= t < a + size and not oa <= u < oa + size):
            diff.difference_update(range(i + 1, i + 5))
            led.append('%X=%X' % (t, u))
    if diff:
        raise ValueError('unverified-suffix')
    return 'outside-M ' + ','.join(led)


def measure(fn, oa, so, status):
    a, sn = fn.a, fn.n
    size = max(sn, so)
    short = min(sn, so)
    inner = interior(ostarts, oa, oa + size)
    nested = interior(f_starts, a, a + size)
    prev_index = bisect.bisect_right(ostarts, oa) - 1
    prev = ostarts[prev_index] if prev_index >= 0 else None
    fm = ('absent' if oa not in osize else 'zero' if not so else 'listed')
    code, runs, method = [], [], '-'
    proof, link = '-', '-'
    def done(reason, n, o):
        length_audit.append(('%X' % a, '%X' % oa, sn, so, n, o, status, reason, fm,
            ('%X+%d' % (prev, osize[prev]) if prev is not None else '-'),
            ','.join('%X+%d:%s' % (t, osize[t], okind[t]) for t in inner) or '-',
            ','.join('%X+%d' % (t, F[t].n) for t in nested) or '-',
            len(code), ','.join('%X+%d' % (a+i, j-i) for i,j in runs) or '-',
            method, proof, link, raw[short:short+12].hex(), peer[short:short+12].hex()))
        return n, o

    raw = text_n[a-tva_n:a-tva_n+size]
    peer = text_o[oa-tva_o:oa-tva_o+size]
    if status != 'M':
        return done('retain-status', sn, so)
    try:
        if a < tva_n or oa < tva_o or len(raw) != size or len(peer) != size:
            raise ValueError('outside-text')
        for start in interior(paired_starts, a, a + size):
            if pair[start] != oa + start - a:
                raise ValueError('other-pair')
        runs = indexed_runs(a, oa, size, raw, peer)
        code = paired_code(a, oa, size, raw, peer, runs)
        starts_here = {p for p, _, _ in code}
        if short not in starts_here or any(t-oa not in starts_here for t in inner):
            raise ValueError('unaligned-cut')
        proof = '%X/%X:%s' % (a + code[-1][0], oa + code[-1][0], code[-1][2])
        if so < sn:
            # same_at already used fn.n on BOTH sides. Require an independent
            # right fence: a funcmap end or the next corresponding entry.
            last = inner[-1] if inner else prev
            if last is not None and last + osize[last] == oa + sn:
                method = 'M+funcmap-end'
            elif pair.get(a + sn) == oa + sn:
                method = 'M+paired-next'
            else:
                raise ValueError('no-end')
            if not so:
                if fm == 'absent' and (prev is None or prev + osize[prev] < oa + sn):
                    raise ValueError('not-enclosed')
                reason = 'interior-entry' if fm == 'absent' else 'zero-entry'
            elif not inner or inner[0] != oa + so:
                raise ValueError('no-split')
            else:
                reason = 'funcmap-' + okind[inner[0]]
            return done(reason, sn, sn)

        # The original span extends past the map cut. Verify the extra
        # bytes separately, including every byte of any embedded region.
        method = suffix_check(a, oa, sn, so, raw, peer, nested, code, runs)
        if code[-1][2] not in ('ret', 'jmp') or any(t-a not in starts_here for t in nested):
            raise ValueError('no-terminal-or-bad-entry')
        if runs:
            reason = 'embedded-tables'
        elif fn.tab_k is not None and odword(oa + fn.tab_k) == oa + sn:
            k = fn.tab_k
            if int.from_bytes(raw[k:k+4], 'little') != a + sn:
                raise ValueError('continuation-offset')
            link = '%X->%X/%X->%X' % (a+k, a+sn, oa+k, oa+sn)
            if k > 0 and raw[k-1] == 0x68 and (k-1, 5, 'push') in code:
                if a + so > nxt.get(a, a) or sn < 5 or (sn-5, 5, 'call') not in code:
                    raise ValueError('push-call')
                items = [(a+p, *insns[a+p]) for p, _, _ in code if a+p in insns]
                if len(items) != len(code):
                    raise ValueError('push-decode')
                rebuilt = build(items, a + so, (a, oa, so))
                if rebuilt.n != so or rebuilt.tn or not same_at(rebuilt, oa):
                    raise ValueError('push-proof')
                F[a] = rebuilt  # the measured function now contains actual code, not a table
                reason = 'pushed-continuation'
            else:
                reason = 'addressed-code'
        elif a + sn in datas:
            reason = 'map-label'
            link = datas[a + sn]
        elif a + sn in nested:
            reason = 'shared-entry'
        else:
            raise ValueError('unknown-cut')
        return done(reason, so, so)
    except ValueError as error:
        return done('retain-' + str(error), sn, so)


# ---- results
def group(obj):
    o = obj.lower()
    if o.startswith('sexyappframework_') or o.startswith('sexyappframework\\'):
        return 'framework'
    if 'imagelib' in o:
        return 'ImageLib'
    if 'paklib' in o:
        return 'PakLib'
    if o.startswith('lawn') or o.startswith('sexy.todlib') or o in ('main.obj', 'resources.obj', 'lawnapp.obj'):
        return 'game'
    if ':' in o or o.startswith('lib') or o.startswith('msvc') or o.startswith('<'):
        return 'CRT/libs'
    return 'third-party'


rows = []
for a in sorted(F):
    f = F[a]
    name, obj = funcs[a]
    g = group(obj)
    if name.startswith(('__unwindfunclet$', '__ehhandler$', '__catch$', '__tryblocktable$')):
        g = 'funclet'
    elif g == 'CRT/libs' and a in annot:
        g = 'game'  # bodies made by link-time code generation have the object "CIL library" in the map; annotated ones belong to the game
    oa = pair.get(a)
    st, ratio, so = '-', 0.0, 0
    if oa is not None:
        so = osize.get(oa, 0)
        if same_at(f, oa):
            st, ratio = 'M', 1.0
        else:
            st = 'D'
            _, ot_list = orig_slice(oa, so or f.n)
            mo = [GADDR.sub('A', t) for t in ot_list]
            ratio = difflib.SequenceMatcher(None, mo, f.txt, autojunk=False).ratio() if mo else 0.0
    sn = f.n
    if oa is not None and sn != so:
        sn, so = measure(f, oa, so, st)
    rows.append((a, g, obj, sn, oa, so, how.get(a, '-'), st, ratio, 'Y' if a in annot else 'N', fcmp.undname(name)))

if starts_path is not None:
    sys.path.insert(0, HERE)
    try:
        from fpair_starts import render
    finally:
        sys.path.pop(0)
    try:
        starts_text = render(pe_n, pe_o, our_map, our_dis, rows)
    except (ValueError, AssertionError, KeyError, IndexError) as exc:
        raise SystemExit('cannot verify unpaired starts: %s' % (str(exc) or type(exc).__name__)) from exc
    with io.open(starts_path, 'x', encoding='utf-8', newline='\n') as report:
        report.write(starts_text)

with io.open(out_path, 'w', encoding='utf-8', newline='\n') as fo:
    fo.write(u'ours\tgroup\tobj\tsize_n\torig\tsize_o\thow\tst\tratio\tannot\tname\n')
    for a, g, obj, n, oa, so, hw, st, ratio, an, nm in rows:
        fo.write(u'%X\t%s\t%s\t%d\t%s\t%d\t%s\t%s\t%.4f\t%s\t%s\n' % (a, g, obj, n, ('%X' % oa) if oa is not None else '-', so, hw, st, ratio, an, nm))

out = []
out.append(u'Our build %s against the original %s (fpair.py; %d passes; seeds: %d address comments, %d unique byte sequences)' % (
    our_exe, orig_exe, rounds, sum(1 for a in how if how[a] == 'annot'), nbytes))
out.append(u'Results: M = byte-identical with addresses masked; D = paired but different; - = not paired. Functions below %d bytes are included (paired through calls or virtual tables).' % MINLEN)
out.append(u'Static functions without a name in the map, split at int3 padding: %d (shown as "(static after <previous symbol>)"). The funclet group holds parts of exception handling, not functions.' % nstatic)
out.append(u'Functions disassembled again, because the linear disassembly had no instruction at their start: ours %d (failed %d); original %d (failed %d).' % (
    len(resync_n), len(resync_n_fail), sum(1 for v in resync_o.values() if v[0]), sum(1 for v in resync_o.values() if not v[0])))
if resync_n:
    out.append(u'   ours: ' + u' '.join(u'%X' % a for a in resync_n))
out.append(u'')
out.append(u'group\tannotated\tfunctions\tM\tD\tunpaired\tM share\tbytes\tM bytes\tbyte share')
agg = collections.defaultdict(lambda: [0, 0, 0, 0, 0, 0])
for a, g, obj, n, oa, so, hw, st, ratio, an, nm in rows:
    for key in ((g, an), (g, '*')):
        x = agg[key]
        x[0] += 1
        x[1] += st == 'M'
        x[2] += st == 'D'
        x[3] += st == '-'
        x[4] += n
        x[5] += n if st == 'M' else 0
for key in sorted(agg):
    x = agg[key]
    out.append(u'%s\t%s\t%d\t%d\t%d\t%d\t%.1f%%\t%d\t%d\t%.1f%%' % (
        key[0], {'Y': u'yes', 'N': u'no', '*': u'all'}[key[1]], x[0], x[1], x[2], x[3], 100.0 * x[1] / max(1, x[0]), x[4], x[5], 100.0 * x[5] / max(1, x[4])))
out.append(u'')
hc = collections.Counter(hw for _, _, _, _, _, _, hw, _, _, _, _ in rows)
out.append(u'Paired by: ' + u', '.join(u'%s %d' % (k, v) for k, v in sorted(hc.items())))
# Consistency check: do the strong votes of an annotated function point to the address in its comment?
conf = 0
for vn in strong:
    if vn in annot and strong[vn] and F[vn].n >= 8:  # the original folded very small functions (empty, or only ret) into one; that is no conflict
        top = strong[vn].most_common(1)[0][0]
        if top != annot[vn][0]:
            conf += 1
            if conf <= 20:
                out.append(u'   !! strong votes differ from the address comment: ours %X comment %X, strong votes %X (%d votes) %s' % (vn, annot[vn][0], top, strong[vn][top], fcmp.undname(funcs[vn][0])[:60]))
out.append(u'Functions whose strong votes contradict the address comment: %d (of %d annotated functions with strong votes)' % (conf, sum(1 for vn in strong if vn in annot)))
dup = collections.Counter(oa for oa in pair.values())
out.append(u'Original addresses paired with several of our functions: %d' % sum(1 for v in dup.values() if v > 1))
for dbg in debug_values:  # for debugging: further arguments are addresses of ours (hexadecimal) whose comparison is printed in detail
    a = int(dbg, 16)
    f, oa = F.get(a), pair.get(a)
    if f is None or oa is None:
        out.append(u'debug %X: no such function, or not paired' % a)
        continue
    off = oa - tva_o
    x = (int.from_bytes(text_o[off:off + f.n], 'little') & f.mint) ^ f.nint
    first = (x & -x).bit_length() // 8 if x else -1
    out.append(u'debug %X -> %X: n=%d fixed=%d refs=%d tab_k=%s tn=%d first different offset in the code=%s' % (
        a, oa, f.n, f.fixed, len(f.refs), f.tab_k, f.tn, ('+%x' % first) if first >= 0 else u'none'))
    if f.tn:
        to = odword(oa + f.tab_k) - tva_o
        y = (int.from_bytes(text_o[to:to + f.tn], 'little') & f.tmint) ^ f.tint
        out.append(u'      table: original %X, first different offset=%s' % (to + tva_o, ('+%x' % ((y & -y).bit_length() // 8)) if y else u'none'))
io.open(sum_path, 'w', encoding='utf-8', newline='\n').write(u'\n'.join(out) + u'\n')
print(u'\n'.join(out))
