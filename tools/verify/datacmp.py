# -*- coding: utf-8 -*-
r"""Compares the initialized data of both images word by word and follows pointers to text.  Read-only; nothing is executed.

If pointers are masked, a table whose entry points to "kx" equals one whose entry points to "ky".  Therefore this tool
takes the runs of constant shift that datashift.py prints (our address + shift = address in the original) and compares
every 4-byte word inside each run:

  text      both words are addresses inside the images and at least one target is text (ASCII or UTF-16,
            zero-terminated): the two strings must be equal
  value     at least one word is not an address: the two words must be equal
  (Two addresses that do not point to text are counted, but not compared.)

Some tables of the C library hold pointers to code that do not start at a multiple of 4 (87tran.obj, adj_fdiv.obj).  The
words would cut such a pointer in two, and its parts would look like values.  Our relocation table says where they are:

  code      an unaligned pointer to code: it must lead to the same place in both images, which means to the same offset in
            a pair of functions (--pairs), or else to the same 32 bytes, if the code of the original contains them only
            once; its bytes are not compared as values

usage: python -I -B -X utf8 datacmp.py <our exe> <original exe> <datashift output> [--map MAP] [--pairs TSV] [--out FILE]
                                       [--pad N]
  <datashift output> = the text of "datashift.py <folder> --sect .data" (or .rdata), saved to a file
  --map MAP : our linker map, to name the place of each difference
  --pairs TSV : fpair.tsv, the result of fpair.py for the same two images
  --pad N   : also compare N bytes behind the last item of each run (default 0: the size of the last item is not known)
In the output, 1051 means the original executable, version 1.0.0.1051.
"""
import bisect
import csv
import os
import re
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import repo  # noqa: E402

RUN = re.compile(r'^shift\s+([+-]\d+)\s+(\d+) items\s+ours ([0-9A-F]+)\.\.([0-9A-F]+)')


class Image:
    def __init__(self, path):
        d = open(path, 'rb').read()
        pe = struct.unpack_from('<I', d, 0x3C)[0]
        nsec = struct.unpack_from('<H', d, pe + 6)[0]
        optsz = struct.unpack_from('<H', d, pe + 20)[0]
        self.base = struct.unpack_from('<I', d, pe + 24 + 28)[0]
        self.size = struct.unpack_from('<I', d, pe + 24 + 56)[0]
        self.data = d
        self.reloc_dir = struct.unpack_from('<II', d, pe + 24 + 96 + 5 * 8)   # data directory 5 = base relocations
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

    def only_once(self, section, data):
        """Does a section contain these bytes at exactly one place?"""
        for name, va, vsize, raw, rsize in self.secs:
            if name == section:
                first = self.data.find(data, raw, raw + rsize)
                return first >= 0 and self.data.find(data, first + 1, raw + rsize) < 0
        return False

    def relocs(self):
        """The set of addresses that carry a base relocation (= the words that really are pointers); None when
        the image has no relocation table (1051 has none)."""
        rva, size = self.reloc_dir
        if not rva or not size:
            return None
        out = set()
        pos, end = self.base + rva, self.base + rva + size
        while pos < end:
            hdr = self.read(pos, 8)
            if hdr is None:
                break
            page, block = struct.unpack('<II', hdr)
            if block < 8:
                break
            ents = self.read(pos + 8, block - 8)
            for i in range(0, len(ents) - 1, 2):
                e = struct.unpack_from('<H', ents, i)[0]
                if e >> 12 == 3:
                    out.add(self.base + page + (e & 0xFFF))
            pos += block
        return out

    def cstr(self, a, limit=300):
        out = bytearray()
        while len(out) < limit:
            b = self.read(a + len(out), 1)
            if b is None or b == b'\0':
                break
            out += b
        return bytes(out)

    def wstr(self, a, limit=300):
        out = bytearray()
        while len(out) < limit:
            b = self.read(a + len(out), 2)
            if b is None or b == b'\0\0':
                break
            out += b
        return bytes(out)


def load_pairs(path):
    """[(our address, size, address in the original)] of all paired functions, sorted"""
    with open(path, encoding='utf-8', errors='replace', newline='') as f:
        rows = [r for r in csv.DictReader(f, delimiter='\t') if r['orig'] not in ('', '-')]
    return sorted((int(r['ours'], 16), int(r['size_n']), int(r['orig'], 16)) for r in rows)


def same_place(im_n, a, im_o, b, pairs, length=32):
    """Is a in our code the same place as b in the code of the original?"""
    if im_o.sec(b) != '.text':
        return False
    i = bisect.bisect_right(pairs, (a, 1 << 32, 0)) - 1
    if i >= 0 and a < pairs[i][0] + pairs[i][1]:
        return a - pairs[i][0] == b - pairs[i][2]
    code = im_n.read(a, length)
    return code is not None and code == im_o.read(b, length) and im_o.only_once('.text', code)


def unaligned(im_n, im_o, start, end, shift, rel, pairs):
    """[(address, our value, value in the original, same place?)] of the pointers to code that are not at a multiple of 4"""
    out = []
    for p in sorted(x for x in rel or () if x % 4 and start <= x < end):
        bn, bo = im_n.read(p, 4), im_o.read(p + shift, 4)
        if bn is not None and bo is not None:
            x, y = struct.unpack('<I', bn)[0], struct.unpack('<I', bo)[0]
            if im_n.sec(x) == '.text':
                out.append((p, x, y, same_place(im_n, x, im_o, y, pairs)))
    return out


