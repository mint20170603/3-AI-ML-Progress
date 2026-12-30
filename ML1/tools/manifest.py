"""Checks the files of this folder against MANIFEST.tsv.

usage, from any folder:
    python -I -B -X utf8 tools/manifest.py                       checks size and SHA-256 of every file, lists what is missing
    python -I -B -X utf8 tools/manifest.py --fill FOLDER [...]   looks for missing files in other folders and copies them here
    python -I -B -X utf8 tools/manifest.py --write               writes MANIFEST.tsv again after deliberate changes (needs Git)

--fill is for a folder that lacks files, for example because somebody has passed it on without the game.  Name the folders of
your own copies, such as the game, Visual Studio 2005 and a checkout of the upstream project.  Files are recognized by size
and SHA-256, so their names do not matter.  Existing files are never replaced, and nothing in the other folders is changed.

--write also prints which files are new in the list, which have changed and which are gone.  If the rules of Git have changed,
it names the files that Git takes now, and those that it leaves out now.  If a file that Git does not track is missing, as in a
clone, its row stays.

Each of the folders ML1, ML3, ML4, ML7 and ML9 has a list of its own, package.tsv.  It holds the rows of MANIFEST.tsv for that
folder, and --write makes it together with MANIFEST.tsv.  The copy of this tool in such a folder reads package.tsv and looks at
this one folder only, so it also works when the folder stands alone.  It has no --write.
tools/level_folders.py makes most of the files in these folders.  --write does not take in a file there that is not as this tool
makes it.  It stops instead, so that a change in a copy cannot get lost.

Exit code 0 means that every listed file is there and unchanged, and that the tables below fit.  Files that the list does not
have give a note, because nobody can say what they should contain.  A damaged MANIFEST.tsv stops the tool.

Columns of MANIFEST.tsv: path, bytes, sha256, git, group.
    git    "yes" if Git may track the file, "no" if .gitignore keeps it out.  A clone lacks the files with "no".
           docs/prerequisites.md says where missing files come from.
    group  what the file is.  SOURCES.md gives the origin and the terms for each group.
The folders work/, which hold everything that the tools write, are not listed, and neither is what Windows, editors and Python
write for themselves, such as Thumbs.db, *.suo and .vscode/.

The check also reads the tables that name archived files.  expected/archive.tsv must have one row for each baseline and key, no
key less and none more, the SHA-256 of MANIFEST.tsv and the path of the settings: tools/config.json, or tools/config-NAME.json
for an earlier baseline.
expected/samples.tsv must have a row with a known role for every program in a folder product/, and the size and SHA-256 of
MANIFEST.tsv.
research/bases.tsv must have one row for each folder of research/ with a patch, and a baseline whose settings are here.
"""
import collections
import functools
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import repo  # noqa: E402

PACKAGE = "package.tsv"
MANIFEST = repo.ROOT / (PACKAGE if repo.ALONE else "MANIFEST.tsv")
SKIP_FOLDERS = {".git", "work", "local", "out", "build"}        # at the root
CACHES = {"__pycache__", ".vs", ".vscode", ".idea"}     # in every folder, like the next ones.  .gitignore has the same names
SKIP_FILES = re.compile(r"Thumbs\.db|desktop\.ini|\.DS_Store|.*\.(?:pyc|suo|user|ncb|aps)", re.I)
NEW_SOURCE = re.compile(r"src(?:/[A-Za-z0-9_][A-Za-z0-9_.-]*)+[.](?:cpp|h)")
# The keys of expected/archive.tsv
ARCHIVED = {"original_exe", "product_exe", "base_exe", "base_map", "base_listings", "annotations", "first_pairs", "pairs",
            "ml5_figures", "link_figures", "fold/candidates.tsv", "fold/references.tsv"}
