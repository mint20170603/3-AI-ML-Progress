"""Compares the functions and the data of a new build with the archived regular build.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/verify/compare_builds.py FOLDER [--against OWN] [--expect TABLES]
    python -I -B -X utf8 tools/verify/compare_builds.py --earlier NAME [--expect TABLES]

FOLDER is the output of pair_all.py for the new build: work/pair-build after "check_build.py".  This takes about ten seconds.
If the archived regular build is missing, one of your own takes its place with --against.  OWN is the output of pair_all.py
for it, and it can be in another copy of the repository.  Make it from the source as supplied and check it with check_build.py.
With --earlier, the "new" build is the archived regular build, and the "archived" one is that of an earlier baseline, which
tools/config-NAME.json describes.  What was found out about the earlier one, one function after the other, then holds for both.
This repository has no earlier baseline at present.

pair_all.py compares a build with the original.  When functions differ, it stops after its first pass, and thousands of functions
stay without a result.  This tool compares the new build with the archived one instead, where names identify the functions.
The archived build has the machine code of the original, so what equals the archived build equals the original as well.
The linker merges equal functions.  Then one function has several names, and any of them identifies it.

Two functions are equal if they have the same length and the same bytes, apart from fields with an address or with the distance
of a call or jump out of the function.  Such a field counts by its target: the name of a function, the name of an import, or the
name and the first bytes of data.  The tool also compares what stands behind the listed part of a function, up to the filling in
front of the next one: some functions of the runtime library have further code or a table there.  A listing can miss a
call behind a table.  If only one of the two listings shows a call, the tool reads the same bytes of the other build as a distance
too.  Such a call counts as equal only if both lead to the same place of the same function.  The output lists these calls, but
of a function with a difference only the ones in front of it.
    same       the code is equal and so are the targets
    target     the code is equal, but a field leads to another function or to other data.  An address can also stand for the end
               of a table, with something else behind it, so look at these one by one.
    moved      equal code and targets, but under another name or from another object file
    moved target   the same, but a field leads to another function or to other data
    tail       the listed part is equal, but not what stands behind it, in front of the next function
    different  other instructions or another length
    archived   only in the archived build                    new        only in the new build
The table functions.tsv in work/compare-builds/ lists all functions that are not the same.  A variable without a name counts as
equal if its first bytes are equal and every function with equal code has the same new variable in its place.  In the same way,
a call counts as equal if several functions share the name and it leads to the partner of the archived one.  The small functions
for exceptions have a row there too.  The output counts them in a line of their own if they belong to a function that is not
equal.

The linker also puts the data into another order.  So the tool looks up every stretch of .rdata and .data in the other build.
The table data.tsv lists the bytes that are in no equal stretch of 12 bytes or more.  A few bytes between other neighbors can
appear there although the value itself is equal, so look at these one by one.  Import tables, debug data and the list of
exception handlers are left out, because the linker makes them.

Then it follows the addresses: the ones that functions with equal code use, the names that both builds have, and the pointers
that it finds there.  It compares what stands at each of them, up to the next such address in either build.  A row "behind" shows
the first place where this differs, and its note names the user.  An address can also stand for the end of a table, so look at
these one by one, too.  The output counts these pairs of addresses and the bytes, without the pairs that only have zeros in both
builds.  Two stretches can overlap, and then some bytes count twice.

--expect compares both results with functions.tsv and data.tsv in a folder such as research/r464-ml1, or in the output of an
earlier run.  Exit code 0: they are the ones of these tables, or without --expect, everything is the same.
"""
import argparse
import bisect
import collections
import ctypes
import json
import os
import re
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import original_db  # noqa: E402
import repo  # noqa: E402
from pe import PE  # noqa: E402

INSN = re.compile(r"^  ([0-9a-f]{6}): ((?:[0-9a-f]{2} )+)\s*\t(\S+)")
BRANCH = {"call", "jmp"} | {"j" + c for c in "o no b ae e ne be a s ns p np l ge le g".split()}
COLUMNS = "ours", "obj", "size_n", "orig", "name"        # what this tool reads in the table of pair_all.py
PART = re.compile(r"(__unwindfunclet|__ehhandler|__catch)\$(.*?)(\$\d+)?$")
STRING = re.compile(rb"[\t\n\r -~]{2,}\0")
FOUR_BYTES = set(bytes.fromhex("0b2333392b033b818385898bc7d8d9dadbf7ff"))  # these read or write 4 bytes at a fixed address
SYMBOL = re.compile(r" [0-9a-f]{4}:[0-9a-f]{8}\s+(\S+)\s+([0-9a-f]{8})\s")
NAMELESS = "(static after "          # pair_all.py names a function without a symbol after the one in front of it
WINDOW = 12                          # the shortest stretch of data that counts as equal


