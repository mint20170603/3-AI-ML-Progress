"""Makes and checks the folders ML1, ML3, ML4, ML7 and ML9.  Each of them can build its product alone.

usage, from any folder:
    python -I -B -X utf8 tools/level_folders.py            compares the folders with what this tool would make, changes nothing
    python -I -B -X utf8 tools/level_folders.py --write    makes what is missing or out of date (needs Git)
    python -I -B -X utf8 tools/level_folders.py --write --resolved FOLDER    the same after a conflict, see below
    python -I -B -X utf8 tools/level_folders.py --write --nearest    the same if a function is gone, see below
    python -I -B -X utf8 tools/level_folders.py --write --take ML7    the same after a change for one version only, see below

Three parts are not made here: product/ in every folder, which has the archived program and the files of the game, ML4/src/, the
source of the regular build, and docs/ in ML1, ML3 and ML4, the tables of the addresses there.  Everything else comes from other
parts of this repository:
    src/                      ML4/src/ with the patch of a trial in research/.  ML7 and ML9 also get the small functions, as
                              tools/ml5/fold_fill.py writes them
    tools/config.json         the settings of the folder
    README.md, README.zh-CN.md    tools/levels/README.md.in and README.zh-CN.md.in.  A line there that begins with, for
                              example, @ML1,ML3: is only for these folders, and {LEVEL} stands for the name of the folder
    docs/ in ML7 and ML9      two tables of docs/address-tables/, because these programs have the addresses of the original.
                              Only the links are other ones, so that they lead to the same places from there
    package.tsv               the rows of MANIFEST.tsv for this folder
    all other files           copies.  tools/levels/files.tsv names the source of each file and the folders that get it
tools/levels/levels.tsv names the trial of each folder and its product in tools/build/products.tsv.

So a change belongs into ML4/src/ or into the file that is copied, not into a copy.  After it, run this tool with --write, and
then manifest.py --write.  The check reports files that are missing or out of date, and files that somebody else has changed or
added: they are neither what the tool would make nor what MANIFEST.tsv has.  --write names these and stops, so that nothing is
lost.  Move such a change to the right place, and delete the changed copy.  The tool also stops if a file of ML4/src/ has
disappeared while its copies are still here, or if tools/levels/files.tsv has lost the row of a file that the folders still have.
At the end, it brings the rows of the files that it made up to date in MANIFEST.tsv, and also those of the files that it copied,
if Git leaves them out.  If an error stops it before that, all files get their old contents again.

There is one exception: a change of the source that only one version shall have.  Make it in the copy, for example in ML7/src/ or
in ML7/tools/build/units.tsv, and start this tool with --write and --take ML7.  It writes the patch in research/ again, so that it
leads to this source.  ML7 and ML9 have the same patch, so both get the change.  If ML1 and ML3 shall have it, make it in both
folders and write --take ML1 --take ML3.  Leave the small functions there as they are, and the tables of their addresses at the
end of some files: the tool writes them itself, and it refuses a change of them.

Most files of the game are also changed by a patch in research/.  If you change such a file in ML4/src/, --write renews the patch
as well, and also patches/, which has the changes to the upstream project.  See renew_patches.py.  A file that Git leaves out gets
no patch, because Git keeps the patches.  If you have changed the same lines as a patch, or lines beside them, only you can
decide what is right.  The tool then writes nothing but a new folder work/conflicts.  Correct the files there, and start again
with --resolved and this folder.

The small functions of ML7 stay behind the same functions, also if these have moved in their file.  If such a function is gone,
or if several beside each other have other names, the tool shows the nearest place for each and stops.  A place in front goes
before one behind, so that the small functions keep their order.  --nearest accepts these places.  With them, the program of ML7
can be another one, so build it.  functions.tsv keeps the function where a small one stood at first in the column home.  When that
function is back, the small one goes back behind it.

A clone lacks the files that Git leaves out.  If the source of a copy is one of them, the tool can only compare the copy with
MANIFEST.tsv, and it says how many such files there are.  It also names the archived programs that it could not compare with
their records.
Exit code 0: the folders are right, or they are now.  1: something is wrong.  2: a wrong option.
"""
import argparse
import collections
import functools
import hashlib
import json
import posixpath
import re
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "build"), str(HERE / "ml5")]
import build  # noqa: E402
import final_image  # noqa: E402
import fold_fill  # noqa: E402
import manifest  # noqa: E402
import renew_patches  # noqa: E402
import repo  # noqa: E402
import trial_copy  # noqa: E402