RESULTS = {"fold/summary.tsv", "fold/order.tsv", "fold/groups.tsv", "references"}      # what the tools compute: no file
# The roles in expected/samples.tsv.  tools/verify/check_levels.py checks every file with one of the first four.
BUILDS = {"regular-build": "regular build", "plain-build": "plain build", "trial-build": "trial build",
          "completed-build": "ML9 file"}
OTHERS = {"original", "linker-baseline"}
CHECKS = ("functions", "tables", "log", "levels")       # words in research/bases.tsv, explained in tools/ml5/trial_copy.py
# The tables that the tools compare with: how many of the first columns name a row, all columns, and those with numbers
COLUMNS = (1, "path bytes sha256 git group")            # MANIFEST.tsv
TABLES = {
    "expected/archive.tsv": (2, "baseline key path sha256", ""),
    "expected/exclusions.tsv": (1, "file_offset length kind field", "file_offset length"),
    "expected/metrics.tsv": (5, "sample_id reference_id rule_id level metric value unit denominator scope source",
                             "value denominator?"),
    "expected/samples.tsv": (1, "sample_id role bytes sha256 file", "bytes"),
    "expected/verification.tsv": (3, "baseline check figure value", "value"),
    "patches/files.tsv": (1, "file action lines_added lines_removed sha256_before sha256_after", "lines_added lines_removed"),
    "research/bases.tsv": (1, "trial baseline build checks product", ""),
}

PROGRAM = re.compile("[^/]+/product/.*[.]exe", re.I)
# The first matching rule names the group.  For a file in ML1, ML3 and so on, the name of that folder does not count.
GROUPS = [
    ("original/", "original game"),
    ("product/", "original game"),                      # but not the programs, see group_of
    ("toolchain/vc8sp1/", "compiler"),
    ("toolchain/redist/", "compiler runtime"),
    ("toolchain/llvm15/", "disassembler"),
    ("toolchain/python/", "Python"),
    ("python/", "Python"),
    ("src/dx8sdk/", "DirectX 8 SDK"),
    ("src/ImageLib/j2k-codec/", "J2K-Codec"),
    ("src/SexyAppFramework/bass", "BASS"),
    ("src/bass.dll", "BASS"),
    ("src/SexyAppFramework/fmod", "FMOD"),
    ("src/ImageLib/", "image libraries"),
    ("src/SexyAppFramework/ogg/", "Ogg Vorbis"),
    ("src/", "source"),
    ("sources/", "archived source"),
    ("patches/", "changes to upstream"),
    ("data/", "measured data"),
    ("expected/", "expected results"),
    ("research/", "research records"),
    ("licenses/", "license text"),
    ("tools/", "tool"),
    ("build.cmd", "tool"),
    ("docs/address-tables/", "address tables"),
    ("", "guide"),
]


def rows(name):
    """The rows of one of the TABLES.  Stops if the table is damaged, see repo.table."""
    keys, columns, numbers = TABLES[name]
    return repo.table(repo.ROOT / name, columns.split(), keys, numbers.split())


def all_settings():
    """[(path, settings)]: tools/config.json and the settings of the other baselines"""
    return [(p, json.loads(p.read_bytes()))
            for p in [repo.ROOT / "tools/config.json", *sorted((repo.ROOT / "tools").glob("config-*.json"))]]


@functools.lru_cache
def programs():
    """{path in small letters: group} of our programs, from expected/samples.tsv and the settings"""
    out = {config[k].lower(): "linker output" for _, config in all_settings() for k in ("base_exe", "base_map", "base_listings")}
    return {**out, **{r["file"].lower(): BUILDS[r["role"]] for r in rows("expected/samples.tsv") if r["role"] in BUILDS}}


def group_of(path):
    name = path.lower()
    if name in programs():
        return programs()[name]
    if PROGRAM.fullmatch(path):
        sys.exit("%s: expected/samples.tsv has no row for this program" % path)
    level, _, rest = path.partition("/")
    if level in repo.LEVELS:
        name = rest.lower()
        if name.startswith("docs/"):                    # the tables of this version.  docs/ at the root has the guides
            return "address tables"
    return next(group for start, group in GROUPS if name.startswith(start.lower()))


