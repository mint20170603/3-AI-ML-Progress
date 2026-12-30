# -*- coding: utf-8 -*-
r"""Compares the literal operands of paired x86 functions.  Both PE32 files are read as data.

python -I -B -X utf8 litcmp.py fpair.tsv ours.exe raw.dis original.exe original.dis
    [--all] [--out FILE] [--map FILE] [--tw N] [--audit NEW_DIRECTORY]

The .map beside ours.exe is used by default.  --tw is a sample size in words: it sets the soft minimum before the next
compatible reference, never a forced read past a boundary.  Windows between references are samples, not recovered C
array sizes.  So a window can reach into the next table.  If a table differs, the line "first difference" shows where: a
difference behind the end of the table only means that another table follows.  tools/ml5/table_places.py --list has the
sizes.  --audit is optional and writes separate TSVs.  Normal use writes only --out.
A missing decode or an unproven pointer is reported, never treated as equality.
For non-M pairs (--all), do not extrapolate beyond both known lengths.
In the output, 1051 means the original executable, version 1.0.0.1051.
In the first line of the output, DIFFERENT counts the texts, constants and tables that differ.  A row "stopped" is another
case: the comparison of this function ends there, at another instruction ("mnemonic") or for another reason.  The first line
counts such a function as "walked up to the first differing mnemonic" in the first case, and as "incomplete" in the others.
"""
import argparse
import bisect
import csv
import os
import subprocess
from collections import Counter, defaultdict
from pathlib import Path
import re
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import repo  # noqa: E402

LINE = re.compile(r'^\s*([0-9a-f]+):\s+(?:[0-9a-f]{2} )*\s*\t?(.*)$')
HEXN = re.compile(r'0x([0-9a-f]+)')
SIZES = {'byte': 1, 'word': 2, 'dword': 4, 'qword': 8, 'tbyte': 10, 'xmmword': 16, 'fword': 6}
STOPPED = 'stopped'                     # a row for a function whose literals could not be compared to its end


class Image:
    def __init__(self, path):
        d = open(path, 'rb').read()
        pe = struct.unpack_from('<I', d, 0x3C)[0]
        nsec = struct.unpack_from('<H', d, pe + 6)[0]
        optsz = struct.unpack_from('<H', d, pe + 20)[0]
        self.base = struct.unpack_from('<I', d, pe + 24 + 28)[0]
        self.size = struct.unpack_from('<I', d, pe + 24 + 56)[0]
        self.data = d
        # data directory 12 = import address table (its slots hold RVAs of names in the file: not constants)
        iat_rva, iat_size = struct.unpack_from('<II', d, pe + 24 + 96 + 12 * 8)
        self.iat = (self.base + iat_rva, self.base + iat_rva + iat_size)
        self.secs = []
        off = pe + 24 + optsz
        for i in range(nsec):
            name = d[off:off + 8].rstrip(b'\0').decode('ascii', 'replace')
            vsize, va, rsize, raw = struct.unpack_from('<IIII', d, off + 8)
            self.secs.append((name, self.base + va, vsize, raw, rsize))
            off += 40

    def inside(self, a):
        return self.base <= a < self.base + self.size

    def sec(self, a):
        for name, va, vsize, raw, rsize in self.secs:
            if va <= a < va + max(vsize, rsize):
                return name
        return None

    def read(self, a, n):
        for name, va, vsize, raw, rsize in self.secs:
            if va <= a < va + max(vsize, rsize):
                o = a - va
                if o + n > rsize:
                    return None
                return self.data[raw + o:raw + o + n]
        return None

    def cstr(self, a, limit=400):
        b = self.read(a, 1)
        if b is None:
            return None
        out = bytearray()
        while len(out) < limit:
            b = self.read(a + len(out), 1)
            if b is None or b == b'\0':
                break
            out += b
        return bytes(out)

    def wstr(self, a, limit=400):
        out = bytearray()
        while len(out) < limit:
            b = self.read(a + len(out), 2)
            if b is None or b == b'\0\0':
                break
            out += b
        return bytes(out)


def printable(b):
    return len(b) >= 1 and all(32 <= c < 127 or c in (9, 10, 13) for c in b)


def looks_wide(img, a):
    b = img.read(a, 4)
    return b is not None and 32 <= b[0] < 127 and b[1] == 0 and 32 <= b[2] < 127 and b[3] == 0


def first_is_pointer(img, a):
    b = img.read(a, 4)
    return b is not None and img.inside(struct.unpack('<I', b)[0])