RECIPES = HERE / "levels"
GUIDES = {"README.md": "README.md.in", "README.zh-CN.md": "README.zh-CN.md.in"}
UNITS = "tools/build/units.tsv"
SETTINGS = "tools/config.json"
OWN_TABLES = "ML1", "ML3", "ML4"                            # they have other addresses than the original, and tables of their own
TABLES = "functions.md", "memory-pointers.md"               # the others get these two of docs/address-tables/
ONLY = re.compile(r"@(ML[0-9](?:,ML[0-9])*): ?")
SHOWN = 20
# A file with nothing but these bytes is empty: the marks that some editors put in front of a text, zero bytes, and spaces
NO_CONTENTS = b"\xef\xbb\xbf\xff\xfe\0 \t\r\n"
# A line of the two files that start a build.  Without it, they would do nothing, or not say that a build has failed
NEEDED = {"build.cmd": "exit /b %CODE%", "tools/make.py": "repo.run(main)"}
WORDS = {"missing": "missing", "old": "out of date", "extra": "no longer needed", "foreign": "changed or added by somebody"}
TO_DO = """These files are copies.  Move the change to ML4/src/ or to the file that is copied, delete the copy, and start again.
If it is a change of the source that only one version shall have, take it over with --write and, for example, --take ML7."""
NO_ROW = "Put the rows back.  If these files shall go for good, delete them yourself, and start again."


def levels():
    """{folder: its row of levels.tsv}"""
    found = {r["level"]: r for r in repo.table(RECIPES / "levels.tsv", ("level", "product", "trial", "completed"), 1)}
    if tuple(found) != repo.LEVELS:
        raise SystemExit("tools/levels/levels.tsv must have one row for each of %s" % ", ".join(repo.LEVELS))
    for level, r in found.items():                          # a folder without a trial would lose its source
        if (r["trial"] == "-") != (level + "/src" == repo.OWN["src"]):
            raise SystemExit("tools/levels/levels.tsv, %s: the trial must be - for the folder with %s, and only there" % (
                level, repo.OWN["src"]))
    if any(found["ML9"][x] != found["ML7"][x] for x in ("product", "trial")):
        raise SystemExit("tools/levels/levels.tsv: ML9 must have the product and the trial of ML7, because its program is that "
                         "of ML7 with some bytes of the original")
    return found


@functools.lru_cache(maxsize=None)
def digest_of_file(path):
    return repo.sha256(path)


def digest(source):
    return hashlib.sha256(source).hexdigest() if isinstance(source, bytes) else digest_of_file(source)


def source_files(known):
    """{src/...: file, or None if a Git clone lacks it} of the regular build.  The copies of a file that has disappeared here may
    be the last ones, so they must not go as well: this tool stops then."""
    own, start = repo.own_source(), repo.OWN["src"] + "/"
    for n, r in known.items():
        if n.startswith(start) and r["git"] != "no" and not (repo.ROOT / n).is_file():
            copies = ["%s/src/%s" % (x, n[len(start):]) for x in repo.LEVELS]
            copies = [x for x in copies if x != n and (repo.ROOT / x).is_file()]
            if copies:
                raise SystemExit("missing: %s\nPut it back.  If it shall go for good, delete its copies as well: %s" % (
                    n, ", ".join(copies)))
    found = {"src/" + n[len(start):]: None for n, r in known.items() if n.startswith(start) and r["git"] == "no"}
    return {**found, **{"src/" + n: p for n, p in manifest.inside(own, known).items()}}


def units_of(trial, found, patches, temp):
    """The list of the units of a trial.  Its patch need not change this list, but a build must be able to use it"""
    own, p, data = UNITS, temp / "units.tsv", found.get(UNITS)
    if data is None:
        data = patches.now(UNITS)
    else:
        own += " in " + " and ".join(x for x, r in levels().items() if r["trial"] == trial)
    p.write_bytes(data)
    try:
        units = build.load_units(p)
    except SystemExit as e:
        raise SystemExit(str(e).replace(repo.show(p), own)) from None
    for _, _, name in units:
        if found.get("src/" + name) is None:
            raise SystemExit("%s names a file that is not there: src/%s" % (own, name))
    return units