def new_sources(names, taken, look=True):
    """Why a trial of research/ cannot add files with these names.  An empty list means that it can.

    taken: the files that exist already, as the patches name them.  Windows does not tell small letters from capital ones.
    look: also look into the folder itself.  Not for a trial that starts from another source than the one of this folder.
    """
    found, taken = [], {x.lower() for x in taken}
    for name in names:
        if not NEW_SOURCE.fullmatch(name):
            found.append("%s: a new file must be a source file in src/" % name)
        elif name.lower() in taken or look and repo.real(name).exists():
            found.append("%s is a new file of the trial, but there is already one with this name" % name)
        taken.add(name.lower())
    return found


def order(path):
    """The order of the list: the files at the root first, small and capital letters mixed"""
    return path.count("/") > 0, path.lower(), path


def files():
    """Every file that belongs into the manifest, as a path relative to the root."""
    out = []
    stack, outputs = [repo.ROOT], [] if repo.ALONE else [repo.ROOT / x / "work" for x in repo.LEVELS]
    while stack:
        for p in stack.pop().iterdir():
            if p.is_dir():
                if not (p.name in CACHES or p.name in SKIP_FOLDERS and p.parent == repo.ROOT or p in outputs):
                    stack.append(p)
            elif p != MANIFEST and not SKIP_FILES.fullmatch(p.name):
                out.append(p.relative_to(repo.ROOT).as_posix())
    return sorted(out, key=order)


def inside(folder, known=()):
    """{path in this folder: file} of a folder with source files, without the ones that files() skips.  known: the paths of
    MANIFEST.tsv.  Stops if a name differs from the one there only in small and capital letters.  Windows takes both for one"""
    found, start = {p.relative_to(folder).as_posix(): p for p in folder.rglob("*") if p.is_file()}, repo.show(folder) + "/"
    names = {n.lower(): n for n in known if n.startswith(start)}
    for n in list(found):
        old = names.get((start + n).lower(), start + n)
        if SKIP_FILES.fullmatch(n.split("/")[-1]) or not CACHES.isdisjoint(n.split("/")):
            del found[n]
        elif old != start + n:
            sys.exit("%s%s: MANIFEST.tsv has this file as %s.\nGive it the old name again, with the same small and capital "
                     "letters" % (start, n, old))
    return found


def asked(*args, names=()):
    """The paths that a command of Git prints.  names: its input"""
    try:
        p = subprocess.run(["git", "-C", str(repo.ROOT), *args], input="\0".join(names).encode("utf-8"), stdout=subprocess.PIPE)
    except FileNotFoundError:
        sys.exit("This tool asks Git which files stay out of it, and there is no git in the search path")
    if p.returncode not in (0, 1):
        sys.exit("This tool asks Git which files stay out of it, and git %s has failed.  This folder must be a Git repository.\n"
                 "If it is none, run git init here first" % args[0])
    return set(x for x in p.stdout.decode("utf-8", "replace").split("\0") if x)


PUT_BACK = "If one of them shall stay out of Git, put its rule back before the next git add, and start this again."


def some(names):
    """Names for a message, each on its own line.  Of many, only the first 20, and the folders of the others"""
    more = ", ".join(sorted({n.split("/")[0] + "/" for n in names[20:]}))
    return "\n".join("  " + n for n in [*names[:20], *["... and %d more, in %s" % (len(names) - 20, more)] * bool(more)])


