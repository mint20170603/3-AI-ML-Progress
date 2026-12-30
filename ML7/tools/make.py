"""Makes the product of this folder: looks at the files, builds, compares the result, and puts it beside the files of the game.

usage:
    build.cmd [options]                                double-click it, or start it in a terminal
    python -I -B -X utf8 tools/make.py [options]       the same with a Python of your own, 3.10 or later
options:
    --check     look at the files and the compiler, build nothing
    --jobs N    number of compilers that run at the same time

The build uses nothing outside of this folder except Windows, the runtime of Visual C++ 2005 that the compiler itself needs, and
the folder for temporary files.  It never changes the source, the compiler or product/.  Every run makes new folders in work/.
If a name exists already, the new one gets a number, such as work/product-2.
    work/build/          the build with all its logs
    work/release-bytes/  only in the folder ML9: the program with the last bytes of the original
    work/product/        the result: your program, and copies of the files in product/ that the game needs
The program that was built is never started.
Exit code: 0 your program is the product of this folder, 1 something is missing, a step failed, or it is another program, 2 a
wrong option.
"""
import argparse
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "build")]
import repo  # noqa: E402
import build  # noqa: E402
import manifest  # noqa: E402

LEVEL = repo.OWN.get("level", "")
WHOLE = "original_exe" in repo.OWN                          # ML9: the last bytes come from the original
if WHOLE:
    import release_bytes  # noqa: E402
PROGRAM = build.NAME + ".exe"
# Where a build reads.  It can do without the archived product, the guides, and a Python that you may have yourself.
NEEDED = "src/", "tools/", "toolchain/vc8sp1/", "original/", "expected/"


def files():
    """Compares the folder with package.tsv.  Returns whether everything is there that a build needs."""
    print("%s: comparing this folder with %s" % (LEVEL, manifest.PACKAGE))
    missing, changed, extra = manifest.report(manifest.listed())
    if changed or extra:
        print("If you have changed these files yourself, the comparison at the end shows what this does.  If you have not, take "
              "them\nagain from where you got this folder.")
    good = True
    for git, text in (("no", "Git leaves out such files.  README.md says how to add them"),
                      ("yes", "Take them again from where you got this folder, or see README.md")):
        needed = [r["path"] for r in missing if r["git"] == git and r["path"].startswith(NEEDED)]
        if needed:
            print("PROBLEM a build needs %d of the missing files, such as %s.  %s." % (len(needed), needed[0], text))
            good = False
    if good and WHOLE:                                      # only the last step reads it, but nobody shall wait for that
        try:
            release_bytes.original_bytes()
        except SystemExit as e:
            print("PROBLEM %s.  Take the file again from where you got this folder." % e)
            good = False
    return good


def collect(program):
    """A new folder with the program and the other files of product/.  Returns it, and the names of those that are missing."""
    folder, missing = repo.new_work_dir("product"), []
    for name in manifest.listed():
        if name.startswith("product/") and name != "product/" + PROGRAM:
            source, target = repo.ROOT / name, folder / name[len("product/"):]
            if not source.is_file():
                missing.append(target.relative_to(folder).as_posix())
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
    shutil.copyfile(program, folder / PROGRAM)
    if repo.sha256(folder / PROGRAM) != repo.sha256(program):
        raise SystemExit("the copy of the program is damaged: %s" % repo.show(folder / PROGRAM))
    return folder, missing


def main():
    ap = argparse.ArgumentParser("build.cmd", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="look at the files and the compiler, build nothing")
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 4) - 2), metavar="N",
                    help="number of compilers that run at the same time (default here: %(default)s)")
    a = ap.parse_args()
    sys.stdout.reconfigure(line_buffering=True)
    if a.jobs < 1:
        ap.error("--jobs must be at least 1")
    if not LEVEL:
        raise SystemExit("this tool belongs into one of the folders %s.  Here, use tools/build/build.py" % ", ".join(repo.LEVELS))
    if not files() or not build.check():
        return 1
    if a.check:
        print("Everything that a build needs is here.")
        return 0
    out = repo.new_work_dir("build")
    right = build.build(out, a.jobs, False) == 0
    if not (out / build.OUTPUTS).is_file():
        print("The build is not complete, so there is no product.")
        return 1
    program = out / "final" / PROGRAM
    if WHOLE:                                               # this step has a check of its own, and it stops below ML7
        print()
        try:
            program, right = release_bytes.completed(program, True), True
        except SystemExit as e:
            print("%s\nSo the program stays as it was built, without any byte of the original." % e)
            right = False
    folder, missing = collect(program)
    print("\nYour program: %s" % (folder / PROGRAM))
    if right:
        print("It is the %s product: every byte %s." % (LEVEL, "is the same as in the original" if WHOLE else
                                                        "outside of the build fields is the same as in ours"))
    else:
        print("IT IS NOT THE %s PRODUCT, see above.  This is normal after a change in src/." % LEVEL)
    if missing:
        print("It cannot run yet, because files of the game are missing in product/: %s" % ", ".join(missing))
    return 0 if right else 1


if __name__ == "__main__":
    repo.run(main)
