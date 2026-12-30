"""Checks a capture of fold_capture.py row by row.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/ml5/fold_check.py work/fold-capture                            the capture and its own log
    python -I -B -X utf8 tools/ml5/fold_check.py work/fold-capture --log work/try-1/link.log  the capture and another log

What it checks
    the notes of the capture report no data that could not be read
    the stops came in the expected order, and every list of candidates is complete
    the saved memory is complete: every index is in order and fits its file
    the stops: the merging is computed again from the memory of the first stop (fold_export.py, fold_replay.py).  The order of
        the candidates before and after each sort, their hashes and sort keys, and which candidate was replaced by which must be
        the computed ones.  Everything else in the lists must stay as it was at the first stop, except for two words and two
        flags of the linker's own.  If the memory of a stop was saved, the list must agree with it byte for byte, also there.
        If any other flag has changed, the tool says so.  No tested capture had that, so it cannot tell whether it is right.
    the log: every row of its groups, in order, with the decorated symbol, the library and the object, and the saved bytes
So the log of a link with another folding result does not pass, and neither does a list that was cut off or changed in any
other place.  Two links of the same inputs can have the same groups and the same saved bytes, and then either log passes.

The last two checks need the memory of the first stop (snap_001_pre_hash).  fold_export.py says which links it can read.
The tool only reads.  It starts no other program and writes no file.  The addresses belong to link.exe 8.00.50727.762.
"""
import argparse
import contextlib
import csv
import io
import mmap
import ntpath
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
import fold_export  # noqa: E402
import fold_replay  # noqa: E402
import link_log  # noqa: E402
import repo  # noqa: E402
from fold_replay import need  # noqa: E402

STOPS = {"pre_hash": 0x45585B, "post_hash": 0x455862, "pre_sort": 0x4558E2, "post_sort": 0x4558E8, "end": 0x45598A}
IMAGE_BASE = 0x400000
REPLACED = 0x4000                           # a flag of a candidate
RECORD_FLAG, MODULE_FLAG = (16, 0x100), (172, 0x20)     # the linker's own flags: offset of the word, flag
BUCKETS, CONTEXT = 0x4B2D78, 0x4B2B5C       # global variables of the linker
NAMES, ORIGINS = 0x4B2EAC, 0x4A5A20         # hash tables: section -> its name, generated section -> the object it comes from
PROBLEMS = (OSError, ValueError, KeyError, IndexError, struct.error, RecursionError)
ALL_READ = "all data were read"
STOPS_FINE = "the stops came in order, and every list of candidates is complete"
MEMORY_FINE = "the saved memory is complete"


