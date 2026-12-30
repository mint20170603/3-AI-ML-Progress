"""Runs all static checks of ML3 and ML4 for a build of your own.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/check_build.py work/build        a build made with tools/build/build.py, two to three minutes

Three tools check different things, and a build passes only if all three find no difference:

    comparison  verify/verify.py       the functions with an address comment and where they lead, the machine code of the other
                                       functions that it can pair, texts, constants, initial values, exception tables, the
                                       fields of the file header, imports and resources
    pairing     verify/pair_all.py     the machine code of all functions, and where the entry point, their calls, their jumps
                                       and their addresses of code lead
    data        ml5/constant_data.py   all data, and where all other addresses lead: to data, to imports or to the file header.
                                       The places in the data that the header names

So verify.py alone is not enough.  For example, it does not notice when a function without an address comment calls another
function than in the original, or uses another variable or import.

If a check fails, the tool prints the lines that say why.  The data can only be checked after all functions are paired.  The
output of every tool goes to a new folder work/check-build/, and the tools make their own folders beside it.  Nothing is
compiled, and no image is run.  Exit code 0 means that all three checks passed.  Exit code 3 means that the build passes the
checks of ML3 but not those of ML4: the comparison is right in the rows of ML3, all functions are paired, and the data are the
same or only differ in exception tables with other states that name no action (exit code 3 of constant_data.py).  Whether the
program behaves like the original is another question, see "What still requires judgment" in docs/verification.md.
"""
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import repo  # noqa: E402

TOOLS = Path(__file__).resolve().parent
STEPS = (("comparison", "verify/verify.py"), ("pairing", "verify/pair_all.py"), ("data", "ml5/constant_data.py"))
PROBLEM = re.compile(r"  (-  |ML[34])  .{42} (?!ok )|(?P<places>Incomplete:.*|The data differ only .*| +\d+ [A-Z ,]{9,})$"
                     r"|[A-Z][A-Z ]{11,}|.*: (NO\b|[A-Z]+ [A-Z]+ [A-Z])")
PLACE = re.compile(r" +([0-9A-F]{6}\b|and \d+ more|(in the (build|original)|the exception table at)\b)")
MOST, WIDTH = 24, 330                                   # lines to show for one tool, and characters of a line
CHECKS = {                                              # rows of verify.py's results.tsv, up to ML4
    "-": ("recorded files of the build", "source of the build", "baseline image and product"),
    "ML3": ("annotated functions", "all functions", "literals used by paired functions", "static initializers"),
    "ML4": ("initialized data", "exception tables of paired functions", "exception tables of the whole image",
            "bytes in front of the PE header", "fields of the PE header", "imports", "resources")}
COMPARE = "To list every function and all data that differ from the regular build:\n"


def problems(text):
    """The lines that say what is wrong, or the last ones"""
    found, places = [], False
    for line in text.splitlines():
        m = PROBLEM.match(line)
        places = bool(m["places"]) if m else places and bool(PLACE.match(line))
        if m or places:
            found.append(line)
    found = found or text.strip().splitlines()[-6:] or ["no output"]
    return found[:MOST] + ["and %d more lines, see the log" % (len(found) - MOST)] * (len(found) > MOST)


def levels(folder, code):
    """Whether the comparison passed for ML3 and for ML4.  Its list must be complete, and it must fit its exit code."""
    path = folder / "results.tsv" if folder else None
    rows = [r.split("\t") for r in path.read_text(encoding="utf-8").splitlines()] if path and path.is_file() else []
    if rows[:1] != [["level", "check", "result", "figures"]] or any(len(r) != 4 for r in rows):
        return False, False
    lower = [r for r in rows[1:] if r[0] in CHECKS]
    if sorted(r[:2] for r in lower) != sorted([level, x] for level, names in CHECKS.items() for x in names):
        return False, False
    fourth = {r[2] for r in lower if r[0] == "ML4"}
    if any(r[2] != "ok" for r in lower if r[0] != "ML4") or not fourth <= {"ok", "differs"} or code != (fourth != {"ok"}):
        return False, False
    return True, fourth == {"ok"}


def main():
    args = repo.arguments(__doc__, 1)
    build = Path(args[0]).resolve()
    if len(args) > 1 or not build.is_dir():
        sys.exit("%s.  Give the folder of one finished build, for example work/build" % (
            "this tool checks one build at a time" if len(args) > 1 else "there is no folder %s" % build))
    program = build / "PlantsVsZombies.exe"
    if program.is_file() and not (build / "outputs.tsv").exists() and not (build / "obj").exists():
        sys.exit("%s has a program, but not the files of its build, so its functions and data cannot be compared.\n"
                 "This measures the program alone:\n    python -I -B -X utf8 tools/verify/check_levels.py %s" % (
                     repo.show(build), repo.quoted(repo.show(program))))
    out, pairs, failed, third, fourth = repo.new_work_dir("check-build"), None, [], False, False
    for name, tool in STEPS:
        if name == "data" and ("pairing" in failed or not pairs):
            third = fourth = False
            print("%-7s %-11s tools/%-22s needs the pairs of all functions" % ("not run", name, tool))
            continue
        started, more = time.time(), ["--pairs", str(pairs)] if name == "data" else []
        p = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", str(TOOLS / tool), "--build", str(build), *more],
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        text = p.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
        code = p.returncode if text.strip() else 1          # a tool that is empty ends with 0 as well
        (out / (name + ".log")).write_text(text, encoding="utf-8", newline="\n")
        made = re.search(r"^output folder: (.+)$", text, re.M)
        folder = repo.ROOT / made[1] if made else None
        if name == "comparison":
            good = third, fourth = levels(folder, code)
        else:
            pairs = pairs or folder
            good = code in ((0,) if name == "pairing" else (0, 3)), not code
            third, fourth = third and good[0], fourth and good[1]
        said = "ok" if good[1] else "ML3 ok" if good[0] else "FAILED"
        print("%-7s %-11s tools/%-22s %4.0f s%s" % (said, name, tool, time.time() - started,
                                                    "  output in " + made[1] if made else ""), flush=True)
        if code:
            failed.append(name)
            print("\n".join("        " + x[:WIDTH].rstrip() for x in problems(text)), flush=True)
    print("%s  Logs: %s" % ("All static checks of ML3 and ML4 passed." if fourth else
                            "All static checks of ML3 passed, but THOSE OF ML4 DID NOT." if third else
                            "THE BUILD DOES NOT PASS.", repo.show(out)))
    if failed and pairs and (pairs / "fpair.tsv").is_file():
        print(COMPARE + repo.compare_command(repo.quoted(repo.show(pairs))))
    return 0 if fourth else 3 if third else 1


if __name__ == "__main__":
    repo.run(main)
