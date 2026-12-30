"""Takes a change in ML4/src/ over into the patches that belong to this source.  level_folders.py uses this module.

    research/<trial>/changes.patch, files.tsv    the way from ML4/src/ to the source of another version
    research/<trial>/functions.tsv               only for ML7: where the small functions stand
    patches/<file>.patch, patches/files.tsv      the way from the upstream project to ML4/src/

If you change a file that such a patch changes as well, the patch does not fit any more.  The other level folders still have the
file as it was, or as the patch has made it from that, and its SHA-256 tells which one it is.  Git merges your change with the one
of the patch, and the patch is written again.  patches/ also gets a new patch if you change a file that was the one of the
upstream project until now, or if you add a file.

A small function stays behind the same function, also if that one has moved or has another head now.  If that one is gone,
somebody has to decide: level_folders.py stops then, or it takes the nearest place with --nearest.  In both cases, functions.tsv
gets one more column, home, with the whole head of the function where the small one stood at first, whatever happens to it later.
As soon as a function with this head is there again, once in the same block, the small one goes back behind it.  So if somebody
takes all changes back, in whatever order, the table is the old one again.  If the new places shall stay for good, take the
column home out of the table.

If you have changed the same lines as the patch, or lines beside them, only you can decide what is right.  Then nothing is written
except a new folder work/conflicts.  Its files have both versions of such a place, with the usual marks of Git.

If only one version shall have a change, somebody makes it in the source of its folder.  With --take, the patch of this folder is
written again, so that it leads from ML4/src/ to this source.

This module compares and merges lines.  It does not know what they mean, so build the other versions afterwards.
"""
import difflib
import hashlib
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "ml5")]
import fold_fill  # noqa: E402
import manifest  # noqa: E402
import repo  # noqa: E402
import trial_copy  # noqa: E402

UPSTREAM = "patches/files.tsv"
UNITS = "tools/build/units.tsv"
HOME = "home"                                               # one more column of functions.tsv, see above
MARKS = re.compile(rb"(?m)^(?:<{7} |>{7} |={7}\r?$)")
CONFLICTS = "conflicts.tsv"
COLUMNS = ("trial", "file", "yours", "before", "after")     # of this table: the SHA-256 of your version, and the two of files.tsv


NO_TEXT = ("%s is no text, so it cannot stand in a patch.\nIf it is one in UTF-16, save it as UTF-8 with a byte order mark.  "
           "Only a .rc file must not have this mark")
WAS_NO_TEXT = ("MANIFEST.tsv has a version of %s that is no text, so there can be no patch from it.\nIf you have added this file "
               "yourself, delete its five rows in MANIFEST.tsv and its copies in the other folders, and start again")
NO_RULE = ("MANIFEST.tsv says that Git leaves out %s, but no rule of Git does so now.\nNothing was written.  If this file shall "
           "stay out of Git, correct its rule.  If Git may have it now, docs/build.md\nsays what to do first")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def git(folder, *args):
    """Starts Git in a folder for temporary files, without the settings of a repository or of the user"""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_CEILING_DIRECTORIES=str(folder.parent))
    try:
        settings = [x for name in ("autocrlf", "safecrlf", "quotePath") for x in ("-c", "core.%s=false" % name)]
        return subprocess.run(["git", *settings, *args], cwd=folder, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE)
    except FileNotFoundError:
        raise SystemExit("A patch does not fit %s/ any more.  To renew it, this tool needs Git, and there is no git in the "
                         "search path" % repo.OWN["src"]) from None


def merged(mine, before, theirs, trial):
    """Your change and the one of a patch in one file, and the number of the conflicts"""
    with tempfile.TemporaryDirectory() as temp:
        for name, data in (("mine", mine), ("before", before), ("theirs", theirs)):
            (Path(temp) / name).write_bytes(data)
        labels = [x for name in (repo.OWN["src"], "before your change", trial) for x in ("-L", name)]
        p = git(Path(temp), "merge-file", "-p", *labels, "mine", "before", "theirs")
    if not 0 <= p.returncode <= 127:
        raise SystemExit("git merge-file failed: %s" % p.stderr.decode("utf-8", "replace").strip())
    return p.stdout, p.returncode


# ---------------------------------------------------------------------------------------------------------
# The parts of a patch as trial_copy.py reads them: [(number of lines in front of the part, [(sign, line)])]
def parts_of(old, new):
    """The change from one version of a file to another"""
    a, b = (trial_copy.LINE.findall(x.decode("latin-1")) for x in (old, new))
    text = "".join(x if x.endswith("\n") else x + "\n" + trial_copy.NO_NEWLINE + "\n"
                   for x in difflib.unified_diff(a, b, "a/file", "b/file"))
    return trial_copy.read_patch(text)[0].get("file", [])