def sources(trial, known, temp, patches):
    """The same for the source of a trial, and the other files that the trial changes, such as the list of the units"""
    found, folder = source_files(known), repo.ROOT / trial
    try:
        found.update(trial_copy.patched(patches.changes[trial], patches.now))
    except SystemExit as e:
        raise SystemExit("%s: %s" % (trial, e))
    units = units_of(trial, found, patches, temp)
    if "functions" not in trial_copy.registered(folder)["checks"].split():
        return found
    for name, source in found.items():                      # fold_fill.py needs real files, but only the units and their parts
        if source is not None and name.startswith("src/") and name.lower().endswith((".c", ".cpp")):
            p = temp / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(source if isinstance(source, bytes) else source.read_bytes())
    places = fold_fill.blocks(temp / "src", units)
    rows = patches.functions(trial, temp / "src", places, {name for _, _, name in units})
    made = renew_patches.named(trial + "/functions.tsv", fold_fill.fill, temp / "src", places, fold_fill.count(rows), units)[1]
    patches.filled(trial, fold_fill.table_of(made, places))
    found.update((p.relative_to(temp).as_posix(), p.read_bytes()) for p in (temp / "src").rglob("*") if p.is_file())
    return found


def settings(row):
    """tools/config.json of a folder"""
    values = {"level": row["level"], "src": "src", "product": row["product"]}
    if row["completed"] == "-":
        values["product_exe"] = "product/PlantsVsZombies.exe"
    else:                                                   # the product is compared with the original there
        values["original_exe"] = "original/popcapgame1.exe"
    values.update(vc8="toolchain/vc8sp1", work="work")
    return (json.dumps(values, indent=2) + "\n").encode()


def lines_of(name):
    """The lines of a page"""
    try:
        return (repo.ROOT / name).read_text(encoding="utf-8").split("\n")
    except UnicodeDecodeError:
        raise SystemExit("%s is not a text in UTF-8" % name)


def page(source, to):
    """A table for another folder: the same text, but its links lead to the same files from there.  source, to: paths"""
    look_at(source, to)
    lines = lines_of(source)
    for i, start, end in reversed(list(repo.page_links(lines, source))):
        path, mark, anchor = lines[i][start:end].partition("#")
        if path and ":" not in path:                        # not a place on the same page, and not an address in the network
            path = posixpath.relpath(posixpath.join(posixpath.dirname(source), path), posixpath.dirname(to))
            lines[i] = lines[i][:start] + path + mark + anchor + lines[i][end:]
    return "\n".join(lines).encode("utf-8")


def guide(name, level):
    """A page for one folder"""
    out = []
    for line in lines_of("tools/levels/" + name):
        m = ONLY.match(line)
        if m and not set(m[1].split(",")) <= set(repo.LEVELS):
            raise SystemExit("tools/levels/%s names a folder that does not exist: %s" % (name, line[:60]))
        if not m or level in m[1].split(","):
            out.append((line[m.end():] if m else line).replace("{LEVEL}", level))
    text = "\n".join(out)
    if re.search(r"[{}]", text):
        raise SystemExit("tools/levels/%s has a { or } that does not belong to {LEVEL}" % name)
    return text.encode("utf-8")


def look_at(name, to):
    """Stops if a file has lost its contents, or the line that starts a build.  All folders would get it, but only somebody who
    builds there would see it, or not even that: Python runs an empty make.py without an error.  to: its name in the folders"""
    data, line = (repo.ROOT / name).read_bytes(), NEEDED.get(to)
    if not data.strip(NO_CONTENTS):
        raise SystemExit("%s is empty, but it goes into the folders.  Put its contents back" % name)
    if line and line.encode() not in [x.strip() for x in data.split(b"\n")]:                # not as a part of a comment
        raise SystemExit("%s no longer has the line %s\nPut it back.  Without it, a build in the folders would do nothing, or "
                         "not say that it has failed.\nIf you want another line there, change NEEDED in tools/level_folders.py "
                         "as well" % (name, line))
    if to.endswith(".py"):
        try:
            data.decode("utf-8-sig")                        # compile() takes other bytes in a comment, but Python does not
            compile(data, name, "exec")
        except (SyntaxError, ValueError) as e:
            raise SystemExit("%s goes into the folders, but Python cannot read it: %s" % (name, e))


def table_sources(level):
    """{path in this folder: its source} of the tables of the original that it gets"""
    return {} if level in OWN_TABLES else {"docs/" + x: "docs/address-tables/" + x for x in TABLES}


