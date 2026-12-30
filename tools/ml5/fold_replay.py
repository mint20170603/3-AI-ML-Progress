"""Replay VC8 SP1 identical COMDAT folding from two compact pre-hash tables.

usage:
    python -I -B -X utf8 tools/ml5/fold_replay.py                              the archived tables
    python -I -B -X utf8 tools/ml5/fold_replay.py --data work/fold-export      the tables of fold_export.py

With no options, check the archived replay. --data reads a fresh export.
--drop and --move vary the input lists while keeping captured references fixed.
--write saves the computed order, groups and representative changes.
"""
import argparse
import csv
import hashlib
import io
import struct
import sys
import zlib
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import groupby
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import repo

CANDIDATES = "id bucket input module section area flags size nrel crc content_sha256"
REFERENCES = "id index offset flags kind target extra_size extra_crc storage value"


def need(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def sig(data, seed=0):
    return zlib.crc32(data, seed ^ 0xFFFFFFFF) ^ 0xFFFFFFFF


def append_crc(seed, length, crc):
    return sig(bytes(length), seed) ^ crc


def encode(fields, rows):
    with io.StringIO(newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(fields.split())
        writer.writerows(rows)
        return stream.getvalue().encode("utf-8")


def save(folder, files):
    for name, data in files.items():
        path = folder / name
        with path.open("xb") as f:
            need(f.write(data) == len(data), "short write")
        need(path.read_bytes() == data, "read-back mismatch")


@dataclass(frozen=True, slots=True)
class Candidate:
    module: int
    section: int
    area: int
    flags: int
    size: int
    nrel: int
    crc: int
    content: str


@dataclass(frozen=True, slots=True)
class Reference:
    pos: int
    flags: int
    kind: str
    target: int
    length: int
    crc: int
    storage: int
    value: int


def rows(data, fields):
    stream = io.StringIO(data.decode("ascii"), newline="")
    reader = csv.reader(stream, delimiter="\t", quoting=csv.QUOTE_NONE)
    names = fields.split()
    need(next(reader, []) == names, "unexpected table header")
    for row in reader:
        need(len(row) == len(names), f"wrong field count at {reader.line_num}")
        yield row


def integers(fields):
    values = tuple(map(int, fields))
    need(all(0 <= x <= 0xFFFFFFFF for x in values), "integer outside 32-bit range")
    return values


def parse(files):
    buckets, units, refs = {}, {}, {}
    locations, contents = set(), {}
    for row in rows(files["candidates.tsv"], CANDIDATES):
        v, bucket, rank, module, section, area, flags, size, nrel, crc = integers(row[:-1])
        digest_hex = row[-1]
        need(len(digest_hex) == 64 and all(ch in "0123456789abcdef" for ch in digest_hex), "bad content digest")
        need(contents.setdefault(digest_hex, (size, crc)) == (size, crc), "inconsistent digest metadata")
        need(v == len(units)+1 and min(module, section, area, size, crc) > 0, "invalid candidate")
        need((module, section) not in locations and not flags & 0x4000, "duplicate or unsupported candidate")
        locations.add((module, section))
        need(bucket >= len(buckets)-1, "unordered buckets")
        seq = buckets.setdefault(bucket, [])
        need(bucket == len(buckets)-1 and rank == len(seq)+1, "unexpected input position")
        seq.append(v)
        units[v] = Candidate(module, section, area, flags, size, nrel, crc, digest_hex)
        refs[v] = []
    need(units, "empty candidate table")
    external = {}
    real = Counter()
    for row in rows(files["references.tsv"], REFERENCES):
        v, index, pos, flags = integers(row[:4])
        kind = row[4]
        t, length, crc = integers(row[5:8])
        need(v in units and index == len(refs[v])+1 and pos < units[v].size, "bad reference owner or offset")
        need(flags & 0x6000000 == (0x4000000 if kind == "name" else 0), "unsupported reference flags")
        if kind in ("candidate", "assoc_skip"):
            need(t in units and length == crc == 0, "unknown candidate reference")
        else:
            need(kind in ("special", "name", "identity") and t > len(units) and length <= 8200,
                 "invalid external reference")
            need(kind != "identity" or length == 8, "invalid identity width")
            info = (kind, length, crc)
            need(external.setdefault(t, info) == info, "inconsistent external descriptor")
        if flags & 65535 == 65535:
            need(row[8:] == ["-", "-"], "unexpected symbol fields")
            storage = value = -1
        else:
            storage, value = integers(row[8:])
            need(storage < 256, "invalid storage class")
            real[v] += 1
        refs[v].append(Reference(pos, flags, kind, t, length, crc, storage, value))
    need(all(real[v] == c.nrel for v, c in units.items()), "relocation count mismatch")
    need(not external or max(external) == len(units)+len(external), "non-contiguous external IDs")
    return buckets, units, refs


def change_order(data, drops, moves):
    buckets, units, refs = data
    omit = set(drops)
    need(len(omit) == len(drops) and omit <= units.keys(), "unknown or duplicate drop")
    changed = {i: [v for v in seq if v not in omit] for i, seq in buckets.items()}
    owner = {v: i for i, seq in changed.items() for v in seq}
    need(owner, "cannot drop every candidate")
    for v in owner:
        for r in refs[v]:
            if r.target in omit:
                raise ValueError(f"candidate {v} still refers to dropped candidate {r.target}")
    for v, before in moves:
        need(v != before and v in owner and before in owner and owner[v] == owner[before],
             "a move needs two distinct remaining IDs from the same bucket")
        seq = changed[owner[v]]
        seq.remove(v)
        seq.insert(seq.index(before), v)
    return changed, {v: units[v] for v in owner}, {v: refs[v] for v in owner}


def reference_keys(buckets, refs):
    """Depth-first reference keys, then three simultaneous updates for cycle-dependent nodes."""
    done, pending, cyclic = {}, set(), set()

    def visit(v):
        if v in done:
            return v not in cyclic
        if v in pending:
            return False
        pending.add(v)
        state = 0xFFFFFFFF
        for r in refs[v]:
            state = sig(struct.pack("<II", r.pos, r.flags), state)
            if r.kind == "candidate":
                if visit(r.target):
                    state = sig(struct.pack("<I", done[r.target]), state)
                else:
                    cyclic.add(v)
            elif r.kind != "assoc_skip":
                state = append_crc(state, r.length, r.crc)
        done[v] = state or 1
        pending.remove(v)
        return v not in cyclic

    for seq in buckets.values():
        for v in seq:
            visit(v)
    for _ in range(3):
        updated = {}
        for v in cyclic:
            state = done[v]
            for r in refs[v]:
                if r.kind == "candidate" and r.target in cyclic:
                    state = sig(struct.pack("<I", done[r.target]), state)
            updated[v] = state or 1
        done.update(updated)
    return done, cyclic


def vc8_order(seq, keys):
    """Model the observed partition and small-run tie behavior. IDs never break a tie."""
    items = list(seq)

    def at(i):
        return keys[items[i]]

    def swap(i, j):
        items[i], items[j] = items[j], items[i]

    todo = [(0, len(items)-1)]
    while todo:
        left, right = todo.pop()
        if right-left < 8:
            for end in range(right, left, -1):
                swap(max(range(left, end+1), key=at), end)
            continue
        pivot = (left+right+1)//2
        for i, j in [(left, pivot), (left, right), (pivot, right)]:
            if at(i) > at(j):
                swap(i, j)
        lo, hi = left, right
        while True:
            lo += 1
            while lo <= right and at(lo) <= at(pivot):
                lo += 1
            hi -= 1
            while hi > pivot and at(hi) > at(pivot):
                hi -= 1
            if hi < lo:
                break
            swap(lo, hi)
            if hi == pivot:
                pivot = lo
        while hi > left and at(hi) == at(pivot):
            hi -= 1
        if lo < right:
            todo.append((lo, right))
        if left < hi:
            todo.append((left, hi))
    need([at(i) for i in range(len(items))] == sorted(keys[v] for v in seq), "sort failed")
    return items


def simulate(data):
    buckets, units, refs = data
    initial, cyclic = reference_keys(buckets, refs)
    bucket = {v: i for i, seq in buckets.items() for v in seq}
    keys = {v: (int(not c.flags & 0x2000), int(v in cyclic), c.nrel, c.size, initial[v], c.crc)
            for v, c in units.items()}
    direct, origin, path, order = {}, {}, {}, {}

    def rep(v):
        while v in direct:
            v = direct[v]
        return v

    def fold(x, y, source):
        if x == y:
            return
        need(x in units and y in units and x not in direct and y not in direct, "conflicting replacement")
        direct[y], origin[y] = x, source
        for a, b in zip(refs[x], refs[y], strict=True):
            if not a.flags & 0x6000000 and a.kind != "special":
                fold(rep(a.target), rep(b.target), "walk")

    def equal(x, y, depth):
        # A shared path depth closes a cycle. Commit a match at its outermost dependency.
        if x == y:
            return True, 0xFFFFFFFF
        if x not in units or y not in units:
            return False, 0
        if x in path or y in path:
            return path.get(x) == path.get(y), path.get(x, 0)
        left, right = units[x], units[y]
        if (left.area != right.area or keys[x][2:] != keys[y][2:]
                or left.flags != right.flags or len(refs[x]) != len(refs[y])):
            return False, 0
        path[x] = path[y] = depth
        low = 0xFFFFFFFF
        try:
            for a, b in zip(refs[x], refs[y]):
                if a.pos != b.pos or (a.flags ^ b.flags) & 0x1FFFFFF:
                    return False, 0
                if a.kind == "name":
                    if b.kind != "name" or a.target != b.target:
                        return False, 0
                    continue
                if a.kind == b.kind == "special":
                    continue
                ok, limit = equal(rep(a.target), rep(b.target), depth+1)
                if not ok:
                    return False, 0
                low = min(low, limit)
            if left.content != right.content:
                return False, 0
            for a, b in zip(refs[x], refs[y]):
                if a.storage != b.storage and {a.storage, b.storage} != {3, 6}:
                    return False, 0
                if a.value != b.value:
                    return False, 0
        finally:
            del path[x], path[y]
        if depth <= low:
            fold(x, y, "scan" if depth == 1 else "recursive")
        return True, low

    for i, seq in buckets.items():
        if i:
            # Later buckets include the module and section of earlier representatives.
            for v in seq:
                state = initial[v]
                for r in refs[v]:
                    w = rep(r.target)
                    if w in units and bucket[w] < i and not r.flags & 0x6000000:
                        c = units[w]
                        state = sig(struct.pack("<II", c.module, c.section), state)
                keys[v] = (*keys[v][:4], state, keys[v][-1])
        order[i] = vc8_order(seq, keys)
        for key, run in groupby(order[i], key=keys.get):
            if key[0]:
                break
            group = list(run)
            for j, x in enumerate(group):
                if x not in direct:
                    for y in group[j+1:]:
                        if y not in direct:
                            equal(x, y, 1)

    bins = defaultdict(list)
    for seq in order.values():
        for v in seq:
            if v in direct:
                bins[rep(v)].append(v)
    groups = [(w, *members) for w, members in bins.items()]
    representatives = {v: rep(v) for v in units}
    return order, keys, initial, direct, representatives, origin, groups


def results(data):
    buckets, units, refs = data
    order, keys, initial, direct, reps, origin, groups = simulate(data)
    start = {v: j for seq in buckets.values() for j, v in enumerate(seq, 1)}
    pos = {v: (i, j) for i, seq in order.items() for j, v in enumerate(seq, 1)}
    need(pos.keys() == units.keys() and len(direct) == sum(len(g)-1 for g in groups), "missing candidates")
    details = []
    for v, (i, j) in pos.items():
        c = units[v]
        dead, cyclic, nr, size, state, crc = keys[v]
        details.append((v, i, j, start[v], c.module, c.section, dead, cyclic, nr, size,
                        f"{initial[v]:08X}", f"{state:08X}", f"{crc:08X}", direct.get(v, v), reps[v],
                        origin.get(v, "-")))
    members = [(i, j, v, g[0], units[v].module, units[v].section, units[v].size)
               for i, g in enumerate(groups, 1) for j, v in enumerate(g, 1)]
    stats = [
        ("candidates", len(units)),
        ("references", sum(len(rs) for rs in refs.values())),
        ("relocations", sum(c.nrel for c in units.values())),
        ("cycle_dependent", sum(k[1] for k in keys.values())),
        ("updated_keys", sum(k[4] != initial[v] for v, k in keys.items())),
        ("groups", len(groups)),
        ("members", len(members)),
        ("replacements", len(direct)),
        ("by_scan", sum(s == "scan" for s in origin.values())),
        ("by_recursion", sum(s != "scan" for s in origin.values())),
        ("selected_later", sum(pos[g[0]] > pos[g[1]] for g in groups)),
        ("replaced_bytes", sum(units[v].size for v in direct)),
    ]
    files = {
        "summary.tsv": encode("metric value", stats),
        "order.tsv": encode("id bucket sorted input module section dead cycle_dependent nrel size "
                            "initial_hash sort_hash crc direct representative origin", details),
        "groups.tsv": encode("group position id representative module section size", members),
    }
    return files, reps


def check(files):
    """Integrity checks apply only to the supplied dataset and its unmodified replay."""
    for name, data in files.items():
        need(digest(data) == repo.recorded("fold/" + name), "archive mismatch in " + name)


def replay(folder=None, drops=(), moves=()):
    source = folder if folder is not None else repo.need("ml5_data") / "fold"
    inputs = {name: (source / name).read_bytes() for name in ("candidates.tsv", "references.tsv")}
    if folder is None:
        check(inputs)
    data = parse(inputs)
    files, baseline = results(data)
    if folder is None:
        check(files)
    if drops or moves:
        trial = change_order(data, drops, moves)
        trial_files, reps = results(trial)
        changes = [(v, baseline[v], reps[v], int(baseline[v] == v), int(reps[v] == v))
                   for v in sorted(reps) if baseline[v] != reps[v]]
        totals = [
            ("common_candidates", len(reps)),
            ("changed_representative", len(changes)),
            ("no_longer_kept", sum(row[3] for row in changes)),
            ("newly_kept", sum(row[4] for row in changes)),
        ]
        trial_files["baseline.tsv"] = files["summary.tsv"]
        trial_files["changes.tsv"] = encode("id before after kept_before kept_after", changes)
        trial_files["operations.tsv"] = encode("operation id before",
            [("drop", v, "-") for v in drops] + [("move", v, target) for v, target in moves])
        trial_files["summary.tsv"] += encode("metric value", totals).split(b"\n", 1)[1]
        files = trial_files
    files["inputs.tsv"] = encode("input sha256", [(name, digest(raw)) for name, raw in inputs.items()])
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--data", type=Path, help="tables from fold_export.py instead of the pinned sample")
    parser.add_argument("--drop", action="append", type=int, default=[], metavar="ID",
                        help="remove an ID before sorting, repeat for a set of IDs")
    parser.add_argument("--move", action="append", type=int, nargs=2, default=[], metavar=("ID", "BEFORE"),
                        help="place ID immediately before another ID in the same bucket, after all drops")
    parser.add_argument("--write", action="store_true", help="save tables under a new work/fold-replay folder")
    args = parser.parse_args()
    files = replay(args.data, args.drop, args.move)
    print("Archived replay verified." if args.data is None else "Custom data. No archive comparison.")
    if args.drop or args.move:
        print("Trial on fixed pre-hash inputs. Only retained input IDs enter the comparison.")
    sys.stdout.write(files["summary.tsv"].decode("ascii"))
    if args.write:
        folder = repo.new_work_dir("fold-replay")
        save(folder, files)
        print("Saved in", repo.show(folder))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, IndexError, struct.error, csv.Error, RecursionError) as error:
        raise SystemExit("Cannot replay these tables: " + repo.reason(error)) from error
