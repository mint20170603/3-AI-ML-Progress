"""Optional fpair start evidence for equivalent x86 MSVC images.

C07/C08/C09 rules. No previous results, address lists, function names, or
paired addresses seed the matching. All state belongs to one invocation.
A complete compatible code tiling is required. An ambiguous class is not a
license to choose the first address. Start identity does not establish size.
"""
from pathlib import Path
from types import SimpleNamespace
from collections import Counter, defaultdict
from dataclasses import dataclass
from hashlib import sha256
import bisect, csv, io, json, re, struct
H = lambda n: '%06X' % n


def leads(place, target, there, other):
    """A line for a message: where a place of the build leads, and where the same place of the original leads.  A place is an
    address or a text, see spot()"""
    return 'in the build, %s leads to %s; in the original, %s leads to %s' % tuple(
        H(x) if isinstance(x, int) else x for x in (place, target, there, other))

def spot(img, at, kind):
    """The call, the jump or the address whose four bytes stand here, for a message.  kind: r relative, a absolute"""
    if kind != 'r':
        return 'the address at %s' % H(at)
    opcode = {b'\xe8': 'call', b'\xe9': 'jump'}.get(rw(img, at - 1, 1))
    return 'the %s at %s' % (opcode or 'jump', H(at - 1 if opcode else at - 2))

def rw(img, a, n=4):
    if img.image_base <= a and a + n <= img.image_base + img.size_headers:
        return img.data[a - img.image_base:a - img.image_base + n]
    sec = img.section_of_va(a)
    if not sec:
        return None
    p = a - img.image_base - sec.vaddr
    if p + n > sec.vsize:
        return None
    r = sec.raw_off
    return img.data[r + p:r + min(sec.raw_size, p + n)].ljust(n, b'\x00')

def word(img, a):
    v = rw(img, a)
    return int.from_bytes(v, 'little') if v else None

def section(img, a):
    if img.image_base <= a < img.image_base + img.size_headers:
        return 'hdr'
    sec = img.section_of_va(a)
    if not sec:
        return 'bad'
    if a >= img.image_base + sec.vaddr + sec.vsize:
        return 'gap'
    if a >= img.image_base + sec.vaddr + sec.raw_size:
        return 'bss'
    return sec.name

def relocations(pe):
    base = pe.image_base
    loc, count = pe.dirs[5]
    cur = base + loc
    end = cur + count
    while cur < end:
        page, sz = struct.unpack('<II', rw(pe, cur, 8))
        assert 8 <= sz <= end - cur
        for mark, in struct.iter_unpack('<H', rw(pe, cur + 8, sz - 8)):
            if not mark:
                continue
            assert mark >> 12 == 3
            yield (base + page + (mark & 4095))
        cur += sz
    assert cur == end

def tag(img, p):
    return img.section_of_va(p).name if img.section_of_va(p) else section(img, p)

class Unsupported(Exception):
    pass

def need(z):
    if not z:
        raise Unsupported

def span(ps, p):
    i = bisect.bisect_right(ps, p) - 1
    assert i >= 0
    return ps[i]

def digest(val):
    return sha256(val if isinstance(val, bytes) else repr(val).encode('utf8')).hexdigest()

def hx(seq):
    return ','.join(map(H, seq)) or '-'

@dataclass(frozen=True)
class Proof:
    a: int
    t: int
    kind: str
    parent: int
    peer: int
    key: str
    field: int
    other: int
    delta: int
    detail: str

def ident(d):
    return 'unique' if len(d) == 1 else 'several candidates' if d else 'no match'

def validate_map(m, A, B):
    if set(m) != set(A.blocks) or set(m.values()) != set(B.blocks) or len(set(m.values())) != len(m):
        return False
    for a, b in m.items():
        if A.blocks[a] != B.blocks[b] or A.classes[a] != B.classes[b]:
            return False
        if [(h, k, m[t], d) for h, k, t, d in A.edges[0].get(a, [])] != B.edges[0].get(b, []):
            return False
    return True

def listed(lines):
    """More lines for an error message.  pair_all.py prints the first ones and writes all of them to incomplete.txt"""
    return ''.join('\n' + s for s in lines)

def operands(classes, graph):
    """{function: {offset of an operand: (kind, function that it leads to, distance from its start)}}.  For an address outside the
    code, the function is None, and the distance is the address itself."""
    found = {a: {} for a in classes}
    for a, edges in graph[0].items():
        found[a].update((h, (k, t, d)) for h, k, t, d in edges)
    for a, h, k, v in graph[2]:
        found[a][h] = k, None, v
    return found

def elsewhere(X, Y, cn, co, L, R, known):
    """The calls, jumps and addresses of code that lead to another function than in the original, as lines of text.  X is the
    build, Y the original.  cn and co are the classes of the last step in which both sides agree.  known has pairs of functions
    with the same machine code that do not depend on where the code leads.  It may be incomplete."""
    ours, theirs = operands(cn, L), operands(co, R)
    known = {a: b for a, b in known.items() if a in ours and b in theirs}
    peer, lines = {b: a for a, b in known.items()}, []

    def same(t, u):
        if t in known or u in peer:
            return known.get(t) == u
        return cn[t] == co[u]

    def target(t, d):
        return H(t + d) if t is not None else 'nothing' if d is None else H(d) + ' outside the code'

    def compare(a, b):
        for h in sorted(ours[a].keys() | theirs[b].keys()):
            (k, t, d), (j, u, e) = (side.get(h, (None, None, None)) for side in (ours[a], theirs[b]))
            if t is None and u is None or k == j and None not in (t, u) and d == e and same(t, u):
                continue                                # two addresses outside the code are compared by constant_data.py
            lines.append(leads(spot(X, a + h, k or j), target(t, d), spot(Y, b + h, j or k), target(u, e)))
    for a in sorted(known):
        compare(a, known[a])

    # The other functions: as many of those that look the same must lead to the same classes in both files.
    def looks(classes, fields):
        return {a: (c, tuple((h, k, None if t is None else (classes[t], d)) for h, (k, t, d) in sorted(fields[a].items())))
                for a, c in classes.items()}
    x, y = looks(cn, ours), looks(co, theirs)
    more, fewer = Counter(x.values()) - Counter(y.values()), Counter(y.values()) - Counter(x.values())
    for look, n in more.items():
        group = [a for a in sorted(x) if x[a] == look and a not in known]
        there = {y[b]: b for b in y if y[b][0] == look[0] and y[b] in fewer}
        if 0 < len(group) <= n and len(there) == 1:
            for a in group:
                compare(a, *there.values())
        elif group:
            lines.append('in the build, %s leads somewhere else than in the original' % ' or '.join(map(H, group[:6])))
    return lines

