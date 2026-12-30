"""Paths shared by all tools in this repository.

Every tool imports this module, so no tool has a fixed path of its own.  The repository can be in any
folder.  Paths are read from tools/config.json and are relative to the root of the repository.

Use in a tool that is in tools/<area>/:

    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import repo

    exe = repo.path("original_exe")          # an absolute Path
    out = repo.new_work_dir("my-check")      # a new folder under work/

To use other files, copy config.json, edit the copy and set the environment variable REPO_CONFIG to it.

The key "baseline" names the archived build that all others are compared with.  expected/archive.tsv has the SHA-256 of its files.

Each of the folders ML1, ML3, ML4, ML7 and ML9 has a copy of this module and settings of its own, with the key "level".  The
tools there use nothing outside of that folder, so it can also stand alone in another place.  REPO_CONFIG has no effect there.
"""
import errno
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEVELS = "ML1", "ML3", "ML4", "ML7", "ML9"               # the folders that can build their product alone


def _load(file):
    try:
        config = json.loads(file.read_text(encoding="utf-8-sig"))
    except OSError as e:
        raise SystemExit("cannot read the configuration %s: %s" % (file, e.strerror))
    except ValueError as e:
        raise SystemExit("the configuration %s is not valid JSON: %s.\nWrite its folders with /, for example D:/pvz/src."
                         % (file, e))
    if not isinstance(config, dict) or not all(isinstance(v, str) for v in config.values()):
        raise SystemExit("the configuration %s must have one text for each key, as tools/config.json has" % file)
    return config


OWN_FILE = ROOT / "tools" / "config.json"
OWN = _load(OWN_FILE)                                    # the settings of this folder, whatever REPO_CONFIG names
ALONE = "level" in OWN                                   # these are the tools of one of the folders above
CONFIG_FILE = OWN_FILE if ALONE else Path(os.environ.get("REPO_CONFIG") or OWN_FILE)
CONFIG = OWN if CONFIG_FILE == OWN_FILE else _load(CONFIG_FILE)


def path(key):
    """The absolute path that config.json gives for a key."""
    if key not in CONFIG:
        raise SystemExit("%s has no key %r" % (CONFIG_FILE, key))
    p = Path(CONFIG[key])
    p = p if p.is_absolute() else ROOT / p
    if ALONE and ROOT not in p.resolve().parents:
        raise SystemExit("%s: %r leads out of this folder, but its tools use nothing outside of it" % (CONFIG_FILE, key))
    return p


def own_source():
    """The folder of the source that belongs to this folder, also if REPO_CONFIG names another one."""
    return ROOT / OWN["src"]


def real(name):
    """The file that a patch or a table names, counted from the root.  src/ stands for the folder of the source there."""
    return own_source() / name[4:] if name.startswith("src/") else ROOT / name


def level_folders():
    """The names of the folders here that can build their product alone.  A trial copy has none."""
    return [x for x in LEVELS if (ROOT / x / "tools" / "config.json").is_file()]


def need(key):
    """The same as path(), but stops with a clear message if the file or folder is missing."""
    p = path(key)
    if not p.exists():
        raise SystemExit("missing: %s (key %r in %s).\n%s says where it comes from." % (
            p, key, CONFIG_FILE, "README.md" if ALONE else "docs/prerequisites.md"))
    return p


def baseline():
    """The name of the archived build that the configuration describes."""
    if "baseline" not in CONFIG:
        raise SystemExit("%s has no key 'baseline'" % CONFIG_FILE)
    return CONFIG["baseline"]