class Build:
    def __init__(self, exe, link_map, table, listing):
        self.pe = PE(str(exe))
        self.base = self.pe.image_base
        text = next(s for s in self.pe.sections if s.name == ".text")
        self.low, self.high = self.base + text.vaddr, self.base + text.vaddr + text.vsize
        self.rows = {}
        for n, r in enumerate(repo.table(table, COLUMNS, more=True), 2):
            if not re.fullmatch("[0-9A-F]{6}", r["ours"]) or int(r["ours"], 16) in self.rows:
                raise SystemExit("%s, line %d: %r is no address of a function, or an earlier line has it as well" % (
                    repo.show(table), n, r["ours"]))
            self.rows[int(r["ours"], 16)] = r
        if not self.rows:
            raise SystemExit("%s has no functions" % repo.show(table))
        self.starts = sorted(self.rows)
        self.names = {va: {r["name"]} for va, r in self.rows.items() if not r["name"].startswith(NAMELESS)}
        self.labels = {}                                # the names of data
        with open(link_map, encoding="latin-1") as f:
            for ln in f:
                m = SYMBOL.match(ln)
                if m:
                    va = int(m[2], 16)
                    if va in self.rows or not self.low <= va < self.high:
                        (self.names if va in self.rows else self.labels).setdefault(va, set()).add(m[1])
        self.labeled = sorted(self.labels)
        count = collections.Counter(n for names in self.names.values() for n in names)
        self.shared = {n for n, times in count.items() if times > 1}
        self.pointers = self.relocations()
        self.imports = {va: "%s %s" % (dll.lower(), name) for va, (dll, name) in self.pe.imports().items()}
        self.branches = set()
        with open(listing, encoding="latin-1") as f:
            for ln in f:
                m = INSN.match(ln)
                if m and m[3] in BRANCH and len(m[2].split()) in (5, 6):
                    self.branches.add(int(m[1], 16) + len(m[2].split()) - 4)

    def relocations(self):
        section = next((s for s in self.pe.sections if s.name == ".reloc"), None)
        if section is None:
            raise SystemExit("%s has no relocation table: this tool needs the baseline image" % self.pe.path)
        data, out, at = self.pe.data[section.raw_off:section.raw_off + section.vsize], set(), 0
        while at + 8 <= len(data):
            page, size = struct.unpack_from("<II", data, at)
            if size < 8:
                break
            for k in range(at + 8, at + size, 2):
                v = struct.unpack_from("<H", data, k)[0]
                if v >> 12 == 3:
                    out.add(self.base + page + (v & 0xFFF))
            at += size
        return out

    def end(self, start):
        """The start of the next function, without the filling in front of it"""
        k = bisect.bisect_right(self.starts, start)
        end = self.starts[k] if k < len(self.starts) else self.high
        while end > start + 1 and self.pe.u8(end - 1) == 0xCC:
            end -= 1
        return end

    def function(self, va):
        """(start, name) of the function that contains an address, or None outside of the code"""
        if not self.low <= va < self.high:
            return None
        start = self.starts[max(0, bisect.bisect_right(self.starts, va) - 1)]
        return start, self.rows[start]["name"]

    def fields(self, start, data):
        """Offset -> (kind, target) of every field with an address or a distance"""
        out, i = {}, 0
        while i < len(data) - 3:
            if start + i in self.pointers:
                out[i] = "address", struct.unpack_from("<I", data, i)[0]
                i += 3
            elif start + i in self.branches and not any(start + i + k in self.pointers for k in (1, 2, 3)):
                to = distance(start, data, i)
                if self.low <= to < self.high and not start <= to < start + len(data):
                    out[i] = "distance", to
            i += 1
        return out

    def place(self, va):
        """(names, distance) of the named data at an address or in front of it"""
        k = bisect.bisect_right(self.labeled, va) - 1
        return self.labels[self.labeled[k]], va - self.labeled[k]

    def section(self, va):
        return next((s.name for s in self.pe.sections if s.vaddr <= va - self.base < s.vaddr + max(s.vsize, s.raw_size)), "")

    def data_at(self, va, size=8):
        """What a pointer to data leads to: an import, a text, or some bytes in which a pointer counts by its kind"""
        if va in self.imports:
            return self.imports[va]
        raw = bytes(self.pe.read(va, 512) or b"")
        text = STRING.match(raw)
        if text and va not in self.pointers:
            return text[0]
        out, i = [self.section(va)], 0
        while i < size:
            if va + i in self.pointers and i + 4 <= len(raw):
                f = self.function(struct.unpack_from("<I", raw, i)[0])
                out.append("code" if f else "data")
                i += 4
            else:
                out.append(raw[i:i + 1])
                i += 1
        return out


