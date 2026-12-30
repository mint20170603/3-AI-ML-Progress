"""Export the VC8 SP1 pre-hash capture as compact tables for fold_replay.py.

usage, after fold_capture.py:
    python -I -B -X utf8 tools/ml5/fold_export.py work/fold-capture
It writes candidates.tsv and references.tsv into a new folder work/fold-export.

Only the three 001_pre_hash files and, for native members, the configured
VC libraries are read. No linker, debugger, process or later snapshot is used.
The record offsets are specific to this 32-bit toolchain.
"""
import argparse
import bisect
import csv
import mmap
import struct
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fold_replay as replay
from fold_replay import need, repo, sig

LIBRARIES = {
    "comsuppw.lib": "71d40d98f4927f156502c5d96859314a8975216b360b933c0e65e3472b5d021a",
    "libcmt.lib": "3bc6c5b90f8507964839fd0264d8565c3b766d01f9efcad336532a11e8f06ac3",
    "libcpmt.lib": "e1b17cb213bfcf77e3c0988f8cb33ec8be143872d1c52de62c5da07ea1eb8031",
}


def u(data, offset=0):
    return struct.unpack_from("<I", data, offset)[0]


class Saved:
    """The memory of one stop: folder/name.bin (data) with its index folder/name.idx"""

    def __init__(self, folder, data, name):
        self.data = data
        self.regions = []
        self.starts = []
        end = offset = 0
        with (folder / (name + ".idx")).open(encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                start, size = int(row["base"], 16), int(row["size"])
                need(start >= end and size > 0 and int(row["offset"]) == offset, "invalid snapshot index")
                self.starts.append(start)
                self.regions.append((start, size, offset))
                offset += size
                end = start+size
        need(self.regions and offset == len(data), "snapshot length mismatch")

    def region(self, address):
        i = bisect.bisect_right(self.starts, address)-1
        if i >= 0 and address < self.starts[i]+self.regions[i][1]:
            return self.regions[i]
        return None

    def read(self, address, length):
        region = self.region(address)
        need(region is not None, "address missing from snapshot")
        base, size, offset = region
        need(0 <= length <= base+size-address, "read spans snapshot regions")
        start = offset+address-base
        return self.data[start:start+length]

    def word(self, address):
        return u(self.read(address, 4))

    def string(self, address, wide=False):
        region = self.region(address)
        need(region is not None, "string outside snapshot")
        base, size, _ = region
        b = self.read(address, min(base+size-address, 8192))
        if wide:
            for i in range(0, len(b)-1, 2):
                if b[i:i+2] == bytes(2):
                    return b[:i].decode("utf-16le")
            raise ValueError("unterminated wide string")
        return b[:b.index(0)]


class Capture(Saved):
    """The memory of the first stop, with the lists of candidates and modules"""

    def __init__(self, folder, data):
        super().__init__(folder, data, "snap_001_pre_hash")
        self.offsets = [r[2] for r in self.regions]
        self.buckets = {}
        self.sections = {}
        self.records = {}
        self.modules = {}
        self.libraries = {}
        self.objects = {}
        self.keys(folder / "keys_001_pre_hash.tsv")

    def keys(self, path):
        expected = {}
        count = None
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            r = line.split("\t")
            if r[0] == "#mod":
                address = int(r[1], 16)
                need(address not in self.modules, "duplicate module")
                self.modules[address] = bytes.fromhex(r[2])
            elif r[0] == "#modules":
                count = int(r[1])
            elif r[0] == "#bucket":
                index = int(r[1])
                need(index == len(self.buckets), "unexpected bucket order")
                self.buckets[index] = []
                expected[index] = int(r[-1])
            elif r[0].isdigit():
                bucket, pos, address = int(r[0]), int(r[1]), int(r[2], 16)
                need(pos == len(self.buckets[bucket]) and address not in self.sections, "bad candidate order")
                self.buckets[bucket].append(address)
                self.sections[address] = bytes.fromhex(r[3])
                self.records[address] = (int(r[4], 16), bytes.fromhex(r[5]))
            else:
                need(r == "bucket pos con con_bytes rec rec_bytes".split(), "unknown key record")
        need(count == len(self.modules) and self.sections, "incomplete key file")
        # Validate the pre-hash state against the VC8 SP1 bucket and module arrays.
        array = self.word(0x4B2D78)
        self.generated = self.word(0x4A5F00)
        options = self.word(0x4B2B5C)
        need(self.word(0x4B2D7C) == len(self.buckets), "bucket count mismatch")
        need(self.read(options+0x162, 1) == b"\x01" and self.word(0x4A5304) == 1, "unexpected ICF mode")
        for i, seq in self.buckets.items():
            ptr = self.word(array+4*i)
            need(expected[i] == self.word(ptr+8) == len(seq), "bucket size mismatch")
            if seq:
                need(self.read(self.word(ptr+4), 4*len(seq)) == struct.pack(f"<{len(seq)}I", *seq),
                     "keys and snapshot have different order")
        for address, module in self.modules.items():
            need(self.read(address, 200) == module, "module differs from snapshot")
        need(u(self.modules[self.generated], 76) == 1, "unsupported generated module")
        self.sections_by_index = {}
        for v, section in self.sections.items():
            need(section == self.read(v, 64), "section differs from snapshot")
            mod = u(section, 16)
            m = self.modules[mod]
            j, rem = divmod(v-u(m, 156), 64)
            need(rem == 0 and 0 <= j < u(m, 188) and not u(m, 172) & 0x800, "unsupported section index")
            record, raw = self.records[v]
            need(record == u(m, 148)+20*j and self.read(record, 20) == raw, "inconsistent auxiliary record")
            need(not any(raw[8:16]) and not raw[17], "expected a pre-hash record")
            if mod == self.generated:
                self.sections_by_index[j+1] = v

    def lookup(self, vector, index):
        # The compiler stores section and symbol records in indexed trees.
        shift, depth = self.word(vector+20), self.word(vector+24)
        need(0 < depth < 8 and shift < 32, "unexpected vector depth")
        root = self.word(vector)
        while depth > 1:
            delta = index-self.word(root)
            need(delta >= 0 and shift >= 0, "invalid vector branch")
            root = self.word(root+4+(delta >> shift)*4)
            depth -= 1
            shift -= self.word(vector+(36 if depth > 1 else 40))
        delta = index-self.word(root)
        need(delta >= 0, "invalid vector index")
        return self.word(root+4+4*delta)

    def vectors(self, count):
        pattern = struct.pack("<I", count)
        offset = 0
        while (offset := self.data.find(pattern, offset)) >= 0:
            if offset % 4 == 0:
                base, size, start = self.regions[bisect.bisect_right(self.offsets, offset)-1]
                v = base+offset-start-44
                if (base <= v and v+48 <= base+size and 0 < self.word(v+24) <= 4
                        and self.word(v+20) < 32 and self.region(self.word(v)) and self.word(v+40) < 32):
                    yield v
            offset += 1

    def symbol(self, index):
        v = self.lookup(self.symbols, index)
        ptr, kind = self.word(v+12), self.word(v)
        if kind == 1:
            return 0x67, self.word(ptr+4)
        if kind == 2:
            return 3, self.word(ptr+56)
        return self.read(ptr+16, 1)[0], self.word(ptr+8)

    def relocations(self, section):
        # Circular list of blocks, with 10 bytes per relocation.
        tail, count = self.word(section+16), self.word(section+48)
        link, result = tail, []
        while len(result) < count:
            block = self.word(link+8)
            n = self.word(block)
            need(0 < n <= count-len(result), "bad relocation block length")
            for pos, index, typ in struct.iter_unpack("<IIH", self.read(block+12, n*10)):
                result.append((pos, typ, *self.symbol(index)))
            link = block
            need((link == tail) == (len(result) == count), "invalid relocation chain")
        return result

    def body(self, section):
        # Either inline bytes, or a 40-byte prefix followed by 500-byte blocks.
        a = self.word(section+12)
        n, last = self.word(a+4), self.word(a+8)
        need(not self.word(a+52) and (not n or (n-40) % 500 == 0) and last <= 500, "unknown code storage")
        if not n:
            return self.read(a+12, last)
        out = [self.read(a+12, 40)]
        tail = self.word(a)
        if tail:
            link, visited = self.word(tail), set()
            while link != tail:
                need(link not in visited and len(out)*500 < n+1000, "bad code block chain")
                visited.add(link)
                out.append(self.read(link+4, 500))
                link = self.word(link)
            if last:
                out.append(self.read(tail+4, last))
        return b"".join(out)

    def generated_sections(self):
        m = self.modules[self.generated]
        self.symbols, = self.vectors(u(m, 100))
        probe = list(self.sections_by_index)[:8]
        vector, = [v for v in self.vectors(u(m, 188))
                   if all(self.word(self.lookup(v, j)+40) == j for j in probe)]
        for j, candidate in self.sections_by_index.items():
            s = self.lookup(vector, j)
            need(self.word(s+40) == j and self.word(s+48) == u(self.sections[candidate], 32),
                 "generated section differs from key record")
            yield candidate, (self.body(s), self.relocations(s))

    def native_member(self, m):
        # Accept only the local, pinned archives. Never open a captured path.
        name = Path(self.string(self.word(u(m, 152)), wide=True)).name.lower()
        need(name in LIBRARIES, "unsupported native library")
        if name not in self.libraries:
            data = (repo.need("vc8") / "VC" / "lib" / name).read_bytes()
            need(replay.digest(data) == LIBRARIES[name], "unexpected library digest for " + name)
            self.libraries[name] = data
        blob, pos = self.libraries[name], u(m)
        need(60 <= pos < len(blob) and blob[pos-2:pos] == b"\x60\n", "invalid archive member")
        size = int(blob[pos-12:pos-2])
        need(20 <= size <= len(blob)-pos, "invalid archive member length")
        return blob[pos:pos+size]

    def native_section(self, m, j):
        key = (u(m, 152), u(m))
        if key not in self.objects:
            self.objects[key] = self.native_member(m)
        obj = self.objects[key]
        need(struct.unpack_from("<H", obj)[0] == 0x14C and 0 <= j < struct.unpack_from("<H", obj, 2)[0],
             "unexpected COFF object")
        header = 20+40*j
        size, raw, rp = struct.unpack_from("<III", obj, header+16)
        count = struct.unpack_from("<H", obj, header+32)[0]
        rel = []
        for i in range(count):
            pos, index, typ = struct.unpack_from("<IIH", obj, rp+i*10)
            value, kind = struct.unpack_from("<I4xB", obj, u(obj, 8)+index*18+8)
            rel.append((pos, typ, kind, value))
        return obj[raw:raw+size], rel

    def references(self, v):
        special = self.word(0x4A5EEC)
        strings = self.word(self.word(self.word(0x4B2B5C)+0x250))
        link = u(self.records[v][1])
        seen = set()
        while link:
            need(link not in seen, "cyclic reference chain")
            seen.add(link)
            n = self.word(link+4)
            for t, pos, flags in struct.iter_unpack("<III", self.read(link+8, 12*n)):
                extra = b""
                if flags & 0x4000000:
                    kind = "name"
                    extra = self.string(strings+self.word(t+4))
                elif flags & 0x2000000:
                    raise ValueError("unsupported reference form")
                elif self.word(self.word(t+20)+8) == special:
                    kind = "special"
                    extra = self.string(self.word(special))+self.read(special+44, 8)
                elif t in self.sections:
                    s = self.sections[t]
                    kind = "assoc_skip" if s[52] == 5 and u(s, 60) else "candidate"
                else:
                    kind = "identity"
                    mod = self.word(t+16)
                    if self.word(mod+172) & 0x800:
                        extra = b"\xff"*8
                    else:
                        ordinal = (((t-self.word(mod+156)) >> 6)+1) & 0xFFFFFFFF
                        extra = struct.pack("<II", self.word(mod+76), ordinal)
                yield pos, flags, kind, t, extra
            link = self.word(link)


def export(capture):
    generated = dict(capture.generated_sections())
    ids = {v: i for i, v in enumerate((v for seq in capture.buckets.values() for v in seq), 1)}
    areas, contents, candidates, references = {}, {}, [], []
    for bucket, seq in capture.buckets.items():
        for rank, v in enumerate(seq, 1):
            s = capture.sections[v]
            m = capture.modules[u(s, 16)]
            j = (v-u(m, 156)) // 64
            if v in generated:
                body, rel = generated[v]
            else:
                body, rel = capture.native_section(m, j)
            need(len(body) == u(s, 8)-u(s, 28) and len(rel) == u(s, 32) and sig(body) == u(s, 40),
                 "candidate length, relocation count or CRC differs from key record")
            content = replay.digest(body)
            need(contents.setdefault(content, body) == body, "ambiguous body digest")
            area = areas.setdefault(u(s, 20), len(areas)+1)
            candidates.append((ids[v], bucket, rank, u(m, 76), j+1, area, u(s, 4),
                               len(body), len(rel), sig(body), content))
            k = 0
            for index, (pos, flags, kind, target, extra) in enumerate(capture.references(v), 1):
                typ = flags & 65535
                storage = value = "-"
                if typ != 65535:
                    need(k < len(rel) and rel[k][:2] == (pos, typ), "relocation and reference disagree")
                    storage, value = rel[k][2:]
                    k += 1
                tag = ids.setdefault(target, len(ids)+1)
                # The zero-seed CRC and byte count preserve the effect on any incoming state.
                length, crc = len(extra), sig(extra)
                need(replay.append_crc(0xFFFFFFFF, length, crc) == sig(extra, 0xFFFFFFFF),
                     "external CRC mismatch")
                references.append((ids[v], index, pos, flags, kind, tag, length, crc, storage, value))
            need(k == len(rel), "missing relocation reference")
    return {"candidates.tsv": replay.encode(replay.CANDIDATES, candidates),
            "references.tsv": replay.encode(replay.REFERENCES, references)}


def convert(folder):
    with (folder / "snap_001_pre_hash.bin").open("rb") as file:
        with mmap.mmap(file.fileno(), 0, access=mmap.ACCESS_READ) as data:
            return export(Capture(folder, data))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("capture", type=Path, help="folder with the three 001_pre_hash files")
    args = parser.parse_args()
    files = convert(args.capture)
    replay.parse(files)
    out = repo.new_work_dir("fold-export")
    replay.save(out, files)
    for name, data in files.items():
        print(name, data.count(b"\n")-1, "rows", replay.digest(data))
    print("Saved in", repo.show(out))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, IndexError, struct.error, csv.Error) as error:
        raise SystemExit("Cannot export this pre-hash capture: " + repo.reason(error)) from error
