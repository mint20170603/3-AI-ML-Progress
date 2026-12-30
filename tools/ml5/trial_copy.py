"""Copies the tools and the data of this repository to a new folder and puts the changed sources of a trial into the copy.

usage, from the root of the repository:
    python -I -B -X utf8 tools/ml5/trial_copy.py research/r464-ml1 NEW_FOLDER    for the ML1 build, see the README there
    python -I -B -X utf8 tools/ml5/trial_copy.py --source r464 NEW_FOLDER        without a patch, for changes of your own

You do not need this only to make the product of ML1, ML3, ML4, ML7 or ML9: the folder with this name does it alone.  A copy is
for all the checks of another source, and for research.

The copy has one source, in src/.  It does not have the folders ML1, ML3, ML4, ML7 and ML9, but only the program of each, in
its folder product/, for the checks that compare with it.

research/bases.tsv lists all folders that hold a patch.  With --source and the name of the present baseline, src/ in the
copy is the same as ML4/src/ here.  The name of an earlier one gives a copy with the source of that time.  This needs its
settings, tools/config-NAME.json, and its source, sources/NAME-src.zip.  This repository has no earlier baseline at present.

The folder of the trial holds two files: changes.patch, a unified diff, and files.tsv with the SHA-256 of every changed file
before and after.  Both write src/ for the folder of the source, as in the copy.  A new file has - as its SHA-256 before, and it
must be a source file in src/.  A patch can also change the list of the compilation units.
research/bases.tsv has a row for every trial of this repository:
    baseline  the regular build whose source the trial starts from.  If this is an earlier one, the copy gets its source from
              sources/, and the settings of that time, so that the tools compare your build with the same data as then
    build     the name for tools/build/build.py
    checks    what the guide of the trial does besides check_build.py.  functions: fold_fill.py lists the small functions first.
              tables: compare_builds.py expects the tables of the trial.  log: the build keeps the log of the linker, for
              measure.py and check_link.py.  levels: check_levels.py reads the program
    product   the archived program that was built this way
The tool checks both sides and never changes this repository.  Build and check in the new folder.
The data are the same there, so the tools compare your build with the same data as here.  In the copy, tools/config.json names the
other folder of the source, and MANIFEST.tsv lists the files of the copy with their size and SHA-256, so manifest.py works there
as well.  The new file TRIAL.txt marks the copy.
fold_fill.py changes more files of src/.  To check the copy with manifest.py after that, first run fold_fill.py clean.

Start from the complete folder or from a Git clone.  If our own products are missing, the copy is made without them, because a
build does not need them.  But the commands that compare your build with them cannot run there, see docs/prerequisites.md.  A
trial that starts from an earlier baseline needs its source in sources/.
The new folder must not exist, and it must be outside of this repository.  It needs about 350 MB.  The tool does not start in a
copy: its src/ may be another one, so make every copy from the folder that you received.
Its path must have fewer than 115 characters, only ASCII ones, but no % and no ;.  See docs/environment.md for the reasons.

At the end, the tool prints the next commands of the guide.
"""
import hashlib
import json
import os
import re
import shutil
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import manifest  # noqa: E402
import repo  # noqa: E402

PART = re.compile(r"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")
LINE = re.compile(r"[^\n]*\n|[^\n]+$")
NO_NEWLINE = "\\ No newline at end of file"
FILES = ("file", "before", "after", "added lines", "removed lines")    # the columns of files.tsv
# The groups of MANIFEST.tsv with our own products, archived sources and tables.  They may be missing here, because no build
# needs them.
PRODUCTS = {"regular build", "linker output", "ML9 file", "plain build", "trial build", "archived source", "address tables"}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def own_baseline():
    """The baseline of the source here.  The variable REPO_CONFIG can name other settings, but it does not change this source."""
    return repo.OWN["baseline"]