def distance(start, data, i):
    return (start + i + 4 + struct.unpack_from("<i", data, i)[0]) & 0xFFFFFFFF


# A reason why two functions are not the same.  kind: leads (a field leads elsewhere), tail, now (the name) or code.
# pair: the two addresses, if they can still turn out to be partners.
Note = collections.namedtuple("Note", "text pair kind", defaults=(None, "leads"))


def place_in_code(build, va):
    f = build.function(va)
    return "%s+%X" % (short(f[1]), va - f[0]) if f else "%06X" % va


def compare(a, x, b, y, uses=None, single=None):
    """(result, notes) for the function at x in build a and the one at y in build b.  The result is same, target, tail or
    different.  A note about a variable without a name or a function that shares its name also has the addresses.  Unless the code
    is different, uses[address, address, bytes or None] gets x for all data, and the set single gets (x, y, offset) for every
    call that only one listing shows."""
    # First the whole code is compared, and then the first difference decides: a tail never hides one in the listed part.
    listed = max(int(a.rows[x]["size_n"] or 0), int(b.rows[y]["size_n"] or 0))
    sizes = [max(build.end(va) - va, int(build.rows[va]["size_n"] or 0)) for build, va in ((a, x), (b, y))]
    for k, (build, va) in enumerate(((a, x), (b, y))):
        if sizes[k] < listed and va + sizes[k] in build.rows:   # one table counts the next entry of the same code too
            sizes[k] = listed
    da, db = bytearray(a.pe.read(x, sizes[0])), bytearray(b.pe.read(y, sizes[1]))
    least, wrong, notes, data = min(sizes), {}, [], []          # wrong: offset -> what is not equal there
    if sizes[0] != sizes[1]:
        longer, name = (da, "archived") if sizes[0] > sizes[1] else (db, "new")
        wrong[least] = "%d more bytes in the %s build from +%X: %s%s" % (
            len(longer) - least, name, least, longer[least:least + 16].hex(" "), " ..." if len(longer) > least + 16 else "")
    fa, fb = a.fields(x, da), b.fields(y, db)
    # The listing shows a table inside of a function as instructions, so it can miss a call behind the table, or show one that is
    # none.  Two other distances to the same place of the same function cannot be chance.  Equal bytes that lead to two places
    # can be a call with another target or equal data, so they are reported.
    alone = {i for i in fa.keys() ^ fb.keys() if (fa.get(i) or fb.get(i))[0] == "distance" and i + 4 <= least}
    for i in alone:
        fa[i], fb[i] = ("distance", distance(x, da, i)), ("distance", distance(y, db, i))
    for i in sorted(fa.keys() | fb.keys()):
        if i not in fa or i not in fb or fa[i][0] != fb[i][0]:
            wrong.setdefault(i, "from +%X" % i)
            continue
        ta, tb = fa[i][1], fb[i][1]
        wa, wb = a.function(ta), b.function(tb)
        if (wa is None) != (wb is None) or wa and ta - wa[0] != tb - wb[0]:
            if i in alone and da[i:i + 4] == db[i:i + 4]:
                places = place_in_code(a, ta), place_in_code(b, tb)
                notes.append((i, Note("+%X a call in one listing only: %s | %s" % (i, *places))))
            else:
                wrong.setdefault(i, "from +%X" % i)
        elif i in alone and wa is None:
            continue
        elif wa and (wa[0], wb[0]) != (x, y):
            common = a.names.get(wa[0], {wa[1]}) & b.names.get(wb[0], {wb[1]})
            if not common:
                notes.append((i, Note("+%X %s | %s" % (i, short(wa[1]), short(wb[1])))))
            elif common <= a.shared | b.shared:
                notes.append((i, Note("+%X %s: %06X | %06X" % (i, short(wa[1]), wa[0], wb[0]), (wa[0], wb[0]))))
        elif not wa:
            four = da[i - 1] in (0xA1, 0xA3) or da[i - 1] & 0xC7 == 5 and da[i - 2] in FOUR_BYTES
            size = 4 if i > 1 and four else 8
            p, q = a.place(ta), b.place(tb)
            known = size == 4 or i > 1 and da[i - 1] & 0xC7 == 5 and da[i - 2] in (0xDC, 0xDD)
            data.append((i, (ta, tb, size if known else None)))
            text = "+%X data %06X | %06X" % (i, ta, tb)
            if a.data_at(ta, size) != b.data_at(tb, size) or p[1] == q[1] == 0 and not p[0] & q[0]:
                notes.append((i, Note(text)))
            elif (p[1] != q[1] or not p[0] & q[0]) and not any(a.pe.read(ta, size) or b""):
                notes.append((i, Note(text, (ta, tb))))
        da[i:i + 4] = db[i:i + 4] = b"\0\0\0\0"
    if da[:least] != db[:least]:
        at = next(i for i in range(least) if da[i] != db[i])
        wrong.setdefault(at, "from +%X" % at)
    first = min(wrong, default=max(sizes))
    if first < listed:
        size = "%d and %d bytes, " % tuple(sizes) if sizes[0] != sizes[1] else ""
        return "different", [Note(size + "from +%X" % first, None, "code")]
    if uses is not None:
        for i, pair in data:
            if i < first:
                uses[pair].add(x)
    if single is not None:
        single |= {(x, y, i) for i in alone if i < first}
    leads = [note for i, note in notes if i < first]
    tail = [Note(wrong[first], None, "tail")] if wrong else []
    return "target" if leads else "tail" if tail else "same", leads + tail


