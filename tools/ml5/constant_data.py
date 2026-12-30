"""Finds the place of all data in the original, and rebuilds the original's data from the data of the build.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/ml5/constant_data.py                       the archived regular build
    python -I -B -X utf8 tools/ml5/constant_data.py --build work/build    a finished build.  Run pair_all.py --build first.
options:
    --pairs DIR      the output folder of pair_all.py for --build, if several fit
    --list           print all parts, with their distances to the original

The data are the sections .rdata and .data: texts, constants, function tables, type data, exception tables and variables.
import_order.py compares the imports, which also stand in .rdata.

How the tool finds the places
  1. A function and its pair in the original only differ in addresses if both have the same length.  So where a function of
     the build names an address in the data, its pair names the place of the same data in the original.
  2. Data that has a place contains pointers, and these give the places of other data.
  3. The data around such a place move with it, as long as they are the same in both files.  Where two neighbours move to
     different places, the border is a name of the map or an address that something refers to.  If the data do not fit then,
     the tool looks for another border.  Nothing in the original may belong to two parts.
  4. If this gives no place, the tool looks for the same bytes in what is left of the original.  It lists these cases.  If
     nothing refers to two pieces with the same bytes, it does not matter which of them stands where.

What it checks in the end, whatever the search did
  - It puts every part at its place, leads each pointer to the place of its target, and fills the rest with zeros.  The result
    must be the data of the original, byte by byte.
  - Every address in the code that leads to the data, in one of the two files, must lead to the place that was found.  Where
    one of them leads to an import, both must lead to an import with the same name, or the same number, of the same DLL.
    Where one of them leads to the header of the file, both must lead to the same place there.
  - Two kinds of instructions can name an address beside the table that they mean: a comparison with the end of the table, and
    an access that adds an index.  Then the address must keep its distance to the table, and the same function must also name
    something in the table.  The tool lists these instructions.  A pointer in the data never leads there.
  - No byte of either file may belong to two parts.
  - The header must lead to the same debug entry and to the same load configuration, and it must name all import addresses.
The relocation table of the build shows which bytes are pointers, in the data and in the code.  The linker writes this table, and
the tool relies on it: it cannot notice a pointer that is missing there.
Some values change with every link.  The time, the GUID and two places in the debug entry are taken from the original.  The
table of the exception handlers must be sorted in both files, and the original must have the pairs of the build's handlers.

Exit code 0 means that the data are the same.  Exit code 3 means that only exception tables differ, and only in states that name
no action of their own.  pair_all.py lists these tables, and this tool reads them again in both files.  That is a difference of
ML4 and not of ML3: all code is paired, and it leads to the same places.  Any other difference gives 1.
"""
import argparse
import bisect
import re
import struct
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "verify"), str(HERE)]
import measure  # noqa: E402
import repo  # noqa: E402
import string_users  # noqa: E402
from pe import PE  # noqa: E402

MAP_LINE = re.compile(r" [0-9a-f]{4}:[0-9a-f]{8} +(\S+) +([0-9a-f]{8}) .*?(\S+)$")
PARTIAL = """NOTE: only %d of the %d functions are paired, see incomplete.txt in that folder.  Without the other pairs, the tool
can call data ONLY IN one file or SOMEWHERE ELSE although they are right.  Look again when all functions are paired."""
FIRST, LAST = "sexyappframework_widgetbuildbase.obj", "sexyappframework_soundbuild.obj"     # the first library objects
RUN = 16                                                # the least length of a run that is found by its bytes, if it is not all
NEAR = 32                      # how far an address can be from the table that it means (a table of characters starts at 20h)
KINDS = (("function", "to the start of a paired function"), ("inside", "into a paired function"),
         ("code", "to code behind a paired function, at the same distance"), ("data", "to the same data"),
         ("end", "to the end of the same table, in a comparison"), ("front", "in front of the same table, with an index"),
         ("wrong", "SOMEWHERE ELSE"), ("unclear", "TO DATA THAT STAND BESIDE A TABLE OF THIS FUNCTION, BUT ONLY IN THE ORIGINAL"),
         ("alone", "FROM CODE THAT HAS NO PAIR"))
BESIDE = {                                              # what can stand in front of such an address, and the instruction
    "end": (rb".*(\x3D|\x81[\xF8-\xFF])", r"cmp e\w\w, 0x%x"),
    "front": (rb".*([\x80-\xBF]|[\x04\x0C\x14\x1C\x24\x2C\x34\x3C\x84\x8C\x94\x9C\xA4\xAC\xB4\xBC].)",
              r"[^[]*\[(\d\*)?e\w\w( \+ (\d\*)?e\w\w)? \+ 0x%x\].*")}


