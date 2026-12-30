"""Completes a product that reaches ML7 with the release bytes of the original.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/build/release_bytes.py [PRODUCT] [--write]

PRODUCT is your own build, for example work/ml7/final/PlantsVsZombies.exe.  Without it, the tool takes the archived ML7 build.
In the folder ML9, build.cmd starts this step after the build.

No build of ours can repeat some bytes of the original: its time stamps, the GUID of its debug data and its signature.
expected/exclusions.tsv lists them.  The tool first checks ML7 as check_levels.py does: every other byte of the product must
already be equal to the original, and the product's own time stamps and checksum must fit the file.  It stops if something
differs.  Then it takes the listed bytes from the original, and nothing else, and compares the whole file with the original.

So the result tells you nothing that ML7 does not tell you.  It only shows that the program needs no other byte of the original.
The level of the build itself stays ML7.  The signature is copied as data, and the tool does not check whether it is valid.

With --write, the completed file, completed.exe, and sources.tsv go to a new folder work/release-bytes/.  sources.tsv says for
every range of the file whether it comes from the product or from the original.  All files are read as data and never run.
"""
import argparse
import csv
import hashlib
import io
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "verify")]
import repo  # noqa: E402
from check_levels import check, differing, original_bytes, ranges  # noqa: E402

NAME = "completed.exe"


def complete(own, ref):
    """The product with the listed bytes of the original, and (start, length, kind, field, unequal bytes) for each range"""
    rows = ranges()
    end = rows[-1][0]                                   # the certificate stands behind the end of a product
    if len(own) != end:
        raise SystemExit("ML7 is not reached: the product has %s bytes, and the original has %s bytes in front of its certificate"
                         % (format(len(own), ","), format(end, ",")))
    skip = {i for start, length, _, _ in rows for i in range(start, start + length)}
    compared, wrong = differing(ref, own, skip)
    if wrong:
        raise SystemExit("ML7 is not reached: %s of %s bytes outside of the listed ones differ"
                         % (format(wrong, ","), format(compared, ",")))
    out, used = bytearray(own), []
    for start, length, kind, field in rows:
        new, old = ref[start:start + length], own[start:start + length]
        out[start:start + length] = new
        used.append((start, length, kind, field, length - sum(p == q for p, q in zip(new, old))))
    return bytes(out), used


def sources(size, used):
    """Every range of the completed file with its source"""
    lines, at = ["file_offset\tlength\tsource\tfield"], 0
    for start, length, kind, field, _ in used:
        if start > at:
            lines.append("%d\t%d\tproduct\t" % (at, start - at))
        lines.append("%d\t%d\toriginal\t%s: %s" % (start, length, kind, field))
        at = start + length
    if at < size:
        lines.append("%d\t%d\tproduct\t" % (at, size - at))
    return "\n".join(lines) + "\n"


def assembled(text, own, ref):
    """The file that a table of sources describes"""
    out = b""
    for row in csv.DictReader(io.StringIO(text), delimiter="\t"):
        start, length = int(row["file_offset"]), int(row["length"])
        part = {"product": own, "original": ref}[row["source"]][start:start + length]
        if start != len(out) or not part or len(part) != length:
            raise SystemExit("the table of sources is wrong at %d" % start)
        out += part
    return out


def completed(product, write):
    """Checks and completes a product, and prints the result.  Returns the path of the completed file if it is to be written."""
    own, ref, path = product.read_bytes(), original_bytes(), None
    out, used = complete(own, ref)
    failed = ["%s  %s: %s" % (level, name, text) for level, name, result, text in check(product)[0]
              if level <= "ML7" and result == "differs"]
    if failed:
        raise SystemExit("ML7 is not reached, although the bytes outside of the listed ones are equal:\n  " + "\n  ".join(failed))
    print("product   %s\noriginal  %s\n" % (repo.show(product), repo.show(repo.need("original_exe"))))
    print("%10s %7s  %-10s %s" % ("offset", "bytes", "not equal", "taken from the original"))
    for start, length, kind, field, unequal in used:
        print("%10d %7d  %-10d %s: %s" % (start, length, unequal, kind, field))
    copied = sum(row[1] for row in used)
    print("\n%s bytes come from the product, %s from the original.  %s of these were not equal already."
          % (format(len(out) - copied, ","), format(copied, ","), format(sum(row[4] for row in used), ",")))
    if out != ref:
        raise SystemExit("the completed file is not equal to the original")
    if write:
        folder = repo.new_work_dir("release-bytes")
        path = folder / NAME
        path.write_bytes(out)
        text = sources(len(out), used)
        (folder / "sources.tsv").write_text(text, encoding="utf-8", newline="\n")
        if path.read_bytes() != ref:
            raise SystemExit("the file on the disk is not equal to the original")
        if (folder / "sources.tsv").read_text(encoding="utf-8") != text or assembled(text, own, ref) != ref:
            raise SystemExit("the table of sources does not describe the file")
        print("saved as %s" % repo.show(path))
    print("%s bytes, SHA-256 %s" % (format(len(out), ","), hashlib.sha256(out).hexdigest()))
    print("ok: every byte is equal to the original.  The direct build itself stays at ML7.")
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("product", nargs="?", type=Path, help="the finished program of a build (default: the archived ML7 build)")
    parser.add_argument("--write", action="store_true", help="save the completed file in work/release-bytes/")
    options = parser.parse_args()
    if not options.product and "trial_exe" not in repo.CONFIG:
        parser.error("name the program of your build")
    completed(options.product.resolve() if options.product else repo.need("trial_exe"), options.write)


if __name__ == "__main__":
    repo.run(main)