def match(a, xs, b, ys, uses):
    """Overloads and static functions share a name, so equal ones are paired first.  Several can have equal code.  The functions
    before them show which data belongs together, so a pair comes after the others if it contradicts them."""
    if len(xs) == len(ys) == 1:
        return [(xs[0], ys[0])], [], []
    partners, order = (collections.defaultdict(set), collections.defaultdict(set)), []
    for old, new, _ in uses:
        partners[0][old].add(new)
        partners[1][new].add(old)
    for x, y in ((x, y) for x in xs for y in ys):
        data = collections.defaultdict(set)
        result = ("same", "target", "tail", "different").index(compare(a, x, b, y, data)[0])
        known = [new in partners[0][old] for old, new, _ in data if old in partners[0] or new in partners[1]]
        order.append((result == 3, known.count(False), result, -known.count(True), x, y))
    rest, pairs = list(ys), {}
    for *_, x, y in sorted(order):
        if x not in pairs and y in rest:
            pairs[x] = y
            rest.remove(y)
    return sorted(pairs.items()), [x for x in xs if x not in pairs], rest


def linker_tables(build):
    """The ranges with imports, debug data and the load configuration, whose contents depend on addresses"""
    pe, base = build.pe, build.base
    (imports, _), (debug, debug_size), (config, _), (iat, iat_size) = (pe.dirs[k] for k in (1, 6, 10, 12))
    rdata = next(s for s in pe.sections if s.name == ".rdata")
    out = [(base + imports, base + rdata.vaddr + rdata.vsize), (base + debug, base + debug + debug_size),
           (base + iat, base + iat + iat_size), (base + config, base + config + 0x48)]
    for at in range(base + debug, base + debug + debug_size, 28):
        out.append((base + pe.u32(at + 20), base + pe.u32(at + 20) + pe.u32(at + 16)))
    table, count = pe.u32(base + config + 0x40), pe.u32(base + config + 0x44)
    return out + [(table, table + 4 * count)]


