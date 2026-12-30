"""Direct checks of one executable against the original, for ML4 to ML9.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/verify/check_levels.py              checks the five archived builds, see docs/builds.md
    python -I -B -X utf8 tools/verify/check_levels.py <exe> [...]  reports the same checks for other files

Without arguments, each file must have the recorded SHA-256, and all 13 figures must equal the published ones in
expected/metrics.tsv; otherwise the exit code is 1.  That table must have these 13 figures for every archived build, measured
against the original, and no other row.
With arguments, the tool only reports what it finds.  Exit code 0 then means that the files could be read, not that a level is
reached.  The original must have its recorded SHA-256 as well.  If it has not, the tool stops.

All files are read as data and never run.  The checks need nothing but the file and the original:
    ML4  the bytes in front of the PE header with the Rich header, the fields of the PE header, the imports, the resources
    ML5  the entry point (one address; tools/ml5/measure.py measures all of them)
    ML6  the section table
    ML7  every byte outside the excluded build and signature bytes
    ML8  every byte outside the excluded signature bytes
    ML9  length and every byte
expected/exclusions.tsv lists the excluded bytes.  They are fixed offsets in the original file.
The fields of the PE header have to be equal, except for the time, the certificate, addresses, and sizes and places of sections.
The sizes, the places and the checksum must fit the file.  pair_all.py checks the function to which the entry point leads.
Results: ok, differs, or "one item only" when a check cannot settle its level.  A level also needs every earlier level.

The lines for ML4 to ML6 do not compare the code or the data, because a finished file does not say where its functions and
variables are.  A changed byte there only shows in the lines for ML7 to ML9.  tools/check_build.py compares all functions and all
data.  It needs the whole folder of the build.
"""
import collections
import hashlib
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent / "build")]
import manifest  # noqa: E402
import repo  # noqa: E402
from final_image import Image, headers, misfits  # noqa: E402
from pe import PE  # noqa: E402

FIELDS = ("Name", "VirtualSize", "VirtualAddress", "SizeOfRawData", "PointerToRawData", "PointerToRelocations",
          "PointerToLinenumbers", "NumberOfRelocations", "NumberOfLinenumbers", "Characteristics")
FIGURES = {("pe-prefix", "matching_bytes"), ("imports", "matched"), ("imports", "dll_count"), ("imports", "by_ordinal"),
           ("imports", "by_name"), ("resources", "matching_bytes"), ("entry", "rva_lower_by"),
           ("section-headers", "matching_fields"), ("section-headers", "virtual_size_smaller_by"),
           ("exclude-build-and-signature", "differing_bytes"), ("exclude-signature", "differing_bytes"),
           ("whole-file", "differing_bytes"), ("whole-file", "missing_tail_bytes")}
PROGRAMS = set(manifest.BUILDS)                         # roles in expected/samples.tsv
# Header fields that depend on the time, on addresses or on sizes
LOOSE = {"TimeDateStamp", "AddressOfEntryPoint", "CheckSum", "SizeOfCode", "SizeOfInitializedData", "SizeOfImage", "BaseOfData",
         "certificate directory, address", "certificate directory, size"}
LOOSE_IN_SECTIONS = ("VirtualSize", "VirtualAddress", "SizeOfRawData", "PointerToRawData")
# Offset, length and kind of the bytes that ML7 leaves out.  The table must have the same ranges, so that no edit can widen them.
RANGES = [(256, 4, "build"), (336, 3, "signature"), (401, 2, "signature"), (404, 2, "signature"), (2434580, 4, "build"),
          (2619452, 16, "build"), (3002368, 5432, "signature")]


def original():
    """The row of the original in expected/samples.tsv"""
    found = [r for r in manifest.rows("expected/samples.tsv") if r["role"] == "original"]
    if len(found) != 1:
        raise SystemExit("expected/samples.tsv has %d rows for the original, but it needs one" % len(found))
    return found[0]


def original_bytes():
    """The original, which must be the recorded file"""
    path, known = repo.need("original_exe"), original()
    data = path.read_bytes()
    if (str(len(data)), hashlib.sha256(data).hexdigest()) != (known["bytes"], known["sha256"]):
        raise SystemExit("%s is not the original of expected/samples.tsv" % repo.show(path))
    return data