def wanted(known, patches):
    """{folder: {path in it: file, bytes or None}}.  None: the file belongs there, but its source is missing here"""
    out, made = {}, {}
    copies = repo.table(RECIPES / "files.tsv", ("from", "to", "levels"))
    for r in copies:
        if r["levels"] != "all" and not set(r["levels"].split(",")) <= set(repo.LEVELS):
            raise SystemExit("tools/levels/files.tsv names a folder that does not exist: %s" % r["levels"])
        if Path(r["to"].lower()).parts[:1] == ("docs",):
            raise SystemExit("tools/levels/files.tsv: no row can make %s.  The tables there are the TABLES of "
                             "tools/level_folders.py, or they belong to the folder itself" % r["to"])
        if r["from"] not in (r["to"], "toolchain/" + r["to"], "tools/levels/" + Path(r["to"]).name):
            # one wrong field, or a column that somebody has sorted alone, would put a file in the place of another one
            raise SystemExit("tools/levels/files.tsv: %s cannot become %s.  The source of a copy has the same path, or this path "
                             "in toolchain/, or this name in tools/levels/" % (r["from"], r["to"]))
        if (repo.ROOT / r["from"]).is_file():
            look_at(r["from"], r["to"])
    for to, source in GUIDES.items():
        look_at("tools/levels/" + source, to)
    for level, row in levels().items():
        files = {}
        for r in copies:
            if r["levels"] == "all" or level in r["levels"].split(","):
                p = repo.ROOT / r["from"]
                if r["to"] in files:
                    raise SystemExit("tools/levels/files.tsv: %s gets two files %s" % (level, r["to"]))
                if not p.is_file() and known.get(r["from"], {}).get("git") != "no":
                    raise SystemExit("tools/levels/files.tsv: there is no %s%s" % (r["from"], (
                        ".  MANIFEST.tsv has it with git=yes, so take it from another copy of this repository.  "
                        "docs/prerequisites.md has more about missing files") if r["from"] in known else (
                        ", and MANIFEST.tsv does not have it either")))
                files[r["to"]] = p if p.is_file() else None
        for name in ("build.cmd", "tools/make.py", "tools/build/build.py"):     # a table without rows must not empty the folders
            if name not in files:
                raise SystemExit("tools/levels/files.tsv has no row for %s in %s, and nobody can build there without it" % (
                    name, level))
        if row["trial"] != "-":
            if row["trial"] not in made:
                with tempfile.TemporaryDirectory() as temp:
                    made[row["trial"]] = sources(row["trial"], known, Path(temp), patches)
            files.update(made[row["trial"]])
        files[SETTINGS] = settings(row)
        files.update((name, guide(source, level)) for name, source in GUIDES.items())
        for to, source in table_sources(level).items():
            files[to] = page(source, level + "/" + to) if (repo.ROOT / source).is_file() else None      # no build needs them
        out[level] = files
    return out


def compare(want, known, taken=()):
    """([(folder, path, what is wrong: one of WORDS)], how many files have no source here).  taken: files that somebody has
    changed on purpose, see --take"""
    def seen(what):
        """what, if the file is still the one of MANIFEST.tsv"""
        path = "%s/%s" % (level, name)
        return what if path in taken or known.get(path, {}).get("sha256") == digest(repo.ROOT / path) else "foreign"

    wrong, open_, there = [], 0, {level: set() for level in want}
    for n in manifest.files():
        level, _, name = n.partition("/")
        by_hand = name.startswith("product/") or n.startswith(repo.OWN["src"] + "/") or (
            level in OWN_TABLES and name.startswith("docs/"))
        if level in there and not by_hand and name != manifest.PACKAGE:
            there[level].add(name)
    for level, files in want.items():
        for name in sorted(there[level] | set(files)):
            if name not in files:
                wrong.append((level, name, seen("extra")))
            elif files[name] is None:
                open_ += 1
                if name in there[level] and seen("") == "foreign":
                    wrong.append((level, name, "foreign"))
            elif name not in there[level]:
                wrong.append((level, name, "missing"))
            elif digest(files[name]) != digest(repo.ROOT / level / name):
                wrong.append((level, name, seen("old")))
    return wrong, open_


def without_row(wrong):
    """The files outside of src/ that the folders still have, but that tools/levels/files.tsv no longer names.  Somebody may have
    lost such a row by mistake, and without some of these files no tool of a folder can start"""
    return ["%s/%s" % (level, name) for level, name, what in wrong if what == "extra" and not name.startswith("src/")]