def exception_tables(build):
    """The ranges of the tables for C++ exceptions"""
    out = []
    for at in build.pointers:
        to = build.pe.u32(at)
        if to % 4 == 0 and build.pe.u32(to) == 0x19930522:
            states, unwind, tries, blocks = (build.pe.u32(to + k) for k in (4, 8, 12, 16))
            out += [(to, to + 36), (unwind, unwind + 8 * states), (blocks, blocks + 20 * tries)]
            for block in range(blocks, blocks + 20 * tries, 20):
                count, handlers = build.pe.u32(block + 12), build.pe.u32(block + 16)
                out.append((handlers, handlers + 16 * count))
    return out


def data_items(build, name, partner):
    """(address, bytes, items) of a section.  An item is a byte, or a pointer with the function or the text that it leads to."""
    s = next(s for s in build.pe.sections if s.name == name)
    start, raw = build.base + s.vaddr, bytes(build.pe.data[s.raw_off:s.raw_off + min(s.vsize, s.raw_size)]).ljust(s.vsize, b"\0")
    items = list(raw)
    for i in range(len(raw) - 3):
        if start + i in build.pointers:
            to = struct.unpack_from("<I", raw, i)[0]
            f = build.function(to)
            kind = build.data_at(to, 0)
            if f:
                items[i] = partner.get(f[0], "new"), to - f[0]
            else:
                items[i] = kind if isinstance(kind, (bytes, str)) else min(build.labels.get(to, ["data"]))
            items[i + 1:i + 4] = ["pointer"] * 3
    return start, raw, items


def unmatched(a, b):
    """The positions in a and in b that belong to no equal stretch.  Zeros do not count."""
    index = collections.defaultdict(list)
    for i in range(len(a) - WINDOW + 1):
        w = tuple(a[i:i + WINDOW])
        if len(set(w)) > 1:
            index[w].append(i)
    left, j, last = ([v != 0 for v in a], [v != 0 for v in b]), 0, 0
    while j < len(b):
        best = (0, 0, 0)
        for i in sorted(index.get(tuple(b[j:j + WINDOW]), ()), key=lambda i: abs(i - last))[:40]:
            n = back = 0
            while i + n < len(a) and j + n < len(b) and a[i + n] == b[j + n]:
                n += 1
            while back < min(i, j, 64) and a[i - back - 1] == b[j - back - 1]:
                back += 1
            best = max(best, (n + back, i - back, back))
        if best[0]:
            size, i, back = best
            left[0][i:i + size] = left[1][j - back:j - back + size] = [False] * size
            last, j = i + size, j - back + size
        else:
            j += 1
    return left


def data_rows(build, other, start, raw, left, where):
    """(kind, address, bytes) of every place that is left.  A text counts as a whole, and only if the other build lacks it."""
    kinds = ["bytes"] * len(raw)
    for ranges, kind in ((exception_tables(build), "exceptions"), (linker_tables(build), None)):
        for low, high in ranges:
            if start <= low < start + len(raw):
                kinds[low - start:high - start] = [kind] * (min(high - start, len(raw)) - low + start)
    rows, i = [], 0
    while i < len(raw):
        if not left[i]:
            i += 1
            continue
        kind, k = kinds[i], i
        while k < len(raw) and any(left[k:k + 4]) and kinds[k] == kind:
            k += 1
        begin = raw.rfind(b"\0", 0, i) + 1
        text = STRING.match(raw, begin)
        if kind == "bytes" and text and text.end() > i:
            k = text.end()
            if b"\0" + text[0] not in other:
                rows.append(("text", where, start + begin, text[0][:-1]))
        elif kind:
            rows.append((kind, where, start + i, raw[i:k]))
        i = k
    return rows


def agree(found, path, columns, optional=()):
    """Compares rows with these columns of a table and prints what is only on one side.  The optional rows may be missing in
    the rows that were found."""
    expected = collections.Counter(tuple(r[c] for c in columns) for r in repo.table(path, columns, more=True))
    found = collections.Counter(found)
    sides = found - expected, expected - found - collections.Counter(optional)
    for text, side in zip(("not in the table", "only in the table"), sides):
        for r in side.elements():
            print("%s: %s" % (text, ", ".join(r)[:200]))
    print("%s: %s" % (repo.show(path), "OTHER ROWS" if any(sides) else "the same rows"))
    return not any(sides)