def table(p, columns=None, keys=0, numbers=(), more=False):
    """The rows of a table, {column: text}.  A tab stands between two fields, and the first line has the names of the columns.

    columns: the names that must be there.  more: the table can have others beside them, in any order.  keys: how many of the
    first columns name a row.  numbers: the columns that must hold a whole number.  Behind the name of one that may also be
    empty stands a question mark.  A damaged table stops the tool: other columns, a row with too few or too many fields, a last
    line without an end, a column without a name, a field that is no number where one belongs, or two rows with the same name.
    Capital and small letters count as the same in the name of a row, as they do in the names of files on Windows.
    """
    def stop(line, text):
        raise SystemExit("%s, line %d: %s" % (show(p), line, text))

    try:
        lines = Path(p).read_text(encoding="utf-8-sig").split("\n")
    except UnicodeDecodeError:
        raise SystemExit("%s is not a text in UTF-8" % show(p)) from None
    names, rows, seen = lines[0].split("\t"), [], {}
    if not set(columns or ()) <= set(names) if more else names != list(columns or names):
        stop(1, "the columns must %s %s" % ("include" if more else "be", ", ".join(columns)))
    if "" in names:
        stop(1, "a column has no name")
    if len(set(names)) != len(names):
        stop(1, "two columns have the same name")
    if lines[-1]:
        stop(len(lines), "this last line has no end")
    for n, line in enumerate(lines[1:-1], 2):
        fields = line.split("\t")
        if len(fields) != len(names):
            stop(n, "the number of fields is %d instead of %d" % (len(fields), len(names)))
        name = tuple(x.lower() for x in fields[:keys])
        if name and seen.setdefault(name, n) != n:
            stop(n, "the same %s as in line %d" % (" and ".join(names[:keys]), seen[name]))
        rows.append(dict(zip(names, fields)))
        for column in numbers:
            text = rows[-1][column.rstrip("?")]
            if not re.fullmatch("0|-?[1-9][0-9]*", text) and (text or not column.endswith("?")):
                stop(n, "%r in the column %s is not a whole number" % (text, column.rstrip("?")))
    return rows


def recorded(key):
    """The SHA-256 that expected/archive.tsv has for a file or a result of the archived build."""
    rows = table(ROOT / "expected" / "archive.tsv", ("baseline", "key", "path", "sha256"), 2)
    found = [r["sha256"] for r in rows if (r["baseline"], r["key"]) == (baseline(), key)]
    if len(found) != 1:
        raise SystemExit("expected/archive.tsv has %d rows for the baseline %s and the key %s, but it needs one"
                         % (len(found), baseline(), key))
    return found[0]


def archived(key):
    """The same as need() for a file of the archived build, after a look at its SHA-256."""
    p = need(key)
    if sha256(p) != recorded(key):
        raise SystemExit("%s is not the file of the baseline %s in expected/archive.tsv" % (show(p), baseline()))
    return p


def show(p):
    """A path for messages: relative to the repository if it is inside it."""
    p = Path(p)
    try:
        return p.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return str(p)


def page_links(lines, name):
    """(index of the line, start, end) of the target of each link on a page.  lines: the page, name: its name for messages.
    Code can look like a link, so it is left out.  Links of other kinds than the two in the message stop the tool, because it
    would not notice if they led nowhere."""
    link = re.compile(r'(?<!\\)\]\(([^()<>\s]+)(?:[ \t]+"(?:\\.|[^"\\])*")?\)')
    block = ""                                              # the marks that have opened a block of code
    for i, line in enumerate(lines):
        marks = re.match(r" {0,3}(`{3,}(?!.*`)|~{3,})", line)
        if block:
            if marks and marks[1].startswith(block) and not line[marks.end():].strip(" \t"):
                block = ""
            continue
        if marks:
            block = marks[1]
            continue
        plain = re.sub(r"``.*?``|`[^`]*`", lambda m: "x" * len(m[0]), line)
        found = [m.span(1) for m in link.finditer(plain)]
        rest = link.sub(" ", plain)                         # without them: a path or a title may have src= or ]( in it
        if (re.search(r"(?<!\\)\]\(|^[\s>*+\-\d.)]*\[(?!\^)[^]]+\]:", rest) or        # other ways to write them, and HTML
                re.search(r"<[a-z][^<>]*\s(?:href|src)\s*=|<(?:a|img)\b[^<>]*$", rest, re.I)):
            raise SystemExit('%s:%d has a link that the tools here cannot follow.  Write it as [text](path) or '
                             '[text](path "title"), in one line' % (name, i + 1))
        yield from ((i, start, end) for start, end in found)
    if block:
        raise SystemExit("%s: a block of code has no end" % name)


def quoted(text):
    """A path or a name for a command line in PowerShell: with / instead of \\, and in quotation marks if it has a space or
    another special character.  If it has no $ and no `, other shells read it in the same way."""
    text = text.replace("\\", "/")
    if "$" in text or "`" in text:                      # PowerShell replaces them inside double quotation marks
        return "'%s'" % text.replace("'", "''")
    return text if re.fullmatch(r"[\w./:+-]+", text) else '"%s"' % text


def unfit(p):
    """The characters of a path with which nothing can be built.  The compiler does not keep % and other characters than ASCII
    in the paths of its listings, and ; separates the folders in the variables for the compiler."""
    return sorted({c for c in str(p) if not c.isascii() or c in "%;"})