def builds():
    """The rows of expected/samples.tsv for our programs.  Every program in a folder product/ must have one."""
    rows = manifest.rows("expected/samples.tsv")
    for r in rows:
        if r["role"] not in PROGRAMS | manifest.OTHERS:
            raise SystemExit("expected/samples.tsv, %s: unknown role %s" % (r["sample_id"], r["role"]))
    found = [r for r in rows if r["role"] in PROGRAMS]
    there = {p.relative_to(repo.ROOT).as_posix() for p in repo.ROOT.glob("*/product/PlantsVsZombies.exe")}
    for name in sorted(there - {r["file"] for r in found}):
        raise SystemExit("%s: expected/samples.tsv has no row for this program" % name)
    if not found:
        raise SystemExit("expected/samples.tsv has no build")
    return found


def archived_figures():
    """{sample: {(rule, metric): (value, denominator)}} of expected/metrics.tsv.  A row that no build needs stops the tool."""
    against, out = original()["sample_id"], {r["sample_id"]: {} for r in builds()}
    for line, r in enumerate(manifest.rows("expected/metrics.tsv"), 2):
        key, known = (r["rule_id"], r["metric"]), out.get(r["sample_id"])
        reason = ("no build has this sample_id" if known is None else "there is no such figure" if key not in FIGURES else
                  "the reference must be " + against if r["reference_id"] != against else
                  "the second row for this figure" if key in known else None)
        if reason:
            raise SystemExit("expected/metrics.tsv, line %d, %s %s %s: %s" % (line, r["sample_id"], *key, reason))
        known[key] = int(r["value"]), int(r["denominator"]) if r["denominator"] else None
    return out


def section_rows(pe):
    """The ten fields of every section header."""
    out = []
    for i in range(pe.nsec):
        o = pe.opt_off + pe.opt_size + 40 * i
        d = pe.data
        out.append([d[o:o + 8]] + [int.from_bytes(d[o + a:o + a + n], "little")
                                   for a, n in ((8, 4), (12, 4), (16, 4), (20, 4), (24, 4), (28, 4), (32, 2), (34, 2), (36, 4))])
    return out


def fixed_fields(path):
    """The other fields of the header.  Of the address of a directory, it only counts whether there is one."""
    return {name: bool(value) if name.endswith("directory, address") else value for name, value in headers(Image(path)).items()
            if name not in LOOSE and not (name.startswith("section ") and name.endswith(LOOSE_IN_SECTIONS))}


def import_list(pe):
    try:
        return collections.Counter((dll.lower(), name) for dll, name in pe.imports().values())
    except (struct.error, AttributeError, TypeError, UnicodeDecodeError) as e:
        raise SystemExit("the import table of the program is damaged: %s" % e) from None


def resource_list(path):
    """Every resource with its contents, without its address."""
    image = Image(path)
    return sorted((repr(key), image.data[image.offset(rva):image.offset(rva) + size]) for key, rva, size in image.resources())


def ranges():
    """The listed ranges as (start, length, kind, field)"""
    rows = [(int(r["file_offset"]), int(r["length"]), r["kind"], r["field"]) for r in manifest.rows("expected/exclusions.tsv")]
    if [row[:3] for row in rows] != RANGES:
        raise SystemExit("expected/exclusions.tsv does not have the ranges of ML7")
    return rows


def excluded(kinds):
    """The excluded offsets as a set."""
    return {i for start, length, kind, _ in ranges() if kind in kinds for i in range(start, start + length)}


def differing(a, b, skip):
    """(compared, different) in the common range, without the offsets in skip."""
    n = min(len(a), len(b))
    skipped = [i for i in skip if i < n]
    total = 0
    for at in range(0, n, 4096):                       # whole blocks first; most of them are quick to compare
        x, y = a[at:min(n, at + 4096)], b[at:min(n, at + 4096)]
        if x != y:
            total += sum(p != q for p, q in zip(x, y))
    return n - len(skipped), total - sum(a[i] != b[i] for i in skipped)