def shared_names(a, b):
    """(address, address) -> name, for every name of data that both builds have at one address only"""
    sides = []
    for x in (a, b):
        places = collections.defaultdict(list)
        for va, names in x.labels.items():
            for name in names:
                places[name].append(va)
        sides.append({name: vas[0] for name, vas in places.items() if len(vas) == 1})
    return {(sides[0][name], sides[1][name]): name for name in sorted(sides[0].keys() & sides[1].keys())}


def behind(a, b, parts, uses):
    """Compares what stands at every pair of addresses, and at the pairs of addresses that it finds there.  Returns rows for the
    differences, and the numbers of addresses and bytes, without those that are only zeros in both builds."""
    fixed = [set(x.labels) | {low for low, _ in exception_tables(x) + linker_tables(x)} for x in (a, b)]
    linker, users = linker_tables(a), collections.defaultdict(set)
    names = shared_names(a, b)
    pairs, origin = dict.fromkeys(names), {pair: "the name " + short(name) for pair, name in names.items()}
    for (ta, tb, size), functions in uses.items():
        pairs[ta, tb] = None if size is None or pairs.get((ta, tb), 0) is None else max(size, pairs.get((ta, tb), 0))
        users[ta, tb] |= functions
    for pair, functions in users.items():
        others = " and %d more" % (len(functions) - 1) if len(functions) > 1 else ""
        origin[pair] = "used by " + short(a.rows[min(functions)]["name"]) + others
    while True:
        known = [sorted(fixed[k] | {p[k] for p in pairs}) for k in (0, 1)]
        rows, count, more = [], [0, 0], {}
        for (ta, tb), size in sorted(pairs.items()):
            if any(low <= ta < high for low, high in linker):
                continue
            part = next(((p, q) for p, q in parts if p[0] <= ta < p[0] + len(p[1]) or q[0] <= tb < q[0] + len(q[1])), None)
            if part is None:
                continue
            (xa, ra, ia), (xb, rb, ib) = part
            if size is None:
                after = [bisect.bisect_right(k, t) for k, t in zip(known, (ta, tb))]
                ends = [k[i] - t for k, i, t in zip(known, after, (ta, tb)) if i < len(k)]
                size = min(ends + [xa + len(ia) - ta, xb + len(ib) - tb])
            p, q = (items[max(0, t - x):max(0, t - x + size)] for items, t, x in ((ia, ta, xa), (ib, tb, xb)))
            if any(p) or any(q):
                count = [count[0] + 1, count[1] + len(p)]
            if p != q:
                at = next((i for i, (x, y) in enumerate(zip(p, q)) if x != y), min(len(p), len(q)))
                rows.append(("behind", "both", ta + at, ra[ta - xa + at:ta - xa + min(size, at + 16)],
                             "%d bytes behind %06X, %s" % (at, ta, origin[ta, tb])))
            for i, item in enumerate(p[:len(q)]):
                if item == q[i] and isinstance(item, str) and item != "pointer":
                    pair = tuple(struct.unpack_from("<I", raw, t - x + i)[0] for raw, t, x in ((ra, ta, xa), (rb, tb, xb)))
                    if pair not in pairs:
                        more.setdefault(pair, "with a pointer at %06X" % (ta + i))
        if not more:
            return rows, count
        pairs.update(dict.fromkeys(more))
        origin.update(more)


def compare_data(a, b, partner, uses):
    """Rows (kind, build, address, bytes, note) for the data that differ, and the numbers that behind() gives"""
    rows, parts = [], []
    for name in (".rdata", ".data"):
        parts.append((data_items(a, name, {va: va for va in a.starts}), data_items(b, name, partner)))
        (xa, ra, ia), (xb, rb, ib) = parts[-1]
        la, lb = unmatched(ia, ib)
        rows += [(*r, "") for r in data_rows(a, rb, xa, ra, la, "archived") + data_rows(b, ra, xb, rb, lb, "new")]
    found, count = behind(a, b, parts, uses)
    return rows + found, count