def records():
    """What is wrong in the records of the products, and in the settings of the repository that belong to them"""
    found, samples = [], {r["sample_id"]: r for r in manifest.rows("expected/samples.tsv")}
    original = [r for r in samples.values() if r["role"] == "original"]
    for level, row in levels().items():
        known, direct = final_image.recorded(row["product"]), samples.get(row["product"])
        product = samples.get(row["completed"] if row["completed"] != "-" else row["product"])
        if not direct or (direct["bytes"], direct["sha256"]) != (known["bytes"], known["sha256"]):
            found.append("tools/build/products.tsv, %s: expected/samples.tsv has another file" % row["product"])
        elif (repo.ROOT / direct["file"]).is_file():
            now = {"product": row["product"], **final_image.record(repo.ROOT / direct["file"])}
            if now != known:
                found.append("tools/build/products.tsv: the row of %s must be %s" % (row["product"], "\t".join(now.values())))
        if not product or product["file"] != level + "/product/PlantsVsZombies.exe":
            found.append("tools/levels/levels.tsv, %s: expected/samples.tsv has no such product" % level)
        elif row["completed"] != "-":                       # the completed program is the original
            if [(r["bytes"], r["sha256"]) for r in original] != [(product["bytes"], product["sha256"])]:
                found.append("expected/samples.tsv: %s must be the same file as the original" % row["completed"])
            elif (repo.ROOT / product["file"]).is_file() and digest(repo.ROOT / product["file"]) != product["sha256"]:
                found.append("%s is not the file of expected/samples.tsv" % product["file"])
        if direct and row["trial"] != "-" and trial_copy.registered(repo.ROOT / row["trial"])["product"] != direct["file"]:
            found.append("tools/levels/levels.tsv, %s: research/bases.tsv has another product for this trial" % level)
        if level + "/src" == repo.OWN["src"] and repo.OWN.get("product") != row["product"]:
            found.append("tools/config.json names another product than tools/levels/levels.tsv")
    return sorted(set(found))


def listed():
    return manifest.listed() if manifest.MANIFEST.is_file() else {}


def renewed(known, folder=None, take=()):
    """What the patches must be for ML4/src/ as it is now"""
    source_files(known)                                     # it says best what to do about a file that has disappeared
    return renew_patches.Patches(levels(), known, folder, take)


def problems():
    """All problems as text, for manifest.py"""
    known = listed()
    patches = renewed(known)
    if patches.conflicts:
        return records() + ["%s/changes.patch: %s: a conflict" % x[:2] for x in patches.conflicts]
    wrong = compare(wanted(known, patches), known)[0]       # this also looks at the places of the small functions
    return records() + ["%s: out of date" % x for x in patches.said] + [
        "%s/%s: %s" % (level, name, WORDS[what]) for level, name, what in wrong]


def small_functions(trial):
    """The rows of functions.tsv of a trial with small functions.  Other trials have none"""
    folder = repo.ROOT / trial
    small = "functions" in trial_copy.registered(folder)["checks"].split()
    return renew_patches.small_table(folder / "functions.tsv") if small else []


def with_lines(trial, changed=None):
    """{file of the source: [the files in research/ that have lines of it]} of a trial.  changed: the files in its patch, if the
    one on the disk is older"""
    out = collections.defaultdict(list)
    for n in trial_copy.changed_files(repo.ROOT / trial) if changed is None else changed:
        out[n].append(trial + "/changes.patch")
    for n in sorted({x["file"] for x in small_functions(trial)}):           # this table has the heads of functions
        out["src/" + n].append(trial + "/functions.tsv")
    return out


