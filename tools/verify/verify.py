"""Compares a build with the original (ML3 and ML4), then runs the direct checks (ML4 to ML9).

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/verify/verify.py                     the archived regular build
    python -I -B -X utf8 tools/verify/verify.py --build work/build  a build made with tools/build/build.py
options:
    --name NAME    name of the output folder under work/ (default: verify)

For a build of your own, start with tools/check_build.py.  It runs this tool and two others, and all three are needed: this one
does not notice when a function without an address comment leads somewhere else than in the original.

Nothing is compiled, and no game file is run.  The first run also prepares the databases of the original
(original_db.py).  The new output folder holds every table and log; results.tsv has one line per check.

What is compared.  The linker writes two images from the same objects: the baseline image, which keeps its
relocation table, and the product.  Relocations tell which bytes are addresses, so the function comparison reads
the baseline image.  The first check shows that both images have the same code and data, and that the sizes of the sections
are the ones in the map of the link.  Without this, the other checks would say nothing about the product, so they do not run.

Every check has one of these results.  "ok": something was compared, and all of it agrees.  "differs": a part does not
agree.  "fewer": what was compared agrees, but one of the counts is lower than in the archived build, so a part stays open.
"incomplete": the tools find the functions through the source, and the source is no longer the one of this build.  Even a new
comment can lead them to another function, so the figures of such a check say nothing.  "unknown": the build has no record.
The figures are also compared with those of the archived build in expected/.  For the archived build they must be equal.
For your own build, the list of differences shows what your change did.  Exit code 0 means that every check of ML3 and ML4
is ok and, for the archived build, that every figure is the expected one.
"""
import argparse
import collections
import csv
import itertools
import re
import shutil
import subprocess
import sys
import time
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent / "build")]
import build  # noqa: E402
import check_levels  # noqa: E402
import final_image  # noqa: E402
import manifest  # noqa: E402
import original_db  # noqa: E402
import repo  # noqa: E402
import srcdb  # noqa: E402

NAME = "PlantsVsZombies"
INITIALIZER = "64FF40"          # address of one static initializer of the original; it locates the table
# The checks that find the functions through the source
THROUGH_SOURCE = {"annotated functions", "all functions", "literals used by paired functions", "static initializers",
                  "initialized data", "exception tables of paired functions"}