def load_dis(path, widths=None):
    out = {}
    order = []
    with open(path, encoding='utf-8', errors='replace') as f:
        for ln in f:
            # llvm-objdump: "<addr>: <bytes or blanks>\t<mnemonic>\t<operands>" - the text starts at the first TAB
            head, tab, rest = ln.rstrip('\n').partition('\t')
            m = re.match(r'^\s*([0-9a-f]+):', head)
            if not m or not tab:
                continue
            a = int(m.group(1), 16)
            txt = re.sub(r'<[^>]*>', '', rest).strip()
            if widths is not None:
                widths[a] = len(head.partition(':')[2].split())
            out[a] = txt
            order.append(a)
    return out, order


def span(order_idx, order, lo, hi):
    import bisect
    i = bisect.bisect_left(order, lo)
    j = bisect.bisect_left(order, hi)
    return order[i:j]


def hx(x):
    return '%06X' % x if x is not None else '-'


def word(img, a):
    data = img.read(a, 4)
    if data is None or len(data) != 4:
        raise ValueError('unreadable dword at ' + hx(a))
    return int.from_bytes(data, 'little')


def relocations(im):
    pe = struct.unpack_from('<I', im.data, 0x3c)[0]
    if im.data[pe:pe+4] != b'PE\0\0' or struct.unpack_from('<H', im.data, pe+24)[0] != 0x10b:
        raise ValueError('PE32 required')
    rva, size = struct.unpack_from('<II', im.data, pe+24+96+5*8)
    result = set()
    if not size:
        return result
    data = im.read(im.base+rva, size)
    pos = 0
    while pos < size:
        page, length = struct.unpack_from('<II', data, pos)
        if length < 8 or length % 2 or pos+length > size:
            raise ValueError('invalid relocation block')
        for (entry,) in struct.iter_unpack('<H', data[pos+8:pos+length]):
            if entry >> 12 == 3:  # IMAGE_REL_BASED_HIGHLOW
                result.add(im.base + page + (entry & 4095))
            elif entry >> 12:
                raise ValueError('unexpected PE32 relocation kind')
        pos += length
    return result


def mnemonic(t):
    return t.split('\t')[0].split(' ')[0]


def decoded(exe, img, start, end):
    # Restart decoding at a known entry, not inside a preceding table.
    tool = str(repo.path('llvm_bin') / 'llvm-objdump.exe')
    p = subprocess.run([tool, '-d', '--x86-asm-syntax=intel', '--print-imm-hex', '--section=.text',
                        '--start-address=0x%x' % start, '--stop-address=0x%x' % end, str(exe)],
                       capture_output=True, check=True)
    out = []
    cursor = start
    for line in p.stdout.decode('utf8', 'replace').splitlines():
        head, tab, rest = line.partition('\t')
        m = re.fullmatch(r'\s*([0-9a-f]+):\s*((?:[0-9a-f]{2}\s*)+)', head)
        if not tab or not m:
            continue
        a, raw = int(m[1], 16), bytes.fromhex(m[2])
        if a != cursor or img.read(a, len(raw)) != raw:
            raise ValueError('noncontiguous disassembly at ' + hx(cursor))
        out.append((a, re.sub(r'<[^>]*>', '', rest).strip()))
        cursor += len(raw)
    if cursor != end:
        raise ValueError('incomplete disassembly at ' + hx(cursor))
    return out


def rows(path, walk_all):
    with open(path, encoding='utf-8-sig') as f:
        for row in csv.DictReader(f, delimiter='\t'):
            if row['st'] != 'M' and not (walk_all and row['st'] == 'D'):
                continue
            yield (int(row['ours'], 16), int(row['size_n']), int(row['orig'], 16),
                   int(row['size_o']), row['st'], row['obj'], row['name'])


def candidates(n, o, left, right, ev=None, ends=None):
    # Preserve the old lexical filters and operand widths. Classify comparisons later.
    cmd = mnemonic(left)
    if cmd.startswith('j') or cmd in ('call', 'loop', 'jecxz'):
        return
    xs, ys = HEXN.findall(left), HEXN.findall(right)
    if len(xs) != len(ys):
        return
    for u, v in zip(xs, ys):
        a, b = int(u, 16), int(v, 16)
        if not (n.inside(a) and o.inside(b)):
            continue
        sa, sb = n.sec(a), o.sec(b)
        if sa not in ('.rdata', '.data') or sb not in ('.rdata', '.data'):
            continue
        if n.iat[0] <= a < n.iat[1] or o.iat[0] <= b < o.iat[1]:
            continue
        m = re.search(r'(\w+) ptr \[([^\]]*)0x%x\]' % a, left)
        if m:
            if sa == sb == '.rdata':
                kind = 'table' if re.search('[a-z]', m[2]) else 'const'
                yield kind, a, b, SIZES.get(m[1], 4)
            continue
        if ends and a == ends[0] and b == ends[1]:
            # Even printable bytes just beyond a proven limit are not a string.
            yield 'string', a, b, 1
            continue
        if first_is_pointer(n, a) and first_is_pointer(o, b):
            if ev is None or (a in ev.rn and (not ev.ro or b in ev.ro)):
                continue  # pointer array passed by address: callee_scan's domain
        s, t = n.cstr(a), o.cstr(b)
        if s is None or t is None:
            continue
        if looks_wide(n, a) or looks_wide(o, b):
            yield 'wstring', a, b, 2
        elif printable(s) or printable(t):
            yield 'string', a, b, 1