def check(path):
    """Returns the checks as (level, name, result, text) and the figures as {(rule, metric): (value, denominator)}."""
    ref_path = repo.need("original_exe")
    ref, own = PE(str(ref_path)), PE(str(path))
    rows, figures = [], {}

    def add(level, name, good, text, undecided=False):
        rows.append((level, name, "one item only" if good and undecided else "ok" if good else "differs", text))

    n = ref.e_lfanew
    same = sum(p == q for p, q in zip(ref.data[:n], own.data[:n]))
    figures["pe-prefix", "matching_bytes"] = same, n
    add("ML4", "bytes in front of the PE header", own.e_lfanew == n and same == n, "%d of %d bytes equal" % (same, n))

    x, y = fixed_fields(ref_path), fixed_fields(path)
    names = list(dict.fromkeys([*x, *y]))
    other, wrong = [k for k in names if x.get(k) != y.get(k)], misfits(Image(path))
    add("ML4", "fields of the PE header", not other and not wrong, "%d of %d fixed fields equal%s, %s" % (
        len(names) - len(other), len(names), " (not: %s)" % "; ".join(other[:4]) if other else "",
        "but the file does not fit: " + "; ".join(wrong[:4]) if wrong else "and the others fit the file"))

    a, b = import_list(ref), import_list(own)
    both = sum((a & b).values())
    ordinal = sum(k for (_, name), k in a.items() if name.startswith("#"))
    figures["imports", "matched"] = both, sum(a.values())
    figures["imports", "dll_count"] = len({dll for dll, _ in b}), None
    figures["imports", "by_ordinal"] = sum(k for (_, name), k in b.items() if name.startswith("#")), sum(a.values())
    figures["imports", "by_name"] = sum(k for (_, name), k in b.items() if not name.startswith("#")), sum(a.values())
    add("ML4", "imports", a == b, "%d of %d entries have a counterpart (%d by ordinal, %d DLLs in the original)" % (
        both, sum(a.values()), ordinal, len({dll for dll, _ in a})))

    x, y = resource_list(ref_path), resource_list(path)
    raw = [next((s for s in pe.sections if s.name == ".rsrc"), None) for pe in (ref, own)]
    if all(raw):
        p, q = (pe.data[s.raw_off:s.raw_off + s.raw_size] for pe, s in zip((ref, own), raw))
        same = sum(i == j for i, j in zip(p, q))
        figures["resources", "matching_bytes"] = same, len(p)
        text = "%d resources, %d of %d bytes of the section equal" % (len(y), same, len(p))
    else:
        text = "%d and %d resources" % (len(x), len(y))
    ends = [pe.data[s.raw_off:s.raw_off + s.raw_size][s.vsize:] for pe, s in zip((ref, own), raw) if s]
    if len(ends) == 2 and ends[0] != ends[1]:
        text += ", other bytes behind the last one"
    add("ML4", "resources", x == y and len(ends) == 2 and ends[0] == ends[1], text)

    delta = ref.entry_rva - own.entry_rva
    figures["entry", "rva_lower_by"] = delta, None
    add("ML5", "entry point", delta == 0, "0x%X, original 0x%X, %s" % (
        own.entry_rva, ref.entry_rva, "equal" if not delta else "%d bytes %s" % (abs(delta), "lower" if delta > 0 else "higher")),
        undecided=True)

    s, t = section_rows(ref), section_rows(own)
    bad = [(u[0].rstrip(b"\0").decode("latin1"), FIELDS[i], v[i] - u[i] if i else "") for u, v in zip(s, t)
           for i in range(10) if u[i] != v[i]]
    equal = 10 * min(len(s), len(t)) - len(bad)
    figures["section-headers", "matching_fields"] = equal, 10 * len(s)
    size = [r[1] for r in t if r[0].startswith(b".rdata")]
    if size:
        figures["section-headers", "virtual_size_smaller_by"] = [r[1] for r in s if r[0].startswith(b".rdata")][0] - size[0], None
    text = "%d sections, %d of %d fields equal" % (len(t), equal, 10 * len(s))
    add("ML6", "section table", len(s) == len(t) and not bad,
        text + "".join("; %s %s %s" % (n, f, "%+d" % d if d != "" else "") for n, f, d in bad[:4]))

    longer = len(ref.data) - len(own.data)
    tail = "" if not longer else "; the original is %d bytes %s" % (abs(longer), "longer" if longer > 0 else "shorter")
    for level, name, rule, kinds in (
            ("ML7", "all bytes except build and signature bytes", "exclude-build-and-signature", ("build", "signature")),
            ("ML8", "all bytes except signature bytes", "exclude-signature", ("signature",)),
            ("ML9", "all bytes", "whole-file", ())):
        skip = excluded(kinds)
        count, wrong = differing(ref.data, own.data, skip)
        figures[rule, "differing_bytes"] = wrong, count
        uncovered = [i for i in range(min(len(ref.data), len(own.data)), max(len(ref.data), len(own.data))) if i not in skip]
        add(level, name, not wrong and not uncovered,
            "%d of %d bytes differ%s" % (wrong, count, tail if uncovered or not kinds else ""))
    figures["whole-file", "missing_tail_bytes"] = max(longer, 0), None
    return rows, figures