def in_copy(path):
    """The path in the copy of a file of this repository, or None if the copy does not have it"""
    own = repo.OWN["src"] + "/"
    if path.startswith(own):
        return "src/" + path[len(own):]
    level, _, rest = path.partition("/")
    if level in repo.LEVELS:                            # check_tables.py reads the programs and the tables in docs/
        return path if manifest.PROGRAM.fullmatch(path) or rest.startswith("docs/") else None
    return None if path.startswith("toolchain/python/") else path      # only the folders ML1, ML3 and so on get this Python


def settings_of_copy(data):
    """tools/config.json with src/ as the folder of the source"""
    old, new = ('"src": "%s"' % x for x in (json.loads(data)["src"], "src"))
    text = data.decode("utf-8")
    if text.count(old) != 1:
        raise SystemExit("tools/config.json does not have the text %s once" % old)
    return text.replace(old, new).encode("utf-8")


def first_column(trial):
    """The name of the first column in functions.tsv of a trial: unit in a table for fold_fill.py, object in a list of functions
    that differ"""
    p = trial / "functions.tsv"
    return p.read_text(encoding="utf-8-sig", errors="replace").split("\t", 1)[0] if p.is_file() else ""


def registered(trial):
    """The row of a trial in research/bases.tsv.  A trial of your own, outside of the repository, has none and starts from the
    source here"""
    found = [r for r in manifest.rows("research/bases.tsv") if r["trial"] == repo.show(trial)]
    if len(found) > 1 or not found and repo.ROOT in trial.parents:
        raise SystemExit("research/bases.tsv has %d rows for %s, but it needs one" % (len(found), repo.show(trial)))
    kind = first_column(trial)
    if found and kind in ("unit", "object") and (kind == "unit") != ("functions" in found[0]["checks"].split()):
        raise SystemExit("research/bases.tsv, %s: the word functions must stand in the column checks if functions.tsv of this "
                         "trial lists small functions, and only then" % found[0]["trial"])
    return found[0] if found else {"baseline": own_baseline(), "build": trial.name, "product": "-",
                                   "checks": "functions log" if (trial / "functions.tsv").is_file() else "-"}


def base_of(trial):
    """The baseline whose source a trial starts from"""
    return registered(trial)["baseline"]


def regular(name):
    """Like a row of research/bases.tsv, for the regular build of a baseline"""
    settings = repo.ROOT / "tools" / ("config-%s.json" % name)
    if name != own_baseline() and not settings.is_file():
        raise SystemExit("%s is no baseline of this repository.  The present one is %s, and for an earlier one there is no %s" % (
            name, own_baseline(), repo.show(settings)))
    return {"baseline": name, "build": "build", "checks": "-", "product": "-"}


def source_archive(name):
    return repo.ROOT / "sources" / (name + "-src.zip")


def has_source(name):
    """Whether the source of a baseline is here, as the source of this folder or in sources/"""
    return name == own_baseline() or source_archive(name).is_file()


def without_source():
    """The baselines whose settings are here, but not their source.  In a copy with an earlier source, this is the later one"""
    names = [p.stem[len("config-"):] for p in sorted((repo.ROOT / "tools").glob("config-*.json"))]
    return [n for n in names if not has_source(n)]


def base_files(name):
    """{path: bytes} of what is not the same in a copy for the trials of an earlier baseline: src/ and the settings"""
    if name == own_baseline():
        return {}
    archive, settings = source_archive(name), repo.ROOT / "tools" / ("config-%s.json" % name)
    if not archive.is_file():
        raise SystemExit("missing: %s.  See docs/prerequisites.md" % repo.show(archive))
    known = manifest.listed()
    for p in (archive, settings):
        if digest(p.read_bytes()) != known.get(repo.show(p), {}).get("sha256"):
            raise SystemExit("%s is not the file that MANIFEST.tsv lists" % repo.show(p))
    if json.loads(settings.read_text(encoding="utf-8"))["baseline"] != name:
        raise SystemExit("%s has the settings of another baseline" % repo.show(settings))
    with zipfile.ZipFile(archive) as z:
        files = {n: z.read(n) for n in z.namelist()}
    files["tools/config.json"] = settings.read_bytes()
    files["tools/config-%s.json" % own_baseline()] = (repo.ROOT / "tools" / "config.json").read_bytes()
    return files