def count(rows, sign):
    return sum(s == sign for s, _ in rows)


def counts(parts):
    """The numbers of the added and of the removed lines"""
    return tuple(str(sum(count(rows, sign) for _, rows in parts)) for sign in "+-")


def turned(parts):
    """The change back"""
    out, moved = [], 0
    for before, rows in parts:
        out.append((before + moved, [({"+": "-", "-": "+"}.get(sign, sign), x) for sign, x in rows]))
        moved += count(rows, "+") - count(rows, "-")
    return out


def text_of(changes):
    """The text of changes.patch for {file: (SHA-256 before or -, SHA-256 after, parts)}"""
    out = []
    for name in sorted(changes):
        (before, _, parts), shown = changes[name], name.encode("utf-8").decode("latin-1")   # as trial_copy.read_patch() reads it
        out.append("--- %s\n+++ b/%s\n" % ("/dev/null" if before == "-" else "a/" + shown, shown))
        moved = 0
        for at, rows in parts:
            sides = []
            for start, sign in ((at, "+"), (at + moved, "-")):
                n = len(rows) - count(rows, sign)
                sides.append("%d" % (start + 1) if n == 1 else "%d,%d" % (start + (n > 0), n))
            out.append("@@ -%s +%s @@\n" % tuple(sides))
            out += [s + (x if x.endswith("\n") else x + "\n" + trial_copy.NO_NEWLINE + "\n") for s, x in rows]
            moved += count(rows, "+") - count(rows, "-")
    return "".join(out).encode("latin-1")


def table_of(columns, rows):
    return "".join("\t".join(map(str, x)) + "\n" for x in [columns, *rows]).encode("utf-8")


def git_patch(name, old, new):
    """One file of patches/, as git diff writes it, and its parts"""
    with tempfile.TemporaryDirectory() as temp:
        for side, data in (("a", old), ("b", new)):
            if data is not None:
                p = Path(temp) / side / name
                p.parent.mkdir(parents=True)
                p.write_bytes(data)
        first = "a/" + name if old is not None else "/dev/null"
        p = git(Path(temp), "diff", "--no-index", "--no-color", "--no-ext-diff", "--no-prefix", "--full-index", "--", first,
                "b/" + name)
    head, _, rest = p.stdout.partition(b"\n")
    if p.returncode != 1 or not head.startswith(b"diff --git "):
        raise SystemExit("git diff failed for %s: %s" % (name, p.stderr.decode("utf-8", "replace").strip()))
    parts = trial_copy.read_patch(rest.decode("latin-1"))[0].get(name, [])
    if trial_copy.changed_file(name, old or b"", parts) != new:
        raise SystemExit("git diff gives no patch that leads to %s/%s" % (repo.OWN["src"], name))
    return ("diff --git a/%s b/%s\n" % (name, name)).encode() + rest, parts


def named(trial, run, *args):
    """run(*args).  An error also names the trial"""
    try:
        return run(*args)
    except SystemExit as e:
        raise SystemExit("%s: %s" % (trial, e)) from None


def small_table(path):
    """The rows of functions.tsv of a trial with small functions.  The column home is empty here if the file does not have it"""
    more = path.read_bytes().partition(b"\n")[0].rstrip(b"\r").endswith(b"\t" + HOME.encode())
    rows = [{HOME: "", **r} for r in repo.table(path, fold_fill.COLUMNS + (HOME,) * more, numbers=("block", "place", "line"))]
    for n, r in enumerate(rows, 2):
        if r["kind"] not in fold_fill.KINDS:
            raise SystemExit("%s, line %d: the kind must be one of %s, not %r" % (
                repo.show(path), n, ", ".join(fold_fill.KINDS), r["kind"]))
    return rows


def described(rows, places):
    """Whether these rows of functions.tsv are about a file with these places"""
    at = {str(k): (str(x[2]), fold_fill.tail(x[1])) for k, x in enumerate(places)}
    return all(at.get(r["place"]) == (r["line"], r["behind"]) for r in rows)


def whole(function):
    """A function of fold_fill.places() as the column home names it: its namespaces and its whole head.  The column behind only
    has the end of a long head"""
    return "".join("namespace %s{ " % (x and x + " ") for x in function[3]) + function[1]


def name_of(function):
    """The name of a function with its namespaces, without its type and its parameters"""
    return re.sub(r".*[\s*&]", "", function[1].partition("(")[0].rstrip()), function[3]


def lines_of(text, places):
    """For every function, the lines from the function in front to its end, without those that have no word"""
    ends = [0] + [x[0] for x in places]
    return [[x.strip() for x in text[a:b].split("\n") if re.search(r"\w", x)] for a, b in zip(ends, ends[1:])]