def unequal(nn, mm):
    """The functions that look the same more often in the build than in the original, after one more step, as lines of text"""
    count, groups = Counter(mm.values()), defaultdict(list)
    for a, z in sorted(nn.items()):
        groups[z].append(a)
    return ['in the build, %s: what leads here, or where this code leads, is not as in the original' % ' or '.join(map(H, ls[:6]))
            for z, ls in groups.items() if len(ls) > count[z]]

def times(n):
    return {0: 'not at all', 1: 'once'}.get(n, '%d times' % n)

def partition(X, Y, mp, dn, relocs, known=()):
    """Tile .text using literal pieces and field offsets, then refine both graphs."""

    def code(img):
        s, = [s for s in img.sections if s.name == '.text']
        assert s.vsize and s.vsize <= s.raw_size
        return (img.image_base + s.vaddr, img.data[s.raw_off:s.raw_off + s.vsize])
    T, built = code(X)
    other, original = code(Y)
    if other != T:
        raise ValueError('the code starts at %s in the build and at %s in the original' % (H(T), H(other)))
    fn = set()
    with Path(mp).open(encoding='latin1') as f:
        for line in f:
            m = re.match('\\s+0001:\\w+\\s+\\S+\\s+([a-fA-F0-9]{8})\\s+f\\s+(?:i\\s+)?\\S+', line)
            if m:
                fn.add(int(m[1], 16))
    assert fn and min(fn) == T and (max(fn) < T + len(built))
    starts = {T + i for i in range(16, len(built), 16) if built[i - 4:i] == b'\xcc' * 4 and built[i] != 204}

    def dirs(txt):
        found = []
        pattern = re.compile(b'^\\s*([a-f0-9]+): ((?:e8|e9|0f 8[0-9a-f])(?: [a-f0-9]{2}){4})\\s+(?:call|j\\w+)\\s+0x([0-9a-f]+)')
        with Path(dn).open('rb') as f:
            for ln in f:
                m = pattern.match(ln)
                if not m:
                    continue
                a = int(m[1], 16)
                d = bytes.fromhex(m[2].decode())
                assert txt[a - T:a - T + len(d)] == d
                to = a + len(d) + int.from_bytes(d[-4:], 'little', signed=True)
                if T <= to < T + len(txt) and to == int(m[3], 16):
                    found.append(a + len(d) - 4)
        return found

    def segments(x, pts):
        a4 = sorted((p for p in relocs if T <= p < T + len(x)))
        r4 = dirs(x)
        rs = {i: 'a' for i in a4}
        rs.update({i: 'r' for i in r4 if all((v not in rs for v in range(i - 3, i + 4)))})
        ls = sorted(rs)
        pts = sorted(pts)
        assert pts[0] == T
        units = {}
        for a, b in zip(pts, pts[1:] + [T + len(x)]):
            s = x[a - T:b - T]
            fixes = [(i - a, rs[i]) for i in ls[bisect.bisect_left(ls, a):bisect.bisect_left(ls, b)]]
            assert all((i + 4 <= len(s) for i, m in fixes))
            units[a] = (s, tuple(fixes))
        return units

    def patterns(u):
        bysig = defaultdict(list)
        for a, (s, fix) in u.items():
            b = bytearray(s)
            for i, m in fix:
                b[i:i + 4] = b'\x00' * 4
            bysig[bytes(b), fix].append(a)
        return bysig

    def pieces(sig):
        s, f = sig
        prev = 0
        t = []
        for i, k in f:
            if prev < i:
                t.append((prev, s[prev:i]))
            prev = i + 4
        if prev < len(s):
            t.append((prev, s[prev:]))
        return t

    def matches(sig, a, y, check=True):
        s, f = sig
        if a < T or a + len(s) > T + len(y):
            return False
        for i, v in pieces(sig):
            if not y.startswith(v, a - T + i):
                return False
        if check:
            for i, m in f:
                v = struct.unpack_from('<I', y, a - T + i)[0]
                if m == 'r':
                    if not T <= v + a + i + 4 & 4294967295 < T + len(y):
                        return False
                elif not Y.image_base <= v < Y.image_base + Y.size_image:
                    return False
        return True

    def nopad(u):
        v = {}
        for a, (s, f) in u.items():
            n = max(f[-1][0] + 4 if f else 1, len(s.rstrip(b'\xcc')))
            v[a] = (s[:n], f)
        return v

    # Prefer unused signatures, then longer spans. The full tiling and graph must agree.
    def tile(pats, y):
        bins = defaultdict(list)
        for sig in pats:
            ps = pieces(sig)
            prefix = ps[0][1][:6]
            bins[prefix].append((sig, sorted(ps, key=lambda z: -len(z[1]))))
        used = Counter()
        byaddr = {}
        gaps = []
        multi = []
        over = []
        k = 0
        while k < len(y):
            if y[k] == 204 and b'\xcc' not in bins:
                k += 1
                continue
            opts = []
            for z in range(6, 0, -1):
                for sig, p in bins.get(y[k:k + z], ()):
                    n = len(sig[0])
                    if k + n > len(y) or any((not y.startswith(v, k + i) for i, v in p)):
                        continue
                    if not matches(sig, k + T, y, True):
                        continue
                    opts.append(sig)
            if not opts:
                if gaps and gaps[-1][1] == k + T:
                    gaps[-1][1] += 1
                else:
                    gaps.append([k + T, k + T + 1])
                k += 1
                continue
            opts.sort(key=lambda s: (used[s] < len(pats[s]), len(s[0])), reverse=True)
            if len(opts) > 1:
                multi.append((k + T, [len(o[0]) for o in opts]))
            cand = opts[0]
            if used[cand] >= len(pats[cand]):
                over.append(k + T)
            byaddr[k + T] = cand
            used[cand] += 1
            k += len(cand[0])
        gaps = [(a, b, b - a) for a, b in gaps]
        missing = [(pats[s][0], len(pats[s]) - used[s], len(s[0])) for s in pats if len(pats[s]) != used[s]]
        return (byaddr, gaps, missing, multi, over)

    def edges(assigned, raw):
        points = list(sorted(assigned))
        outgoing = defaultdict(list)
        incoming = defaultdict(list)
        extra = []
        pdata = []
        pad = []
        cnt = Counter()
        for a in points:
            pat = assigned[a]
            for h, k in pat[1]:
                v = struct.unpack_from('<I', raw, a + h - T)[0]
                if k == 'r':
                    v = v + a + h + 4 & 4294967295
                if T <= v < T + len(raw):
                    t = points[bisect.bisect_right(points, v) - 1]
                    delta = v - t
                    if delta >= len(assigned[t][0]):
                        pad.append((a, h, k, t, delta))
                    outgoing[a].append((h, k, t, delta))
                    incoming[t].append((h, k, a, delta))
                    cnt[k] += 1
                else:
                    extra.append((a, h, k, v))
        return (outgoing, incoming, extra, pad, cnt)

    # Both graphs share one class index per refinement step.
    def refine(ass1, ass2, x, y, mode=2):
        n, m = (ass1, ass2)
        cn, co = (n, m)
        left, right = (edges(n, x), edges(m, y))
        stats = []
        for i in range(len(n) + 1):
            index = {}

            def roll(z, graph):
                out, inc, *_ = graph
                result = {}
                for a, c in z.items():
                    oid = tuple(((h, k, z[t], d) for h, k, t, d in out.get(a, []))) if i and mode >= 1 else ()
                    iid = tuple(sorted(((h, k, z[t], d) for h, k, t, d in inc.get(a, [])))) if i and mode >= 2 else ()
                    key = (c, oid, iid)
                    result[a] = index.setdefault(key, len(index))
                return result
            nn = roll(cn, left)
            mm = roll(co, right)
            u, v = (Counter(nn.values()), Counter(mm.values()))
            stats.append((i, len(u), len(v), sum((c == 1 for c in u.values())), sum((u - v).values())))
            if u != v:
                break
            cn, co = (nn, mm)
            if i and stats[-1][1] == stats[-2][1]:
                break
        return (stats, cn, co, left, right, nn, mm)
    pats = patterns(nopad(segments(built, fn | starts)))
    N = {a: s for s, ls in pats.items() for a in ls}
    O, gaps, missing, multi, over = tile(pats, original)
    if gaps or missing or over:
        there = Counter(O.values())
        lines = ['in the build, %s: this code occurs %s; in the original, %s' % (H(ls[0]), times(len(ls)), times(there[s]))
                 for s, ls in pats.items() if len(ls) != there[s]]
        lines += ['in the original, %s: %d bytes that belong to no function of the build' % (H(a), n) for a, _, n in gaps]
        raise ValueError('the code of the original could not be divided into the functions of the build' + listed(lines))
    for blocks, raw in ((N, built), (O, original)):
        pos = T
        for p in sorted(blocks):
            assert p >= pos and raw[pos - T:p - T] == b'\xcc' * (p - pos)
            pos = p + len(blocks[p][0])
        assert pos == T + len(raw)
    stats, cn, co, L, R, nn, mm = refine(N, O, built, original)
    # refine() gives the classes of the last step that was tried, and cn and co are older ones if both sides do not agree in it.
    if Counter(nn.values()) != Counter(mm.values()) or L[4] != R[4]:
        lines = elsewhere(X, Y, cn, co, L, R, {a: b for a, b in dict(known).items() if a in N and N[a] == O.get(b)})
        raise ValueError('the code leads to other places' + listed(lines or unequal(nn, mm)))
    if L[3] or R[3]:
        raise ValueError('the code leads behind the end of a function' + listed(
            ['in the %s, %s leads to %s' % (name, spot(img, a + h, k), H(t + d))
             for name, img, g in (('build', X, L), ('original', Y, R)) for a, h, k, t, d in g[3]]))
    if len(stats) < 2 or stats[-1][1] != stats[-2][1]:
        raise ValueError('the functions could not be compared to the end')
    return (N, O, cn, co, L, R)