def made_of(names, changes=None):
    """[(one of these files in ML1, ML3 and so on, a file that it is made from)], for manifest.alike().  Also functions.tsv,
    because it has the heads of functions that only the patch has.  changes: {trial: the files in its patch}, if the patches on
    the disk are older"""
    rows, out, source = repo.table(RECIPES / "files.tsv", ("from", "to", "levels")), [], {}
    for level, r in levels().items():
        source[level] = {x["to"]: [x["from"]] for x in rows if x["levels"] == "all" or level in x["levels"].split(",")}
        source[level].update((name, ["tools/levels/" + page]) for name, page in GUIDES.items())
        source[level][SETTINGS] = ["tools/levels/levels.tsv"]
        source[level].update((to, [x]) for to, x in table_sources(level).items())
        trial, own = r["trial"], {}
        if trial != "-":
            own, small, table = with_lines(trial, changes and changes[trial]), small_functions(trial), trial + "/functions.tsv"
            for n in sorted({x["unit"] for x in small} - {x["file"] for x in small}):
                own["src/" + n].append(table)               # its last lines name the functions, with the namespaces around them
            pair = table, trial + "/changes.patch"
            out += [pair] * (bool(small) and pair not in out)
        for n in names:
            name = n[len(level) + 1:]
            if n.startswith(level + "/"):
                first = source[level].get(name, [repo.OWN["src"] + name[3:]] if name.startswith("src/") else [])
                out += [(n, x) for x in [*first, *own.get(name, ())]]
    return out


def no_private_lines(names, left):
    """For manifest.py: stops if Git keeps a patch or functions.tsv with lines of a file of the source that Git leaves out.  Also
    stops if patches/ has other patches than its table: this tool would never take such a patch away.  names: all files.  left:
    those that Git leaves out"""
    rows, folder = {r["file"] for r in manifest.rows("patches/files.tsv")}, repo.ROOT / "patches"
    there = {p.relative_to(folder).as_posix()[:-len(".patch")] for p in folder.rglob("*.patch")}
    kept = collections.defaultdict(list)
    for n in rows | there:
        kept[repo.OWN["src"] + "/" + n].append("patches/%s.patch" % n)
    for level, r in levels().items():
        own = with_lines(r["trial"]) if r["trial"] != "-" else {}
        source = {n for n in names if n.startswith(level + "/src/")}
        whole = source <= left                              # such a rule is for the folder, and not for a private file in it
        for n, tables in own.items():
            for x in [repo.show(repo.real(n))] + [level + "/" + n] * (not whole):
                kept[x] += tables
        public = sorted({x for tables in own.values() for x in tables} - left)
        if source and whole and public:
            print("note: Git leaves out all of %s/src/, but it keeps %s, with lines of this source" % (
                level, " and ".join(public)))
    found = [(n, [x for x in kept[n] if x not in left]) for n in sorted(left & set(kept))]
    found = [(n, public[0]) for n, public in found if public]
    if found:
        (n, x), *others = found
        more = "".join("\n  %s: %s" % y for y in others[:SHOWN])
        raise SystemExit("Git leaves out %s, but it keeps %s, which has lines of it.\nNothing was written.  %s the rule of Git "
                         "away%s" % (n, x, "Delete this patch and its row in patches/files.tsv, or take" if
                                     x.startswith("patches/") else "Take", others and "\nThe same is true for %d more:%s" % (
                                         len(others), more) or ""))
    for n in sorted(there - rows):
        raise SystemExit("patches/files.tsv has no row for patches/%s.patch.\nNothing was written.  Delete this patch as well, "
                         "or put its row back" % n)
    for n in sorted(rows - there):
        raise SystemExit("patches/files.tsv has a row for patches/%s.patch, but there is no such file.\nNothing was written.  "
                         "Delete the row as well, or put the patch back" % n)


def show(title, names, what="file", limit=None):
    """Prints how many files there are, and their names, or only the first ones"""
    print("%s: %d %s%s" % (title, len(names), what, "" if len(names) == 1 else "s"))
    print("\n".join("  " + n for n in names[:limit]))
    if limit and len(names) > limit:
        print("  and %d more" % (len(names) - limit))


def conflicts(patches, a):
    """Says what to do about places that you and a patch have changed.  With --write: also write the files with both versions"""
    print("You and a patch in research/ have changed the same lines, or lines beside them.")
    if not a.write:
        show("conflicts", ["%s/changes.patch: %s" % x[:2] for x in patches.conflicts])
        print("With --write, this tool changes no file, but it writes both versions of these places into work/conflicts.")
        return 1
    folder = patches.save_conflicts()
    show("No file was changed.  Both versions of these places stand in", [
        repo.show(folder / Path(trial).name / name) for trial, name, _ in patches.conflicts])
    print("Yours stands behind <<<<<<<, the one of the patch behind =======.  Each file is for the source of another version:")
    for trial in sorted({x[0] for x in patches.conflicts}):
        print("    %s: %s" % (Path(trial).name, ", ".join(x for x, r in levels().items() if r["trial"] == trial)))
    print("Make it what this version shall have, and take the marks away.  If you only keep the lines of the patch, this\n"
          "version does not get your change.  ML4/src/ stays as it is.  Then start again:\n"
          "    python -I -B -X utf8 tools/level_folders.py --write --resolved %s%s" % (
              repo.quoted(repo.show(folder)), "".join(" --take " + x for x in a.take)))
    return 1