def bounded_index(seq, j):
    """Recognize two tightly constrained access patterns on each side."""
    here = seq[j][1]
    # Unsigned byte guard: (u - lo) <= span, then signed extension of u.
    if j >= 5:
        p = [s for _, s in seq[j-5:j]]
        copy = re.fullmatch(r'mov\t([abcd][lh]), ([abcd][lh])', p[0])
        load = re.fullmatch(r'movsx\t(e\wx), ([abcd][lh])', p[4])
        if copy and load and copy[2] == load[2] and copy[1] != copy[2]:
            sub = re.fullmatch(r'sub\t'+copy[1]+r', 0x([0-9a-f]+)', p[1])
            cmp = re.fullmatch(r'cmp\t'+copy[1]+r', 0x([0-9a-f]+)', p[2])
            jump = re.fullmatch(r'ja\t0x([0-9a-f]+)', p[3])
            if (sub and cmp and jump and int(jump[1], 16) > seq[j][0]
                    and 'byte ptr ['+load[1]+' + 0x' in here):
                lo, width = int(sub[1], 16), int(cmp[1], 16)+1
                if lo+width <= 128:
                    return lo, width, 'biased-index'
    # Zero-based loop: clear index, load, increment, compare, jl back to load.
    # A second load may reuse the upper bound through an explicit cmp/jge.
    m = re.search(r'\bword ptr \[2\*(e\w+) \+ (0x[0-9a-f]+)\]', here)
    if not m:
        return
    reg = m[1]
    for i in range(j, max(-1, j-32), -1):
        if m[0] not in seq[i][1]:
            continue
        for k in range(i+1, min(i+16, len(seq)-2)):
            if seq[k][1] != 'add\t%s, 0x1' % reg:
                continue
            cmp = re.fullmatch(r'cmp\t'+reg+r', 0x([0-9a-f]+)', seq[k+1][1])
            if not cmp or seq[k+2][1] != 'jl\t0x%x' % seq[i][0]:
                continue
            clear = 'xor\t%s, %s' % (reg, reg)
            if not any(t == clear for _, t in seq[max(0, i-6):i]):
                continue
            if any(re.match(r'\w+\t'+reg+r'[, ]', t) for _, t in seq[i:k]):
                continue
            if i == j or (j > k+2 and seq[j-2][1] == seq[k+1][1] and seq[j-1][1].startswith('jge\t')):
                count = int(cmp[1], 16)
                if 0 < count <= 0x10000:
                    return 0, 2*count, 'counted-index'


def loop_end(seq, j, end):
    """Only treat an address as one-past with a matching load, stride, use and back edge."""
    m = re.fullmatch(r'cmp\t(e\w+), 0x%x' % end, seq[j][1])
    if not m:
        return
    reg = m[1]
    for i in range(j-1, max(-1, j-32), -1):
        start = re.fullmatch(r'mov\t'+reg+r', 0x([0-9a-f]+)', seq[i][1])
        if not start:
            continue
        value = int(start[1], 16)
        adds = [(x, int(t.split('0x')[-1], 16)) for x,t in seq[i+1:j]
                if re.fullmatch(r'add\t'+reg+r', 0x[0-9a-f]+', t)]
        if len(adds) != 1:
            return
        add, step = adds[0]
        if not (0 < end-value <= 65536 and step > 0 and (end-value) % step == 0):
            return
        for q in range(j+1, min(len(seq), j+128)):
            t = seq[q][1]
            if not t.startswith(('mov', 'f')):
                edge = re.fullmatch(r'j(?:l|b|ne)\t0x([0-9a-f]+)', t)
                if not edge or not (seq[i][0] < int(edge[1],16) <= add):
                    return
                if not any('['+reg+' - 0x%x]' % step in op for _,op in seq[j+1:q]):
                    return
                for addr, op in seq[i+1:q]:
                    if addr != add and not op.startswith('cmp\t') and (
                            op.startswith(('call', 'j')) or re.match(r'\w+\t'+reg+r'(,|$)', op)):
                        return
                return seq[i][0], value, step