def in_code_page(p):
    """The tools write the paths of this computer into the archived listings, in the system code page.  Can it hold this one?"""
    try:
        str(p).encode("mbcs" if os.name == "nt" else "ascii")
        return True
    except UnicodeEncodeError:
        return False


def arguments(description, least):
    """The command line of a small tool.  Prints its description and stops if help is wanted or something is missing."""
    args = sys.argv[1:]
    if {"-h", "--help"} & set(args):
        print(description)
        raise SystemExit(0)
    for x in args:
        if x.startswith("--") and not re.search(re.escape(x) + r"(?![\w-])", description):
            raise SystemExit("this tool has no option %s\n\n%s" % (x, description))
    if len([x for x in args if not x.startswith("--")]) < least:
        raise SystemExit(description)
    return args


# What compare_builds.py reads in the output of pair_all.py for a build
PAIRING = "PlantsVsZombies.exe", "PlantsVsZombies.map", "fpair.tsv", "raw.dis"


def compare_command(folder):
    """The command that lists all differences from the regular build, for a message"""
    here = path("base_exe").is_file() and path("base_map").is_file()
    return "    python -I -B -X utf8 tools/verify/compare_builds.py %s%s" % (folder, "" if here else (
        " --against OWN\nOWN is the folder that the step \"pairing\" printed for a regular build of your own.  "
        "The archived one is not here."))


def reason(e):
    """The text of an error.  It names a file that is missing or that cannot be read as the other messages do."""
    if not isinstance(e, OSError) or e.filename is None:
        return str(e)
    if isinstance(e, PermissionError) and Path(e.filename).is_dir():    # Windows refuses to open a folder as a file
        program = Path(e.filename) / "final/PlantsVsZombies.exe"
        return "a file is expected, but this is a folder: %s%s" % (
            show(e.filename), ".\nThe program file of this build is " + show(program) if program.is_file() else "")
    if isinstance(e, FileNotFoundError):
        return "missing: %s" % show(e.filename)
    return "cannot read or write: %s (%s)" % (show(e.filename), e.strerror)


def run(main):
    """Runs a tool and ends with its exit code.  A wrong file name gives one line instead of a traceback, and so does a program
    that the tool has started and that failed.  A note tells if the settings are not the usual ones.  Only the first tool prints
    it, not the ones that this one starts, because their output can be read by a tool."""
    if os.environ.get("REPO_CONFIG") and not os.environ.get("REPO_NOTED"):
        os.environ["REPO_NOTED"] = "1"
        print("note: REPO_CONFIG is set" + (
            ", but this folder always uses its own settings" if ALONE else
            ".  The settings come from %s, and the source is %s" % (show(CONFIG_FILE), show(ROOT / CONFIG.get("src", "src")))),
            file=sys.stderr, flush=True)
    try:
        sys.exit(main())
    except subprocess.CalledProcessError as e:
        sys.exit("%s ended with exit code %d" % (Path(e.cmd[0]).name, e.returncode))
    except OSError as e:
        if e.filename is None and e.errno != errno.ENOSPC:  # a full disk is no mistake of the tool
            raise
        sys.exit(reason(e))


def new_work_dir(name):
    """Creates work/<name>, or work/<name>-2, -3 and so on.  An existing folder is never reused."""
    if name in ("", ".", "..") or name != Path(name).name:
        raise SystemExit("not the name of a single folder: %r" % name)
    if unfit(name):
        raise SystemExit("the name of the folder must have only ASCII characters, but no %% and no ; (%s)" % name)
    base = path("work")
    base.mkdir(parents=True, exist_ok=True)
    n = 1
    while True:
        p = base / (name if n == 1 else "%s-%d" % (name, n))
        try:
            p.mkdir()
            return p
        except FileExistsError:
            n += 1


def twin_dir(folder):
    """Creates a new folder under work/ whose path has exactly as many characters as the given one.

    Objects contain a few paths of the folder in which they were compiled.  Only a path of the same length can replace one.
    """
    base = path("work")
    base.mkdir(parents=True, exist_ok=True)
    length = len(str(folder)) - len(str(base)) - 1
    for n in map(str, range(1, 1000)):
        if len(n) > length:
            break
        p = base / (("same-length-" * (length // 12 + 1))[:length - len(n)] + n)
        try:
            p.mkdir()
            return p
        except FileExistsError:
            pass
    raise SystemExit("no new folder under %s can have a path as long as %s.\nMake the build in a folder with a longer name."
                     % (base, folder))


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()