def printable(b):
    return len(b) >= 1 and all(32 <= c < 127 or c in (9, 10, 13) for c in b)


def looks_wide(img, a):
    b = img.read(a, 4)
    return b is not None and 32 <= b[0] < 127 and b[1] == 0 and 32 <= b[2] < 127 and b[3] == 0


def load_map(path):
    syms = []
    with open(path, encoding='mbcs', errors='replace') as f:
        for line in f:
            m = re.match(r'\s*000[2-9]:[0-9a-f]{8}\s+(\S+)\s+([0-9a-f]{8})\s+(\S.*)$', line)
            if m:
                syms.append((int(m.group(2), 16), m.group(1), m.group(3).split()[-1]))
    syms.sort()
    return syms


def main():
    args = repo.arguments(__doc__, 3)
    opt = {'--map': None, '--pairs': None, '--out': None, '--pad': '0'}
    for k in list(opt):
        if k in args:
            i = args.index(k)
            opt[k] = args[i + 1]
            del args[i:i + 2]
    exe_n, exe_o, runs_path = args[:3]
    pad = int(opt['--pad'])
    im_n, im_o = Image(exe_n), Image(exe_o)
    syms = load_map(opt['--map']) if opt['--map'] else []
    keys = [s[0] for s in syms]
    pairs = load_pairs(opt['--pairs']) if opt['--pairs'] else []

    def where(a):
        if not syms:
            return ''
        i = bisect.bisect_right(keys, a) - 1
        if i < 0:
            return ''
        return '%s+%X [%s]' % (syms[i][1][:60], a - syms[i][0], syms[i][2][:36])

    runs = []
    for ln in open(runs_path, encoding='utf-8', errors='replace'):
        m = RUN.match(ln)
        if m:
            runs.append((int(m.group(3), 16), int(m.group(4), 16), int(m.group(1))))
    stats = dict(words=0, text=0, value=0, ptrs=0, code=0, bad=0)
    out = []
    rel = im_n.relocs()

    class _All:
        def __contains__(self, x):
            return True
    rel_or_all = rel if rel is not None else _All()
    for lo, hi, shift in runs:
        a = lo & ~3
        end = hi + 4 + pad
        followed = set()                          # bytes of unaligned pointers
        for p, x, y, same in unaligned(im_n, im_o, a, end, shift, rel, pairs):
            stats['code'] += 1
            followed.update(range(p, p + 4))
            if not same:
                out.append(('code', p, p + shift, '%08X' % x, '%08X' % y))
        while a < end:
            bn, bo = im_n.read(a, 4), im_o.read(a + shift, 4)
            if bn is None or bo is None:
                a += 4
                continue
            stats['words'] += 1
            wn, wo = struct.unpack('<I', bn)[0], struct.unpack('<I', bo)[0]
            pn, po = im_n.inside(wn), im_o.inside(wo)
            if rel is not None:
                pn = pn and a in rel          # our relocation table says which words are pointers
                po = po and pn
            if pn and po:
                sn, so = im_n.sec(wn), im_o.sec(wo)
                tn4, to4 = im_n.read(wn, 4), im_o.read(wo, 4)
                both_tables = (tn4 is not None and to4 is not None and
                               im_n.inside(struct.unpack('<I', tn4)[0]) and wn in rel_or_all and
                               im_o.inside(struct.unpack('<I', to4)[0]))
                if both_tables:
                    stats['ptrs'] += 1            # a pointer to a table of pointers
                elif sn in ('.rdata', '.data') and so in ('.rdata', '.data'):
                    if looks_wide(im_n, wn) or looks_wide(im_o, wo):
                        tn = im_n.wstr(wn).decode('utf-16-le', 'replace')
                        to = im_o.wstr(wo).decode('utf-16-le', 'replace')
                        stats['text'] += 1
                        if tn != to:
                            out.append(('text', a, a + shift, repr(tn), repr(to)))
                    else:
                        tn, to = im_n.cstr(wn), im_o.cstr(wo)
                        if printable(tn) or printable(to):
                            stats['text'] += 1
                            if tn != to:
                                out.append(('text', a, a + shift, repr(tn.decode('latin-1')),
                                            repr(to.decode('latin-1'))))
                        else:
                            stats['ptrs'] += 1
                else:
                    stats['ptrs'] += 1
            else:
                stats['value'] += 1
                if any(bn[i] != bo[i] and a + i not in followed for i in range(4)):
                    out.append(('value', a, a + shift, '%08X' % wn, '%08X' % wo))
            a += 4
    stats['bad'] = len(out)
    lines = ['runs %d; words compared %d: pointers to text %d, plain values %d, other pointers (not compared) %d; '
             'unaligned pointers to code %d; DIFFERENT: %d'
             % (len(runs), stats['words'], stats['text'], stats['value'], stats['ptrs'], stats['code'], stats['bad'])]
    for kind, a, b, x, y in out:
        lines.append('%-5s ours %06X / 1051 %06X   ours %s | 1051 %s   %s' % (kind, a, b, x, y, where(a)))
    text = '\n'.join(lines) + '\n'
    if opt['--out']:
        open(opt['--out'], 'w', encoding='utf-8', newline='\n').write(text)
        print(lines[0])
        print('written to', opt['--out'])
    else:
        sys.stdout.write(text)


if __name__ == '__main__':
    repo.run(main)