class File:
    """The data of one file"""

    def __init__(self, path):
        self.image = image = PE(str(path))
        self.base, sections = image.image_base, {s.name: s for s in image.sections}
        text, rdata, data = (sections[name] for name in (".text", ".rdata", ".data"))
        self.code = range(self.base + text.vaddr, self.base + text.vaddr + text.vsize)
        self.start, self.values = self.base + rdata.vaddr, self.base + data.vaddr
        self.limit, self.end = self.values + min(data.raw_size, data.vsize), self.values + data.vsize
        self.bytes = bytearray(self.end - self.start)
        for s in rdata, data:
            self.put(self.base + s.vaddr, image.data[s.raw_off:s.raw_off + min(s.raw_size, s.vsize)])
        self.dirs = [self.base + at for at, _ in image.dirs]
        self.imports = range(self.dirs[12], self.dirs[12] + image.dirs[12][1])
        self.slots = {at: "%s of %s" % (name, dll.lower()) for at, (dll, name) in image.imports().items()}
        self.areas = (self.imports.stop, self.dirs[1]), (self.values, self.end)

    def word(self, at):
        return struct.unpack_from("<I", self.bytes, at - self.start)[0]

    def part(self, start, end):
        return self.bytes[start - self.start:end - self.start]

    def put(self, at, data):
        self.bytes[at - self.start:at - self.start + len(data)] = data

    def area(self, at):
        return next((r for r in self.areas if r[0] <= at < r[1]), None)

    def content(self, start, end):
        """The part of this range that is not zero, in steps of 4 bytes, or None"""
        data = self.part(start, end)
        if not any(data):
            return None
        first, last = start + len(data) - len(data.lstrip(b"\0")), start + len(data.rstrip(b"\0"))
        return max(first & ~3, start), min((last + 3) & ~3, end)