def small_ones(text):
    """({offset in the text without them: the small functions there}, the text of their tables) of a file in ML7/src/"""
    out, cut = {}, 0
    for m in fold_fill.OURS.finditer(text):
        out[m.start() - cut] = out.get(m.start() - cut, "") + m[0]
        cut += len(m[0])
    tables = fold_fill.OUR_TABLES.search(text)
    return out, tables[0] if tables else ""


def moved_places(old, new, homes):
    """({number of a function in the old text of a file: its number in the new one}, the same for those that nobody can be sure
    about).  homes: {number of a function in the old text: {the functions where its small ones stood at first, see whole()}}.

    A function is the same one, wherever it stands, if its whole head and its namespaces are there once in both texts.  Then its
    name counts in the same way, because its type or its parameters may have changed.  If one function is left between the same
    neighbours, it has another name now, but only if at least half of its lines are as before: it can also be a new function in
    the place of an old one.  In that case, or if several are left, but as many as before, their places are only likely.  A
    function of homes that was gone and is back is none with another name, unless the old one there gets its first name back."""
    sides, same, likely = [fold_fill.places(x) for x in (old, new)], {}, {}
    heads, names = [[whole(x) for x in xs] for xs in sides], [[name_of(x) for x in xs] for xs in sides]
    lines = [lines_of(*x) for x in zip((old, new), sides)]
    gone = {x for i, xs in homes.items() for x in xs if x != heads[0][i]}
    for keys, others in ((heads, ()), (names, gone)):
        used = set(same.values())
        a = {i: x for i, x in enumerate(keys[0]) if i not in same}
        b = {k: x for k, x in enumerate(keys[1]) if k not in used and heads[1][k] not in others}
        numbers, once = {x: k for k, x in b.items()}, [Counter(x.values()) for x in (a, b)]
        same.update({i: numbers[x] for i, x in a.items() if once[0][x] == once[1][x] == 1})
    back = {k: i for i, k in same.items()}
    a = [i if i in same else "old %d" % i for i in range(len(heads[0]))]
    b = [back.get(k, "new %d" % k) for k in range(len(heads[1]))]
    for _, i, j, k, m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        left, right = [x for x in range(i, j) if x not in same], [x for x in range(k, m) if x not in back]
        for x in list(left):
            first = [y for y in right if heads[1][y] in homes.get(x, ()) and heads[0][x] not in homes[x]]
            if len(first) == 1:
                same[x] = first[0]
                left.remove(x)
                right.remove(first[0])
        right = [y for y in right if heads[1][y] not in gone]
        if len(left) == len(right) == 1:
            alike = difflib.SequenceMatcher(None, lines[0][left[0]], lines[1][right[0]], autojunk=False).ratio() >= .5
            (same if alike else likely)[left[0]] = right[0]
        elif len(left) == len(right):
            likely.update(zip(left, right))
    return same, likely