def lost(patches, a):
    """Names the functions that are gone, but behind which small functions stand.  Returns whether this stops --write"""
    show("Small functions stand behind these, but they are gone or have other names", [
        "%s, src/%s, line %d: %s\n      %d behind it.  The nearest place, line %d: %s" % (trial, f, *old, len(names), *new)
        for (trial, f, old, new), names in patches.lost.items()], "function")
    print("The lines are those of the closing braces in the source of the trial, before and after the change.\n"
          "A function between #if and #endif counts as gone.")
    if a.write and a.nearest:
        print("They get these places now.  functions.tsv keeps the functions where they stood at first in the column home.\n"
              "When such a function is back, they go back behind it.  The program of ML7 can be another one now, so build it.")
        return False
    print("Nothing was written.  Put the functions back, or start this again with --nearest to accept these places." if a.write
          else "--write stops here.  Put the functions back, or accept these places with --write --nearest.")
    return a.write


def put(path, source):
    """Makes one file from bytes or from another file.  None: takes it away, and the folders that are empty then"""
    p = repo.ROOT / path
    if source is None:
        p.unlink(missing_ok=True)
        while p.parent != repo.ROOT and p.parent.is_dir() and not any(p.parent.iterdir()):
            p = p.parent
            p.rmdir()
        return
    p.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(source, bytes):
        p.write_bytes(source)
    else:
        shutil.copyfile(source, p)


def lost_rules(pairs, known, left):
    """Stops if somebody has changed a file that this tool copies, and Git would take it now, but MANIFEST.tsv says that Git
    leaves it out: the copies would get its lines.  renew_patches.py does the same for the source, before it makes a patch.
    Returns the files that Git leaves out, but whose rows are old.  MANIFEST.tsv must know them at once, and not only behind
    manifest.py"""
    out = []
    for n in sorted({x for _, x in pairs if (repo.ROOT / x).is_file()}):
        old, now = known.get(n, {"git": "", "sha256": ""}), digest(repo.ROOT / n)
        if n in left and (old["git"], old["sha256"]) != ("no", now):
            out.append(n)
        if n not in left and old["git"] == "no" and old["sha256"] != now:
            raise SystemExit(renew_patches.NO_RULE % n)
    return out