class Evidence:
    def __init__(self, n, o, functions, symbols, left, right):
        self.n, self.o, self.symbols = n, o, symbols
        self.tx, self.ty = left, right
        self.rn, self.ro = relocations(n), relocations(o)
        self.rs, self.os = sorted(self.rn), sorted(self.ro)
        self.forward = {a:b for a,s,b,l,st,_,_ in functions if st == 'M'}
        self.ends = {(a+s, b+s) for a,s,b,l,st,_,_ in functions if st == 'M'}
        self.direct = defaultdict(set)
        self.reverse = defaultdict(set)
        for a,s,b,l,st,_,_ in functions:
            if st != 'M':
                continue
            for x in span(None, self.rs, a, a+s-3):
                y = b+x-a
                if self.ro and y not in self.ro:
                    continue
                u, v = word(n,x), word(o,y)
                if n.sec(u) == o.sec(v) and n.sec(u) in ('.rdata', '.data'):
                    self.direct[u].add(v)
                    self.reverse[v].add(u)
        self.xs, self.ys = sorted(self.direct), sorted(self.reverse)
        self.pointers = []

    def fence(self, a):
        i = bisect.bisect_right(self.symbols, a)
        return self.symbols[i] if i < len(self.symbols) else None

    def slots_at(self, a, b, u, v, width=15):
        # The field in the paired instruction must actually encode the operand.
        for p in span(None, self.rs, a, a+width-3):
            q = b+p-a
            if word(self.n,p)==u and word(self.o,q)==v and (not self.ro or q in self.ro):
                return True
        return False

    def window(self, a, b, minimum):
        # Bound BEFORE reading. No search for a common byte prefix.
        edges = []
        for im, p in ((self.n,a), (self.o,b)):
            for name, va, size, _, raw in im.secs:
                if va <= p < va+min(size,raw):
                    edges.append((va+min(size,raw)-p, 'section'))
        if self.fence(a):
            edges.append((self.fence(a)-a, 'symbol'))
        for seq, index, x, y, side in [(self.xs,self.direct,a,b,'ours'),
                                       (self.ys,self.reverse,b,a,'1051')]:
            for i in range(bisect.bisect_right(seq,x), len(seq)):
                width = seq[i]-x
                moved = y+width not in index[seq[i]]
                if moved or width >= minimum:
                    edges.append((width, ('displaced-' if moved else 'next-')+side))
                    break
        return min(edges) if edges else (0,'no-bound')

    def enclosed(self, a, b):
        # Unpaired code has to fill the gap between TWO already matched functions.
        # Compare its instructions, resolving every changed call and absolute field.
        end = self.fence(a)
        if not end or (a,b) not in self.ends or self.forward.get(end) != b+end-a:
            return False
        if end-a > 65536:
            return False
        x, y = a, b
        while x < end:
            if x not in self.tx or y not in self.ty:
                return False
            t, u = self.tx[x], self.ty[y]
            if not t or mnemonic(t) != mnemonic(u):
                return False
            size = next((i for i in range(1,16) if x+i in self.tx), None)
            if not size or x+size>end or y+size not in self.ty:
                return False
            data = bytearray(self.n.read(x,size))
            other = self.o.read(y,size)
            if size == 5 and data[0] in (0xe8,0xe9):
                v, w = word(self.n,x+1), word(self.o,y+1)
                if self.forward.get((x+size+v)&0xffffffff) != (y+size+w)&0xffffffff:
                    return False
                data[1:] = other[1:]
            for p in span(None, self.rs, x, x+size-3):
                q = y+p-x
                if self.ro and q not in self.ro:
                    return False
                if word(self.o,q) not in self.direct.get(word(self.n,p), ()):
                    return False
                data[p-x:p-x+4] = other[p-x:p-x+4]
            if data != other:
                return False
            x += size
            y += size
        return True

    def target(self, x, y, context):
        n, o = self.n, self.o
        if n.sec(x) != o.sec(y):
            return
        if n.sec(x) == '.text':
            if context:
                a,b,length = context
                if a <= x < a+length and x-a == y-b:
                    return 'local-offset'
            if self.forward.get(x) == y:
                return 'paired-code'
            if self.enclosed(x,y):
                return 'anchored-code'
        elif n.sec(x) in ('.data','.rdata'):
            if y in self.direct.get(x, ()):
                return 'paired-data-reference'
            s = n.cstr(x)
            if s and printable(s) and n.read(x+len(s),1)==b'\0' and o.read(y,len(s)+1)==s+b'\0':
                return 'literal-content'

    def compare(self, a, b, length, context=None):
        # Read complete 4-byte fields, even at either edge of an unaligned sample.
        n, o = self.n, self.o
        left, right = n.read(a,length), o.read(b,length)
        if length <= 0 or left is None or right is None or len(left)!=length or len(right)!=length:
            return 'unreadable'
        slots = span(None, self.rs, a-3, a+length)
        if self.ro and [x-a for x in slots] != [y-b for y in span(None,self.os,b-3,b+length)]:
            return 'relocation-layout'
        flat = bytearray(left)
        unresolved = False
        for x in slots:
            y = b+x-a
            u, v = word(n,x), word(o,y)
            why = self.target(u,v,context)
            self.pointers.append((hx(a),hx(b),hx(x),hx(y),hx(u),hx(v),why or 'unresolved'))
            if not why:
                unresolved = True
            lo, hi = max(0,x-a), min(length,x+4-a)
            flat[lo:hi] = right[lo:hi]
        if flat != right:
            return 'different+unresolved' if unresolved else 'different'
        return 'unresolved' if unresolved else 'ok'

    def regions(self, a, b, size):
        """Split only on indexed JMPs with relocated slots to local code.
        A biased base may be the adjacent word rather than the first entry.
        Outside the paired span use the same next-symbol/CC fence as fpair.
        """
        limit = self.fence(a)
        spans = set()
        tail = []
        for p in span(None, self.rs, a+3, a+size-3):
            marker = self.n.read(p-3,3)
            if marker[:2] != b'\xff\x24' or marker[2] & 0xc7 != 0x85:
                continue
            start = word(self.n,p)
            if not (a <= start < max(a+size,limit or a)):
                continue
            q = b+p-a
            if word(self.o,q)-b != start-a or self.o.read(q-3,3) != marker:
                raise ValueError('jump table base mismatch at '+hx(p))
            if start >= a+size:
                tail.append(start)
                continue

            def local(x):
                return a <= x <= a+size-4 and x in self.rn and a <= word(self.n,x) < a+size

            base = next((v for v in (start,start+4,start-4) if local(v)),None)
            if base is None:
                raise ValueError('unproven jump table at '+hx(start))
            lo, hi = base, base+4
            while local(lo-4):
                lo -= 4
            while local(hi):
                hi += 4
            spans.add((lo,hi,'embedded'))
        if tail:
            lo, hi = min(tail), limit
            while hi>lo and self.n.read(hi-1,1)==b'\xcc' and not any(x in self.rn for x in range(hi-4,hi)):
                hi -= 1
            spans.add((lo,hi,'appended'))
        return sorted(spans)