def short(name):
    """A decorated name as text, with short names for common templates"""
    m = PART.match(name)
    if m:
        return "%s of %s%s" % (m[1].strip("_"), short(m[2]), m[3] or "")
    if name.startswith("?") and os.name == "nt":
        buf = ctypes.create_string_buffer(8192)
        if ctypes.WinDLL("dbghelp").UnDecorateSymbolName(name.encode("latin-1", "replace"), buf, 8192, 0x1000):
            name = buf.value.decode("latin-1")
    name = name.replace("std::basic_string<char,std::char_traits<char>,std::allocator<char> >", "string")
    for _ in range(4):
        name = re.sub(r",std::(?:allocator|less)<(?:[^<>]|<[^<>]*>)*>", "", name)
    return name


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", type=Path, nargs="?", help="the output of pair_all.py for the new build: work/pair-build")
    parser.add_argument("--against", type=Path, metavar="OWN", help="the output of pair_all.py for a regular build of your own")
    parser.add_argument("--earlier", metavar="NAME", help="compare the archived regular build with that of an earlier baseline")
    parser.add_argument("--expect", type=Path, metavar="TABLES", help="a folder with the expected functions.tsv and data.tsv")
    options = parser.parse_args()
    folder = options.folder
    if (folder is None) == (options.earlier is None):
        parser.error("give either a folder or --earlier")
    if options.against and options.earlier:
        parser.error("--against needs a folder")
    keys = ("base_exe", "base_map", "first_pairs")
    archived = [options.against / n for n in repo.PAIRING] if options.against else [repo.need(k) for k in keys]
    if options.earlier:
        files, settings = archived, repo.ROOT / "tools" / ("config-%s.json" % Path(options.earlier).name)
        if not settings.is_file():
            raise SystemExit("missing: %s" % repo.show(settings))
        settings = json.loads(settings.read_text(encoding="utf-8"))
        archived = [repo.ROOT / settings[k] for k in keys]
    else:
        files = [folder / n for n in repo.PAIRING]
    for p in archived + files + ([options.expect / n for n in ("functions.tsv", "data.tsv")] if options.expect else []):
        if not p.is_file():
            raise SystemExit("missing: %s.\nFirst run tools/check_build.py for your build, and give the folder that its step "
                             "\"pairing\" prints." % repo.show(p))
    out = repo.new_work_dir("compare-builds")
    if options.against:
        print("in place of the archived build: %s.  It has %s" % (repo.show(archived[0]), (
            "the same table of functions" if repo.sha256(archived[2]) == repo.recorded("first_pairs") else
            "ANOTHER TABLE OF FUNCTIONS, so --expect does not fit")))
    else:
        original_db.objdump(archived[0], out / "archived.dis", True)
        archived.append(out / "archived.dis")
    a = Build(*archived)
    if options.earlier:
        original_db.objdump(files[0], out / "raw.dis", True)
        files = [*files, out / "raw.dis"]
    b = Build(*files)

    names = [collections.defaultdict(list) for _ in range(2)]
    for group, build in zip(names, (a, b)):
        for va in build.starts:
            group[build.rows[va]["obj"], build.rows[va]["name"]].append(va)
    found, left, uses, single = [], ([], []), collections.defaultdict(set), set()
    # Names that several functions share come last.  By then, the others have shown which variables belong together.
    for key in sorted(set(names[0]) | set(names[1]), key=lambda k: (max(len(group[k]) for group in names), k)):
        pairs, *rest = match(a, names[0][key], b, names[1][key], uses)
        found += [(key, x, y, *compare(a, x, b, y, uses, single)) for x, y in pairs]
        for group, vas in zip(left, rest):
            group.extend(vas)
    # A function can have another first name in the new build, or come from another object file, where its code can differ.
    for va in left[0]:
        old, some = a.rows[va], a.names.get(va)
        fits = [y for y in left[1]
                if (some & b.names.get(y, set()) if some else y not in b.names and compare(a, va, b, y)[0] == "same")]
        if len(fits) != 1:
            found.append(((old["obj"], old["name"]), va, None, "archived", []))
            continue
        left[1].remove(fits[0])
        result, notes = compare(a, va, b, fits[0], uses, single)
        new = b.rows[fits[0]]
        found.append(((old["obj"], old["name"]), va, fits[0], result,
                      [Note("now %s in %s" % (short(new["name"]), new["obj"]), None, "now")] + notes))
    found += [((b.rows[y]["obj"], b.rows[y]["name"]), None, y, "new", []) for y in left[1]]
    once = [collections.defaultdict(set) for _ in range(2)]
    for ta, tb in ({(old, new) for old, new, _ in uses} | {f[1:3] for f in found if f[1] and f[2]}
                   | {note.pair for f in found for note in f[4] if note.pair}):
        once[0][ta].add(tb)
        once[1][tb].add(ta)
    count, table = collections.Counter(), []
    for key, x, y, result, notes in sorted(found, key=lambda t: (t[0], t[1] or 0, t[2] or 0)):
        notes = [n for n in notes if not n.pair or len(once[0][n.pair[0]]) > 1 or len(once[1][n.pair[1]]) > 1]
        kinds, note = {n.kind for n in notes}, "; ".join(n.text for n in notes)
        if result not in ("different", "archived", "new"):
            moved = "now" in kinds
            result = (("moved target" if moved else "target") if "leads" in kinds else
                      "tail" if "tail" in kinds else "moved" if moved else "same")
        count[result] += 1
        if result != "same":
            original = a.rows[x]["orig"] if x else ""
            part = PART.match(key[1])
            table.append((key[0], short(key[1]), result, "%06X" % x if x else "", "%06X" % y if y else "", original.strip("-"),
                          note, part[2] if part else ""))
    head = "object function result archived new original note".split()
    with open(out / "functions.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join("\t".join(r) for r in [head] + [t[:7] for t in table]) + "\n")

    print("functions: %d in the archived build, %d in this one" % (len(a.starts), len(b.starts)))
    owners = {name for t in table if t[2] in ("different", "archived", "new") for build, va in ((a, t[3]), (b, t[4])) if va
              for name in build.names.get(int(va, 16), ())}
    rest = [t for t in table if t[7] not in owners]
    print("%6d same" % count["same"])
    for result, text in (("target", "target: equal code that leads to another function or to other data"),
                         ("moved", "moved: equal code under another name or from another object file"),
                         ("moved target", "moved, and leads to another function or to other data"),
                         ("tail", "tail: only what stands behind the function is not equal"),
                         ("different", "different"), ("archived", "only in the archived build"), ("new", "only in this build")):
        print("%6d %s" % (sum(t[2] == result for t in rest), text))
    print("%6d parts of exception handling that belong to the last three groups" % (len(table) - len(rest)))
    print("%6d calls that only one of the two listings shows" % len(single))
    for x, y, i in sorted(single):
        print("  one listing  %06X+%X | %06X+%X" % (x, i, y, i))
    order = ("target", "moved", "moved target", "tail", "different", "archived", "new")
    for t in sorted(rest, key=lambda t: order.index(t[2])):
        print("  %-12s %-9s %-34s %s" % (t[2], t[5] or t[3] or t[4], t[0][-34:], t[1][:100]))
    data, compared = compare_data(a, b, {y: x for _, x, y, _, _ in found if x and y}, uses)
    lines = [(kind, where, "%06X" % va, str(len(raw)), ascii(raw.decode("latin-1")) if kind == "text" else raw.hex(), note)
             for kind, where, va, raw, note in data]
    with open(out / "data.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("kind\tbuild\taddress\tlength\tcontent\tnote\n" + "".join("\t".join(r) + "\n" for r in lines))
    print("data: %d pairs of addresses with a name or a use, with %d bytes at them" % tuple(compared))
    print("data without an equal stretch in the other build, or not equal at such an address:%s" % ("" if data else " none"))
    for (kind, where), rows in sorted(collections.Counter(r[:2] for r in data).items()):
        size = sum(len(r[3]) for r in data if r[:2] == (kind, where))
        print("  %-9s %-11s %3d places, %d bytes" % (where, kind, rows, size))
    print("tables: %s and data.tsv" % repo.show(out / "functions.tsv"))
    if options.expect:
        keys = [(*t[:3], t[5]) for t in rest], [(*t[:3], t[5]) for t in table if t not in rest]
        same = [agree(keys[0], options.expect / "functions.tsv", ("object", "function", "result", "original"), keys[1]),
                agree([r[:5] for r in lines], options.expect / "data.tsv", ("kind", "build", "address", "length", "content"))]
        return not all(same)
    return bool(rest or data)


if __name__ == "__main__":
    repo.run(main)