def read_patch(text):
    """{file: [(number of lines before this part, [(sign, line)])]} and the set of the new files.  A line keeps its end.
    The headers must be right as well, so that other programs can read the patch too.  text: the bytes of the patch as Latin-1,
    because the files have different encodings.  Only the names of the files are always UTF-8."""
    files, fresh, name, moved, rows, i = {}, set(), None, 0, text.split("\n"), 0
    while i < len(rows):
        head = PART.match(rows[i])
        if rows[i].startswith("--- ") and i + 1 < len(rows) and rows[i + 1].startswith("+++ "):
            old, new = (x[4:].split("\t")[0].encode("latin-1").decode("utf-8", "replace") for x in rows[i:i + 2])
            name, moved = new[2:], 0
            if not new.startswith("b/") or old not in ("a/" + name, "/dev/null"):
                raise SystemExit("changes.patch, line %d: these names do not belong together: %s and %s" % (i + 1, old, new))
            if name in files:
                raise SystemExit("changes.patch names %s twice" % name)
            files[name] = []
            fresh |= {name} if old == "/dev/null" else set()
            i += 2
        elif head:
            old, new = (1 if head[k] is None else int(head[k]) for k in (2, 4))
            before = int(head[1]) - (old > 0)
            if not name or int(head[3]) - (new > 0) != before + moved:
                raise SystemExit("changes.patch, line %d: this part does not fit what is in front of it" % (i + 1))
            moved += new - old
            lines, i = [], i + 1
            while old or new:
                sign = rows[i][:1] if i < len(rows) else ""
                if sign not in (" ", "-", "+") or not sign:
                    raise SystemExit("changes.patch: a part of %s ends too early, line %d" % (name, i + 1))
                old, new = old - (sign != "+"), new - (sign != "-")
                last = i + 1 < len(rows) and rows[i + 1] == NO_NEWLINE
                lines.append((sign, rows[i][1:] + ("" if last else "\n")))
                i += 2 if last else 1
            files[name].append((before, lines))
        else:
            i += 1
    return files, fresh


def changed_file(name, data, parts):
    """The file after the change.  Every line that stays or goes must be where the patch says."""
    old, new, at = LINE.findall(data.decode("latin-1")), [], 0
    for before, lines in parts:
        if not at <= before <= len(old):
            raise SystemExit("changes.patch: a part of %s is out of order or behind the end of the file" % name)
        new += old[at:before]
        at = before
        for sign, line in lines:
            if sign != "+":
                if at >= len(old) or old[at] != line:
                    raise SystemExit("changes.patch does not fit %s, line %d" % (name, at + 1))
                at += 1
            if sign != "-":
                new.append(line)
    return "".join(new + old[at:]).encode("latin-1")


def own_regular():
    """The output of pair_all.py in work/ for a regular build of your own that can take the place of the archived one, or None"""
    for p in sorted(repo.path("work").glob("pair-*/fpair.tsv")):
        if all((p.parent / n).is_file() for n in repo.PAIRING) and repo.sha256(p) == repo.recorded("first_pairs"):
            return p.parent
    return None


def changed_files(trial):
    """{name: (SHA-256 before or -, SHA-256 after, parts of the patch)} of a trial"""
    want = {r["file"]: r for r in repo.table(trial / "files.tsv", FILES, 1)}
    parts, fresh = read_patch((trial / "changes.patch").read_bytes().decode("latin-1"))
    if set(want) != set(parts):
        odd = sorted(set(want) ^ set(parts))[:5]
        raise SystemExit("files.tsv and changes.patch name different files: " + ", ".join(odd))
    for name, r in want.items():
        signs = [sign for _, lines in parts[name] for sign, _ in lines]
        counts = [str(signs.count(x)) for x in "+-"]
        if (r["before"] == "-") != (name in fresh) or [r["added lines"], r["removed lines"]] != counts:
            raise SystemExit("files.tsv does not describe the change of %s in changes.patch" % name)
    return {name: (want[name]["before"], want[name]["after"], parts[name]) for name in sorted(parts)}