def write(want, wrong, known, patches):
    """Makes the files of the list, and the patches that are out of date.  Stops if somebody else has changed one of the files.
    If an error stops it later, every file gets its old contents again."""
    pairs = made_of(["%s/%s" % (level, name) for level, files in want.items() for name in files], patches.changes)
    # this also stops here, and not behind the first file, if Git cannot help
    left = manifest.ignored([manifest.MANIFEST.name, *patches.files, *{n for pair in pairs for n in pair}])
    manifest.alike(pairs, left)
    manifest.tracked(left, pairs)
    private = lost_rules(pairs, known, left)
    changed = ["%s/%s" % (level, name) for level, name, what in wrong if what == "foreign"]
    if changed:
        show("Nothing was written.  This tool did not make these files, or somebody has changed them since", changed, limit=SHOWN)
        print(TO_DO)
        return 1
    if without_row(wrong):
        show("Nothing was written.  tools/levels/files.tsv has no rows for these files any more", without_row(wrong))
        print(NO_ROW)
        return 1
    todo = {**patches.files, **{"%s/%s" % (level, name): want[level].get(name) for level, name, _ in wrong}}
    lists = [manifest.MANIFEST.name, *(level + "/" + manifest.PACKAGE for level in want)]
    before = {n: (repo.ROOT / n).read_bytes() if (repo.ROOT / n).is_file() else None for n in [*todo, *lists]}
    try:
        for path, source in todo.items():
            put(path, source)
        digest_of_file.cache_clear()
        made = [n for n in [*todo, *patches.settled, *private] if (repo.ROOT / n).is_file()]
        rows = {n: r for n, r in known.items() if n not in todo and n not in patches.settled}
        now = manifest.save({**rows, **manifest.new_rows(made)})
        if compare(want, known)[0] or renewed(listed()).files:
            raise SystemExit("the folders are still not right.  Has another program changed them?")
    except BaseException:
        left = []
        for path, data in sorted(before.items(), key=lambda x: x[1] is not None):   # new files go first, that frees space
            try:
                p = repo.ROOT / path
                if (p.read_bytes() if p.is_file() else None) != data:
                    put(path, data)
            except OSError:
                left.append(path)
        if left:
            show("An error has stopped this.  These files could not get their old contents again", left)
        else:
            print("An error has stopped this.  All files are as they were before.")
        sys.stdout.flush()
        raise
    done = [n + (" is new" if before[n] is None else " is gone" if data is None else "") for n, data in patches.files.items() if
            data != before[n]]
    if done:
        show("patches and tables renewed", done, limit=SHOWN)
    for what, text in (("missing", "new"), ("old", "changed"), ("extra", "taken away")):
        names = ["%s/%s" % (level, name) for level, name, w in wrong if w == what]
        if names:
            show(text, names, limit=SHOWN)
    taken, lost = manifest.moved(known, now)                # manifest.py can only name the other ones
    if taken:
        show("Git takes these files now", taken, limit=SHOWN)
        print(manifest.PUT_BACK)
    if lost:
        show("Git leaves these files out now", lost, limit=SHOWN)
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true", help="make what is missing or out of date")
    ap.add_argument("--resolved", type=Path, metavar="FOLDER", help="the folder in which you have corrected the conflicts")
    ap.add_argument("--nearest", action="store_true", help="if functions are gone, accept the places shown for the small ones")
    ap.add_argument("--take", choices=[x for x in repo.LEVELS if x + "/src" != repo.OWN["src"]], action="append", default=[],
                    help="take over the changes that you have made in the source of this folder.  Repeat it for more folders")
    a = ap.parse_args()
    if (a.resolved or a.nearest or a.take) and not a.write:
        ap.error("--resolved, --nearest and --take only work together with --write")
    if (repo.ROOT / "TRIAL.txt").is_file():
        print("This is a trial copy.  It does not have these folders, so there is nothing to check.")
        return 0
    known, other = listed(), records()
    if a.write and other:
        print("\n".join(other) + "\nNothing was written.  First correct these records of the products.")
        return 1
    patches = renewed(known, a.resolved and a.resolved.resolve(), a.take)
    if patches.conflicts:
        return conflicts(patches, a)
    want = wanted(known, patches)
    for path, why in patches.odd.items():                   # such a file is right if this tool would write the same
        level, _, name = path.partition("/")
        if digest(want[level][name]) != digest(repo.ROOT / path):
            raise SystemExit(why)
    if patches.lost and lost(patches, a):
        return 1
    wrong, open_ = compare(want, known, patches.settled)
    todo = bool(wrong or patches.files)
    if a.write and todo and write(want, wrong, known, patches):
        return 1
    print("files that this tool makes: %s" % ", ".join("%s %d" % (level, len(files)) for level, files in want.items()))
    if open_:
        print("note: %d of them were not made again, because their sources are missing here: files that Git leaves out, or "
              "address tables" % open_)
    if not a.write:
        if patches.said:
            show("patches that do not fit ML4/src/ any more", patches.said, limit=SHOWN)
        for what, text in WORDS.items():
            names = ["%s/%s" % (level, name) for level, name, w in wrong if w == what]
            if names:
                show(text, names, limit=SHOWN)
    for x in patches.notes:
        print("note: " + x)
    gone = [x for x in repo.LEVELS if not (repo.ROOT / x / "product/PlantsVsZombies.exe").is_file()]
    print("\n".join(other) if other else "the records of the products fit the archived programs" if not gone else
          "the records of the products fit each other, but these programs are missing here and were not compared: %s" %
          ", ".join(gone))
    good = not other and (a.write or not todo)
    print("ok: all five folders are as this tool makes them" if good else "THE FOLDERS ARE NOT RIGHT.")
    if a.write and todo:
        print("Next: python -I -B -X utf8 tools/manifest.py --write")
    elif todo and any(what == "foreign" for _, _, what in wrong):
        print(TO_DO)
    elif without_row(wrong):
        print("tools/levels/files.tsv has no rows for files outside of src/ that are no longer needed.  " + NO_ROW)
    elif todo and not patches.lost:
        print("--write makes everything again that is missing or out of date.")
    return 0 if good else 1


if __name__ == "__main__":
    repo.run(main)