def partial_ok(ev, seq, peer, a, b, begin, end, size):
    """Verify bytes beyond the shorter length. Never infer a tail from length alone."""
    n, o = ev.n, ev.o
    u, v = n.read(a+begin,end-begin), o.read(b+begin,end-begin)
    if u is None or v is None:
        return 'unreadable-tail'
    raw = bytearray(u)
    for pos in span(None,ev.rs,a+begin,a+end-3):
        dest = b+pos-a
        if ev.ro and dest not in ev.ro:
            return 'tail-relocation'
        x, y = word(n,pos), word(o,dest)
        if not (x-a == y-b and 0 <= x-a < size or ev.forward.get(x)==y
                or y in ev.direct.get(x, ())):
            return 'tail-target-'+hx(pos)
        i = pos-a-begin
        raw[i:i+4] = v[i:i+4]
    for (x,t),(y,r) in zip(seq,peer):
        if x < a+begin or not re.fullmatch(r'(?:call|j[a-z]+)\t0x[0-9a-f]+',t):
            continue
        z = n.read(x,2)
        length = 5 if z[0] in (0xe8,0xe9) else 6 if z[0]==15 and 128<=z[1]<144 else 0
        if not length:
            continue
        p = (x+length+word(n,x+length-4)) & 0xffffffff
        q = (y+length+word(o,y+length-4)) & 0xffffffff
        if not (p-a == q-b and 0 <= p-a < size or ev.forward.get(p)==q):
            # A byte-identical rel32 can land beyond the paired extent. Keep
            # the entire word unmasked and verify the bridge and target entry.
            # This is not an inferred pairing with an external function.
            gap = p-a-size
            step = next((k for k in range(1,16) if p+k in ev.tx and q+k in ev.ty),0)
            if (p-a != q-b or p in ev.forward or p not in ev.tx or q not in ev.ty
                    or not step or not (0 <= gap < 65536) or n.sec(p) != '.text' or o.sec(q) != '.text'
                    or n.read(a+size,gap+step) != o.read(b+size,gap+step)):
                return 'tail-branch-'+hx(x)
            ev.external.append((hx(a),hx(x),hx(y),hx(p),hx(q),gap,step,'equal-rel32-and-bridge'))
            continue
        j = x-a-begin+length
        raw[j-4:j] = v[j-4:j]
    return 'verified' if raw==v else 'tail-bytes'