def relocations(image):
    """The addresses of all pointers"""
    at, found = image.image_base + image.dirs[5][0], []
    end = at + image.dirs[5][1]
    while at < end:
        page, size = struct.unpack("<2I", image.read(at, 8))
        found += [image.image_base + page + (x & 0xFFF)
                  for x in struct.unpack("<%dH" % ((size - 8) // 2), image.read(at + 8, size - 8)) if x >> 12 == 3]
        at += size
    if not found:
        raise SystemExit("the build has no relocations.  Give the folder of a regular build.")
    found.sort()
    if any(y - x < 4 for x, y in zip(found, found[1:])):
        raise SystemExit("the relocation table of the build is damaged: it names the same bytes twice")
    return found


def functions(a, exe):
    """[(function, length, its pair, length)]"""
    path, suffix, a.states, a.partial = repo.need("pairs"), "_439", b"", ""
    if a.build:
        files = {"baseline": exe, "product": a.build / "final" / exe.name, "map": exe.with_suffix(".map"),
                 "original": repo.need("original_exe")}
        try:
            path, index = measure.select_run(a.pairs, {k: repo.sha256(v) for k, v in files.items()})
            images = [measure.PE(files[k].read_bytes()) for k in ("product", "original")]
            records, extended, _, _, a.partial = measure.pair_tables(path, index, *images)
            if "idle_states" in index:
                a.states = measure.read(path / "evidence" / "idle_states.tsv", index["idle_states"])
        except (OSError, ValueError) as e:
            raise SystemExit("pairs: %s" % repo.reason(e)) from None
        suffix = "_439" if extended else ""
    else:
        records = measure.table(path.read_bytes())
    print("pairs: %s" % repo.show(path))
    pairs = sorted((int(r["ours"], 16), int(r["size_n" + suffix]), int(r["orig" + suffix], 16), int(r["size_o" + suffix]))
                   for r in records if r["st" + suffix] == "M")
    if a.partial:                                       # the reason that pair_all.py wrote down
        a.partial = PARTIAL % (len(pairs), len(records))
        print(a.partial)
    return pairs


def exception_table(f, at):
    """(its nine values, [(next state, action)]), or None if it is not in the data.  The values are the mark, the number and the
    place of the states and of the try blocks, three fields without use, and the flags."""
    if f.area(at) is None or f.area(at + 35) != f.area(at):
        return None
    head = [f.word(at + 4 * k) for k in range(9)]
    end = head[2] + 8 * head[1]
    if not head[1] or f.area(head[2]) is None or f.area(end - 1) != f.area(head[2]):
        return None
    return head, [(f.word(p), f.word(p + 4)) for p in range(head[2], end, 8)]


class Part:
    """Data that keep their distance to the original.  During the search, start and end are [lowest, highest]."""

    def __init__(self, first, sure, distance, area):
        self.first, self.distance, self.area = first, distance, area
        self.start, self.end = [first, first], [sure, sure]


class Comparison:
    def __init__(self, exe, map_file, pairs):
        self.build, self.original = b, o = File(exe), File(repo.need("original_exe"))
        self.exe, self.pairs, self.functions = exe, pairs, [x for x, *_ in pairs]
        self.theirs = sorted(y for _, _, y, _ in pairs)
        pointers = relocations(b.image)
        self.pointers = [at for at in pointers if b.area(at) and b.area(at + 3)]
        if len(self.pointers) + sum(at in b.code and at + 3 in b.code for at in pointers) != len(pointers):
            raise SystemExit("the relocation table of the build is damaged: it names bytes outside the code and the data")
        self.references, self.beside = list(self.from_code(pointers)), {}
        self.names, self.owner, self.code_names = {}, {}, {}
        for m in filter(None, map(MAP_LINE.match, map_file.read_text("latin-1").splitlines())):
            at = int(m[2], 16)
            if b.area(at) and at not in self.names:
                self.names[at], self.owner[at] = m[1], m[3].lower()
            elif at in b.code:
                self.code_names.setdefault(at, m[1])
        self.code = defaultdict(Counter)                # address in the data: {address in the original: how often code says so}
        for _, _, t, u in self.references:
            if b.area(t) and u is not None and o.area(u):
                self.code[t][u] += 1
        for t, u in self.link_values().items():
            self.code[t][u] += 1
        # a table of virtual functions begins with the pointer in front of its name, if this leads to its type record
        slots = set(self.pointers)
        self.tables = {at for at, name in self.names.items() if name.startswith("??_7") and at - 4 in slots
                       and self.names.get(b.word(at - 4), "").startswith("??_R4")}
        found = {b.word(at) for at in self.pointers} | set(self.code) | set(self.names)
        self.cuts = sorted({t - 4 if t in self.tables else t for t in found if b.area(t)} | {r[0] for r in b.areas})
        self.known, self.parts, self.by_bytes, self.soft = {t: set(v) for t, v in self.code.items()}, [], {}, set()
        self.parts_of = {}                              # number of a function: the parts that it names

    def link_values(self):
        """Gives the build the values that belong to the link of the original.  Returns the places that the headers name."""
        b, o = self.build, self.original
        entry, entry2, config, config2 = b.dirs[6], o.dirs[6], b.dirs[10], o.dirs[10]
        if not (b.area(entry) and b.area(entry + 27) and b.area(config) and b.area(config + 71)):
            raise SystemExit("the header of the build does not lead to its debug entry or to its load configuration")
        record, record2 = b.base + b.word(entry + 20), o.base + o.word(entry2 + 20)
        if b.part(record, record + 4) != b"RSDS":
            raise SystemExit("the debug entry of the build does not lead to the name of the debugging database")
        for at, there, n in (entry + 4, entry2 + 4, 4), (entry + 20, entry2 + 20, 8), (record + 4, record2 + 4, 16):
            b.put(at, o.part(there, there + n))
        table, table2, count = b.word(config + 64), o.word(config2 + 64), b.word(config + 68)
        if not count or b.area(table) is None or b.area(table) != b.area(table + 4 * count - 1):
            raise SystemExit("the load configuration of the build does not lead to a table of exception handlers")
        ours, theirs = ([f.word(at + 4 * k) for k in range(count)] for f, at in ((b, table), (o, table2)))
        pair = {x - b.base: y - o.base for x, _, y, _ in self.pairs}
        self.handlers = count, [text for wrong, text in (
            (ours != sorted(set(ours)), "it is not sorted in the build"),
            (theirs != sorted(set(theirs)), "it is not sorted in the original"),
            (any(x not in pair for x in ours), "some of its entries are not the start of a paired function"),
            (sorted(pair.get(x, 0) for x in ours) != sorted(theirs), "the original has other handlers")) if wrong]
        b.put(table, struct.pack("<%dI" % count, *sorted(pair.get(x, 0) for x in ours)))
        return {entry: entry2, record: record2, config: config2, table: table2}

    def directories(self):
        """What is wrong with the places in the data that the header names"""
        b, o = self.build, self.original
        wrong = ["another place for the %s, %06X and in the original %06X" % (name, b.dirs[i], o.dirs[i])
                 for i, name in ((6, "debug entry"), (10, "load configuration")) if self.place(b.dirs[i]) != o.dirs[i]]
        return wrong + ["another range than the import addresses in the " + name for f, name in ((b, "build"), (o, "original"))
                        if not f.slots or (f.imports.start, f.imports.stop) != (min(f.slots), max(f.slots) + 8)]

    def from_code(self, pointers):
        """(place of an operand, in the original, its address, in the original), if one of the addresses leads out of the code.
        The original's values are None where the code has no pair."""
        for at in pointers:
            if at in self.build.code:
                t, there = self.build.image.u32(at), self.pair_of(at)[1]
                u = self.original.image.u32(there) if there else None
                if t not in self.build.code or u is not None and u not in self.original.code:
                    yield at, there, t, u

    # ------------------------------------------------------------------------------------- compare the data at a distance
    def pair_of(self, t):
        """(kind, place) of an address in the code.  The place is None if no pair shows it."""
        x, n, y, n2 = self.pairs[max(bisect.bisect_right(self.functions, t) - 1, 0)]
        u = y + t - x
        if t == x:
            return "function", y
        if t < x or n != n2:
            return "code", None
        if t < x + n:
            return "inside", u
        # behind the end of a function, there must be no other one in front of the place in the original
        return "code", u if self.theirs[bisect.bisect_right(self.theirs, u) - 1] == y else None

    def leads(self, t, u):
        """Whether two pointers can lead to the same thing, as far as it is known"""
        if t in self.build.code:
            return self.pair_of(t)[1] == u
        return u in self.known[t] if t in self.known else self.original.start <= u < self.original.end

    def forward(self, at, distance, end):
        """How far the data from here to end are the same"""
        b, o, k = self.build, self.original, bisect.bisect_left(self.pointers, at)
        area = o.area(at + distance)
        end = min(end, area[1] - distance) if area else at
        while at < end:
            pointer = self.pointers[k] if k < len(self.pointers) else end
            stop = min(pointer, end)
            x, y = b.part(at, stop), o.part(at + distance, stop + distance)
            if x != y:
                return max((at + next(i for i, (p, q) in enumerate(zip(x, y)) if p != q)) & ~3, at)
            if stop == end:
                return end
            if pointer + 4 > end or not self.leads(b.word(pointer), o.word(pointer + distance)):
                return pointer
            at, k = pointer + 4, k + 1
        return end

    def back(self, at, distance, start):
        """How far the data in front of this address are the same"""
        b, o, k = self.build, self.original, bisect.bisect_left(self.pointers, at) - 1
        area = o.area(at - 1 + distance)
        start = max(start, area[0] - distance) if area else at
        while at > start:
            stop = max(self.pointers[k] + 4, start) if k >= 0 else start
            x, y = b.part(stop, at), o.part(stop + distance, at + distance)
            if x != y:
                wrong = at - 1 - next(i for i, (p, q) in enumerate(zip(reversed(x), reversed(y))) if p != q)
                return min((wrong + 4) & ~3, at)
            if stop == start:
                return start
            if stop - 4 < start or not self.leads(b.word(stop - 4), o.word(stop - 4 + distance)):
                return stop
            at, k = stop - 4, k - 1
        return start

    # ------------------------------------------------------------------------------------------------- find the places
    def anchors(self, votes):
        """[(start, end of what is certain, distance)] of the pieces between two cuts that a reference leads to"""
        pieces, last, found, b = defaultdict(Counter), {}, [], self.build
        for t, places in votes.items():
            area = b.area(t)
            if area:
                k = bisect.bisect_right(self.cuts, t)
                piece = self.cuts[k - 1], min(self.cuts[k], area[1]) if k < len(self.cuts) else area[1]
                for u, n in places.items():
                    pieces[piece][u - t] += n
                last[piece] = max(last.get(piece, 0), t)
        for (start, end), distances in sorted(pieces.items()):
            best, need = None, last[start, end]
            for distance, n in distances.items():
                stop = self.forward(start, distance, end)
                if stop > need:                         # the data fit at least as far as something refers to them
                    best = max(best or (False, 0, 0), (b.content(stop, end) is None, n, distance))
            if best:
                content = b.content(start, end) if best[0] and end not in self.soft else None
                sure = need + (4 if b.word(need) else 1)
                found.append((start, max(content[1] if content else 0, min(sure, end)), best[2]))
        return found

    def solve(self, votes):
        """Makes the parts that follow from these references"""
        parts, content = [], self.build.content
        for start, sure, distance in self.anchors(votes):
            p, area = parts[-1] if parts else None, self.build.area(start)
            if p and p.area == area and p.distance == distance and self.forward(p.end[0], distance, start) == start:
                p.end = [sure, sure]
            else:
                parts.append(Part(start, sure, distance, area))
        for p, q in zip([None] + parts, parts + [None]):
            together = p and q and p.area == q.area
            if p:
                inside = content(p.end[0], self.forward(p.end[0], p.distance, q.first if together else p.area[1]))
                high = inside[1] if inside else p.end[0]
            if q:
                inside = content(self.back(q.first, q.distance, p.end[0] if together else q.area[0]), q.first)
                low = inside[0] if inside else q.first
            if together and low <= high:
                p.end = q.start = [low, high]           # one border for both
            else:
                if p:
                    p.end = [p.end[0], high]
                if q:
                    q.start = [low, q.first]
        there = sorted(parts, key=lambda p: p.first + p.distance)
        order = list(zip(there, there[1:]))
        self.narrow(order)
        for p, q in zip(parts, parts[1:] + [None]):
            for edge in p.start, p.end:
                if edge[0] < edge[1]:                   # a name is the best border
                    k = bisect.bisect_right(self.cuts, edge[1]) - 1
                    named = q and edge is q.start and self.cuts[k] >= edge[0]
                    edge[:] = [self.cuts[k] if named else edge[edge is p.end]] * 2
                    self.narrow(order)
        for p in parts:
            p.start, p.end = p.start[0], p.end[0]
        self.parts, self.firsts = parts, [p.start for p in parts]

    @staticmethod
    def narrow(order):
        """Nothing in the original belongs to two parts"""
        changed = True
        while changed:
            changed = False
            for p, q in order:
                gap = p.distance - q.distance
                high, low = min(p.end[1], q.start[1] - gap), max(q.start[0], p.end[0] + gap)
                if p.end[0] <= high < p.end[1]:
                    p.end[1], changed = high, True
                if q.start[0] < low <= q.start[1]:
                    q.start[0], changed = low, True

    def place(self, t):
        """The place of an address in the data, or None"""
        k = bisect.bisect_right(self.firsts, t) - 1
        return t + self.parts[k].distance if k >= 0 and t < self.parts[k].end else None

    def rest(self, original):
        """What does not belong to a part, in the build or in the original: {start: end}"""
        f = self.original if original else self.build
        spans, found = sorted((p.start + original * p.distance, p.end + original * p.distance) for p in self.parts), {}
        for start, end in f.areas:
            at = start
            for a, z in [s for s in spans if start <= s[0] < end] + [(end, end)]:
                if a > at:
                    found[at] = a
                at = max(at, z)
        return found

    def left(self):
        """What does not belong to a part and is not zero: two lists of (start, end)"""
        return [list(filter(None, (f.content(a, z) for a, z in self.rest(original).items())))
                for original, f in enumerate((self.build, self.original))]

    def look_up(self):
        """The longest run of the same bytes in what is left in both files: (start, end, distance)"""
        (here, there), b, o, best = self.left(), self.build, self.original, None
        words, slots = defaultdict(list), set(self.pointers)
        for x, y in there:
            for u in range(x, y, 4):
                words[o.word(u)].append((u, y))
        for a, z in here:
            k = bisect.bisect_right(self.firsts, a) - 1
            if 0 <= k < len(self.parts) - 1 and self.parts[k].distance == self.parts[k + 1].distance:
                continue                                # something else stands where these data should be
            distances = Counter()
            for t in range(a, z, 4):
                w = b.word(t)
                if t in slots:
                    w = self.pair_of(w)[1] if w in b.code else self.place(w)
                distances.update((u - t, y) for u, y in words.get(w, ())[:64])
            for (distance, y), _ in distances.most_common(40):
                at = a
                while at < z:
                    stop = self.forward(at, distance, min(z, y - distance))
                    if (stop - at >= RUN or (at, stop) == (a, z)) and (best is None or stop - at > best[1] - best[0]):
                        if any(x <= at + distance for x, end in there if end == y):
                            best = at, stop, distance
                    at = max(stop, at) + 4
        return best

    def search(self):
        """Follows the references until nothing changes"""
        seen, b = set(), self.build
        while len(seen) < 500:
            votes = defaultdict(Counter, {t: Counter(v) for t, v in self.code.items()})
            for at in self.pointers if seen else ():
                there, t = self.place(at), b.word(at)
                if there is not None and b.area(t):
                    votes[t][self.original.word(there)] += 1
            for t, distance in self.by_bytes.items():
                votes[t][t + distance] += 1
            self.solve(votes)
            state = tuple((p.start, p.end, p.distance) for p in self.parts)
            if state in seen:
                run = self.look_up()
                if not run or run[0] in self.by_bytes:
                    break
                self.by_bytes[run[0]] = run[2]
                self.soft |= {at for at in run[:2] if b.area(at)} - set(self.cuts)      # only the bytes show these borders
                self.cuts = sorted(set(self.cuts) | self.soft)
            seen.add(state)
            self.known = {t: set(v) for t, v in self.code.items()}
            for t in {b.word(at) for at in self.pointers} | set(self.by_bytes):
                if t not in self.known and b.area(t) and self.place(t) is not None:
                    before = self.place(t - 1)          # it may also be the end of the part in front
                    self.known[t] = {self.place(t)} | ({before + 1} if before is not None else set())
        self.fill()
        return self

    def fill(self):
        """Zeros beside a part belong to it as far as both files have them there"""
        b, o = self.build, self.original
        for step in "piece", "behind", "front":         # first the piece where the part begins
            here, there = self.rest(0), self.rest(1)
            if step != "behind":
                here, there = {z: a for a, z in here.items()}, {z: a for a, z in there.items()}
            for p in self.parts:
                at = p.end if step == "behind" else p.start
                u = at + p.distance
                n = min(abs(here.get(at, at) - at), abs(there.get(u, u) - u))
                if step == "piece":
                    n = min(n, at - self.cuts[bisect.bisect_right(self.cuts, at) - 1])
                low = at if step == "behind" else at - n
                if b.part(low, low + n) == o.part(low + p.distance, low + p.distance + n) == bytes(n):
                    p.start, p.end = min(p.start, low), max(p.end, low + n)
        self.firsts = [p.start for p in self.parts]

    # ------------------------------------------------------------------------------------------------- check the result
    def operand(self, at, t, u):
        """What an operand in the code leads to.  t is its address, and u the one in the original."""
        b, o = self.build, self.original
        if u is None:
            return "alone"
        if b.base <= t < b.code.start and t - b.base == u - o.base:
            return "header"
        if t in b.imports or u in o.imports:            # the two files have other orders of the imports, so the names decide
            return "import" if t in b.slots and b.slots[t] == o.slots.get(u) else "wrong"
        if not (b.area(t) and o.area(u)):
            return "wrong"
        same = self.place(t) == u
        for p in self.named(at):
            there = u - p.distance                      # the address in the build, if it means this part
            kind = "end" if 0 <= there - p.end <= NEAR else "front" if 0 < p.start - there <= NEAR else None
            if kind and same != (t == there) and re.fullmatch(BESIDE[kind][0], b.image.read(at - 3, 3), re.S):
                start, text = self.instruction(at)
                if re.fullmatch(BESIDE[kind][1] % t, text):
                    self.beside[at] = "%06X  %s" % (start, text)
                    return "unclear" if same else kind
        return "data" if same else "wrong"

    def named(self, at):
        """The parts that the function with this operand names"""
        k = bisect.bisect_right(self.functions, at) - 1
        if k not in self.parts_of:
            first, last = (bisect.bisect_left(self.references, (x,)) for x in (self.functions + [self.build.start])[k:k + 2])
            found = {t for _, _, t, u in self.references[first:last] if u is not None and self.place(t) == u}
            self.parts_of[k] = [self.parts[i] for i in sorted({bisect.bisect_right(self.firsts, t) - 1 for t in found})]
        return self.parts_of[k]

    def instruction(self, at):
        """The address and the text of the instruction that contains this operand"""
        start = self.functions[bisect.bisect_right(self.functions, at) - 1]
        limits = "--start-address=%#x" % start, "--stop-address=%#x" % (at + 16)
        run = subprocess.run([str(repo.need("llvm_bin") / "llvm-objdump.exe"), "-d", "--x86-asm-syntax=intel", "--print-imm-hex",
                              "--no-show-raw-insn", *limits, str(self.exe)], stdout=subprocess.PIPE, check=True)
        lines = re.findall(r"^ *([0-9a-f]+):\s+(.*?)\s*$", run.stdout.decode("ascii", "replace"), re.M)
        first, text = next((line for line in reversed(lines) if int(line[0], 16) <= at), ("0", ""))
        return int(first, 16), " ".join(text.split())

    def rebuild(self):
        """Makes the original's data from the parts: ({kind: pointers}, [ranges that differ], [ranges that two parts use])"""
        b, o, kinds, made = self.build, self.original, Counter(), bytearray(len(self.original.bytes))
        for p in self.parts:
            data = b.part(p.start, p.end)
            for at in self.pointers[bisect.bisect_left(self.pointers, p.start):bisect.bisect_left(self.pointers, p.end)]:
                t = b.word(at)
                kind, there = self.pair_of(t) if t in b.code else ("data", self.place(t))
                kinds[kind if there == o.word(at + p.distance) else "wrong"] += 1
                struct.pack_into("<I", data, at - p.start, there or 0)
            made[p.start + p.distance - o.start:p.end + p.distance - o.start] = data
        differ = []
        for start, end in o.areas:
            for at in range(start, end, 4096):
                stop = min(at + 4096, end)
                x, y = made[at - o.start:stop - o.start], o.part(at, stop)
                if x != y:
                    for k in range(0, stop - at, 4):
                        if x[k:k + 4] != y[k:k + 4]:
                            if differ and differ[-1][1] == at + k:
                                differ[-1][1] = at + k + 4
                            else:
                                differ.append([at + k, at + k + 4])
        twice = []
        for f, shift in (b, 0), (o, 1):
            spans = sorted((p.start + shift * p.distance, p.end + shift * p.distance) for p in self.parts)
            twice += [(f, q[0], min(p[1], q[1])) for p, q in zip(spans, spans[1:]) if q[0] < p[1]]
        return kinds, differ, twice

    def leads_from(self, x, t, u):
        """Whether the function x of the build leads to t, and its pair at the same place to u"""
        k = bisect.bisect_right(self.functions, x) - 1
        first, last = (bisect.bisect_left(self.references, (z,)) for z in (self.functions + [self.build.start])[k:k + 2])
        return any(r[2:] == (t, u) for r in self.references[first:last])

    def other_states(self, listed):
        """The exception tables of pair_all.py's list: [(line of text, places in the build, places in the original)].  The
        places are the number of states and the states that only one file has.  Nothing if the tables also differ in something
        else, or if the list does not fit the files."""
        found, used = [], set()
        for r in measure.table(listed):
            handler, there, *spots = (int(r[k], 16) for k in ("handler_n", "handler_o", "table_n", "table_o"))
            tables = [exception_table(f, at) for f, at in zip((self.build, self.original), spots)]
            if (None in tables or used & set(enumerate(spots)) or self.pair_of(handler) != ("function", there)
                    or not self.leads_from(handler, *spots)):
                return []
            used.update(enumerate(spots))
            (x, ours), (y, theirs) = tables
            n = min(len(ours), len(theirs))
            if (len(ours) == len(theirs) or (len(ours), len(theirs)) != (int(r["states_n"]), int(r["states_o"]))
                    or x[0] != y[0] or x[0] != 0x19930522 or x[3] != y[3] or x[5:] != y[5:]
                    or (self.place(x[4]) if x[4] else 0) != y[4]
                    or [(to, self.pair_of(t)[1] if t else 0) for to, t in ours[:n]] != theirs[:n]
                    or any(t for _, t in ours[n:] + theirs[n:])
                    or any(to != 0xFFFFFFFF and to >= k for states in (ours, theirs) for k, (to, _) in enumerate(states))):
                return []
            places = [[(at + 4, at + 8)] + [(head[2] + 8 * n, head[2] + 8 * len(states))] * (len(states) > n)
                      for at, (head, states) in zip(spots, tables)]
            text = "the exception table at %06X has %d states, in the original the one at %06X has %d.  %d bytes hold the others"
            found.append((text % (spots[0], len(ours), spots[1], len(theirs), 8 * abs(len(ours) - len(theirs))), *places))
        return found

    # ------------------------------------------------------------------------------------------------- show the result
    def name(self, at):
        """The name at an address, or the last one in front of it"""
        k = bisect.bisect_right(self.cuts, at)
        while k:
            k -= 1
            for start in self.cuts[k], self.cuts[k] + 4:
                if start in self.names and self.build.area(start) == self.build.area(at):
                    text = self.names[start]
                    text = string_users.readable(text) if text.startswith(string_users.TEXT) else text[:50]
                    return text if at <= start else "%s +%X" % (text, at - start)
        return "no name"

    def in_build(self, u):
        """The place in the build for one in the original, or None if no part holds it"""
        return next((u - p.distance for p in self.parts if p.start + p.distance <= u < p.end + p.distance), None)

    def lead(self, at, there, t, u):
        """Where an address in the code leads, in both files, as a line of text"""
        def what(f, x):
            if x in f.imports or x in f.slots:
                return f.slots.get(x, "no import")
            if not f.area(x):
                return "outside the data"
            x = x if f is self.build else self.in_build(x)      # the names belong to the build
            return "no name" if x is None else self.name(x)
        function, _, peer, _ = self.pairs[max(bisect.bisect_right(self.functions, at) - 1, 0)]
        text = "in the build, the address at %06X (function %06X, %s) leads to %06X, %s" % (
            at, function, self.code_names.get(function, "no name")[:70], t, what(self.build, t))
        return text + ("; the original has no counterpart" if u is None else
                       "; in the original, the address at %06X (function %06X) leads to %06X, %s" % (
                           there, peer, u, what(self.original, u)))

    def regions(self):
        """[(title, start, end)]"""
        b = self.build
        texts = sorted(at for at, name in self.names.items() if name.startswith(string_users.TEXT) and at < b.values)
        types = sorted(at for at, name in self.names.items() if name.startswith("??_R") and at < b.values)
        first = [at for at in texts if self.owner[at].endswith(FIRST)]
        last = [at for at in texts if self.owner[at].endswith(LAST)]
        game = [at for at in texts if ":" not in self.owner[at]]
        if not (first and last and game and types):
            raise SystemExit("the map does not have the objects of a regular build")
        starts = [("start", b.areas[0][0]), ("game", game[0]), ("framework", first[0]),
                  ("libraries", next(at for at in texts if at > last[-1])), ("types", types[0]),
                  ("exceptions", next(at for at in self.cuts if at > types[-1])), ("values", b.values), ("variables", b.limit)]
        ends = [at for _, at in starts[1:6]] + [b.areas[0][1], b.limit, b.end]
        return [(title, start, end) for (title, start), end in zip(starts, ends)]

    def moved(self, start, end):
        """([parts in this range], those of them that move if as few bytes as possible move)"""
        parts = [(max(p.start, start), min(p.end, end), p.distance) for p in self.parts if p.start < end and p.end > start]
        best = []                                       # (bytes that stay, the part in front of this one that also stays)
        for k, (a, z, distance) in enumerate(parts):
            front = [i for i in range(k) if parts[i][0] + parts[i][2] < a + distance]
            j = max(front, key=lambda i: best[i][0], default=None)
            best.append((z - a + (best[j][0] if j is not None else 0), j))
        k = max(range(len(best)), key=lambda i: best[i][0], default=None)
        stay = set()
        while k is not None:
            stay.add(k)
            k = best[k][1]
        return parts, [p for k, p in enumerate(parts) if k not in stay]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--build", type=Path, help="the folder of a finished build (default: the archived files)")
    p.add_argument("--pairs", type=Path, metavar="DIR", help="the output folder of pair_all.py for --build, if several fit")
    p.add_argument("--list", action="store_true", help="print all parts, with their distances to the original")
    a = p.parse_args()
    if a.pairs and not a.build:
        p.error("--pairs needs the folder of a build")
    exe = a.build / "PlantsVsZombies.exe" if a.build else repo.need("base_exe")
    map_file = exe.with_suffix(".map") if a.build else repo.need("base_map")
    print("build: %s\noriginal: %s" % (repo.show(exe), repo.show(repo.need("original_exe"))))
    c = Comparison(exe, map_file, functions(a, exe)).search()
    b, o = c.build, c.original
    kinds, differ, twice = c.rebuild()
    here, there = c.left()
    code = defaultdict(list)
    for reference in c.references:                      # (place, in the original, its address, in the original)
        code[c.operand(reference[0], *reference[2:])].append(reference)

    print("\n%d parts, and each one keeps its distance to the original" % len(c.parts))
    print("%d pointers in the data lead" % sum(kinds.values()))
    for kind, text in KINDS:
        if kinds[kind]:
            print("  %6d %s" % (kinds[kind], text))
    print("%d addresses in the code lead" % (len(c.references) - len(code["import"]) - len(code["header"])))
    for kind, text in KINDS:
        if code[kind]:
            print("  %6d %s" % (len(code[kind]), text))
            places = code[kind] if kind != "data" else []
            for at, *rest in places[:20]:
                print("           " + (c.beside[at] if at in c.beside else c.lead(at, *rest)))
            if len(places) > 20:
                print("           and %d more" % (len(places) - 20))
    print("  %6d more name an import, and both files name the same one" % len(code["import"]))
    print("  %6d more lead to the same place in the header of the file" % len(code["header"]))
    count, faults = c.handlers
    print("The table of the %d exception handlers: %s" % (count, "; ".join(faults).upper() or (
        "sorted in both files, with a paired function for each entry")))
    header = c.directories()
    print("The places in the data that the header names: %s" % ("; ".join(header).upper() or "the same in both files"))
    twice = [[(x, y) for f, x, y in twice if f is g] for g in (b, o)]
    other = [d for d in differ if not any(x <= d[0] < y for x, y in there)]
    for title, places, f in (("ONLY IN THE BUILD", here, b), ("ONLY IN THE ORIGINAL", there, o),
                             ("OTHER BYTES IN THE ORIGINAL", other, o),
                             ("USED TWICE IN THE BUILD", twice[0], b), ("USED TWICE IN THE ORIGINAL", twice[1], o)):
        for x, y in places[:20]:
            text = " ".join("%08X" % f.word(at) for at in range(x & ~3, y, 4)[:6])
            spot = x if f is b else c.in_build(x) if places is other else None
            print("%s: %06X to %06X, %s%s%s" % (title, x, y - 1, text, ", in the build at %06X" % spot if spot and f is o else "",
                                                ", " + c.name(spot) if spot else ""))
        if len(places) > 20:
            print("%s: %d more" % (title, len(places) - 20))

    print("\n%d places follow from the bytes only:" % len(c.by_bytes))
    for t, distance in sorted(c.by_bytes.items()):
        print("  %06X, in the original %06X  %s" % (t, t + distance, c.name(t)))
    zeros = [[(x, y - x) for x, y in c.rest(k).items()] for k in (0, 1)]
    print("\nZeros that only one file has, to align what follows: %s" % ("none" if not any(zeros) else ""))
    for title, runs, f in zip(("build", "original"), zeros, (b, o)):
        for section, area in zip((".rdata", ".data"), f.areas):
            found = [(x, n) for x, n in runs if area[0] <= x < area[1] and not f.content(x, x + n)]
            print("  %-9s %-6s %3d bytes: %s" % (title, section, sum(n for _, n in found), ", ".join(
                "%d at %06X" % (n, x) for x, n in found) or "none"))

    print("\nThe order.  A part moves if it does not keep its place among the others, and as few bytes as possible move.")
    print("  %-11s %-18s %6s %6s %8s" % ("", "in the build", "parts", "moved", "bytes"))
    texts, moves = [], set()
    for title, start, end in c.regions():
        parts, moved = c.moved(start, end)
        moves |= {x for x, _, _ in moved}
        size = sum(z - x for x, z, _ in moved)
        print("  %-11s %06X to %06X %6d %6d %8d" % (title, start, end - 1, len(parts), len(moved), size))
        if title == "framework":
            texts = [(t, t + distance) for x, z, distance in moved for t in c.names
                     if x <= t < z and c.names[t].startswith(string_users.TEXT)]
    print("Texts of the first %s objects that move: %d" % ("framework", len(texts)))
    for t, u in sorted(texts):
        print("  %06X, in the original %06X  %s" % (t, u, c.name(t)))
    if a.list:
        print("\nAll parts: build, original, distance, bytes.  * = it moves")
        for q in c.parts:
            print("%s %06X %06X %+8d %7d  %s" % ("*" if q.start in moves else " ", q.start, q.start + q.distance, q.distance,
                                                 q.end - q.start, c.name(q.start)))
    if (differ or here or there or any(twice) or kinds["wrong"] or faults or header
            or any(code[k] for k in ("wrong", "unclear", "alone"))):
        states = c.other_states(a.states)
        known = [[s for t in states for s in t[k]] for k in (1, 2)]
        if (any(twice) or kinds["wrong"] or faults or header or any(code[k] for k in ("wrong", "unclear", "alone"))
                or not all(any(p <= x and y <= q for p, q in known[k]) for k, places in ((0, here), (1, there), (1, differ))
                           for x, y in places)):
            print("\nTHE BUILD DOES NOT HAVE THE SAME DATA AS THE ORIGINAL.%s" % (a.partial and "\n" + a.partial))
            return 1
        print("\nThe data differ only in the number of states without an action of their own, which belongs to ML4:")
        print("\n".join("  " + text for text, *_ in states))
        return 3
    print("\nThe parts make all %d bytes of the original's data.  There is no difference except the order and these zeros."
          % sum(z - x for x, z in o.areas))
    return 0


if __name__ == "__main__":
    repo.run(main)
