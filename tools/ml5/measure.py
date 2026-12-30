"""Measures how many functions, references and bytes of a build stand at the same address as in the original."""
import argparse
import bisect
import hashlib
import struct
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import repo
from pe32 import PE, encode, need, table, u32


def read(path, expected):
    data = path.read_bytes()
    need(hashlib.sha256(data).hexdigest() == expected, "unexpected bytes in " + repo.show(path))
    return data


def lis(values):
    """Return indices for one longest strictly increasing subsequence."""
    tails, indices, previous = [], [], []
    for i, x in enumerate(values):
        k = bisect.bisect_left(tails, x)
        previous.append(indices[k-1] if k else -1)
        if k == len(tails):
            tails.append(x)
            indices.append(i)
        else:
            tails[k] = x
            indices[k] = i
    path = []
    j = indices[-1] if indices else -1
    while j >= 0:
        path.append(j)
        j = previous[j]
    return set(path)


def entry_stats(stats, records, suffix, label, detailed):
    matches = [(int(r["ours"], 16), int(r["orig"+suffix], 16)) for r in records
               if r["group"] != "funclet" and r["st"+suffix] == "M"]
    keep = lis(y for x, y in matches)
    shifts = Counter(x-y for x, y in matches)
    for metric, count in (("same", shifts[0]), ("lis", len(keep)), ("moves", len(matches)-len(keep))):
        stats.append((label+"_"+metric, count, len(matches)))
    if detailed:
        stats.extend([("nonzero_shifts", len(set(shifts)-{0}), "-"),
                      ("shift_plus16", shifts[16], len(matches)), ("shift_minus128", shifts[-128], len(matches))])
    return [(f"{x:X}", f"{y:X}", x-y, int(i in keep)) for i, (x, y) in enumerate(matches)]


def group_places():
    """The addresses of the original where one function of a group of identical ones was kept."""
    raw = read(repo.ROOT / "research" / "r464-ml7" / "kept.tsv", KEPT)
    places = {int(r["group"]): int(r["original"], 16) for r in table(raw)}
    need(len(places) == len(set(places.values())) == 273, "unexpected groups of identical functions")
    return set(places.values())


def outside_stats(records, suffix, groups):
    """Entries that do not stand for a group of identical functions.

    Which function of a group the linker keeps can change with every small edit of the sources, see docs/folding.md.
    So these figures show better than the others how much of the order is right.
    """
    matches = [(int(r["ours"], 16), int(r["orig"+suffix], 16)) for r in records
               if r["group"] != "funclet" and r["st"+suffix] == "M"]
    rest = sorted((x, y) for x, y in matches if y not in groups)
    return [("outside_groups_same", sum(x == y for x, y in rest), len(rest)),
            ("outside_groups_moves", len(rest)-len(lis(y for x, y in rest)), len(rest))]


def section_stats(stats, p, o):
    common = equal = 0
    for name in (".text", ".rdata", ".data"):
        s, t = p.sections[name], o.sections[name]
        start = max(s.rva, t.rva)
        end = min(s.rva+min(s.vs, s.size), t.rva+min(t.vs, t.size))
        n = max(0, end-start)
        a, b = s.raw+start-s.rva, t.raw+start-t.rva
        count = sum(x == y for x, y in zip(p.b[a:a+n], o.b[b:b+n], strict=True))
        stats.append((name, count, n))
        common += n
        equal += count
    stats.append(("same_bytes", equal, common))


def text_limits(image):
    s = image.sections[".text"]
    return image.base+s.rva, image.base+s.rva+min(s.vs, s.size)


def reference_stats(stats, p, b, o, records, suffix, complete):
    # Keep every boundary, even when its row has no partner.
    low, high = text_limits(p)
    lo, hi = text_limits(o)
    by_start = {int(r["ours"], 16): r for r in records}
    starts = sorted(by_start)
    targets = sorted(int(r["orig"+suffix], 16) for r in records if r["st"+suffix] == "M")
    refs, gaps, used = [], [], set()
    sites = sorted(x for x in b.relocs() if low <= x < high)
    need(sites and len(sites) == len(set(sites)), "missing or duplicate code relocations")
    for x in sites:
        need(x+4 <= high and p.read32(x) == b.read32(x), "reference mismatch")
        i = bisect.bisect_right(starts, x)-1
        if i < 0 or (i+1 < len(starts) and x+4 > starts[i+1]):
            gaps.append((f"{x:X}", "no single owner"))
            continue
        a = starts[i]
        r = by_start[a]
        if r["st"+suffix] != "M":
            gaps.append((f"{x:X}", "owner not matched"))
            continue
        target = int(r["orig"+suffix], 16)
        y = target+x-a
        j = bisect.bisect_right(targets, target)
        if not complete and x+4-a > min(int(r[k+suffix]) for k in ("size_n", "size_o")):
            gaps.append((f"{x:X}", "outside matched lengths"))
            continue
        need(lo <= y and y+4 <= hi and (j == len(targets) or y+4 <= targets[j]), "split target")
        need(y not in used, "duplicate operand target")
        used.add(y)
        v, w = p.read32(x), o.read32(y)
        refs.append((f"{x:X}", f"{y:X}", f"{v:X}", f"{w:X}", int(x == y), int(v == w)))
    need(not complete or not gaps, "unmapped operand in full pairing")
    stats.extend([("same_site", sum(r[-2] for r in refs), len(refs)),
                  ("same_value", sum(r[-1] for r in refs), len(refs)),
                  ("same_reference", sum(r[-1]*r[-2] for r in refs), len(refs))])
    return refs, gaps