def patched(changes, data_of):
    """{name: bytes} of the changed and new files.  data_of gives the present contents of a file."""
    out = {}
    for name, (before, after, parts) in changes.items():
        data = b"" if before == "-" else data_of(name)
        if before != "-" and digest(data) != before:
            raise SystemExit("%s is not the file that the trial starts from" % name)
        out[name] = changed_file(name, data, parts)
        if digest(out[name]) != after:
            raise SystemExit("%s does not become the file of the trial" % name)
    return out


def next_commands(trial, row, against="", final=True):
    """The commands that build and check the copy, as in the guide of the trial.  against: an option for compare_builds.py.
    final: the archived product of the trial is there.  Without it, the last command cannot run."""
    patch, quoted = trial and repo.show(trial), repo.quoted
    own, checks = "work/" + row["build"], row["checks"].split()
    program = quoted(own + "/final/PlantsVsZombies.exe")
    steps = ["tools/ml5/fold_fill.py list " + quoted(patch + "/functions.tsv")] if "functions" in checks else []
    steps += ["tools/build/build.py --name %s%s" % (quoted(row["build"]), " --link-log" if "log" in checks else ""),
              "tools/check_build.py " + quoted(own)]
    if "tables" in checks:
        steps.append("tools/verify/compare_builds.py work/pair-build%s --expect %s" % (against, quoted(patch)))
    if "log" in checks:
        steps += ["tools/ml5/measure.py --build " + quoted(own), "tools/ml5/check_link.py " + quoted(own)]
    if "levels" in checks:
        steps.append("tools/verify/check_levels.py " + program)
    if row["product"] != "-" and final:
        steps.append("tools/build/final_image.py %s %s" % (program, quoted(row["product"])))
    return steps