# ---------------------------------------------------------------------------------------------------------
class Patches:
    """What the patches and their tables must be for ML4/src/ as it is now.

    changes    {trial: what trial_copy.changed_files() would read}
    files      {path: new contents} of the patches and tables that are out of date.  None: the file must go
    settled    files that are right as they are, but MANIFEST.tsv must have them as they are now: those that have no patch in
               patches/, or need none any more, because it is the only record of them, and those of taken
    taken      {trial: {file: what changes must have for it, None if it has no change any more}} of the versions with --take
    said       these patches with the files of the source that have changed, for people
    notes      what people should know about them
    heads      {trial: files with functions that have another head now, or other namespaces, and small functions behind them}
    odd        {path of a file of taken: what is wrong with its small functions}.  This is fine if the tool would write this file
    lost       {(trial, file, (line, head) of a function that is gone, the same of the nearest place): names of the small
               functions behind it}
    conflicts  [(trial, file, both versions in one file)]
    """

    def __init__(self, levels, known, resolved=None, take=()):
        """levels: the rows of levels.tsv by folder.  known: the rows of MANIFEST.tsv by path.  resolved: a folder work/conflicts
        in which somebody has corrected the files.  take: folders in whose source somebody has made a change for this version"""
        self.levels, self.known, self.solved, self.homes, self.odd = levels, known, {}, {}, {}
        self.files, self.lost, self.settled, self.said, self.notes, self.conflicts = {}, {}, [], [], [], []
        self.heads = defaultdict(set)
        self.old = {trial: named(trial, trial_copy.changed_files, repo.ROOT / trial) for trial in sorted(
            {r["trial"] for r in levels.values()} - {"-"})}
        self.taken = {}
        for level in take:
            self.taken.setdefault(levels[level]["trial"], {}).update(self.own_changes(level))
        for r in repo.table(resolved / CONFLICTS, COLUMNS, 2) if resolved else ():
            trial, name = r["trial"], r["file"]
            same = self.old.get(trial, {}).get(name, ())[:2] == (r["before"], r["after"])
            if not same or digest(self.now(name)) != r["yours"]:
                raise SystemExit("%s: your version or the patch in %s was changed after %s was made.  Start again without "
                                 "--resolved" % (name, trial, repo.show(resolved)))
            choice = resolved / Path(trial).name / name
            if not choice.is_file():
                raise SystemExit("missing: %s" % repo.show(choice))
            self.solved[trial, name] = choice.read_bytes()
            if MARKS.search(self.solved[trial, name]):
                raise SystemExit("%s still has the marks of a conflict" % repo.show(choice))
        self.changes = {trial: self.renewed(trial) for trial in self.old}
        if not self.conflicts:
            self.upstream()

    def now(self, name):
        p = repo.real(name)
        if not p.is_file():
            raise SystemExit("missing: %s\nIf it shall go for good, take it out of the patches in research/ and patches/, and "
                             "out of their tables, by hand" % repo.show(p))
        data = p.read_bytes()
        if b"UnusedE" in data and any(small_ones(data.decode("latin-1"))):
            raise SystemExit("%s has small functions, but these belong only into ML7/src/ and ML9/src/.  Is it a copy of a file "
                             "there?\nPut the old file back, and make only your own change in it" % repo.show(p))
        return data

    def before(self, name, want):
        """The version of a file with this SHA-256.  A copy is this version, or the patch of its folder has made it from that
        version.  Then the patch leads back to it."""
        if digest(self.now(name)) == want:
            return self.now(name)
        for level, row in self.levels.items():
            p = repo.ROOT / level / name
            if not p.is_file() or p == repo.real(name):
                continue
            data = p.read_bytes()
            if digest(data) == want:
                return data
            start, after, parts = self.old.get(row["trial"], {}).get(name, ("", "", []))
            if start == want:
                data = fold_fill.read(p).encode("latin-1")
                if digest(data) == after:
                    old = named(row["trial"], trial_copy.changed_file, name, data, turned(parts))
                    if digest(old) == want:
                        return old
        raise SystemExit("No level folder has %s as it was before your change, so its patches cannot be renewed.\n"
                         "The SHA-256 of that version is %s" % (name, want))

    def state(self, path):
        """(the contents of a file, None if it is not here, whether it is as MANIFEST.tsv has it).  A clone may lack some files"""
        p, record = repo.ROOT / path, self.known.get(path)
        if not p.is_file():
            return None, not record or record["git"] == "no"
        data = p.read_bytes()
        return data, bool(record) and digest(data) == record["sha256"]

    def own_changes(self, level):
        """What changes must have for the files that somebody has changed, added or taken away in the source of this folder"""
        trial, folder, out = self.levels[level]["trial"], repo.ROOT / level, {}
        if not self.known:
            raise SystemExit("missing: MANIFEST.tsv\nWithout it, nobody can say which files of %s/src/ were changed" % level)
        small = "functions" in trial_copy.registered(repo.ROOT / trial)["checks"].split()
        partners = [x for x, r in self.levels.items() if r["trial"] == trial and x != level]
        listed = [n[len(level) + 1:] for n in self.known if n.startswith((level + "/src/", level + "/" + UNITS))]
        here = ["src/" + n for n in manifest.inside(folder / "src", self.known)] + [UNITS] * (folder / UNITS).is_file()
        for name in sorted({*here, *listed}):
            path, base = "%s/%s" % (level, name), repo.show(repo.real(name))
            data, same = self.state(path)
            if same:
                continue
            mine, base_same = self.state(base)
            if data is None and mine is not None:
                raise SystemExit("missing: %s\nPut it back.  A patch in research/ cannot take a file of %s/ away" % (
                    path, repo.OWN["src"]))
            if mine is None and base in self.known:
                raise SystemExit("missing: %s\nWithout it, nobody can say what was changed in %s" % (base, path))
            if not base_same:
                raise SystemExit("%s and %s have both been changed.\nTake one of the changes back, start this again, then "
                                 "manifest.py --write, and make the other one afterwards" % (base, path))
            left = manifest.ignored([path, base, trial + "/changes.patch"])         # a patch has lines of both
            self.still_out((path, base), left)
            if trial + "/changes.patch" not in left and (path in left or mine is not None and base in left):
                raise SystemExit("%s is a file that Git leaves out.  Git keeps the patches, so they must not have lines of it.\n"
                                 "Put %s back.  %s" % (path if path in left else base, path, (
                                     "If you change %s instead, all versions get this change" % base) if path in left else
                                     "Then make the rule of Git fit all copies: begin it with **/src/.  Take it away only if\n"
                                     "everybody may read this file"))
            self.settled.append(path)
            for x in ("%s/%s" % (x, name) for x in partners):
                other, same = self.state(x)
                if other is None or same:                   # a missing file is made again
                    continue
                if other != data:
                    raise SystemExit("%s and %s have both been changed, but they are not the same now.\nThese folders have one "
                                     "patch.  Change only one of the files, and put the other one back" % (path, x))
                self.settled.append(x)
            if data is not None:
                if b"\0" in data:
                    raise SystemExit(NO_TEXT % path)
                data = self.without_small_ones(trial, name, path, data, mine) if small else data
            before = "-" if mine is None else digest(mine)
            out[name] = None if data == mine else (before, digest(data), parts_of(mine or b"", data))
        if not out:
            self.notes.append("nobody has changed %s/src/" % level)
        return out

    def without_small_ones(self, trial, name, path, data, mine):
        """The source in a file that somebody has changed in ML7/src/ or ML9/src/.  mine: the file of ML4/src/.  The tool writes
        the small functions and their tables again, so a change of them would be lost.  odd gets this file unless they are the old
        ones, behind the same functions, or gone together with their function"""
        text, (level, _, f), table = data.decode("latin-1"), path.partition("/src/"), trial + "/functions.tsv"
        (small, tables), plain, want, homes = small_ones(text), fold_fill.plain(text), {}, {}
        rows, odd, tables_fit = small_table(repo.ROOT / table), list(small.values()), not tables
        if any(f in (r["unit"], r["file"]) for r in rows):  # all other files have none
            named(level, fold_fill.places_in, repo.ROOT / level / "src", f)     # stops if the braces do not match
            old = mine or b""
            if name in self.old[trial]:
                old = named(trial, trial_copy.changed_file, name, old, self.old[trial][name][2])
            old = old.decode("latin-1")
            sides, made, last = [fold_fill.places(x) for x in (old, plain)], "", 0
            rows = [r for r in rows if r["file"] == f]
            if not described(rows, sides[0]):
                raise SystemExit("%s does not fit src/%s as it was before your change of %s" % (table, f, path))
            for r in rows:
                at = int(r["place"])
                want[at] = want.get(at, "") + " " + fold_fill.KINDS[r["kind"]][0].format(r["name"])
                homes.setdefault(at, set()).add(r[HOME] or whole(sides[0][at]))
            numbers, same = {x[0]: k for k, x in enumerate(sides[1])}, moved_places(old, plain, homes)[0]
            here = {piece: numbers.get(offset, -1) for offset, piece in small.items()}
            odd = [x for x, n in Counter(small.values()).items() if n > 1 or x not in want.values()]
            for at, piece in sorted(want.items()):          # the old file again, but with the tables of this one
                made, last, k = made + old[last:sides[0][at][0]] + piece, sides[0][at][0], here.get(piece)
                if k == -1 or at in same and same[at] != k:  # behind no function, behind another one, or gone alone
                    odd.append(piece)
            made, end, lines = made + old[last:], "\r\n" if "\r\n" in old else "\n", tables.splitlines()
            if lines:
                made += end.join([*lines, ""] if old.endswith("\n") else ["", *lines])
            tables_fit = digest(made.encode("latin-1")) == self.known[path]["sha256"]
        if odd or not tables_fit:
            names = sorted(set(re.findall(r"\w+(?=\(\) \{)", " ".join(odd))))
            what = "small functions: " + ", ".join(names[:5] + ["..."] * (len(names) > 5)) if names else (
                "the tables with the addresses of the small functions")
            self.odd[path] = ("%s: somebody has changed %s\nThis tool writes them again from %s, so this change would be lost.\n"
                              "Put them back.  If ML7 and ML9 shall have other small functions, change this table instead" % (
                                  path, what, table))
        return plain.encode("latin-1")

    def renewed(self, trial):
        """The changes of a trial from the present source on"""
        taken = self.taken.get(trial, {})
        changes = {k: x for k, x in {**self.old[trial], **taken}.items() if x}
        news = list(taken)
        for name, (before, after, parts) in self.old[trial].items():
            if name in taken:
                continue
            if before == "-":
                if repo.real(name).exists():
                    raise SystemExit("%s adds %s, but there is such a file in %s/ now" % (trial, name, repo.OWN["src"]))
                continue
            mine = self.now(name)
            if digest(mine) == before:
                continue
            self.left_out([name], trial + "/changes.patch")
            old = self.before(name, before)                 # a damaged patch stops here, or it would look right afterwards
            theirs = named(trial, trial_copy.patched, {name: (before, after, parts)}, lambda _: old)[name]
            data = self.solved.get((trial, name))
            if data is None:
                if b"\0" in mine:
                    raise SystemExit(NO_TEXT % repo.show(repo.real(name)))
                data, open_ = merged(mine, old, theirs, trial)
                if open_:
                    self.conflicts.append((trial, name, data))
                    continue
            news.append(name)
            if data == mine:                                # your change has brought the one of the patch as well
                del changes[name]
            else:
                changes[name] = digest(mine), digest(data), parts_of(mine, data)
        if news:
            rows = [(name, before, after, *counts(parts)) for name, (before, after, parts) in sorted(changes.items())]
            self.files[trial + "/changes.patch"] = text_of(changes)
            self.files[trial + "/files.tsv"] = table_of(trial_copy.FILES, rows)
            self.said += ["%s/changes.patch: %s" % (trial, name) for name in sorted(news)]
        if len(changes) != len(self.old[trial]):
            self.notes.append("%s/changes.patch is for %d files now.  README.md and README.zh-CN.md there can name another "
                              "number" % (trial, len(changes)))
        return changes

    def older(self, trial, f):
        """The other versions of a file without small functions, as the tools made them: first those of the same trial"""
        name = "src/" + f
        for level in sorted(self.levels, key=lambda x: self.levels[x]["trial"] != trial):
            p, record = repo.ROOT / level / name, self.known.get("%s/%s" % (level, name), {})
            if p.is_file() and p != repo.real(name) and digest(p.read_bytes()) == record.get("sha256"):
                yield fold_fill.read(p)
        if name in self.old[trial]:                         # no copy is left, but an older file and the patch lead to it
            change = self.old[trial][name]
            data = named(trial, trial_copy.patched, {name: change}, lambda _: self.before(name, change[0]))[name]
            yield data.decode("latin-1")

    def functions(self, trial, src, found, units):
        """The rows of functions.tsv of a trial with the places of its new source in the folder src.  found: fold_fill.blocks() of
        this source.  units: the names in its list of the units"""
        path, here = repo.ROOT / trial / "functions.tsv", {x[:2]: (unit, str(k)) for unit, k, xs in found for x in xs}
        rows, folders = small_table(path), [x for x, r in self.levels.items() if r["trial"] == trial]
        if not rows:
            raise SystemExit("%s lists no small functions, so %s would lose all of them.\nPut its rows back.  If this trial "
                             "shall have none, delete this file, and the word functions in research/bases.tsv" % (
                                 repo.show(path), " and ".join(x + "/src/" for x in folders)))
        if digest(path.read_bytes()) != self.known.get(repo.show(path), {}).get("sha256", digest(path.read_bytes())):
            had = sum(len(fold_fill.OURS.findall(p.read_bytes().decode("latin-1"))) for p in (
                repo.ROOT / folders[0] / "src").rglob("*.cpp"))
            self.notes.append("somebody has changed %s.  Small functions: %d in this table, %d in %s/src/ as it was" % (
                repo.show(path), len(rows), had, folders[0]))
        gone = sorted({r["unit"] for r in rows} - {unit for unit, _ in here.values()})
        if gone and gone[0] in units:
            raise SystemExit("%s has small functions for src/%s, but there is no function in this file now.  Put them back" % (
                repo.show(path), gone[0]))
        if gone:
            raise SystemExit("%s has small functions for src/%s, but the list of the units of this trial, %s, does not have\n"
                             "this file.  Put its line back" % (repo.show(path), gone[0], UNITS))
        for f in sorted({r["file"] for r in rows}):
            own, text = [r for r in rows if r["file"] == f], fold_fill.read(src / f)
            start = fold_fill.BLOCK_STARTS.get(f)
            if start and not any(x[1].startswith(start) for x in fold_fill.places(text)):
                raise SystemExit("A new block of small functions begins at one function of src/%s, but this one is gone or has\n"
                                 "another head now:\n    %s...\n--nearest cannot help here.  Put this head back, or change it in "
                                 "BLOCK_STARTS in tools/ml5/fold_fill.py\nas well." % (f, start))
            for old in self.older(trial, f):
                if old == text:                             # nothing has moved since these rows were written
                    break
                if described(own, fold_fill.places(old)):
                    self.move(trial, f, own, old, text, here)
                    break
            else:                                           # the rows may still fit, if somebody has put an old table back
                if not described(own, fold_fill.places(text)):
                    raise SystemExit("%s: no version of src/%s here fits its lines, so nobody knows where the small functions "
                                     "belong" % (repo.show(path), f))
                self.heads[trial].add(f)                    # nobody knows what they were
        fold_fill.check_places(rows, repo.show(path), found)
        self.homes[trial] = {}
        for r in rows:
            if r[HOME]:
                self.homes[trial].setdefault((r["file"], r["place"], r["kind"]), []).append(r[HOME])
        if self.homes[trial]:
            self.notes.append("small functions that do not stand behind the function where they stood at first: %d.  See the "
                              "column %s in %s" % (sum(map(len, self.homes[trial].values())), HOME, repo.show(path)))
        return rows

    def move(self, trial, f, rows, old, new, here):
        """Gives the rows of one file their new places.  old, new: the texts of this file.  here: the unit and the block of every
        place in the new source"""
        sides, homes, first, changed, again = [fold_fill.places(x) for x in (old, new)], {}, {}, {}, Counter()
        for r in rows:                                      # in this method, every row names the function where it stood at first
            r[HOME] = r[HOME] or whole(sides[0][int(r["place"])])
            homes.setdefault(int(r["place"]), set()).add(r[HOME])
        for k, x in enumerate(sides[1]):
            first.setdefault((whole(x), here.get((f, k))), []).append(k)
        same, likely = moved_places(old, new, homes)
        for r in rows:
            at, block = int(r["place"]), (r["unit"], r["block"])
            was, home, k = sides[0][at], first.get((r[HOME], block), ()), same.get(at)
            if len(home) == 1:                              # that function is here, or it is here again
                k = home[0]
                if r[HOME] != whole(was):
                    again[sides[1][k][1]] += 1
            elif here.get((f, k)) != block:                 # the function is gone, or it belongs to another block now
                head, k = was[1] + ("" if k is None else "  (in another block now)"), likely.get(at)
                near = [(m > at, abs(m - at), n) for m, n in {**likely, **same}.items() if here.get((f, n)) == block]
                if not near:
                    raise SystemExit("%s/functions.tsv: src/%s has no function left in the block of %s" % (trial, f, r["behind"]))
                if here.get((f, k)) != block:               # in front, so that they stay where they are in the order of the file
                    k = min(near)[2]
                self.lost.setdefault((trial, f, (was[2], head), (sides[1][k][2], sides[1][k][1])), []).append(r["name"])
            elif whole(was) != whole(sides[1][k]):
                changed.setdefault((was[1], sides[1][k][1]), []).append(r["name"])
            now = sides[1][k]
            if whole(was) != whole(now):
                self.heads[trial].add(f)
            r.update({"place": str(k), "line": str(now[2]), "behind": fold_fill.tail(now[1]),
                      HOME: "" if whole(now) == r[HOME] else r[HOME]})
        self.notes += ["src/%s: %s is %s now.  Small functions behind it: %d" % (f, a, b, len(names)) for (a, b), names in
                       changed.items()]
        self.notes += ["src/%s: %s is back, and so are the small functions behind it: %d" % (f, *x) for x in again.items()]

    def filled(self, trial, text):
        """text: functions.tsv after the small functions were written.  Their names are numbers in the order of the file.  At one
        place, all of one kind are alike, so it does not matter which of them get the column home."""
        name, homes = trial + "/functions.tsv", self.homes[trial]
        if homes:
            head, *rows = [x.split("\t") for x in text.split("\n")[:-1]]
            for x in rows:
                left = homes.get((x[2], x[3], x[5]))
                x.append(left.pop(0) if left else "")
            text = "".join("\t".join(x) + "\n" for x in [head + [HOME], *rows])
        old, new = (repo.ROOT / name).read_bytes(), text.encode()
        a, b = ({x.rstrip("\r\t") for x in t.decode().split("\n")[1:]} for t in (old, new))      # home is empty in most rows
        files = sorted({x.split("\t")[2] for x in a ^ b if x})
        # this table has the heads of functions.  Their namespaces go into the source, also if home keeps the first head here
        self.left_out(["src/" + f for f in sorted({*files, *self.heads[trial]})], name)
        if old != new:
            self.files[name] = new
            self.said += ["%s: src/%s" % (name, f) for f in files] or [name]

    def still_out(self, paths, left):
        """Stops if Git would take one of these new or changed files, although MANIFEST.tsv says that it leaves the file out.
        Somebody has lost the rule, or it does not work any more, and Git does not say so.  left: what Git leaves out now"""
        for n in sorted(paths):
            if n not in left and self.known.get(n, {}).get("git") == "no":
                raise SystemExit(NO_RULE % n)

    def left_out(self, names, kept=None):
        """Those of these new or changed files of the source that Git leaves out.  kept: a file that would get lines of them.
        This stops if Git keeps it"""
        own = {repo.show(repo.real(n)): n for n in names}
        left = manifest.ignored([*own] + [kept] * bool(kept)) if own else set()
        self.still_out(own, left)
        found = sorted(left & set(own))
        if found and kept and kept not in left:
            raise SystemExit("Git leaves out %s, but it keeps %s, which would get your change.\nPut the old file back, or take "
                             "the rule of Git away" % (found[0], kept))
        return [own[x] for x in found]

    def upstream(self):
        """Renews the files in patches/"""
        columns, own, start, news = manifest.TABLES[UPSTREAM][1].split(), repo.own_source(), repo.OWN["src"] + "/", []
        rows, there = {r["file"]: r for r in manifest.rows(UPSTREAM)}, set()
        if self.known:                                      # without MANIFEST.tsv, nobody knows which other files are new
            there = set(manifest.inside(own))
            self.notes += ["%s is gone, and patches/ does not say so.  Add that by hand" % n for n, r in self.known.items() if
                           n.startswith(start) and r["git"] == "yes" and n[len(start):] not in there | set(rows)]
        todo, private = {}, []                              # todo: {file: (contents or None, SHA-256 that it had, action)}
        for name in sorted(there | set(rows), key=str.lower):
            row, record = rows.get(name), self.known.get(start + name)
            action = row["action"] if row else "changed" if record else "added"
            if action == "removed":
                if (own / name).exists():
                    raise SystemExit("patches/%s.patch takes this file away, but %s has it.  Correct patches/ by hand" % (
                        name, start))
                continue
            if not row and record and record["git"] == "no":    # from other projects, see SOURCES.md, or one of your own
                if digest(self.now("src/" + name)) != record["sha256"]:
                    private.append("src/" + name)
                continue
            if action == "added" and not (own / name).exists():
                todo[name] = None, "-", action
                continue
            mine, want = self.now("src/" + name), row["sha256_after"] if row else record["sha256"] if record else "-"
            if digest(mine) != want:
                todo[name] = mine, want, action
        for name in self.left_out(private + ["src/" + n for n, x in todo.items() if x[0] is not None]):
            if name[4:] in rows:
                self.left_out([name], "patches/%s.patch" % name[4:])
                self.notes.append("Git leaves out %s%s and its patch" % (start, name[4:]))      # so it can have these lines
                continue
            self.notes.append("Git leaves out %s%s, so patches/ has no patch for it" % (start, name[4:]))
            todo.pop(name[4:], None)
        for name, (mine, want, action) in todo.items():
            row, path, old = rows.get(name), "patches/%s.patch" % name, None
            if mine is not None:
                old = self.before("src/" + name, want) if action == "changed" else None
                if b"\0" in mine:                           # a picture, or a text that an editor has saved in UTF-16
                    if row or mine[:2] in (b"\xff\xfe", b"\xfe\xff") or old is not None and b"\0" not in old:
                        raise SystemExit(NO_TEXT % (start + name))
                    self.notes.append("%s%s is no text, so patches/ has no patch for it" % (start, name))
                    self.settled.append(start + name)
                    continue
                if old is not None and b"\0" in old:
                    raise SystemExit(WAS_NO_TEXT % (start + name))
                if row and old is not None:
                    parts = trial_copy.read_patch((repo.ROOT / path).read_bytes().decode("latin-1"))[0].get(name, [])
                    old = trial_copy.changed_file(name, old, turned(parts))
                    if digest(old) != row["sha256_before"]:
                        raise SystemExit("%s does not lead back to the file of the upstream project" % path)
            if old == mine:                                 # the file is the one of the upstream project again, or it is gone
                self.files[path] = None
                self.settled.append(start + name)
                del rows[name]
                news.append(path + " goes away")
                continue
            self.files[path], parts = git_patch(name, old, mine)
            rows[name] = dict(zip(columns, (name, action, *counts(parts), "-" if old is None else digest(old), digest(mine))))
            news.append(path + ("" if row else " is new"))
        if news:
            self.files[UPSTREAM] = table_of(columns, [rows[n].values() for n in sorted(rows, key=str.lower)])
            self.said += news
        if any(x.endswith((" is new", " goes away")) for x in news):
            self.notes.append("there are %d patches in patches/ now.  README.md and README.zh-CN.md there name the number, "
                              "also in the commands" % len(rows))

    def save_conflicts(self):
        """Writes the files with conflicts into a new folder and returns it.  Those that somebody has corrected already go there
        as well, so that the next start has them all"""
        folder, rows = repo.new_work_dir("conflicts"), []
        for trial, name, data in [*self.conflicts, *((*k, v) for k, v in self.solved.items())]:
            p = folder / Path(trial).name / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
            rows.append((trial, name, digest(self.now(name)), *self.old[trial][name][:2]))
        (folder / CONFLICTS).write_bytes(table_of(COLUMNS, sorted(rows)))
        return folder


if __name__ == "__main__":
    print(__doc__)