def engine(X, Y, mp, dn, known=()):
    """known: pairs of the first pass.  They only serve the message if the code of both files leads to other places."""
    if not __debug__:
        raise ValueError('start Python without the option -O')
    relocs = set(relocations(X))
    N, O, cn, co, L, R = partition(X, Y, mp, dn, relocs, known)
    clsN = defaultdict(list)
    clsO = defaultdict(list)
    for v, z in cn.items():
        clsN[z].append(v)
    for v, z in co.items():
        clsO[z].append(v)
    for d in (clsN, clsO):
        for v in d.values():
            v.sort()
    points = sorted(N)
    qpoints = sorted(O)
    E = sorted(((a, h, v) for a, h, t, v in L[2]))
    assert all((t == 'a' for a, h, t, v in L[2] + R[2]))
    assert {a + h for a, h, v in E} == {v for v in relocs if section(X, v) == '.text' and section(X, word(X, v)) != '.text'}

    def ascode(img, t):
        ps, blocks, classes = (points, N, cn) if img is X else (qpoints, O, co)
        i = bisect.bisect_right(ps, t) - 1
        if i < 0:
            return None
        a = ps[i]
        return (classes[a], t - a) if t - a < len(blocks[a][0]) else None

    class Read:

        def __init__(self, img):
            self.i = img
            self.amb = []
            self.dest = []
            self.seen = {}
            self.code_count = 0
            self.regions = []
            self.at = None                              # the last record, for a message

        def get(self, v, n, kind, offsets=()):
            self.at = v
            need(n > 0 and tag(self.i, v) == kind)
            r = rw(self.i, v, n)
            need(r and len(r) == n)
            if self.i is X:
                need({q - v for q in range(v - 3, v + n) if q in relocs} == set(offsets))
            self.regions.append((v, n))
            return r

        def rec(self, v, n, ptr, kind='.rdata'):
            self.at = v
            need(1 <= n <= 4096)
            z = rw(self.i, v, n * 4)
            need(z and len(z) == n * 4)
            a = struct.unpack('<%dI' % n, z)
            self.get(v, n * 4, kind, [4 * p for p in ptr if a[p]])
            return a

        def code(self, p):
            if not p:
                return None
            e = ascode(self.i, p)
            need(e is not None)
            self.code_count += 1
            self.dest.append((p - e[1], e[1]))
            if len(clsO[e[0]]) != 1:
                self.amb.append(e)
            return e

        def slots(self, v):
            out = []
            for p in range(v, v + 4 * 1024, 4):
                t = word(self.i, p)
                if t is None or tag(self.i, t) != '.text':
                    break
                self.rec(p, 1, [0])
                out.append(self.code(t))
            need(0 < len(out) < 1024)
            return tuple(out)

        def typedesc(self, v):
            need(v)
            vt, spare = self.rec(v, 2, [0], '.data')
            need(not spare and vt)
            s = bytearray()
            for j in range(2048):
                val = rw(self.i, v + 8 + j, 1)
                need(val)
                s += val
                if val == b'\x00':
                    break
            need(s.startswith(b'.') and s.endswith(b'\x00'))
            self.get(v + 8, len(s), '.data')
            return (self.slots(vt), spare, bytes(s))

        def vtable(self, v):
            col, = self.rec(v - 4, 1, [0])
            need(col)
            sign, adj, cd, td, cl = self.rec(col, 5, [3, 4])
            need(sign == 0)
            ty = self.typedesc(td)
            hierarchy = self.hierarchy(cl)
            need(ty == hierarchy[-1][0][0])
            return (sign, adj, cd, ty, hierarchy, self.slots(v))

        def hierarchy(self, cl):
            if cl in self.seen:
                return ('ref', self.seen[cl])
            self.seen[cl] = len(self.seen)
            sig, att, n, ba = self.rec(cl, 4, [3])
            need(sig == 0 and 1 <= n <= 1024)
            bases = []
            for d in self.rec(ba, n, range(n)):
                ty, nc, m, p, q, fl = self.rec(d, 6, [0])
                sub = None
                if fl & 64:
                    nested, = self.rec(d + 24, 1, [0])
                    need(nested)
                    sub = self.hierarchy(nested)
                bases.append((self.typedesc(ty), nc, m, p, q, fl, sub))
            return (sig, att, tuple(bases))

        def funcinfo(self, v):
            magic, m, uw, n, tr, ni, ip, es, flags = self.rec(v, 9, [2, 4, 6, 7])
            need(magic == 429065506 and m <= 4096 and (n <= 512) and (not (ni or ip or es)))
            need(bool(m) == bool(uw) and bool(n) == bool(tr))
            unwind = []
            tries = []
            for k in range(m):
                s, p = self.rec(uw + 8 * k, 2, [1])
                unwind.append((s, self.code(p)))
            for k in range(n):
                l, h, ch, num, hh = self.rec(tr + 20 * k, 5, [4])
                need(1 <= num <= 64 and hh)
                handlers = []
                for i in range(num):
                    adj, t, disp, addr = self.rec(hh + 16 * i, 4, [1, 3])
                    need(addr)
                    handlers.append((adj, self.typedesc(t) if t else None, disp, self.code(addr)))
                tries.append((l, h, ch, tuple(handlers)))
            return (magic, m, n, ni, ip, es, flags, tuple(unwind), tuple(tries))

        def throw(self, v):
            attr, unw, fwd, ca = self.rec(v, 4, [1, 2, 3])
            need(ca and (not fwd))
            n, = self.rec(ca, 1, [])
            need(0 < n <= 256)
            cs = []
            for p in self.rec(ca + 4, n, range(n)):
                props, typ, m, d, z, sz, copy = self.rec(p, 7, [1, 6])
                cs.append((props, self.typedesc(typ), m, d, z, sz, self.code(copy)))
            return (attr, self.code(unw), fwd, tuple(cs))
    I = SimpleNamespace(X=X, Y=Y, N=N, O=O, cn=cn, co=co, clsN=clsN, clsO=clsO, L=L, R=R, points=points, qpoints=qpoints, relocs=relocs, E=E, rw=rw, word=word, section=section)

    def way(i, v, j, w):
        """A line for a message: the place i of the build leads to v, and the place j of the original to w"""
        kind = 'a' if i in I.relocs else 'r'
        return leads(spot(X, i, kind), v, spot(Y, j, kind), w)

    def safe(img):
        """The table of the exception handlers that Windows accepts (/SAFESEH): [(place, handler)]"""
        side = 'in the build, ' if img is X else 'in the original, '
        loc = img.image_base + img.dirs[10][0]
        size, ptr, n = (I.word(img, loc + k) for k in (0, 64, 68))
        if not size or size < 72 or not ptr or not n or not I.word(img, ptr) or not I.word(img, ptr + 4 * (n - 1)):
            raise ValueError('the load configuration names no table of exception handlers' + listed([side + H(loc)]))
        table = [(ptr + 4 * i, img.image_base + I.word(img, ptr + 4 * i)) for i in range(n)]
        wrong = ['%sthe entry at %s names %s, and the one in front of it names %s' % (side, H(p), H(v), H(u))
                 for (_, u), (p, v) in zip(table, table[1:]) if v <= u]
        if wrong:
            raise ValueError('the table of the exception handlers is not in order' + listed(wrong))
        return table

    def add(index, k, v):
        if k in index:
            raise ValueError('multiple values for one occurrence' + listed(['in the build or in the original, ' + H(k)]))
        index[k] = v

    class Side:

        def __init__(self, img):
            self.img = img
            if img is I.X:
                self.blocks, self.classes, self.ps, self.edges = (I.N, I.cn, I.points, I.L)
            else:
                self.blocks, self.classes, self.ps, self.edges = (I.O, I.co, I.qpoints, I.R)
            side = 'in the build, ' if img is X else 'in the original, '
            handlers = safe(img)
            self.safe = {v for _, v in handlers}
            self.external = defaultdict(list)
            self.thunks = {}
            wrong, stray = [], []
            for a, d, k, v in self.edges[2]:
                self.external[a].append((d, v))
                if (I.section(img, v) == '.rdata' and d >= 1 and I.rw(img, a + d - 1, 1) == b'\xb8'
                        and I.rw(img, a + d + 4, 1) == b'\xe9'):        # mov eax, table and jmp
                    if I.word(img, v) == 429065506:
                        add(self.thunks, a, (d, v))
                        if a not in self.safe:
                            wrong.append('%sthe handler %s is not in the table of the exception handlers' % (side, H(a)))
                    elif a in self.safe:
                        stray.append('%sthe handler %s names %s, but no exception table starts there' % (side, H(a), H(v)))
            s = next((s for s in img.sections if s.name == '.rdata'))
            base = img.image_base + s.vaddr
            data = I.rw(img, base, s.vsize)
            magic = struct.pack('<I', 429065506)
            found = set()
            i = data.find(magic)
            while i >= 0:
                found.add(base + i)
                i = data.find(magic, i + 1)
            users = defaultdict(list)
            for a, (d, v) in sorted(self.thunks.items()):
                users[v].append(a)
            wrong += ['%s%d handlers name the exception table at %s: %s' % (side, len(ls), H(v), ', '.join(map(H, ls[:6])))
                      for v, ls in sorted(users.items()) if len(ls) > 1]
            wrong += ['%sno handler names the exception table at %s' % (side, H(v)) for v in sorted(found - set(users))]
            if wrong:
                stray += ['%sthe entry at %s of the table of the exception handlers names %s, but no function starts there'
                          % (side, H(p), H(v)) for p, v in handlers if v not in self.blocks]
                raise ValueError('the exception data do not fit together' + listed(stray + wrong))
            self.decoded = {}
            for v in sorted(found):
                dec = Read(img)
                try:
                    self.decoded[v] = (dec.funcinfo(v), dec.dest)
                except Unsupported:
                    leader = [', to which the address at %s leads,' % H(v + k) for k in (8, 16) if I.word(img, v + k) == dec.at]
                    wrong.append('%sthe handler %s names the exception table at %s, and its record at %s%s is wrong'
                                 % (side, H(users[v][0]), H(v), H(dec.at), ''.join(leader)))
            if wrong:
                raise ValueError('the exception data are wrong' + listed(wrong))

        def containing(self, v):
            a = span(self.ps, v)
            assert v - a < len(self.blocks[a][0])
            return a
    A = Side(X)
    B = Side(Y)

    def candidates(a):
        return I.clsO[I.cn[a]]

    def single(a):
        return len(candidates(a)) == 1

    def sameclass(a, t):
        return a in I.cn and t in I.co and (I.cn[a] == I.co[t]) and (I.N[a] == I.O[t])

    def unpack(side, v):
        a = side.containing(v)
        return (a, v - a)

    # Use state/ordinal and structure fields as keys, never the absolute address.
    def table_uses(side, thunk):
        img = side.img
        d, f = side.thunks[thunk]
        rep, _ = side.decoded[f]
        uw = I.word(img, f + 8)
        tr = I.word(img, f + 16)
        for j, (state, act) in enumerate(rep[-2]):
            if act:
                slot = uw + j * 8 + 4
                to = struct.unpack('<i', I.rw(img, slot - 4))[0]
                assert to & 4294967295 == state
                yield ('unwind', 'state=%d,to=%d' % (j, to), slot, I.word(img, slot))
        for k, (lo, hi, ch, handlers) in enumerate(rep[-1]):
            hh = I.word(img, tr + 20 * k + 16)
            for j in range(len(handlers)):
                slot = hh + j * 16 + 12
                yield ('catch', 'try=%d,handler=%d' % (k, j), slot, I.word(img, slot))

    def unlike(f, g):
        """The first records in which two exception tables differ, as lines of a message"""
        x, y = A.decoded[f][0], B.decoded[g][0]
        for part, pointer, size in ((-2, 8, 8), (-1, 16, 20)):     # the states, then the try blocks
            if len(x[part]) != len(y[part]):
                break
            for k, (p, q) in enumerate(zip(x[part], y[part])):
                if p != q:
                    i, j = I.word(X, f + pointer) + size * k, I.word(Y, g + pointer) + size * k
                    if part == -1 and p[:3] == q[:3] and len(p[3]) == len(q[3]):    # the try block itself is equal:
                        n = [u != v for u, v in zip(p[3], q[3])].index(True)        # name its first other handler
                        i, j = I.word(X, i + 16) + 16 * n, I.word(Y, j + 16) + 16 * n
                    return ['in the build, the record at %s is another one; in the original, it stands at %s' % (H(i), H(j))]
        if (x[1], x[2]) != (y[1], y[2]):
            return ['in the build, %d states and %d try blocks; in the original, %d and %d' % (x[1], x[2], y[1], y[2])]
        if x[6] != y[6]:                                    # the same records, so only the last field is left
            return ['in the build, the flags at %s are %X; in the original, the flags at %s are %X' % (
                H(f + 32), x[6], H(g + 32), y[6])]
        return []

    def idle_states(f, g):
        """Do two exception tables only differ in states at the end of the longer one that name no action of their own?  Such
        states lead to no other function, so the functions can be paired all the same.  verify.py compares the tables themselves.
        Every state must lead to an earlier one or to none."""
        x, y = A.decoded[f][0], B.decoded[g][0]
        short, long = sorted((x[7], y[7]), key=len)
        return ((x[0], *x[2:7], x[8]) == (y[0], *y[2:7], y[8]) and long[:len(short)] == short
                and not any(act for _, act in long[len(short):])
                and all(to == 4294967295 or to < k for k, (to, _) in enumerate(long)))

    def exception_slots(img, v):
        if I.word(img, v + 4):
            yield ('destructor', v + 4, I.word(img, v + 4))
        arr = I.word(img, v + 12)
        for j in range(I.word(img, arr)):
            p = I.word(img, arr + 4 + j * 4) + 24
            if I.word(img, p):
                yield ('copy=%d' % j, p, I.word(img, p))

    def kindof(v):
        if I.section(X, v) != '.rdata':
            return ''
        if v in I.relocs and v - 4 in I.relocs and (I.section(X, I.word(X, v)) == '.text') and (I.section(X, I.word(X, v - 4)) == '.rdata'):
            return 'vtable'
        if v + 4 in I.relocs and v + 12 in I.relocs and (I.section(X, I.word(X, v + 4)) == '.text') and (I.word(X, v + 8) == 0) and (I.section(X, I.word(X, v + 12)) == '.rdata'):
            return 'throw'
        return ''

    def scan_type(img, v, kind):
        decoder = Read(img)
        rep = getattr(decoder, kind)(v)
        if kind == 'vtable':
            slots = [('slot=%d' % j, v + j * 4, I.word(img, v + j * 4)) for j in range(len(rep[-1]))]
        else:
            slots = list(exception_slots(img, v))
        return (rep, slots)

    # Validate both bounds and the complete non-null call loop, including its back edge.
    def initializer(side, src, d):
        site = src + d
        img = side.img
        if I.rw(img, site - 1, 1) != b'\xbe' or I.rw(img, site + 4, 3) != b'\x8b\xc6\xbf' or I.rw(img, site + 11, 19) != bytes.fromhex('3bc759730f8b0685c07402ffd083c6043bf772') or (I.rw(img, site + 30, 1) != b'\xf1'):
            return
        begin, end = (I.word(img, site), I.word(img, site + 7))
        assert (d + 7, end) in side.external[src] and I.section(img, begin) == I.section(img, end) == '.rdata'
        assert begin < end and (end - begin) % 4 == 0 and (I.word(img, begin) == I.word(img, end) == 0)
        values = [(p, I.word(img, p)) for p in range(begin, end, 4) if I.word(img, p)]
        assert all((v in side.blocks for p, v in values))
        if img is X:
            assert all((p in I.relocs for p, v in values))
        return (begin, end, values)

    # Compare length-prefixed data tokens loaded by mov edx, imm32 followed by a tail jump.
    def descriptor(img, a):
        if I.rw(img, a, 1) != b'\xba' or I.rw(img, a + 5, 1) != b'\xe9':
            return
        v = I.word(img, a + 1)
        if I.section(img, v) != '.data':
            return
        n = I.rw(img, v, 1)[0]
        data = I.rw(img, v + 1, n)
        if not n or not data or (not re.fullmatch(b'[a-zA-Z0-9_]+', data)):
            return
        return (v, data)

    # Other references must come from singleton code classes.
    def alias_keys(side, v):
        return tuple(sorted(((side.classes[p], d) for p, d in side.xrefs.get(v, ()) if len(I.clsO[side.classes[p]]) == 1 and I.rw(side.img, p + d - 1, 1) == b'\xba')))

    def table_ok(groups, right):
        return len(groups) == len(right) and all((sameclass(x, y) for (_, x), (_, y) in zip(groups, right)))

    class Match:

        def __init__(self):
            self.m = {}
            self.rev = {}
            self.first = {}
            self.log = []
            self.checks = []
            self.init = []
            self.math = []
            self.fi = []
            self.idle = []
            self.skip = []
            for side in (A, B):
                side.xrefs = defaultdict(list)
                for a, d, k, v in side.edges[2]:
                    side.xrefs[v].append((a, d))
            for a in I.points:
                if single(a):
                    self.lock(Proof(a, candidates(a)[0], 'graph', 0, 0, 'class=%d' % I.cn[a], 0, 0, 0, '-'))

        # Require a proven parent and a one-to-one binding in both directions.
        def lock(self, r):
            a, t = (r.a, r.t)
            if not sameclass(a, t):
                raise ValueError('different code classes')
            if r.parent and (self.m.get(r.parent) != r.peer or r.parent == a):
                raise ValueError('unproven parent')
            if a in self.m and self.m[a] != t or (t in self.rev and self.rev[t] != a):
                raise ValueError('two functions instead of one, or one instead of two' + listed([way(r.field, a, r.other, t)]))
            if a not in self.m:
                self.m[a] = t
                self.rev[t] = a
                self.first[a] = len(self.log)
                self.log.append(r)
                return True
            return False

        def via(self, a, b, kind, key, i, j, v, w, detail):
            p, d = unpack(A, v)
            q, e = unpack(B, w)
            if d != e or not sameclass(p, q):
                raise ValueError('a table leads to other places' + listed([way(i, v, j, w)]))
            if p == a:
                assert b == q
                return
            r = Proof(p, q, kind, a, b, key, i, j, d, detail)
            self.lock(r)
            self.checks.append(r)

        def handler(self, h, t):
            d, f = A.thunks[h]
            j, g = B.thunks[t]
            x = list(table_uses(A, h))
            y = list(table_uses(B, t))
            if d == j and A.decoded[f][0] != B.decoded[g][0] and idle_states(f, g):
                self.idle.append((h, t, f, g, A.decoded[f][0][1], B.decoded[g][0][1]))
            elif d != j or A.decoded[f][0] != B.decoded[g][0]:
                lines = [way(h + d, f, t + j, g)] + unlike(f, g)
                for (kind, key, i, v), (_, _, j, w) in zip(x, y):
                    self.via(h, t, kind, key, i, j, v, w, '-')
                raise ValueError('another table for the handling of exceptions' + listed(lines))
            self.fi.append((h, t, d, f, g, len(x), digest(A.decoded[f][0])))
            for (kind, key, i, v), (other, label, j, w) in zip(x, y, strict=True):
                assert (kind, key) == (other, label)
                self.via(h, t, kind, key, i, j, v, w, 'FI=' + H(f) + '/' + H(g))

        def tables(self):
            seen = set()
            for a in I.points:
                if not single(a):
                    continue
                b = self.m[a]
                for d, v in A.external.get(a, ()):
                    t = I.word(Y, b + d)
                    if (d, t) not in B.external.get(b, ()):
                        raise ValueError('external operand mismatch')
                    kind = kindof(v)
                    if not kind or (v, t) in seen:
                        continue
                    seen.add((v, t))
                    try:
                        rep, slots = scan_type(X, v, kind)
                        val, others = scan_type(Y, t, kind)
                    except Unsupported:
                        self.skip.append((kind, H(v), H(t)))
                        continue
                    if rep != val:
                        for (_, i, x), (_, j, y) in zip(slots, others):
                            self.via(a, b, kind, '-', i, j, x, y, '-')
                        raise ValueError('another table' + listed([way(a + d, v, b + d, t)]))
                    for (key, i, x), (key2, j, y) in zip(slots, others, strict=True):
                        assert key == key2
                        self.via(a, b, kind, 'field=%d,' % d + key, i, j, x, y, H(v) + '/' + H(t) + '/' + digest(rep))

        def initializers(self):
            for a in I.points:
                if not single(a):
                    continue
                b = self.m[a]
                for d, v in A.external.get(a, ()):
                    hit = initializer(A, a, d)
                    if not hit:
                        continue
                    p, q, x = hit
                    r, s, y = initializer(B, b, d)
                    if not table_ok(x, y):
                        raise ValueError('the table of the start-up functions leads to other places' + listed(
                            [way(i, t, j, u) for (i, t), (j, u) in zip(x, y) if not sameclass(t, u)] or
                            ['in the build, %s has %d functions; in the original, %s has %d' % (H(p), len(x), H(r), len(y))]))
                    for idx, ((i, t), (j, u)) in enumerate(zip(x, y, strict=True)):
                        self.init.append((a, b, d, p, q, r, s, idx, i, j, t, u))
                        self.via(a, b, 'initializer', 'call=%d' % idx, i, j, t, u, 'bounds_field=%d,%d' % (d, d + 7))

        def aliases(self):
            for a in I.points:
                if single(a):
                    continue
                entry = descriptor(X, a)
                if not entry:
                    continue
                v, token = entry
                keys = alias_keys(A, v)
                if not keys:
                    continue
                fit = []
                for t in candidates(a):
                    arg = descriptor(Y, t)
                    if arg and token == arg[1] and (alias_keys(B, arg[0]) == keys):
                        fit.append(t)
                if len(fit) == 1:
                    t, = fit
                    z, d = keys[0]
                    p, = I.clsN[z]
                    q, = I.clsO[z]
                    self.math.append((a, t, p, q, d, v, I.word(Y, t + 1), token.decode()))
                    self.via(p, q, 'shared_object', 'reference=%d,other=1' % d, p + d, q + d, a, t, 'EDX=' + H(v) + '/' + H(I.word(Y, t + 1)) + ';token=' + token.hex())

        def forward(self, a, t):
            for (d, k, p, off), (j, z, q, add) in zip(A.edges[0].get(a, ()), B.edges[0].get(t, ()), strict=True):
                assert (d, k, off) == (j, z, add)
                self.via(a, t, 'edge', 'field=%d,kind=%s' % (d, k), a + d, t + d, p + off, q + add, '-')

        def run(self, order=True):
            done = set()
            for h in sorted(A.thunks):
                if h in self.m:
                    self.handler(h, self.m[h])
                    done.add(h)
            self.tables()
            if order:
                self.initializers()
            self.aliases()
            pos = 0
            while pos < len(self.log):
                pr = self.log[pos]
                pos += 1
                if pr.a in A.thunks and pr.a not in done:
                    self.handler(pr.a, pr.t)
                    done.add(pr.a)
                self.forward(pr.a, pr.t)
            return self

        def options(self, a):
            if a in self.m:
                return [self.m[a]]
            return [v for v in candidates(a) if v not in self.rev]

        # The completion is only a consistency test and never chooses among candidates.
        def witness(self):
            m = self.m.copy()
            for z, group in I.clsN.items():
                free = [a for a in group if a not in m]
                remain = [b for b in I.clsO[z] if b not in self.rev]
                m.update(zip(free, remain, strict=True))
            assert validate_map(m, A, B)
            return m
    return SimpleNamespace(I=I, A=A, B=B, Match=Match, initializer=initializer, table_ok=table_ok, descriptor=descriptor, table_uses=table_uses, scan_type=scan_type, kindof=kindof, alias_keys=alias_keys)


