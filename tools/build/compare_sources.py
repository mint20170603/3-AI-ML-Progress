"""Shows that ML4/src/ and the project's working copy of the same source differ only in comments.

usage, from any folder:
    python -I -B -X utf8 tools/build/compare_sources.py           compares sources/<baseline>-exact.zip with ML4/src/
    python -I -B -X utf8 tools/build/compare_sources.py --write   also writes sources/<baseline>-exact-files.tsv
    python -I -B -X utf8 tools/build/compare_sources.py --unpack  makes work/src-exact/src, a complete tree with these files

In the tables and below, src/ stands for the folder of the source.  Here that is ML4/src/, and in a trial copy src/.
The archive holds the files with the comments of the working copy.  src/ holds the same code with comments for readers.
The archived build was compiled from src/, not from the archive.  For every file the tool compares the text outside
comments, the line breaks and the number of lines, because some assertions of the program contain line numbers.
It also checks that the two tables sources/<baseline>-exact-files.tsv and patches/files.tsv describe the files in src/, and
that the trials in research/ start from them (see tools/ml5/trial_copy.py).  In a copy with an earlier source, patches/ and
some trials belong to a later source, so the tool leaves them out.
Results: identical; comments (only comment text differs); comments, lines added (whole comment lines were added later);
code (anything else: this must not happen); only in the archive; only in src.
The archive has no third-party headers, libraries and resource files of its own.  --unpack takes them from src/ and also
writes the configuration file work/src-exact/config.json, so that all tools can work with this source.
"""
import hashlib
import json
import os
import re
import shutil
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ml5"))
import build  # noqa: E402
import manifest  # noqa: E402
import repo  # noqa: E402
import trial_copy  # noqa: E402

ARCHIVE = repo.ROOT / "sources" / (repo.baseline() + "-exact.zip")
TABLE = repo.ROOT / "sources" / (repo.baseline() + "-exact-files.tsv")
PATCHES = repo.ROOT / "patches"
TEXT = (".c", ".cpp", ".h", ".inc", ".inl", ".hpp", ".rc")
# \0 and \1 stand for a backslash with the end of its line, \n or \r\n.  The compiler joins these lines before it looks for
# comments.
PART = re.compile(
    rb'(?P<line>/[\0\1]*/(?:[^\r\n]|\r(?!\n))*)'
    rb'|(?P<block>/[\0\1]*\*.*?\*[\0\1]*/)'
    rb'|(?P<str>"(?:[^"\\\n]|\\[\0\1]*[^\n])*")'
    rb"|(?P<chr>'(?:[^'\\\n]|\\[\0\1]*[^\n])*')", re.S)
BLANKS = re.compile(rb"(?<![\\ \t])[ \t]+(?=\r?\n|\Z)")       # at the end of a line, but not behind a backslash


def code(data, keep_lines):
    """The file without comment text and without blanks at the ends of lines.  With keep_lines, the line breaks inside comments
    stay."""
    def cut(m):
        if m.lastgroup in ("str", "chr"):
            return m.group()
        breaks = re.findall(rb"\r?\n|[\0\1]", m.group()) if keep_lines else []
        return b" " + b"".join({b"\0": b"\n", b"\1": b"\r\n"}.get(x, x) for x in breaks)
    if b"\0" in data or b"\1" in data:                    # not a text file
        return data
    joined = data.replace(b"\\\r\n", b"\1").replace(b"\\\n", b"\0")
    return BLANKS.sub(b"", PART.sub(cut, joined)).replace(b"\0", b"\\\n").replace(b"\1", b"\\\r\n")


def tokens(data):
    """The code as a list of lines without the lines that are empty or held only a comment."""
    return [x for x in code(data, False).split(b"\n") if x.strip()]


def relation(name, a, b):
    """How two versions of a file differ, see the top.  The line breaks of a block comment do not end a line of code: behind
    #define, the text after such a comment still belongs to the macro.  So the code must be the same without them as well."""
    if a == b:
        return "identical"
    if not name.lower().endswith(TEXT) or tokens(a) != tokens(b):
        return "code"
    if code(a, True) == code(b, True):
        return "comments"
    return "comments, lines added" if a.count(b"\n") != b.count(b"\n") else "code"


def unpack(exact):
    """A complete source tree for a build: src/ with the exact files of the archive on top."""
    folder = repo.new_work_dir("src-exact")
    target, src = folder / "src", repo.need("src")
    shutil.copytree(src, target)
    for name, data in exact.items():
        p = target / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    config = dict(repo.CONFIG, src=repo.show(target))
    file = folder / "config.json"
    file.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("written: %s and %s" % (repo.show(target), repo.show(file)))
    before = os.environ.get("REPO_CONFIG", "")
    for what, value in (("To use it in PowerShell:", file),
                        ("To go back:" if before else "To go back to %s/:" % repo.show(repo.own_source()), before)):
        print("%-25s $env:REPO_CONFIG = '%s'" % (what, str(value).replace("'", "''")))
    return 0