@functools.cache
def rules_are_there():
    """Stops if .gitignore or .gitattributes has lost its rules, or if a line of the rules is in UTF-16.  Git does not say so.  It
    would take files that shall stay out"""
    own = "".join(asked("rev-parse", "--git-path", "info/exclude")).strip()             # rules that a clone does not get
    for name, what in ((".gitignore", "take everything that the tools write, and all other files that shall stay out"),
                       (".gitattributes", "give the source other line ends in a clone"), (own, "")):
        p = repo.ROOT / name
        lines = [x.strip(b"\xef\xbb\xbf \t\r") for x in p.read_bytes().split(b"\n")] if p.is_file() else []
        if any(b"\0" in x for x in lines):
            sys.exit("%s has lines in UTF-16.  Git takes them for other rules, or for none, and does not say so.\nNothing was "
                     "written.  Write these lines again, and save the file as UTF-8.  In Windows PowerShell,\n> and >> write "
                     "UTF-16, but Add-Content does not" % name)
        if what and all(not x or x.startswith(b"#") for x in lines):
            sys.exit("%s is missing, or it has no rules.  Git would %s.\nNothing was written.  Put the contents of this file "
                     "back" % (name, what))


def moved(old, new):
    """(the files that Git takes now, the files that it leaves out now), both since the old rows.  old, new: {path: row}"""
    both = [(n, old[n]["git"], new[n]["git"]) for n in sorted(new, key=order) if n in old]
    return [n for n, a, b in both if (a, b) == ("no", "yes")], [n for n, a, b in both if (a, b) == ("yes", "no")]


def ignored(paths):
    """The paths that a rule of Git leaves out, also if Git already has one of these files"""
    rules_are_there()
    return asked("check-ignore", "--no-index", "-z", "--stdin", names=paths)


def tracked(left, pairs):
    """Stops if a rule leaves out a file that Git already has: one of the source, a patch, another file that level_folders.py
    copies, or such a copy.  A rule is only for files that Git does not have, so Git would get every change of this one.  The
    compiler, Python and the game do not count: nobody changes them.  left: the paths that a rule leaves out.  pairs: see
    alike()"""
    have = {n.lower() for n in asked("ls-files", "-z")}
    texts = {n for pair in pairs if pair[0].split("/")[1] not in ("toolchain", "python", "original") for n in pair}
    found = sorted((n for n in left if n.lower() in have and (
        "src" in n.split("/")[:2] or n.startswith("patches/") or n in texts)), key=order)
    if found:
        sys.exit("Git already has these files, so it takes their changes in spite of the rule that leaves them out:\n%s\n"
                 "Nothing was written.  Take the rule away, or take the files out of Git with git rm --cached.  They stay in "
                 "this\nfolder then.  Earlier commits keep the contents that they have%s" % (some(found), (
                     ".  For a whole folder, use git rm -r --cached") * (len(found) > 20)))


def alike(pairs, left):
    """Stops if Git leaves out a file, but not another one that is made from it.  Its contents would get into Git after all.
    pairs: [(file in ML1, ML3 and so on, or a table in research/, file that it is made from)], all as paths.  left: the paths
    that Git leaves out"""
    found = collections.defaultdict(list)
    for made, path in pairs:
        if path in left and made not in left:
            found[path].append(made)
    for path, made in found.items():
        if path.startswith(repo.OWN["src"] + "/"):
            sys.exit("Git leaves out %s, but not its copy %s.\nNothing was written.  A rule for a file of the source must fit "
                     "all copies, so begin it with **/src/" % (path, made[0]))
        sys.exit("Git leaves out %s, but not these files, which are made from it:\n%s\nNothing was written.  Take the rule "
                 "away, or write rules for these files as well.  If nothing in\nthem is private, they need no rule: just do not "
                 "add them to Git" % (path, some(made)))


def text_of(rows):
    """The text of MANIFEST.tsv or of a package.tsv with these rows, {path: row}"""
    columns = COLUMNS[1].split()
    return "".join("\t".join(r[c] for c in columns) + "\n"
                   for r in [dict(zip(columns, columns)), *(rows[n] for n in sorted(rows, key=order))])


