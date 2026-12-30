"""Runs every check of this repository that needs no compilation, one after the other.

usage, from any folder:
    python -I -B -X utf8 tools/check_all.py            all checks, about three minutes
    python -I -B -X utf8 tools/check_all.py --list     prints the steps and stops

Each step is a separate tool with its own guide in docs/.  A step fails if its tool reports a problem or prints nothing,
because an empty tool ends without an error as well.  A line that a tool starts with "note:" is shown below its step.  The
output of every step goes to a new folder work/check-all/.  Nothing is compiled, and neither the game nor any other image is
run: the tools read the files as data.  "tools/build/build.py --check" starts the compiler, the linker and the resource
compiler only to read their version lines.
"""
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import repo  # noqa: E402

TOOLS = Path(__file__).resolve().parent
STEPS = [
    ("files", "every file has the recorded size and SHA-256", ["manifest.py"]),
    ("level folders", "ML1, ML3, ML4, ML7 and ML9 are as their tool makes them", ["level_folders.py"]),
    ("toolchain", "the compiler starts, and the files that it compiles are present", ["build/build.py", "--check"]),
    ("commands", "the build script gives the recorded commands", ["build/build.py", "--print-commands"]),
    ("sources", "the source and the copy in sources/ differ only in comments", ["build/compare_sources.py"]),
    ("comparison", "the regular build against the original, ML3 and ML4", ["verify/verify.py"]),
    ("pairing", "all functions paired, the archived table reproduced", ["verify/pair_all.py"]),
    ("references", "18,253 references from code to data", ["verify/static_refs.py"]),
    ("positions", "addresses and order, ML5 baseline", ["ml5/measure.py"]),
    ("link", "load order, imports and texts of the archived link, ML5", ["ml5/check_link.py"]),
    ("numbers", "the numbers of the names explain the load order, ML5", ["ml5/name_numbers.py"]),
    ("names", "the spelling of the names explains their order, ML5", ["ml5/name_order.py"]),
    ("texts", "each text belongs to the first object that uses it, ML5", ["ml5/string_users.py"]),
    ("data", "the build's data make all data of the original, ML5", ["ml5/constant_data.py"]),
    ("merging", "the merging of identical functions computed again", ["ml5/fold_replay.py"]),
    ("completed file", "the ML7 build with the release bytes of the original, ML9", ["build/release_bytes.py"]),
    ("levels", "direct checks of all builds, ML4 to ML9", ["verify/check_levels.py"]),
    ("tables", "the address tables against all builds and the source", ["check_tables.py"]),
]


def main():
    args = repo.arguments(__doc__, 0)
    if args == ["--list"]:
        for name, text, cmd in STEPS:
            print("%-14s %-66s tools/%s" % (name, text, " ".join(cmd)))
        return 0
    if args:
        sys.exit(__doc__)
    out = repo.new_work_dir("check-all")
    failed = []
    for name, text, cmd in STEPS:
        started = time.time()
        p = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", str(TOOLS / cmd[0])] + cmd[1:],
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=str(repo.ROOT))
        log = p.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
        good = p.returncode == 0
        if not log.strip():
            good, log = False, "This tool has printed nothing.  Is tools/%s empty?\n" % cmd[0]
        if name == "commands" and good:
            expected = (repo.ROOT / "expected" / "build-commands.txt").read_text(encoding="utf-8")
            good = log == expected
        (out / (name.replace(" ", "-") + ".log")).write_text(log, encoding="utf-8", newline="\n")
        print("%-6s %-14s %-66s %5.0f s" % ("ok" if good else "FAILED", name, text, time.time() - started), flush=True)
        if not good:
            failed.append(name)
        for line in log.splitlines() if good else log.splitlines()[-6:]:
            if not good or line.startswith("note:"):
                print("         " + line[:200], flush=True)
    print("%d of %d steps ok.  Logs: %s" % (len(STEPS) - len(failed), len(STEPS), repo.show(out)))
    return 1 if failed else 0


if __name__ == "__main__":
    repo.run(main)