RESULT = ('fpair_line x candidates_y status group size_n span_size class before after rule proof_line '
          'depth root_x parent_x role c08_entry missing').split()
EXTRA = ('init_required init_only without_init_count without_init_y usable_aliases '
         'compatibility_count compatible_y rule_chain proof_chain').split()
STEP = 'x y rule depth parent_line parent_x parent_y role field_x field_y addend evidence'.split()


def hex0(v):
    return H(v) if v else '-'


def c08_entries(ctx, matched):
    """Mark the unwind-action entry subset. No C08 result is used to choose a candidate."""
    hits=set()
    A=ctx.A
    for a in matched:
        handlers=[t for h,k,t,d in A.edges[0].get(a,()) if k=='a' and not d and
                  t in A.thunks and rw(A.img,a+h-1,1)==b'\x68' and h+4<=96]
        for h in handlers:
            for kind,key,site,t in ctx.table_uses(A,h):
                if kind!='unwind':continue
                for field,op,target,addend in A.edges[0].get(t,()):
                    if not addend and target not in matched:
                        hits.add(target)
    return hits


def chain_index(D):
    """Local line numbers use the C07 proof order. Each TSV row also embeds its whole path."""
    paths={}
    for line,r in enumerate(D.log,2):
        p=r.parent
        assert D.first[r.a]==line-2 and (not p or p in paths)
        path=paths[p] if p else ()
        steps=(H(r.a),H(r.t),r.kind,len(path),D.first[p]+2 if p else '-',
               hex0(p),hex0(r.peer),r.key,hex0(r.field),hex0(r.other),r.delta,r.detail)
        paths[r.a]=path+(dict(zip(STEP,steps,strict=True)),)
    return paths