def package(rows, level):
    """The text of the list of one folder, such as ML7: its rows of MANIFEST.tsv, without the name of the folder"""
    start = level + "/"
    inside = {n[len(start):]: r for n, r in rows.items() if n.startswith(start) and n != start + PACKAGE}
    return text_of({n: {**r, "path": n} for n, r in inside.items()})


def new_rows(names):
    """{path: row} of files as they are now"""
    columns, out = COLUMNS[1].split(), ignored(names)
    return {n: dict(zip(columns, (n, str((repo.ROOT / n).stat().st_size), repo.sha256(repo.ROOT / n),
                                  "no" if n in out else "yes", group_of(n)))) for n in names}


def save(rows):
    """Writes MANIFEST.tsv and every package.tsv from the rows of all other files.  Returns all rows."""
    lists = [x + "/" + PACKAGE for x in repo.level_folders()]
    rows = {n: r for n, r in rows.items() if n not in lists}
    for n in lists:
        (repo.ROOT / n).write_text(package(rows, n.split("/")[0]), encoding="utf-8", newline="\n")
    rows.update(new_rows(lists))
    MANIFEST.write_text(text_of(rows), encoding="utf-8", newline="\n")
    return rows


def write():
    if repo.ALONE:
        sys.exit("%s comes with this folder.  Only the whole repository can write it again." % PACKAGE)
    if repo.level_folders():
        import level_folders                            # it uses this module, so it cannot stand at the top
        wrong = level_folders.problems()
        if wrong:
            show("not right", wrong)
            sys.exit("Nothing was written.  First run tools/level_folders.py.  It says more, and it can make these files again.")
    old, names, present = listed() if MANIFEST.is_file() else {}, files(), {}
    for n in names:
        if present.setdefault(n.lower(), n) != n:
            sys.exit("Windows cannot tell the names of two files here apart: %s and %s" % (present[n.lower()], n))
    kept = {n: r for n, r in old.items() if n.lower() not in present and r["git"] == "no"}
    rows_here = new_rows(names)
    left = {n for n, r in rows_here.items() if r["git"] == "no"}
    pairs = level_folders.made_of(names) if repo.level_folders() else []
    alike(pairs, left)
    tracked(left, pairs)
    if repo.level_folders():
        level_folders.no_private_lines(names, left)
    new = save({**rows_here, **kept})
    print("%d files listed, %d of them stay out of Git" % (len(new), sum(r["git"] == "no" for r in new.values())))
    show("new in the list", [n for n in new if n not in old])
    both = {n: (old[n], new[n]) for n in new if n in old}
    show("changed", [n for n, (a, b) in both.items() if {**a, "git": ""} != {**b, "git": ""}])
    taken, lost = moved(old, new)
    show("Git takes this file now", taken)
    if taken:
        print(PUT_BACK)
    show("Git leaves this file out now", lost)
    show("no longer in the list", [n for n in old if n not in new])
    start = repo.OWN["src"] + "/"
    known = {r["file"] for r in rows("patches/files.tsv")} if repo.level_folders() else ()
    public = [n for n, r in new.items() if known and n.startswith(start) and n[len(start):] not in known and r["git"] == "yes" and
              old.get(n, r)["git"] == "no"]
    if public:
        show("note: Git takes these files now, but patches/ has no patch for them", public)
        print("If one of them is your own, or you have changed it, docs/build.md says how to get its patch.")
    if kept:
        print("note: %d of these files are missing here.  Git does not track them, so their rows stay as they were.\n"
              "If you have removed one of them for good, delete its row." % len(kept))
    return 0