def table(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def numbers(text):
    """All "<name> <number>" pairs of a summary line."""
    return {k.strip(): int(v) for k, v in re.findall(r"([A-Za-z][A-Za-z0-9 ()/-]*?):? ([+-]?\d+)(?=[,;:\s]|$)", text)}


def sources_of(names, map_file, where):
    """{name of a listing: its source} for the listings of one build.

    The linker writes a listing for every object that it uses: for all objects on the link line, and from the framework library
    for the members that something needs.  Those that the map names have to be there.  It may leave one out, because it shows
    many functions without their object (CIL library), so the listing of another member is right as well."""
    named = {x.lower() for x in re.findall(r"([^\s:]+)\.obj[ \t\r]*$", Path(map_file).read_text("latin-1"), re.M | re.I)}
    known, needed = {}, set()
    for target, _, source in build.load_units():
        name = build.object_name(source)
        known[name + ".cod"] = source
        if target == "image" or name.lower() in named:
            needed.add(name + ".cod")
    missing, other = needed - names, names - known.keys()
    if missing or other:
        sys.exit("%s: %d assembly listings are missing and %d are not in units.tsv: %s" % (
            where, len(missing), len(other), ", ".join(sorted(missing | other)[:6])))
    return {name: known[name] for name in sorted(names)}


def some(names):
    """The first three names, and how many there are in total"""
    return ", ".join(names[:3]) + (", ... (%d files)" % len(names) if len(names) > 3 else "")


class Run:
    def __init__(self, name, build_folder):
        """Checks the inputs first, then makes the output folder work/<name>."""
        self.archived = not build_folder
        self.archive = {(r["check"], r["figure"]): int(r["value"]) for r in manifest.rows("expected/verification.tsv")
                        if r["baseline"] == repo.baseline()}
        self.original = repo.need("original_exe")
        check_levels.original_bytes()     # stops if this is another file
        self.rows = []                    # (level, check, result, text)
        self.figures = []                 # (check, figure, value)
        self.edited = []                  # the files of the source that the tools read and that are not as in this build
        if build_folder:
            b = Path(build_folder).resolve()
            self.product = b / "final" / (NAME + ".exe")
            base, map_file, listings = b / (NAME + ".exe"), b / (NAME + ".map"), b / "cod"
        else:
            self.product = repo.need("product_exe")
            base, map_file, listings = repo.need("base_exe"), repo.need("base_map"), repo.need("base_listings")
        for p in (self.product, base, map_file, listings):
            if not p.exists():
                sys.exit("missing: %s" % p)
        for p in (repo.path("src"), repo.path("work")):
            # The compiler does not keep all characters in its listings.  The archived ones get the path of this folder here.
            if repo.unfit(p) if build_folder else not repo.in_code_page(p):
                sys.exit("the path %s has characters that these listings cannot hold.  See docs/environment.md." % p)
        if build_folder:
            changed = build.changed_outputs(b)
            if changed:
                sys.exit(build.NOT_THE_BUILD % (len(changed), changed[0]))
            self.same_source(listings, map_file)
        self.out = repo.new_work_dir(name)
        print("output folder: %s" % repo.show(self.out), flush=True)
        self.source_of_base = base
        self.exe, self.map = self.out / (NAME + ".exe"), self.out / (NAME + ".map")
        shutil.copyfile(base, self.exe)
        shutil.copyfile(map_file, self.map)
        self.unpack(listings)
        if build_folder:
            known = changed is not None
            self.add("-", "recorded files of the build", True, {}, known=known, text="unchanged since the build" if known else
                     "%s is missing, so nothing shows whether the files belong together" % build.OUTPUTS)
            self.source(b)

    def source(self, folder):
        """Is the source still the one of the build?  Files that the tools do not read only give a note."""
        changed = build.changed_sources(folder)
        if changed is None:
            self.add("-", "source of the build", True, {}, known=False,
                     text="%s is missing, so nothing shows whether the source is still the same" % build.SOURCES)
            return
        self.edited = [x for x in changed if srcdb.reads(x.rpartition(" (")[0])]
        other = [x for x in changed if x not in self.edited]
        self.add("-", "source of the build", True, {}, text="the files that the tools read are unchanged" if not self.edited else
                 "not as in the build: " + some(self.edited))
        if other:
            print("       note: other files of the source, which the checks do not read, are not as in the build: " + some(other),
                  flush=True)

    def same_source(self, listings, map_file):
        """The comparison finds the functions of a listing in the configured source.  It must be the one of the build."""
        for name, source in sources_of({p.name for p in listings.iterdir()}, map_file, listings).items():
            want, listing = str(repo.path("src") / source), listings / name
            with open(listing, encoding="mbcs", errors="replace") as f:
                title = [x.split("\t")[2].strip() for x in itertools.islice(f, 12) if x.startswith("\tTITLE\t")]
            if [x.lower() for x in title] != [want.lower()]:
                sys.exit("%s was compiled from %s,\nbut the configured source is %s.\n"
                         "Set REPO_CONFIG to the configuration that the build used.  See docs/build.md."
                         % (repo.show(listing), ", ".join(title) or "an unknown file", want))

    def unpack(self, listings):
        """Copies the assembly listings.  The archive has placeholders for the folders of the source and the compiler."""
        target = self.out / "cod"
        target.mkdir()
        if listings.is_dir():
            for p in listings.iterdir():
                shutil.copyfile(p, target / p.name)
        else:
            names = {b"<SRC>": str(repo.path("src")).encode("mbcs"), b"<VC8>": str(repo.path("vc8")).encode("mbcs")}
            with zipfile.ZipFile(listings) as z:
                for item in z.namelist():
                    data = z.read(item)
                    for old, new in names.items():
                        data = data.replace(old, new)
                    (target / Path(item).name).write_bytes(data)
        sources_of({p.name for p in target.iterdir()}, self.map, listings)

    def tool(self, name, *args, log=None):
        """Runs one tool of this folder and returns its output.  Any failure ends the run."""
        cmd = [sys.executable, "-I", "-B", "-X", "utf8", str(HERE / name)] + [str(a) for a in args]
        p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        text = p.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
        (self.out / (log or Path(name).stem + ".log")).write_text(text, encoding="utf-8", newline="\n")
        if p.returncode:
            sys.exit("%s failed (exit code %d):\n%s" % (name, p.returncode, "\n".join(text.splitlines()[-12:])))
        return text

    def add(self, level, name, good, figures, compared=(), text=None, known=True):
        """One line of the result.  compared: the figures that count what was compared.  known: there is a record to check."""
        less = [k for k in compared if figures[k] < self.archive.get((name, k), 0)]
        nothing = bool(compared) and not any(figures[k] for k in compared)
        result = "differs" if not good or nothing else "fewer" if less else "ok"
        text = text or ", ".join("%s %d" % x for x in figures.items())
        if result == "fewer":
            text += "; fewer than in the archived build: " + ", ".join(less)
        if not known:
            result = "unknown"
        elif self.edited and name in THROUGH_SOURCE | {"source of the build"}:
            text += "; it would be: " + result if name in THROUGH_SOURCE else ""
            result = "incomplete"
        self.rows.append((level, name, result, text))
        self.figures += [(name, k, v) for k, v in figures.items()]
        print("  %-3s  %-42s %-8s %s" % self.rows[-1], flush=True)

    # ---------------------------------------------------------------------------------------------- the checks
    def images(self):
        good = final_image.same_code_and_data(self.source_of_base, self.product)
        ends = collections.Counter()                    # the map ends a section where its last part ends
        for line in self.map.read_text("latin-1").splitlines():
            m = re.match(r" ([0-9a-f]{4}):([0-9a-f]{8}) ([0-9a-f]{8})H \S+ +(CODE|DATA)$", line)
            if m:
                n, at, size = (int(x, 16) for x in m.group(1, 2, 3))
                ends[n] = max(ends[n], at + size)
        sections = final_image.Image(self.source_of_base).sections
        other = [x for n, x in enumerate(sections, 1) if x != ".reloc" and sections[x][1] != ends[n]]
        self.add("-", "baseline image and product", good and not other, {}, text="different code, data or header" if not good else
                 "the map has other sizes for " + ", ".join(other) if other else "same code, data and entry point")
        return good and not other

    def annotated(self, db):
        """Every function of the game source has the address of its original in a comment."""
        self.tool("fcmp.py", "prep", "--dir", self.out, log="fcmp_prep.log")
        self.tool("fcmp.py", "run", "--dir", self.out, "--brief")
        rows = table(self.out / "fcmp.tsv")
        count = collections.Counter(r["st"] for r in rows)
        # An annotated function without a body of its own must not have one in the original either.
        starts = {int(x.split()[0], 16) for x in open(db / "funcmap.txt", encoding="utf-8") if re.match(r"^[0-9A-Fa-f]{8} ", x)}
        lost = [r["name"] for r in rows if r["st"] == "X" and int(r["orig"], 16) in starts]
        self.add("ML3", "annotated functions", not lost and count["M"] + count["X"] == len(rows),
                 {"functions": len(rows), "identical": count["M"], "unconfirmed reference": count["m"],
                  "other reference": count["O"], "different": count["D"], "inlined in both": count["X"] - len(lost),
                  "missing": len(lost)},
                 compared=("identical", "unconfirmed reference", "other reference", "different"))

    def paired(self, db):
        """Every function of the image, with or without a comment."""
        with open(self.out / "raw.dis", "wb") as f:
            subprocess.run([str(repo.need("llvm_bin") / "llvm-objdump.exe"), "-d", "--x86-asm-syntax=intel", "--print-imm-hex",
                            "--section=.text", str(self.exe)], stdout=f, check=True)
        self.tool("fpair.py", self.exe, self.map, self.out / "raw.dis", self.original, db / "original.dis", db / "funcmap.txt",
                  self.out / "fcmp.tsv", self.out / "fpair.tsv", self.out / "fpair_summary.txt")
        count = collections.Counter(r["st"] for r in table(self.out / "fpair.tsv"))
        self.add("ML3", "all functions", count["D"] == 0,
                 {"functions": sum(count.values()), "identical": count["M"], "different": count["D"],
                  "not paired here": count["-"]},
                 compared=("identical", "different"))

    def literals(self, db):
        self.tool("litcmp.py", self.out / "fpair.tsv", self.exe, self.out / "raw.dis", self.original, db / "original.dis",
                  "--all", "--out", self.out / "litcmp.txt")
        with open(self.out / "litcmp.txt", encoding="utf-8") as f:
            n = numbers(f.readline().replace("checked: ", ""))
        stopped = n["walked up to the first differing mnemonic"]    # functions whose instructions differ, so the comparison ends
        self.add("ML3", "literals used by paired functions", not (n["DIFFERENT"] or stopped or n["incomplete"]),
                 {"strings": n["strings"], "constants": n["constants"], "tables": n["tables"], "different": n["DIFFERENT"],
                  "stopped at another instruction": stopped, "incomplete": n["incomplete"]},
                 compared=("strings", "constants", "tables"))

    def initializers(self):
        self.tool("dyninit_cmp.py", self.out, INITIALIZER, self.out / "dyninit.tsv", self.out / "dyninit.txt")
        count = collections.Counter(r["st"] for r in table(self.out / "dyninit.tsv"))
        total = sum(count.values())
        self.add("ML3", "static initializers", count["M"] + count["m"] == total,
                 {"functions": total, "identical": count["M"], "unconfirmed reference": count["m"],
                  "different or unpaired": total - count["M"] - count["m"]}, compared=("functions",))

    def data(self):
        runs = self.out / "datashift.txt"
        runs.write_text(self.tool("datashift.py", self.out, "--sect", ".data"), encoding="utf-8", newline="\n")
        self.tool("datacmp.py", self.exe, self.original, runs, "--map", self.map, "--pairs", self.out / "fpair.tsv",
                  "--out", self.out / "datacmp.txt")
        with open(self.out / "datacmp.txt", encoding="utf-8") as f:
            n = numbers(f.readline().replace("(not compared)", ""))
        self.add("ML4", "initialized data", n["DIFFERENT"] == 0,
                 {"words": n["words compared"], "pointers to text": n["pointers to text"], "plain values": n["plain values"],
                  "other pointers, not compared": n["other pointers"],
                  "unaligned pointers to code": n["unaligned pointers to code"], "different": n["DIFFERENT"]},
                 compared=("pointers to text", "plain values"))

    def exception_tables(self, db):
        self.tool("ehcmp.py", self.out / "fpair.tsv", self.exe, self.out / "raw.dis", self.original, db / "original.dis",
                  "--out", self.out / "ehcmp.txt", "--sizes", self.out / "ehcmp_sizes.tsv", "--map", self.map)
        n = {}
        for line in open(self.out / "ehcmp.txt", encoding="utf-8"):
            m = re.match(r"^   (\S.*?) {2,}(\d+)$", line)
            if m:
                n[m.group(1)] = int(m.group(2))
        other = sum(v for k, v in n.items() if re.match(r"^\S+: ", k) and k != "M: tables equal")
        self.add("ML4", "exception tables of paired functions", n["M: tables equal"] > 0 and other == 0,
                 {"pairs with tables": n["M: tables equal"] + other, "equal": n["M: tables equal"], "different": other,
                  "unwind functions": n["funclets"], "catch handlers": n["catch handlers"]}, compared=("pairs with tables",))
        last = self.tool("ehtotal.py", self.exe, self.original).splitlines()
        total = numbers(last[1].replace("funcinfo", "records"))
        delta = numbers(last[-1].split(":", 1)[1])
        self.add("ML4", "exception tables of the whole image", len(delta) == 7 and not any(delta.values()),
                 {"records": total["records"], "states": total["states"], "try blocks": total["tries"],
                  "bytes": total["bytes"], "totals that differ": sum(v != 0 for v in delta.values())}, compared=("records",))
        self.tool("ehorder.py", self.out / "fpair.tsv", self.exe, self.original, "--out", self.out / "ehorder.txt", "--max", "0")

    def direct(self):
        rows, figures = check_levels.check(self.product)
        for level, name, result, text in rows:
            self.rows.append((level, name, result, text))
            print("  %-3s  %-42s %-8s %s" % self.rows[-1], flush=True)
        if self.archived:
            bad = check_levels.published(self.product, figures, repo.baseline() + "-regular")
            self.add("-", "file and figures of ML4 to ML9", not bad, {}, text="as published" if not bad else "; ".join(bad))

    def expected(self):
        """The figures of this run against those of the archived build."""
        want, have = self.archive, {(c, f): v for c, f, v in self.figures}
        bad = [(k, want.get(k), have.get(k)) for k in sorted(set(want) | set(have)) if want.get(k) != have.get(k)]
        text = "%d figures, %d differ from the archived build" % (len(have), len(bad))
        if self.archived:
            self.add("-", "figures of ML3 and ML4", not bad, {}, text=text)
        else:
            print(text)
        for (c, f), w, h in bad:
            print("  %s, %s: %s, archived build %s" % (c, f, h, w))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--build", metavar="FOLDER", help="made by tools/build/build.py; without it, the archived regular build")
    ap.add_argument("--name", default="verify", help="name of the output folder under work/ (default: verify)")
    a = ap.parse_args()
    started = time.time()
    run = Run(a.name, a.build)
    db = original_db.ensure()
    if not run.images():
        sys.exit("The other checks read the baseline image, so they would say nothing about this product.  They did not run.")
    run.annotated(db)
    run.paired(db)
    run.literals(db)
    run.initializers()
    run.data()
    run.exception_tables(db)
    run.direct()
    run.expected()
    with open(run.out / "results.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("level\tcheck\tresult\tfigures\n")
        f.writelines("\t".join(r) + "\n" for r in run.rows)
    with open(run.out / "figures.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("check\tfigure\tvalue\n")
        f.writelines("%s\t%s\t%d\n" % r for r in run.figures)
    lower = [r for r in run.rows if r[0] in ("-", "ML3", "ML4")]
    good = all(r[2] == "ok" for r in lower)
    print("ML3 and ML4: %d of %d checks ok.  %.0f s" % (sum(r[2] == "ok" for r in lower), len(lower), time.time() - started))
    if run.edited:
        print("INCOMPLETE: the source is not the one of this build.  Restore it, or build again.")
    elif a.build and good:
        print("Not checked: where the functions without an address comment lead.  tools/check_build.py runs all static checks.")
    return 0 if good else 1


if __name__ == "__main__":
    repo.run(main)