def cross_refs(ctx, partial):
    fwd=defaultdict(set)
    rev=defaultdict(set)
    for a,d,v in ctx.I.E:
        if a in partial.m:
            t=word(ctx.I.Y,partial.m[a]+d)
            fwd[v].add(t)
            rev[t].add(v)
    return fwd,rev


def sensitivity(ctx,a,choices,partial,refs):
    # Use the no-order run, including *indirect* dependents of initialization slots.
    options=partial.options(a)
    required=len(choices)==1 and len(options)>1
    if not required:
        return (0,0,len(options),hx(options),'-','-','-')
    fwd,rev=refs
    slots=[(h,v) for h,v in ctx.A.external.get(a,())
           if len(fwd[v])==1 and len(rev[next(iter(fwd[v]))])==1]
    compatible=[t for t in options if all(word(ctx.I.Y,t+h) in fwd[v] for h,v in slots)]
    if choices[0] not in compatible:
        raise ValueError('by the order of the start-up functions these are partners, but they name other data' + listed(
            ['in the build, %s; in the original, %s' % (H(a), H(choices[0]))]))
    return (1,int(len(compatible)>1),len(options),hx(options),len(slots),len(compatible),hx(compatible))


def render(X,Y,mp,dn,rows):
    """Compute an independent start report. Never mutate the original fpair rows."""
    ctx=engine(X,Y,mp,dn,{r[0]:r[4] for r in rows if r[7]=='M'})
    I=ctx.I
    full=ctx.Match().run()
    partial=ctx.Match().run(order=False)
    refs=cross_refs(ctx,partial)
    paths=chain_index(full)
    selected=[(i,r) for i,r in enumerate(rows,2) if r[7]=='-' and r[4] is None]
    opts={r[0]:full.options(r[0]) for _,r in selected}
    # Validate a completion only when all unpaired starts have direct evidence.
    # No witness is used to choose an unproven member of a class.
    if all(a in paths for a in opts):
        full.witness()
    matched={r[0]:r[4] for r in rows if r[7]=='M'}
    if set(I.N)!={r[0] for r in rows} or len(rows)!=len(I.N):
        raise ValueError('incompatible fpair start inventory')
    if any(b not in full.options(a) for a,b in matched.items()):
        raise ValueError('existing match conflicts with code or structural evidence')
    hits=c08_entries(ctx,matched)
    used=set(matched.values())
    out=io.StringIO(newline='')
    writer=csv.writer(out,delimiter='\t',lineterminator='\n')
    writer.writerow(RESULT+EXTRA)
    for line,r in selected:
        a,g,n=r[0],r[1],r[3]
        choices=opts[a]
        path=paths.get(a,())
        if len(choices)==1 and not path:
            # A leftover singleton from exclusion alone is not a direct proof.
            choices=I.clsO[I.cn[a]]
        if path and choices[0] in used:
            raise ValueError('a start already has another owner')
        if path:used.add(choices[0])
        item=path[-1] if path else {}
        state=ident(choices)
        missing='-' if path else ('no independent structure field or caller separates starts of this class' if choices else 'code or structure constraints disagree')
        z=I.cn[a]
        fields=(line,H(a),hx(choices),state,g,n,len(I.N[a][0]),z,len(I.clsO[z]),len(choices),
                item.get('rule','-'),full.first[a]+2 if path else '-',item.get('depth','-'),
                path[0]['x'] if path else '-',item.get('parent_x','-'),item.get('role','-'),int(a in hits),missing)
        extra=sensitivity(ctx,a,choices,partial,refs)
        writer.writerow(fields+extra+('>'.join(q['rule'] for q in path) or '-',
                                     json.dumps(path,separators=(',',':'),ensure_ascii=False)))
    return out.getvalue()