def listed():
    """{path: row} of MANIFEST.tsv.  Stops at a row that write() cannot have written, such as one that leads to another folder."""
    if not MANIFEST.is_file():
        sys.exit("missing: " + MANIFEST.name)
    found = repo.table(MANIFEST, COLUMNS[1].split(), COLUMNS[0])
    groups = {group for _, group in GROUPS} | {*BUILDS.values(), "linker output", "trial"}
    for n, r in enumerate(found, 2):
        good = {"path": not re.search(r'[\\:*?"<>|]', r["path"]) and not {"", ".", ".."} & set(r["path"].split("/")),
                "bytes": re.fullmatch("0|[1-9][0-9]*", r["bytes"]), "sha256": re.fullmatch("[0-9a-f]{64}", r["sha256"]),
                "git": r["git"] in ("yes", "no"), "group": r["group"] in groups}
        for column, fine in good.items():
            if not fine:
                sys.exit("%s, line %d: %r cannot stand in the column %s" % (MANIFEST.name, n, r[column], column))
    return {r["path"]: r for r in found}


def tables(want):
    """What is wrong in the tables of files, samples and trials.  want: the rows of MANIFEST.tsv by path"""
    found, seen, settings = [], set(), {}
    for p, config in all_settings():
        settings.setdefault(config["baseline"], config)
        if p.name not in ("config.json", "config-%s.json" % config["baseline"]):
            found.append("%s: its baseline is %s" % (repo.show(p), config["baseline"]))
    for r in rows("expected/archive.tsv"):
        name = "expected/archive.tsv, %s %s: " % (r["baseline"], r["key"])
        seen.add((r["baseline"], r["key"]))
        if not re.fullmatch("[0-9a-f]{64}", r["sha256"]) or (r["path"] == "-") != (r["key"] in RESULTS):
            found.append(name + "not a SHA-256, or a path where none belongs, or none where one belongs")
        if r["path"] == "-":
            continue
        if r["path"] not in want or want[r["path"]]["sha256"] != r["sha256"]:
            found.append(name + "MANIFEST.tsv does not have this file with this SHA-256")
        config, fold = settings.get(r["baseline"]), r["key"].startswith("fold/")
        # A trial copy with an earlier baseline lacks the settings of the later one.
        if config and r["path"] != (config["ml5_data"] + "/" + r["key"] if fold else config.get(r["key"])):
            found.append(name + "the settings have another path")
    for name in settings:
        keys = {k for b, k in seen if b == name}
        for k in sorted(keys ^ (ARCHIVED | RESULTS)):
            found.append("expected/archive.tsv, %s %s: %s" % (name, k, "a key too many" if k in keys else "no row"))
    samples = rows("expected/samples.tsv")
    for r in samples:
        name, file = "expected/samples.tsv, %s: " % r["sample_id"], want.get(r["file"])
        if r["role"] not in {*BUILDS, *OTHERS}:
            found.append(name + "unknown role " + r["role"])
        if not file or (file["bytes"], file["sha256"]) != (r["bytes"], r["sha256"]):
            found.append(name + "MANIFEST.tsv does not have this file with this size and SHA-256")
    programs_there = {r["file"] for r in samples if r["role"] in BUILDS}
    if [r["role"] for r in samples].count("original") != 1:
        found.append("expected/samples.tsv must have one row for the original")
    found += ["%s: expected/samples.tsv has no row for this program" % n for n in want
              if PROGRAM.fullmatch(n) and n not in programs_there]
    found += ["expected/metrics.tsv, %s: expected/samples.tsv does not have it" % x
              for x in sorted({r["sample_id"] for r in rows("expected/metrics.tsv")} - {r["sample_id"] for r in samples})]
    trials = rows("research/bases.tsv")
    there = {n.rsplit("/", 1)[0] for n in want if n.startswith("research/") and n.endswith("/changes.patch")}
    found += ["research/bases.tsv, %s: only in one of the table and research/" % t
              for t in sorted(there ^ {r["trial"] for r in trials})]
    for r in trials:
        name = "research/bases.tsv, %s: " % r["trial"]
        if r["baseline"] not in settings:
            found.append(name + "no settings for " + r["baseline"])
        if not r["build"] or r["checks"] != "-" and not set(r["checks"].split()) <= set(CHECKS):
            found.append(name + "no name for the build, or an unknown check")
        if r["product"] != "-" and r["product"] not in programs_there:
            found.append(name + "expected/samples.tsv does not have its product " + r["product"])
    for level in sorted({n.split("/")[0] for n in want if n.endswith("/" + PACKAGE)} | set(repo.level_folders())):
        p = repo.ROOT / level / PACKAGE
        if p.is_file() and p.read_bytes() != package(want, level).encode():
            found.append("%s does not have the rows of MANIFEST.tsv for this folder" % repo.show(p))
    return found