def events(folder):
    with open(folder / "events.tsv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def keys_file(folder, event):
    return folder / ("keys_%03d_%s.tsv" % (int(event["seq"]), event["name"]))


def check_notes(folder):
    """fold_capture.py notes everything that it could not read."""
    notes = (folder / "notes.txt").read_text(encoding="utf-8")
    return "; ".join([x for x in notes.splitlines() if x.startswith("ERROR")][:3]) or None


def attempt(check, *arguments):
    """The result of a check, or the text of the error that stopped it"""
    try:
        return check(*arguments)
    except PROBLEMS as e:
        return "%s: %s" % (type(e).__name__, e)


# ---------------------------------------------------------------------------------------------------------
# Checks without the saved memory.  Each returns None if all is well, or a text that says what is wrong.
def bucket_sizes(path):
    """The number of candidates in each bucket of a key file, or None if its rows do not fit its headers"""
    sizes, count = [], []
    for line in path.read_text(encoding="utf-8").splitlines()[1:]:
        r = line.split("\t")
        if r[0] == "#bucket":
            sizes.append(int(r[5]))
            count.append(0)
        elif r[0].isdigit():
            if int(r[0]) != len(count) - 1 or int(r[1]) != count[-1] or r[3] == "-":
                return None
            count[-1] += 1
    return sizes if sizes == count else None


def check_stops(folder):
    """Expected: both hash stops, then the two sort stops of one bucket after the other, then the end."""
    rows = events(folder)
    names = [r["name"] for r in rows]
    sorts = rows[2:-1]
    if (len(sorts) < 2 or names != ["pre_hash", "post_hash"] + ["pre_sort", "post_sort"] * (len(sorts) // 2) + ["end"]
            or [int(r["seq"]) for r in rows] != list(range(1, len(rows) + 1))
            or [int(r["hit"]) for r in rows] != [names[:i + 1].count(n) for i, n in enumerate(names)]
            or [int(r["stop"], 16) for r in rows] != [STOPS[n] for n in names]):
        return "the sequence is %s" % " ".join(names)
    sizes = None
    for r in rows:
        keys = keys_file(folder, r)
        here = bucket_sizes(keys) if keys.is_file() else None
        sizes = sizes or here
        if not here or here != sizes or len(here) != int(r["buckets"]) or sum(here) != int(r["cons"]):
            return "the list of candidates at stop %s is missing or not complete" % r["seq"]
        if r["iter_limit"] != "1" or r["ctx_162"] != "01":
            return "the linker merges in another mode than in a normal build"
    done = []
    for a, b in zip(sorts[::2], sorts[1::2]):
        if any(a[k] != b[k] for k in ("sort_bucket", "sort_iter", "sort_base", "sort_count")):
            return "the stops %s and %s do not belong to the same sort" % (a["seq"], b["seq"])
        if int(a["sort_count"]) != sizes[int(a["sort_bucket"])]:
            return "bucket %s has another size at stop %s" % (a["sort_bucket"], a["seq"])
        done.append((int(a["sort_iter"]), int(a["sort_bucket"])))
    if done != sorted(set(done)) or not {(0, b) for b, n in enumerate(sizes) if n > 1} <= set(done) or any(i for i, _ in done):
        return "the buckets were not sorted once each: %s" % done
    return None


def check_memory(folder, wanted=None):
    """The index of every saved block of memory must fit its file.  wanted: the names of the stops that had to be saved"""
    rows = [r for r in events(folder) if (int(r["snap_bytes"]) if wanted is None else r["name"] in wanted)]
    for r in rows:
        path = folder / ("snap_%03d_%s" % (int(r["seq"]), r["name"]))
        end = offset = 0
        own = False
        if not path.with_suffix(".bin").is_file() or not path.with_suffix(".idx").is_file():
            return "stop %s was not saved" % r["seq"]
        with open(path.with_suffix(".idx"), encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                base, size = int(row["base"], 16), int(row["size"])
                if base < end or size <= 0 or int(row["offset"]) != offset:
                    return "the index of stop %s is not in order" % r["seq"]
                end, offset = base + size, offset + size
                own = own or base <= IMAGE_BASE < end
        if not own or offset != path.with_suffix(".bin").stat().st_size or offset != int(r["snap_bytes"]):
            return "the file of stop %s does not fit its index" % r["seq"]
    return None if rows else "no stop was saved"


# ---------------------------------------------------------------------------------------------------------
# Checks against the computed merging.  They raise ValueError or another one of PROBLEMS.
def entry(memory, table, key):
    """The value of a key in a hash table of the linker, or 0.

    The table has open addressing: keys, values, a bit map of the used places and one of the deleted places.
    """
    word = memory.word
    keys, size, values = word(table), word(table + 4), word(table + 12)
    need(size <= len(memory.data) // 4, "a hash table has an impossible size")

    def bit(where, i):
        return i // 32 < word(table + where + 4) and word(word(table + where) + i // 32 * 4) >> i % 32 & 1

    for step in range(size):
        i = ((key >> 3) + step) % size
        if bit(24, i):
            if word(keys + 4 * i) == key:
                return word(values + 4 * i)
        elif not bit(36, i):
            break
    return 0


def origin(memory, section):
    """(decorated symbol, library, object) of a candidate, as the log names them"""
    word = memory.word
    name = memory.string(entry(memory, NAMES, section) or word(word(section + 20))).decode("ascii")
    module = word(section + 16)
    if module == memory.generated and word(ORIGINS):
        module = entry(memory, word(ORIGINS), section) or module
    need(module and not word(module + 172) & 0x800, "a candidate belongs to an unsupported module")
    library = word(module + 152)
    return (name, "-" if word(library + 48) & 16 else ntpath.basename(memory.string(word(library), wide=True)),
            ntpath.basename(memory.string(word(module + 8), wide=True)))


def table(data):
    return csv.DictReader(io.StringIO(data.decode("ascii")), delimiter="\t")


def check_log(memory, files, tables, savings):
    """Compares every row of the groups in the log with the computed ones.  Returns the number of rows."""
    candidates = [p for bucket in memory.buckets.values() for p in bucket]
    expected = [(int(r["group"]), int(r["position"]) - 1) + origin(memory, candidates[int(r["id"]) - 1])
                for r in table(files["groups.tsv"])]
    found = tables["folds"]
    need(len(found) == len(expected), "the log has %d rows of merged functions, the replay %d" % (len(found), len(expected)))
    other = [x for x, y in zip(expected, found) if x != y]
    need(not other, "%d of the %d rows of merged functions differ, first in group %d" % (
        len(other), len(found), other[0][0] if other else 0))
    saved = {r["metric"]: int(r["value"]) for r in table(files["summary.tsv"])}["replaced_bytes"]
    need(saved == savings, "the replay saves %d bytes, the log %s" % (saved, savings))
    return len(found)


def block(text, size):
    data = bytes.fromhex(text)                          # it skips blanks, so both lengths count
    need(len(text) == 2 * size and len(data) == size, "a record in a list of candidates has another length")
    return data


def word_at(data, offset):
    return struct.unpack_from("<I", data, offset)[0]


def without(data, *places):
    """The data with zeros at some places: (offset, length)"""
    data = bytearray(data)
    for at, length in places:
        data[at:at + length] = bytes(length)
    return data


def settled(data, first, place, name):
    """The data with one word as at the first stop.  In this word, only the given flag may differ."""
    at, flag = place
    other = (word_at(data, at) ^ word_at(first, at)) & ~flag
    need(not other, name + "the flags %X at offset %d changed.  No tested capture had that, so this tool cannot judge it" % (
        other, at))
    return data[:at] + first[at:at + 4] + data[at + 4:]


@contextlib.contextmanager
def saved_memory(folder, event):
    """The memory of a stop, or None if it was not saved"""
    if not int(event["snap_bytes"]):
        yield None
        return
    name = "snap_%03d_%s" % (int(event["seq"]), event["name"])
    with open(folder / (name + ".bin"), "rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as data:
        yield fold_export.Saved(folder, data, name)


def check_keys(folder, memory, files):
    """Compares the lists of candidates at every stop with the computed ones.  Returns (stops, candidates, replacements)."""
    before = memory.buckets
    number = {p: i for i, p in enumerate((p for bucket in before.values() for p in bucket), 1)}
    address_of = {i: p for p, i in number.items()}
    computed = {int(r["id"]): r for r in table(files["order.tsv"])}
    after = {b: sorted(seq, key=lambda p: int(computed[number[p]]["sorted"])) for b, seq in before.items()}
    done = set()
    replaced = 0
    rows = events(folder)
    for event in rows:
        stop = event["name"]
        here = "stop %s: " % event["seq"]
        need(int(event["ctx"], 16) == memory.word(CONTEXT), here + "another context")
        sorting = int(event["sort_bucket"]) if stop in ("pre_sort", "post_sort") else None
        if stop == "post_sort":
            done.add(sorting)
        bucket, position, modules, announced = -1, 0, set(), None
        with open(keys_file(folder, event), encoding="utf-8", newline="") as f, saved_memory(folder, event) as saved:

            def in_memory(address, data, what):
                need(saved is None or saved.read(address, len(data)) == data,
                     what + "the list and the saved memory of this stop differ")
                return data

            lines = csv.reader(f, delimiter="\t")
            need(next(lines, None) == "bucket pos con con_bytes rec rec_bytes".split(), here + "unknown columns")
            for r in lines:
                need(r, here + "an empty line")
                if r[0] == "#bucket":
                    need(announced is None and (bucket < 0 or position == len(before[bucket])), here + "a bucket is too short")
                    bucket, position = bucket + 1, 0
                    need(len(r) == 6 and int(r[1]) == bucket and bucket in before, here + "unexpected bucket")
                    head, address = block(r[3], 16), memory.word(memory.word(BUCKETS) + 4 * bucket)
                    in_memory(address, head, here)
                    need(int(r[2], 16) == address and head == memory.read(address, 16) and int(r[4], 16) == word_at(head, 4)
                         and int(r[5]) == word_at(head, 8) == len(before[bucket]), here + "a bucket has moved")
                    if sorting == bucket:
                        need(int(event["sort_base"], 16) == word_at(head, 4)
                             and int(event["sort_count"]) == len(before[bucket]), here + "another list is sorted")
                elif r[0] == "#modules":
                    need(announced is None and len(r) == 2, here + "unexpected list of modules")
                    announced = int(r[1])
                elif r[0] == "#mod":
                    address = int(r[1], 16)
                    need(announced is not None and len(r) == 3 and address in memory.modules and address not in modules,
                         here + "another module")
                    name, first = here + "module %d: " % (len(modules) + 1), memory.modules[address]
                    module = settled(in_memory(address, block(r[2], 200), name), first, MODULE_FLAG, name)
                    need(module == first, name + "other data")
                    modules.add(address)
                else:
                    need(announced is None and len(r) == 6 and int(r[0]) == bucket and int(r[1]) == position,
                         here + "a row does not belong to its bucket")
                    order = after[bucket] if bucket in done or stop == "end" else before[bucket]
                    need(position < len(order) and int(r[2], 16) == order[position],
                         here + "bucket %d has another order" % bucket)
                    p = order[position]
                    in_memory(word_at(head, 4) + 4 * position, struct.pack("<I", p), here)
                    position += 1
                    name = here + "candidate %d: " % number[p]
                    known, record = computed[number[p]], in_memory(int(r[4], 16), block(r[5], 20), name)
                    # The first record changes only when the bucket has been sorted and merged.
                    section, kept = memory.sections[p], int(known["direct"])
                    if kept != number[p] and (stop == "end" or bucket in done and bucket != sorting):
                        section = section[:4] + struct.pack("<I", word_at(section, 4) | REPLACED) + section[8:60] + struct.pack(
                            "<I", address_of[kept])
                        replaced += stop == "end"
                    need(in_memory(p, block(r[3], 64), name) == section, name + "other data or another replacement")
                    # The second record has the hash, which becomes a sort key, between two words that change as well.
                    address, first = memory.records[p]
                    rest, own = settled(record, first, RECORD_FLAG, name), (4, 12)
                    need(int(r[4], 16) == address and without(rest, own) == without(first, own), name + "another second record")
                    if stop != "pre_hash" and len(order) > 1:           # a list of one is not sorted, and none was seen yet
                        key = "sort_hash" if stop == "end" or bucket == sorting or bucket in done else "initial_hash"
                        need(word_at(record, 8) == int(known[key], 16), name + "another hash or sort key")
        need(bucket + 1 == len(before) and position == len(before[bucket]) and len(modules) == announced
             and modules == memory.modules.keys(), here + "the list ends early")
    return len(rows), len(number), replaced


def check_replay(folder, tables, savings):
    """Computes the merging again and compares it with every stop and with the log.

    Returns ([(what was compared, None or what is wrong)], the numbers of compared things).
    """
    out, numbers = [], ()
    with open(folder / "snap_001_pre_hash.bin", "rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as data:
        what = "the merging can be computed again"
        try:
            memory = fold_export.Capture(folder, data)
            files, _ = fold_replay.results(fold_replay.parse(fold_export.export(memory)))
        except PROBLEMS as e:
            return [(what, str(e) or repr(e))], numbers
        out.append((what, None))
        for what, compare in (
                ("the lists at every stop are the computed ones", lambda: check_keys(folder, memory, files)),
                ("the log has the computed groups, row by row", lambda: (check_log(memory, files, tables, savings),))):
            try:
                numbers += compare()
                out.append((what, None))
            except PROBLEMS as e:
                out.append((what, str(e) or repr(e)))
    return out, numbers


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("capture", type=Path, help="a folder of fold_capture.py")
    p.add_argument("--log", type=Path, help="compare with this link log instead of the one in the folder")
    a = p.parse_args()
    if not (a.capture / "events.tsv").is_file():
        raise SystemExit("not a capture: %s has no events.tsv" % repo.show(a.capture))
    tables, savings, wrong = link_log.parse(a.log or a.capture / "link.log")
    results = [("the log is complete", "; ".join(wrong)), (ALL_READ, attempt(check_notes, a.capture)),
               (STOPS_FINE, attempt(check_stops, a.capture)), (MEMORY_FINE, attempt(check_memory, a.capture))]
    numbers = ()
    if not any(wrong for _, wrong in results):
        if (a.capture / "snap_001_pre_hash.bin").is_file():
            more, numbers = check_replay(a.capture, tables, savings)
            results += more
        else:
            results.append(("the merging can be computed again", "the memory of the first stop was not saved"))
    for what, wrong in results:
        print("PROBLEM  %s: %s" % (what, wrong) if wrong else "ok       " + what)
    if len(numbers) == 4:
        print("compared: %d stops, %d candidates, %d replacements, %d rows of the log" % numbers)
    return 1 if any(wrong for _, wrong in results) else 0


if __name__ == "__main__":
    repo.run(main)