def old_tables(text, here):
    """What the two tables say that is not true for src/ any more"""
    found = []
    if not TABLE.is_file() or TABLE.read_bytes() != text.encode("utf-8"):
        found.append("%s describes %s/ as supplied, but it is not the same any more.  After a change of your own, leave the "
                     "table as it is.  --write is for those who maintain this repository." % (
                         repo.show(TABLE), repo.show(repo.own_source())))
    rows = {r["file"]: r for r in manifest.rows("patches/files.tsv")}
    patches = {p.relative_to(PATCHES).as_posix()[:-6] for p in PATCHES.rglob("*.patch")}
    copy = (repo.ROOT / "TRIAL.txt").is_file()
    later = trial_copy.without_source() if copy else []
    if later:
        print("patches/ is not checked, because it describes the source of %s" % " and ".join(later))
        rows, patches = {}, set()
    for name in sorted(set(rows) | patches, key=str.lower):
        if name not in rows or name not in patches:
            found.append("patches/%s.patch and patches/files.tsv do not belong together" % name)
        elif rows[name]["sha256_after"] != (hashlib.sha256(here[name]).hexdigest() if name in here else "-"):
            found.append("patches/%s.patch leads to another file than the one in %s/" % (name, repo.show(repo.own_source())))
    bases = {}
    for table in sorted((repo.ROOT / "research").rglob("files.tsv")):
        base = trial_copy.base_of(table.parent)
        if copy and not trial_copy.has_source(base):
            print("%s is not checked, because this copy does not have the source of %s" % (repo.show(table), base))
            continue
        if base not in bases:                           # {path from the root: bytes}, or nothing for the source in src/
            bases[base] = trial_copy.base_files(base)
        older = bases[base]
        there = older or {"src/" + n: d for n, d in here.items()}
        before = [(r["file"], r["before"]) for r in repo.table(table, trial_copy.FILES, 1)]
        new = [name for name, digest in before if digest == "-"]                      # files that the trial adds
        found += ["%s: %s" % (repo.show(table), x) for x in manifest.new_sources(new, there, not older)]
        for name, digest in before:
            if digest == "-":
                continue
            if name.startswith("src/") or name in there:
                data = there.get(name)
            else:                                             # such as the list of the compilation units
                data = repo.real(name).read_bytes() if repo.real(name).is_file() else None
            if data is None or hashlib.sha256(data).hexdigest() != digest:
                found.append("%s starts from another %s than the one of %s" % (repo.show(table), name, base))
    return found


def main():
    args = repo.arguments(__doc__, 0)
    if args not in ([], ["--write"], ["--unpack"]):
        sys.exit(__doc__)
    if not ARCHIVE.is_file():
        sys.exit("missing: %s.  See docs/prerequisites.md" % repo.show(ARCHIVE))
    src = repo.need("src")
    standard = src.resolve() == repo.own_source().resolve()
    if args == ["--write"] and not standard:
        sys.exit("--write describes %s/, but the configuration names %s" % (repo.show(repo.own_source()), repo.show(src)))
    with zipfile.ZipFile(ARCHIVE) as z:
        exact = {n.split("/", 1)[1]: z.read(n) for n in z.namelist() if not n.endswith("/")}
    if args == ["--unpack"]:
        return unpack(exact)
    here = {n: p.read_bytes() for n, p in manifest.inside(src).items()}
    lower = {k.lower(): k for k in here}
    rows, count, seen = [], {}, set()
    for name in sorted(exact, key=str.lower):
        a = exact[name]
        other = lower.get(name.lower())
        b = here.get(other) if other else None
        seen.add(other)
        result = "only in the archive" if b is None else relation(name, a, b)
        rows.append((name, len(a), hashlib.sha256(a).hexdigest(), len(b) if b is not None else "",
                     hashlib.sha256(b).hexdigest() if b is not None else "", result))
    for name in sorted(set(here) - seen, key=str.lower):
        b = here[name]
        rows.append((name, "", "", len(b), hashlib.sha256(b).hexdigest(), "only in src"))
    for r in rows:
        count[r[-1]] = count.get(r[-1], 0) + 1
    print("%d files in the archive, %d in %s: %s" % (
        len(exact), len(here), repo.show(src), ", ".join("%s %d" % x for x in sorted(count.items()))))
    for kind in ("code", "comments, lines added"):
        for r in [r for r in rows if r[-1] == kind][:20]:
            print("  %s: %s" % (kind, r[0]))
    units = [source for _, _, source in build.load_units()]
    missing = [u for u in units if u not in exact or u not in here]
    print("source files of the build: %d, missing in the archive or in src: %d" % (len(units), len(missing)))
    text = "file\texact_bytes\texact_sha256\tsrc_bytes\tsrc_sha256\trelation\n"
    text += "".join("\t".join(map(str, r)) + "\n" for r in rows)
    if args:
        TABLE.write_bytes(text.encode("utf-8"))
        print("written: %s" % repo.show(TABLE))
    old = []
    if standard:
        old = old_tables(text, here)
        print("\n".join(old[:20]) or "all tables that were checked describe the files in %s/" % repo.show(repo.own_source()))
    else:
        print("the tables in sources/ and patches/ were not checked, because they describe %s/" % repo.show(repo.own_source()))
    return 1 if count.get("code") or missing or old else 0


if __name__ == "__main__":
    repo.run(main)