def fill(folders):
    """Copies missing files from other folders if their size and SHA-256 are the recorded ones."""
    for d in folders:
        if not os.path.isdir(d):
            sys.exit("not a folder: %s" % d)
    want = collections.defaultdict(lambda: collections.defaultdict(list))        # size -> digest -> paths
    for n, r in listed().items():
        if not (repo.ROOT / n).exists():
            want[int(r["bytes"])][r["sha256"]].append(n)
    copied = 0
    for d in folders:
        for at, _, names in os.walk(d):
            for name in names:
                p = os.path.join(at, name)
                try:
                    size = os.path.getsize(p)
                    if size not in want or not want[size]:
                        continue
                    digest = repo.sha256(p)
                except OSError:
                    continue
                for n in want[size].pop(digest, []):
                    target = repo.ROOT / n
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(p, target)
                    if repo.sha256(target) != digest:
                        sys.exit("the copy is damaged: %s" % n)
                    copied += 1
    print("%d files copied" % copied)
    return check()


def show(title, names):
    for n in names[:20]:
        print("  %s: %s" % (title, n))
    if len(names) > 20:
        print("  ... and %d more" % (len(names) - 20))


def compare(want):
    """(rows of missing files, changed files, files that are not listed)"""
    have = set(files())
    missing, changed = [], []
    for n, r in want.items():
        p = repo.ROOT / n
        if n not in have:
            missing.append(r)
        elif p.stat().st_size != int(r["bytes"]) or repo.sha256(p) != r["sha256"]:
            changed.append(n)
    return missing, changed, sorted(have - set(want))


def report(want):
    """Prints what compare() finds, and returns it"""
    missing, changed, extra = compare(want)
    print("%d files listed, %d present and unchanged, %d changed, %d missing, %d not listed" % (
        len(want), len(want) - len(missing) - len(changed), len(changed), len(missing), len(extra)))
    show("changed", changed)
    show("not listed", extra)
    whole, gone = collections.Counter((r["group"], r["git"]) for r in want.values()), collections.defaultdict(list)
    for r in missing:
        gone[r["group"], r["git"]].append(r["path"])
    guide = "README.md" if repo.ALONE else "docs/prerequisites.md"
    for (group, git), names in sorted(gone.items()):
        print("  missing: %-20s %5d files%s" % (
            group, len(names), "" if git == "yes" else "  (not part of a Git clone, see %s)" % guide))
        if len(names) < whole[group, git]:              # the others of this group are here
            print("\n".join("      " + n for n in names[:20]) + ("\n      and %d more" % (len(names) - 20)) * (len(names) > 20))
    if extra:
        print("note: %s does not list %d files of this folder, so nothing was checked about them" % (MANIFEST.name, len(extra)))
    return missing, changed, extra


def check():
    want = listed()
    missing, changed, _ = report(want)
    wrong = [] if repo.ALONE else tables(want)          # a single folder does not have these tables, or only a part of them
    for text in wrong:
        print("  " + text)
    return 0 if not missing and not changed and not wrong else 1


def main():
    args = repo.arguments(__doc__, 0)
    if args == ["--write"]:
        return write()
    if args[:1] == ["--fill"] and args[1:]:
        return fill(args[1:])
    if args:
        sys.exit(__doc__)
    return check()


if __name__ == "__main__":
    repo.run(main)