def metrics(p, b, o, records, extended, complete, groups=None):
    need(p.base == b.base == o.base and text_limits(p) == text_limits(b), "image base or code range mismatch")
    stats = [("entry_delta_bytes", u32(p.b, p.opt+16)-u32(o.b, o.opt+16), "-")]
    entries = entry_stats(stats, records, "", "426", not extended)
    if extended:
        entries = entry_stats(stats, records, "_439", "439", True)
    if groups:
        stats.extend(outside_stats(records, "_439" if extended else "", groups))
    section_stats(stats, p, o)
    refs, gaps = reference_stats(stats, p, b, o, records, "_439" if extended else "", complete)
    files = {"entries.tsv": encode("product_va original_va delta one_lis", entries),
             "references.tsv": encode("product_va original_va product_value original_value same_site same_value", refs)}
    if gaps:
        files["gaps.tsv"] = encode("product_va reason", gaps)
    return stats, files, (len(refs), len(refs)+len(gaps))


def alignment():
    p, b, o = (PE(repo.archived(key).read_bytes()) for key in ("product_exe", "base_exe", "original_exe"))
    raw = repo.archived("pairs").read_bytes()
    records = sorted(table(raw), key=lambda r: int(r["ours"], 16))
    pairs = {int(r["ours"], 16): int(r["orig_439"], 16) for r in records}
    need(len(records) == len(pairs) == len(set(pairs.values())) > 11000, "pair coverage")
    summary, files, _ = metrics(p, b, o, records, True, True)
    return summary, files


def measure():
    stats, files = alignment()
    files["summary.tsv"] = encode("metric value sample", stats)
    return files


def fingerprint(raw):
    return hashlib.sha256(raw).hexdigest()


KEPT = "5db1c139af4276c77ad4640c36425d4d06f9b445b4907b2afa81059bc092903a"


def input_index(path):
    rows = list(table(path.read_bytes()))
    index = {r["input"]: r["sha256"] for r in rows}
    need(len(rows) == len(index) and all(len(v) == 64 and set(v) <= set("0123456789abcdef") for v in index.values()),
         "invalid inputs.tsv")
    return index


def select_run(folder, expected):
    if folder is not None:
        need((folder / "inputs.tsv").is_file(), "%s is no output of tools/verify/pair_all.py --build DIR" % repo.show(folder))
        index = input_index(folder / "inputs.tsv")
        need(expected.items() <= index.items(), "pairing belongs to different inputs")
        return folder, index
    matches = []
    for path in sorted(repo.path("work").glob("pair-build*/inputs.tsv")):
        index = input_index(path)
        if expected.items() <= index.items():
            matches.append((path.parent, index))
    need(matches, "no matching pairing, run tools/verify/pair_all.py --build DIR first")
    first, index = matches[0]
    for other, candidate in matches[1:]:
        need(candidate == index, "several different runs match, specify --pairs DIR")
        for name in ("fpair_extended.tsv", "incomplete.txt", "counts.tsv"):
            a, b = first / name, other / name
            need(a.exists() == b.exists() and (not a.exists() or repo.sha256(a) == repo.sha256(b)),
                 "runs disagree, specify --pairs DIR")
    return first, index


def check_pass(records, suffix, label, p, o):
    counts = Counter(r["st"+suffix] for r in records)
    need(records and set(counts) <= {"M", "D", "-"}, "empty or invalid pairing")
    low, high = text_limits(p)
    lo, hi = text_limits(o)
    seen, targets = set(), set()
    same = entries = 0
    for r in records:
        x = int(r["ours"], 16)
        need(low <= x < high and x not in seen, "invalid or repeated build address")
        seen.add(x)
        if r["st"+suffix] != "M":
            continue
        y = int(r["orig"+suffix], 16)
        need(lo <= y < hi and y not in targets, "invalid or repeated matched target")
        targets.add(y)
        need(min(int(r[k+suffix]) for k in ("size_n", "size_o")) > 0, "empty match")
        if r["group"] != "funclet":
            entries += 1
            same += x == y
    return label, len(records), counts["M"], counts["D"], counts["-"], entries, same


def same_start(records, p, o):
    """Do both programs start at the same function?  Without this, pair_all.py does not call a pairing complete."""
    x, y = (image.base + u32(image.b, image.opt+16) for image in (p, o))
    return any(int(r["ours"], 16) == x and r["st_439"] == "M" and int(r["orig_439"], 16) == y for r in records)