def export(folder, name, columns, items):
    with (folder/(name+'.tsv')).open('x',encoding='utf8',newline='') as file:
        writer = csv.writer(file,delimiter='\t',lineterminator='\n')
        writer.writerow(columns.split())
        writer.writerows(items)


def run(opt):
    n,o = Image(opt.exe_n),Image(opt.exe_o)
    widths = {}
    left,ln = load_dis(opt.dis_n, widths)
    right,lo = load_dis(opt.dis_o)
    source = opt.map or Path(opt.exe_n).with_suffix('.map')
    with open(source, encoding='utf8',errors='replace') as file:
        symbols = sorted({int(m[1],16) for line in file
                          if (m:=re.match(r'^\s+[\da-fA-F]{4}:[\da-fA-F]{8}\s+\S+\s+([\da-fA-F]{8})\s+',line))})
    if not symbols:
        raise ValueError('a matching linker map is required')
    functions = list(rows(opt.fpair,opt.all))
    ev = Evidence(n,o,functions,symbols,left,right)
    ev.external = []
    stats = Counter()
    walks, ledger, regions, issues, extra = [], [], [], [], []
    seen, prior = set(), Counter()
    sampled = set()
    for a,s,b,l,st,obj,name in functions:
        # Mirror the original stopping rule solely to account for coverage.
        u,v = span(None,ln,a,a+s),span(None,lo,b,b+l)
        stop = 0
        for x,y in zip(u,v):
            if mnemonic(left[x]) != mnemonic(right[y]):
                break
            stop += 1
            for tag,h,k,w in candidates(n,o,left[x],right[y]):
                prior[(a,x,y,tag,h,k,w)] += 1
        formerly = set(zip(u[:stop],v[:stop]))
        old = ('empty' if not u or not v else 'mnemonic' if stop<min(len(u),len(v))
               else 'count' if len(u)!=len(v) else 'complete')
        if len(u)!=len(v) or not u or not v:
            stats['old_skip'] += 1
        elif old == 'mnemonic':
            stats['old_hidden'] += 1
        size = max(s,l) if st=='M' else min(s,l)
        border = min(s,l)
        inside, reason, restarted, walked = [], '', [], 0
        where = a,b,'%d bytes' % s,'%d bytes' % l       # the place where the walk stops, and what stands there
        try:
            areas = ev.regions(a,b,size)
        except ValueError as err:
            areas, reason = [], str(err)
        cursor = a
        spans = []
        for first,last,kind in areas:
            if kind == 'embedded':
                spans.append((cursor,first))
                cursor = last
            other = b+first-a
            result = ev.compare(first,other,last-first,(a,b,size))
            stats[kind] += 1
            stats[kind+'_bytes'] += last-first
            regions.append((hx(a),hx(b),kind,hx(first),hx(other),last-first,result))
            inside.append('%s+%s/%d' % (kind,hx(first),last-first))
            if result!='ok':
                issues.append(('table',name,obj,first,other,'jump table '+result,
                               (n.read(first,last-first) or b'').hex(),(o.read(other,last-first) or b'').hex()))
        spans.append((cursor,a+size))
        if s!=l and st!='M':
            reason = 'unpaired-tail-D'
        if not size:
            reason = 'empty-range'
        suffix = 'equal-size' if s==l else 'unchecked'
        for start,end in spans:
            if start>=end:
                continue
            begin = b+start-a
            finish = b+end-a
            xs, ys = span(None,ln,start,end),span(None,lo,begin,finish)
            restart = not xs or not ys or xs[0]!=start or ys[0]!=begin or len(spans)>1
            if restart:
                restarted.append(hx(start))
                try:
                    seq = decoded(opt.exe_n,n,start,end)
                    peer = decoded(opt.exe_o,o,begin,finish)
                except (OSError,subprocess.CalledProcessError,ValueError) as err:
                    reason = 'resync-'+type(err).__name__
                    break
            else:
                seq,peer = [(i,left[i]) for i in xs],[(i,right[i]) for i in ys]
                if any(addr+widths.get(addr,0)!=nxt for addr,nxt in zip(xs,xs[1:]+[end])):
                    reason = 'gap-in-raw-listing'
            if border<size and end>a+border and st=='M':
                tail = partial_ok(ev,seq,peer,a,b,max(start-a,border),end-a,size)
                suffix = tail if suffix in ('unchecked','verified') else suffix
                if tail!='verified':
                    reason = tail
            halted = False
            for j,((x,t),(y,r)) in enumerate(zip(seq,peer)):
                if not t or not r or x-a!=y-b or mnemonic(t)!=mnemonic(r):
                    reason = 'mnemonic' if mnemonic(t)!=mnemonic(r) else 'boundary'
                    halted = True
                    where = x,y,t.replace('\t',' '),r.replace('\t',' ')
                    break
                walked += 1
                if t.count('0x') != r.count('0x'):
                    reason = 'operand-count'
                ends = None
                if mnemonic(t)=='cmp' and mnemonic(r)=='cmp':
                    for u0,v0 in zip(HEXN.findall(t),HEXN.findall(r)):
                        h,k = int(u0,16),int(v0,16)
                        p,q = loop_end(seq,j,h),loop_end(peer,j,k)
                        if (p and q and p[0]-a==q[0]-b and h-p[1]==k-q[1] and p[2]==q[2]
                                and ev.slots_at(p[0],q[0],p[1],q[1],5)
                                and ev.slots_at(x,y,h,k,(seq[j+1][0] if j+1<len(seq) else end)-x)):
                            ends = (h,k,p[1],q[1])
                            break
                for tag,h,k,width in candidates(n,o,t,r,ev,ends):
                    key = (a,x,y,tag,h,k,width)
                    site = key[1:]
                    status = 'old' if prior[key] else 'repeat' if site in sampled else 'new'
                    if status == 'old':
                        prior[key] -= 1
                    if status == 'new' and (x,y) in formerly:
                        status = 'expanded'
                    sampled.add(site)
                    extra.append((status,tag,x,y))
                    start_n,start_o,extent = h,k,width
                    how = 'operand-width'
                    group = {'const':'constants','table':'tables'}.get(tag,'strings')
                    if tag=='table':
                        wx, wy = bounded_index(seq,j), bounded_index(peer,j)
                        if wx and wx==wy:
                            shift,extent,how = wx
                            start_n,start_o = h+shift,k+shift
                        else:
                            extent,how = ev.window(h,k,opt.tw*4)
                        ilen = (seq[j+1][0] if j+1<len(seq) else end)-x
                        if not ev.slots_at(x,y,h,k,ilen):
                            reason = 'unproven-table-base-'+hx(x)
                    if tag in ('string','wstring'):
                        if ends and ends[:2] == (h,k):
                            group,how = 'compares','loop-end'
                            start_n,start_o,extent = ends[2],ends[3],h-ends[2]
                            first,second = n.read(start_n,extent),o.read(start_o,extent)
                        else:
                            get = Image.wstr if tag=='wstring' else Image.cstr
                            first,second = get(n,h),get(o,k)
                            extent = len(first)
                            how = 'text'
                            if mnemonic(t)=='cmp':
                                # Preserve the old literal probe as bytes, without claiming this is text.
                                group,how = 'compares','compare-value-sample'
                        result = ('unreadable' if first is None or second is None
                                  else 'ok' if first==second else 'different')
                    else:
                        result = ev.compare(start_n,start_o,extent)
                        first,second = n.read(start_n,extent),o.read(start_o,extent)
                    stats[group] += 1
                    stats[status+'_'+group] += 1
                    ledger.append((hx(a),hx(x),hx(y),tag,hx(h),hx(k),width,status,how,
                                   hx(start_n),hx(start_o),extent,result))
                    token = (tag,start_n,start_o,extent,result)
                    if result!='ok' and token not in seen:
                        seen.add(token)
                        issues.append((tag,name,obj,x,y,t+' ['+how+' '+result+']',
                                       first.hex() if first is not None else '-',
                                       second.hex() if second is not None else '-'))
            if halted or len(seq)!=len(peer):
                reason = reason or 'instruction-count'
                break
        stats['pairs'] += 1
        stats['resync'] += int(bool(restarted))
        if reason:
            stats['mnemonic' if reason=='mnemonic' else 'incomplete'] += 1
            issues.append((STOPPED,name,obj,*where[:2],'walk incomplete: '+reason,*where[2:]))
        else:
            stats['whole'] += 1
        ux,vy = u[stop] if stop<len(u) else a+s,v[stop] if stop<len(v) else b+l
        entry = ('both' if a not in left and b not in right else 'ours' if a not in left
                 else '1051' if b not in right else '-')
        case = ('size-o-zero' if not l else 'size-n-zero' if not s else
                'size-with-jump-tables' if s!=l and len(spans)>1 else
                'size-n-shorter' if s<l else 'size-o-shorter' if l<s else
                'entry-same-count' if entry!='-' and len(u)==len(v) else
                'entry-count' if entry!='-' else 'aligned')
        walks.append((hx(a),hx(b),s,l,len(u),len(v),old,stop,hx(ux),hx(vy),
                      mnemonic(left[ux]) if stop<len(u) else 'end',
                      mnemonic(right[vy]) if stop<len(v) else 'end',
                      'size' if s!=l else 'entry' if not u or not v or u[0]!=a or v[0]!=b else 'aligned',
                      ','.join(restarted) or '-',walked,reason or 'whole',suffix,
                      ','.join(inside) or '-',entry,case,name))

    lost = [key for key,count in prior.items() for _ in range(count)]
    for a,x,y,tag,h,k,w in lost:
        issues.append((tag,'legacy coverage','',x,y,'unreconciled legacy check',hx(h),hx(k)))
    if opt.audit:
        folder = Path(opt.audit)
        folder.mkdir()
        columns = ('ours orig size_n size_o lines_n lines_o old stop_index stop_n stop_o mnemonic_n '
                   'mnemonic_o cause restart_n instructions result tail text_tables missed_entry case name')
        export(folder,'walks',columns,walks)
        export(folder,'stops',columns,[row for row in walks if row[6]!='complete'])
        export(folder,'checks','function site_n site_o kind base_n base_o width origin rule start_n start_o length result',ledger)
        export(folder,'pointers','range_n range_o field_n field_o target_n target_o evidence',ev.pointers)
        export(folder,'text_tables','function_n function_o kind start_n start_o bytes result',regions)
        export(folder,'external','function site_n site_o target_n target_o gap first_instruction test',ev.external)
        export(folder,'lost','fn site_n site_o kind base_n base_o width',lost)

    lines = [('pairs %d, walked whole %d, walked up to the first differing mnemonic %d; '
              'checked: strings %d, constants %d, tables %d; DIFFERENT: %d' %
              (stats['pairs'],stats['whole'],stats['mnemonic'],stats['strings'],stats['constants'],
               stats['tables'],sum(t[0]!=STOPPED for t in issues))) +
             ('; compare operands %d; incomplete %d; embedded tables %d; appended tables %d; '
              'redecoded pairs %d; new checks %d; expanded probes %d; revisits %d; unreconciled %d; external rel32 sites %d' %
              (stats['compares'],stats['incomplete'],stats['embedded'],stats['appended'],stats['resync'],
               sum(t[0]=='new' for t in extra),sum(t[0]=='expanded' for t in extra),
               sum(t[0]=='repeat' for t in extra),len(lost),len({item[1] for item in ev.external})))]
    for kind,name,obj,x,y,t,a,b in issues:
        lines.append('%-7s ours %06X / 1051 %06X  %s  [%s]' % (kind,x,y,name[:70],obj[:40]))
        lines.append('        '+t.replace('\t',' '))
        lines.append('        ours %r' % (a,))
        lines.append('        1051 %r' % (b,))
        if kind == 'table' and a != b and '-' not in (a,b):
            first = next((i for i in range(0,min(len(a),len(b)),2) if a[i:i+2] != b[i:i+2]), min(len(a),len(b)))//2
            lines.append('        first difference: %d bytes behind the start, in a window of %d' % (first,len(a)//2))
    return '\n'.join(lines)+'\n', stats


def main():
    cmd = argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    for key,text in (('fpair','fpair.tsv, made by fpair.py'),('exe_n','the baseline image of the build'),
                     ('dis_n','its disassembly, raw.dis'),('exe_o','the original'),
                     ('dis_o','its disassembly, work/original-db/original.dis')):
        cmd.add_argument(key,help=text)
    cmd.add_argument('--all',action='store_true',help='compare the pairs with different code as well')
    cmd.add_argument('--tw',type=int,default=4,metavar='N',help='sample size of a table, in words (default: 4)')
    for key,text in (('--out','write the result to this file'),('--map','the linker map (default: beside exe_n)'),
                     ('--audit','write the separate tables to this new folder')):
        cmd.add_argument(key,help=text)
    opt = cmd.parse_args()
    if opt.tw <= 0:
        cmd.error('--tw must be positive')
    text, _ = run(opt)
    if opt.out:
        with open(opt.out,'w',encoding='utf8',newline='\n') as out:
            out.write(text)
        print(text.splitlines()[0])
        print('written to', opt.out)
    else:
        sys.stdout.write(text)


if __name__ == '__main__':
    main()