def first_difference(path):
    """A line of text with the first byte that keeps the file from ML7, or else from ML8 or ML9, or None"""
    ref, own = repo.need("original_exe").read_bytes(), Path(path).read_bytes()
    for level, kinds in ("ML7", ("build", "signature")), ("ML8", ("signature",)), ("ML9", ()):
        skip = excluded(kinds)
        for at in range(0, min(len(ref), len(own)), 4096):
            if ref[at:at + 4096] != own[at:at + 4096]:
                for i, (p, q) in enumerate(zip(ref[at:at + 4096], own[at:at + 4096]), at):
                    if p != q and i not in skip:
                        text = Image(repo.need("original_exe")).place(i)
                        return "  First difference for %s: %s%s" % (level, text, " in the original" if "address" in text else "")
    return None


def published(path, figures, sample):
    """Compares one archived file and its figures with samples.tsv and metrics.tsv in expected/.  Returns the problems."""
    bad, want = [], archived_figures().get(sample, {})
    if [r["sha256"] for r in builds() if r["sample_id"] == sample] != [repo.sha256(path)]:
        bad.append("this is not the archived file: the SHA-256 is not the one of %s in expected/samples.tsv" % sample)
    for key in sorted(FIGURES):
        if key not in figures:
            bad.append("%s %s: not measured" % key)
        elif want.get(key) != figures[key]:
            bad.append("%s %s: %s, published %s" % (*key, figures[key], want.get(key, "nowhere")))
    return bad


def report(path, sample=None):
    """Prints the checks of one file.  Returns the problems with the published figures if the file is an archived one."""
    print("%s\n%d bytes, SHA-256 %s" % (repo.show(path), Path(path).stat().st_size, repo.sha256(path)))
    rows, figures = check(path)
    for level, name, result, text in rows:
        print("  %s  %-44s %-13s  %s" % (level, name, result, text))
    if sample is None:
        print(first_difference(path) or "  Every byte that both files have is equal.")
        return []
    bad = published(path, figures, sample)
    print("  %s: %d figures compared with expected/metrics.tsv, %d problems" % (sample, len(FIGURES), len(bad)))
    for line in bad:
        print("    " + line)
    return bad


def main():
    args = repo.arguments(__doc__, 0)
    if any(x.startswith("-") for x in args):
        sys.exit(__doc__)
    original_bytes()                                    # stops if this is another file
    if args:
        for name in args:
            report(Path(name).resolve())
        print("The lines for ML4 to ML6 do not compare the code or the data.  A changed byte there only shows in the lines for\n"
              "ML7 to ML9.  To compare all functions and all data, run tools/check_build.py with the whole folder of the build.\n"
              "Report only.  Exit code 0 does not mean that a level is reached.")
        return 0
    archived_figures()                                  # stops at a row that no build needs
    absent = [r["file"] for r in builds() if not (repo.ROOT / r["file"]).is_file()]
    if absent:
        sys.exit("missing: %s.\nWithout the archived builds, give the tool the program of your own build, see "
                 "docs/prerequisites.md" % ", ".join(absent))
    bad = [line for r in builds() for line in report(repo.ROOT / r["file"], r["sample_id"])]
    return 1 if bad else 0


if __name__ == "__main__":
    repo.run(main)