def main():
    args = repo.arguments(__doc__, 2)
    source = args[0] == "--source"
    if len(args) != 2 + source:
        raise SystemExit("wrong number of arguments, see the top of this file")
    if (repo.ROOT / "TRIAL.txt").exists():
        raise SystemExit("this folder is a copy itself, see TRIAL.txt.  Make the new one from the original folder")
    trial, target = None if source else Path(args[0]).resolve(), Path(args[-1]).resolve()
    if target.exists():
        raise SystemExit("the folder exists: %s" % target)
    if repo.ROOT == target or repo.ROOT in target.parents:
        raise SystemExit("the new folder must be outside of the repository")
    if repo.unfit(target) or len(str(target / "work")) >= 120:
        raise SystemExit("nothing can be built in this folder: %s\n"
                         "The path must have fewer than 115 characters, only ASCII ones, but no %% and no ;" % target)
    changes = {} if source else changed_files(trial)
    row = regular(args[1]) if source else registered(trial)
    # the rows of the files that the copy gets, with their paths there
    rows = [{**r, "path": in_copy(r["path"])} for r in manifest.listed().values() if in_copy(r["path"])]
    older = base_files(row["baseline"])
    if older:                                           # the source of an earlier baseline takes the place of src/
        git = {r["path"]: r["git"] for r in rows}
        rows = [r for r in rows if not r["path"].startswith("src/") and r["path"] not in older]
        rows += [{"path": n, "bytes": str(len(d)), "sha256": digest(d), "git": git.get(n, "yes"), "group": manifest.group_of(n)}
                 for n, d in older.items()]
    new_files = sorted(name for name, (before, _, _) in changes.items() if before == "-")
    for reason in manifest.new_sources(new_files, (r["path"] for r in rows), not older):
        raise SystemExit(reason)
    unknown = set(changes) - set(new_files) - {r["path"] for r in rows}
    if unknown:
        raise SystemExit("not in MANIFEST.tsv: " + ", ".join(sorted(unknown)))
    changed = patched(changes, lambda name: older[name] if name in older else repo.real(name).read_bytes())
    own = settings_of_copy(older.get("tools/config.json") or repo.OWN_FILE.read_bytes())
    absent = {r["path"]: r["group"] for r in rows if r["path"] not in older and not repo.real(r["path"]).is_file()}
    needed = [n for n, group in absent.items() if group not in PRODUCTS]
    if needed:
        raise SystemExit("%d files of MANIFEST.tsv that a build needs are missing here, for example %s"
                         % (len(needed), needed[0]))
    if absent:
        print("%d archived products or sources are missing here, and the copy will not have them either" % len(absent))
    print("copying %d files to %s" % (len(rows) - len(absent), target), flush=True)
    rows += [{"path": name, "git": "yes", "group": manifest.group_of(name)} for name in new_files]
    other = {**changed, "tools/config.json": own}
    for r in rows:
        if r["path"] in absent:
            continue
        p = target / r["path"]
        p.parent.mkdir(parents=True, exist_ok=True)
        if r["path"] in other:
            data = other[r["path"]]
            p.write_bytes(data)
            r["bytes"], r["sha256"] = str(len(data)), digest(data)
        elif r["path"] in older:
            p.write_bytes(older[r["path"]])
        else:
            shutil.copyfile(repo.real(r["path"]), p)
    old, new = len(changed) - len(new_files), len(new_files)
    if trial:
        count = "%d files" % old + (" and added %d" % new if new else "")
        note = ("This folder is a trial copy.  Its src/ is not the source code of the project: tools/ml5/trial_copy.py has "
                "changed\n%s, as the folder %s of the repository says.\n" % (count, repo.show(trial))).encode()
    elif older:
        note = ("This folder is a copy with the source code and the settings of an earlier baseline, %s.\n" % args[1]).encode()
    else:
        note = ("This folder is a copy for experiments.  When tools/ml5/trial_copy.py made it, its src/ was the folder %s of the "
                "repository.\n" % repo.OWN["src"]).encode()
    (target / "TRIAL.txt").write_bytes(note)
    mark = {"path": "TRIAL.txt", "bytes": str(len(note)), "sha256": digest(note), "git": "no", "group": "trial"}
    names = list(rows[0])
    rows.append(mark)
    rows.sort(key=lambda r: manifest.order(r["path"]))
    text = "".join("\t".join(x) + "\n" for x in [names] + [[r[k] for k in names] for r in rows])
    (target / "MANIFEST.tsv").write_text(text, encoding="utf-8", newline="\n")
    done = "%d files are changed there%s" % (old, ", %d are new" % new if new else "")
    print("%s.  Next, in the new folder:" % (done if trial else "src/ is the source of %s there" % row["baseline"]))
    if os.environ.get("REPO_CONFIG"):
        print("First clear the environment variable REPO_CONFIG, because the new folder has settings of its own.")
    settings = json.loads(own)
    lacking = any(settings[key] in absent for key in ("base_exe", "base_map", "first_pairs"))
    pairs = own_regular() if lacking else None
    against = " --against " + repo.quoted(str(pairs or "OWN")) if lacking else ""
    steps = next_commands(trial, row, against, row["product"] not in absent)
    for x in steps:
        print("    python -I -B -X utf8 " + x)
    if len(next_commands(trial, row)) > len(steps):
        print("The guide's last command is left out: it compares with an archived file that is missing here")
    if any("--against" in x for x in steps):
        print("The archived regular build is missing here.  " + (
            "The folder behind --against has one of your own" if pairs else
            "OWN is the output of pair_all.py for one of your own.  Build and check that one first"))
    if trial:
        print("build.py ends with FAIL and exit code 1, because it compares the product with the regular build.\n"
              "Go on if it says that the build itself is complete.")
    return 0


if __name__ == "__main__":
    repo.run(main)