def pair_tables(folder, index, p, o):
    read(folder / "fcmp.tsv", index["annotations"])
    raw = read(folder / "fpair.tsv", index["first_pass"])
    records = list(table(raw))
    totals = [check_pass(records, "", "first", p, o)]
    extra = folder / "fpair_extended.tsv"
    extended = extra.is_file()
    if "counts" in index:
        need(extended == ("extended_pass" in index), "extended output missing or unexpected")
    if extended:
        data = extra.read_bytes()
        if "extended_pass" in index:
            need(fingerprint(data) == index["extended_pass"], "extended table digest mismatch")
        else:
            print("Older pairing without an extended digest. Rerun pair_all.py for a digest check.", file=sys.stderr)
            index["extended_pass"] = fingerprint(data)
        more = list(table(data))
        need(len(more) == len(records), "different populations")
        for line, (r, s) in enumerate(zip(records, more, strict=True), 2):
            need(int(s["source_line"]) == line and all(s[k] == v for k, v in r.items()), "first pass differs")
            if r["st"] == "M":
                need(s["st_439"] == "M" and r["orig"] == s["orig_439"], "extension changed a match")
        totals.append(check_pass(more, "_439", "extended", p, o))
        records = more
    counts = encode("pass rows M D unpaired matched_entries same_address", totals)
    need(counts == (folder / "counts.tsv").read_bytes(), "pairing counts mismatch")
    need(index.get("counts", fingerprint(counts)) == fingerprint(counts), "counts digest mismatch")
    index["counts"] = fingerprint(counts)
    complete = extended and totals[-1][1] == totals[-1][2] and same_start(records, p, o)
    note = folder / "incomplete.txt"
    need(note.is_file() != complete, "inconsistent pairing completion flag")
    reason = "" if complete else note.read_text(encoding="utf-8").strip()
    need(complete or reason, "empty incomplete.txt")
    return sorted(records, key=lambda r: int(r["ours"], 16)), extended, totals, counts, reason


def measure_build(build, pairs=None):
    name = "PlantsVsZombies"
    paths = {"baseline": build / (name+".exe"), "product": build / "final" / (name+".exe"),
             "original": repo.need("original_exe"), "map": build / (name+".map")}
    raw = {k: path.read_bytes() for k, path in paths.items()}
    folder, index = select_run(pairs, {k: fingerprint(v) for k, v in raw.items()})
    print("Pairing:", repo.show(folder))
    p, b, o = (PE(raw[k]) for k in ("product", "baseline", "original"))
    records, extended, totals, counts, reason = pair_tables(folder, index, p, o)
    groups = group_places()
    stats, files, coverage = metrics(p, b, o, records, extended, not reason, groups)
    last, n, m, d, missing, entries, same = totals[-1]
    stats.extend([("matched_rows", m, n), ("different_rows", d, n), ("unpaired_rows", missing, n),
                  ("mapped_operands", *coverage), ("omitted_operands", coverage[1]-coverage[0], coverage[1])])
    archive = repo.archived("ml5_figures").read_bytes()
    baseline = {r["metric"]: (r["value"], r["sample"]) for r in table(archive)}
    regular = outside_stats(table(repo.archived("pairs").read_bytes()), "_439", groups)
    baseline.update((key, (value, sample)) for key, value, sample in regular)
    report = []
    for key, value, sample in stats:
        old = baseline.get(key, ("-", "-"))
        label = key.replace("426_", "first_").replace("439_", "extended_")
        report.append((label, value, sample, *old))
    files["comparison.tsv"] = encode("metric build sample archive archive_sample", report)
    files["inputs.tsv"] = encode("input sha256", sorted(index.items()))
    files["counts.tsv"] = counts
    print("Using", last, "pass for entries and references. Coverage:", m, "of", n, "rows.")
    if reason:                                          # a title for each reason, and below it the places
        print("Partial pairing:", "; ".join(x for x in reason.split("\n") if not x.startswith(" ")))
        print("For the places, see", repo.show(folder / "incomplete.txt"))
        files["incomplete.txt"] = (reason+"\n").encode("utf-8")
    return files, 2 if reason else 0


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--write", action="store_true", help="export evidence into a fresh work directory")
    p.add_argument("--build", type=Path, help="measure a paired build instead of the archived one")
    p.add_argument("--pairs", type=Path, help="pair_all.py output folder for --build")
    args = p.parse_args()
    status = 0
    if args.build is not None:
        files, status = measure_build(args.build, args.pairs)
        summary = files["comparison.tsv"]
    else:
        if args.pairs is not None:
            p.error("--pairs requires --build")
        files = measure()
        summary = files["summary.tsv"]
        need(summary == repo.archived("ml5_figures").read_bytes(), "baseline result differs")
    sys.stdout.write(summary.decode("utf-8"))
    if args.write:
        dest = repo.new_work_dir("ml5")
        for name, data in files.items():
            with (dest / name).open("xb") as f:
                need(f.write(data) == len(data), "short write")
        print("Saved in", repo.show(dest))
    return status


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError, IndexError, struct.error) as error:
        raise SystemExit(repo.reason(error)) from error
