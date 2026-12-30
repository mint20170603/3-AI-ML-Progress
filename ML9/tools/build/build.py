"""Builds the product from the source of this folder with the compiler in toolchain/.

In the whole repository, the source is ML4/src/, and the product is the regular one (ML4).  A trial copy has its source in src/,
and so has each of the folders ML1, ML3, ML4, ML7 and ML9.  There, build.cmd starts this script and does the rest as well.

usage, from any folder:
    python -I -B -X utf8 tools/build/build.py                    build everything into a new folder work/build
    python -I -B -X utf8 tools/build/build.py --check            check the tools and the inputs, build nothing
    python -I -B -X utf8 tools/build/build.py --print-commands   print every command, build nothing
options:
    --name NAME   name of the output folder under work/ (default: build)
    --jobs N      number of compilers that run at the same time
    --link-log    let the first link write a detailed log (/VERBOSE) for tools/ml5/link_log.py; the image stays the same

Steps
  1. Compile the source files of units.tsv, 176 for the regular product: the precompiled header first, then the rest in parallel.
  2. Put the framework and third-party objects, 117 for the regular product, into sexyappframework.lib.
  3. Compile the resource script.
  4. Link the baseline image.  It keeps its relocation table (/FIXED:NO), which the verification tools need.
  5. Link the product: the same command without /FIXED:NO.
  6. Replace the icon and write the checksum, as was done for the original after linking.  The code and the data must equal the
     baseline's, and the headers of both files must fit.  Now the build is finished, and outputs.tsv records the files of the
     output folder.  Other tools use it to see that the files still belong together.  sources.tsv records the files of the
     source at the start of the build.
  7. Compare the product with the reference product, the archived one that the settings name, field by field.  If this file is
     missing, compare with its record in products.tsv.

The output folder is always new.  The tools never write to the source.  Nothing that was built is run.
Exit code: 0 all checks passed, 1 a step or a check failed, 2 built but the settings name no product to compare with.
After a change in the source, the product differs from the reference product, so step 7 ends with FAIL and exit code 1.  The build
is complete all the same.  The last lines say so and name the next command, tools/check_build.py.
units.tsv lists the source files in link order.  expected/build-commands.txt holds the commands that built
the reference product, in the format of --print-commands.
"""
import argparse
import codecs
import ctypes
import os
import re
import subprocess
import sys
import time
import uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import repo  # noqa: E402

SRC = repo.path("src")
VC8 = repo.path("vc8")
CL = VC8 / "VC/bin/cl.exe"
LINK = VC8 / "VC/bin/link.exe"
RC = VC8 / "VC/bin/rc.exe"

UNITS = HERE / "units.tsv"
CHECK = repo.ROOT / "tools/check_build.py"              # a folder that stands alone does not have it
NAME = "PlantsVsZombies"
LIBRARY = "sexyappframework"
PDB_PATH_IN_IMAGE = r"c:\Popcap\Lawn\releasefinal\PlantsVsZombies.pdb"
OUTPUTS, SOURCES = "outputs.tsv", "sources.tsv"
RECORD_HEAD = "path\tbytes\tsha256"
DEBUG_DATA = (".pdb", ".idb")       # not recorded: a helper process of the compiler can keep them open for some minutes
NOT_THE_BUILD = "files that are not as the build wrote them: %d, such as %s.  Build again."
# The compiler and the linker leave the debugging databases to the helper mspdbsrv.exe.  Without this name, all builds of
# a user share the one that is running, which can come from another folder.  With it, the first tool that needs the helper
# starts one from toolchain/.
SERVICE = "_MSPDBSRV_ENDPOINT_", "pvz-" + uuid.uuid4().hex

# ---------------------------------------------------------------------------------------------------------
# Compiler options.  The game and the framework of the original were separate projects with different options.
WARNINGS = ["/W3", "/wd4996", "/wd4482", "/wd4244"]
GAME = ["/GS-", "/GR-", "/D_CRT_SECURE_NO_DEPRECATE", "/D_VC80_UPGRADE=0x0700", "/D_MBCS"]
DEFINES = ["/DWIN32", "/DNDEBUG", "/D_WINDOWS", "/D_VISUALC_", "/D_JPEGLIB_", "/DTOD1051_NOINLINE=__declspec(noinline)"]
KINDS = {
    # third-party C code
    "c": ["/O2", "/GL", "/MT", "/GF", "/Gy"] + WARNINGS + ["/FAsc", "/Ob1"],
    # framework C++ code: run-time type information, stack checks, inlining only where asked, no debug information
    "framework": ["/O2", "/GL", "/MT", "/GR", "/EHsc", "/GF", "/Gy"] + WARNINGS + ["/FAsc", "/Ob1"],
    # one file of the game that was built with the options of the framework
    "drm": ["/O2", "/GL", "/MT", "/EHsc", "/GF", "/Gy"] + WARNINGS + ["/Zi", "/FAsc", "/Ob1", "/GR"],
    # the game: "pch" creates the precompiled header, "game" uses it, "plain" does not
    "pch": ["/O2", "/GL", "/MT", "/EHsc", "/GF", "/Gy"] + WARNINGS + ["/Zi", "/FAsc"] + GAME,
    "game": ["/O2", "/GL", "/MT", "/EHsc", "/GF", "/Gy"] + WARNINGS + ["/Zi", "/FAsc"] + GAME,
    "plain": ["/O2", "/GL", "/MT", "/EHsc", "/GF", "/Gy"] + WARNINGS + ["/Zi", "/FAsc"] + GAME,
}
LINK_OPTIONS = ["/LTCG", "/OPT:REF", "/DEBUG"]
SYSTEM_LIBS = ["winmm.lib", "wsock32.lib", "kernel32.lib", "user32.lib", "gdi32.lib", "winspool.lib", "comdlg32.lib",
               "advapi32.lib", "shell32.lib", "ole32.lib", "oleaut32.lib", "uuid.lib", "odbc32.lib", "odbccp32.lib",
               LIBRARY + ".lib", "wininet.lib"]          # the framework library stands between the system libraries


def load_units(table=UNITS):
    """The source files in the order of the link line: [(target, kind, source)]"""
    units, objects = [], set()
    for n, r in enumerate(repo.table(table, ("target", "kind", "source")), 2):
        name = object_name(r["source"]).lower()
        if r["target"] not in ("library", "image") or r["kind"] not in KINDS or not name or name in objects:
            raise SystemExit("%s, line %d: the target or the kind is unknown, or another line has the same object file" % (
                repo.show(table), n))
        objects.add(name)
        units.append((r["target"], r["kind"], r["source"]))
    if not units:
        raise SystemExit("%s has no source files" % repo.show(table))
    return units


def object_name(source):
    return re.sub(r"[/ ]", "_", source.rsplit(".", 1)[0])


# ---------------------------------------------------------------------------------------------------------
# Commands.  Every function returns the complete argument list, so that --print-commands shows what is run.
class Plan:
    def __init__(self, out, link_log=False):
        self.link_log = link_log
        self.out = Path(out)
        self.obj = self.out / "obj"
        self.final = self.out / "final"
        self.units = load_units()

    def compile(self, kind, source):
        name = object_name(source)
        cmd = [str(CL), "/nologo", "/c"] + KINDS[kind] + DEFINES
        cmd += ["/I" + str(SRC), "/I" + str(SRC / "SexyAppFramework")]
        if kind in ("pch", "game"):
            cmd += [("/Yc" if kind == "pch" else "/Yu") + "Precompile.h", "/Fp" + str(self.obj / (NAME + ".pch"))]
            cmd += ["/Fd" + str(self.obj / "vc80_game.pdb")]     # all users of the header share one PDB
        elif "/Zi" in cmd:
            cmd += ["/Fd" + str(self.obj / (name + ".pdb"))]
        cmd += ["/Fa" + str(self.out / "cod" / (name + ".cod"))]
        cmd += ["/Fo" + str(self.obj / (name + ".obj")), str(SRC / source)]
        return cmd

    def objects(self, target):
        return [str(self.obj / (object_name(s) + ".obj")) for t, _, s in self.units if t == target]

    def library(self):
        """The response file of the librarian."""
        return ["/NOLOGO", "/LTCG", "/OUT:" + str(self.out / (LIBRARY + ".lib"))] + self.objects("library")

    def resources(self):
        folder = SRC / "SexyAppFramework"
        return [str(RC), "/l", "0x409", "/dNDEBUG", "/i", str(folder), "/fo" + str(self.out / "LawnProject.res"),
                str(folder / "LawnProject.rc")]

    def link(self, final):
        """The response file of the linker, for the baseline image or for the product."""
        base = (self.final if final else self.out) / NAME
        args = ["/NOLOGO", "/SUBSYSTEM:WINDOWS", "/MACHINE:X86", "/OUT:%s.exe" % base, "/PDB:%s.pdb" % base,
                "/MAP:%s.map" % base] + LINK_OPTIONS
        if not final:
            args.append("/FIXED:NO")
            if self.link_log:
                args.append("/VERBOSE")
        args.append("/PDBALTPATH:" + PDB_PATH_IN_IMAGE)
        libs = [str(self.out / x) if x == LIBRARY + ".lib" else x for x in SYSTEM_LIBS]
        return args + self.objects("image") + [str(self.out / "LawnProject.res")] + libs


def environment(tool=None):
    """The environment of the tools: a few system variables, the folders of this toolchain and the name of the helper."""
    keep = ("SystemRoot", "SystemDrive", "TEMP", "TMP", "COMSPEC", "PATHEXT", "windir", "NUMBER_OF_PROCESSORS",
            "PROCESSOR_ARCHITECTURE", "USERPROFILE", "APPDATA", "LOCALAPPDATA", "ProgramFiles", "ProgramFiles(x86)",
            "ProgramData", "ALLUSERSPROFILE", "HOMEDRIVE", "HOMEPATH")
    env = {k: os.environ[k] for k in keep if k in os.environ}
    windows = os.environ.get("SystemRoot", r"C:\Windows")
    vc, sdk = VC8 / "VC", VC8 / "VC/PlatformSDK"
    env["PATH"] = ";".join(map(str, [VC8 / "Common7/IDE", vc / "bin", sdk / "Bin", windows + r"\System32", windows]))
    include = [vc / "include", sdk / "Include", SRC / "dx8sdk/include", SRC / "Sexy.TodLib"]
    if tool == RC:
        include.append(vc / "atlmfc/include")            # winres.h; no other tool has this folder
    env["INCLUDE"] = ";".join(map(str, include))
    env["LIB"] = ";".join(map(str, [vc / "lib", sdk / "Lib", SRC / "dx8sdk/lib"]))
    env.update([SERVICE])
    return env


def print_commands(link_log):
    """One command per line, with <SRC>, <OUT> and <VC8> in place of the folders of this computer."""
    plan = Plan("Q:\\output", link_log)

    def neutral(s):
        return s.replace(str(SRC), "<SRC>").replace(str(VC8), "<VC8>").replace("Q:\\output", "<OUT>")

    env = environment()
    for key in ("INCLUDE", "LIB"):
        print(neutral("set %s=%s" % (key, env[key])))
    for _, kind, source in sorted(plan.units, key=lambda u: (u[1] != "pch", object_name(u[2]).lower())):
        print(neutral("compile " + " ".join(plan.compile(kind, source)[1:])))
    for row in plan.library():
        print(neutral("library " + row))
    print(neutral("set-for-resource INCLUDE=" + environment(RC)["INCLUDE"]))
    print(neutral("resource " + " ".join(plan.resources()[1:])))
    for row in plan.link(False):
        print(neutral("link-baseline " + row))
    for row in plan.link(True):
        print(neutral("link-product " + row))


# ---------------------------------------------------------------------------------------------------------
def banner(tool, *args):
    """Starts a tool without input and returns its version line, or the reason why it did not start."""
    try:
        p = subprocess.run([str(tool), *args], env=environment(tool), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT)
    except OSError as e:
        return "cannot start: %s" % e
    lines = [x.strip() for x in p.stdout.decode("mbcs", "replace").splitlines() if "Version" in x]
    return lines[0] if lines else "no version line (exit code %08X)" % (p.returncode & 0xFFFFFFFF)


def hidden_ends():
    """["file, line"] where the compiler would miss the end of a line or of a comment.  Then it can leave out code without an
    error.  It reads a file without a byte order mark in the code page of Windows.  In those for Chinese, Japanese and Korean,
    the last byte of a character can form a pair with the byte behind it."""
    first, found = bytes(b for b in range(128, 256) if ctypes.windll.kernel32.IsDBCSLeadByte(b)), []
    if not first:
        return found
    pair = re.compile(b"[%s](.?)|." % first, re.S)
    kinds = ".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".hxx", ".inc", ".inl"
    for p in sorted(SRC.rglob("*")):
        data = p.read_bytes() if p.suffix.lower() in kinds and p.is_file() else b""
        if data.isascii() or data.startswith((codecs.BOM_UTF8, codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)):
            continue
        for n, line in enumerate(data.splitlines(keepends=True), 1):
            if any(m[1] == b"\n" or m[1] == b"*" and line[m.end():m.end() + 1] == b"/" for m in pair.finditer(line)):
                found.append("%s, line %d" % (repo.show(p), n))
    return found


def check():
    """Checks everything that can be checked without building.  Returns True if a build can start."""
    good = True

    def report(ok, text, problem=None):
        nonlocal good
        good = good and ok
        print("ok      " + text if ok else "PROBLEM " + (problem or text))

    report(os.name == "nt", "Windows (the compiler and the resource functions need it)")
    report(sys.version_info >= (3, 10), "Python %s (3.10 or later; tested with 3.12)" % sys.version.split()[0])
    for what, p in (("this folder", repo.ROOT), ("the output folder", repo.path("work"))):
        report(not repo.unfit(p) and len(str(p)) < 120,
               "the path of %s is short and has only ASCII characters, but no %% and no ; (%s)" % (what, p),
               "the path of %s must be short and have only ASCII characters, but no %% and no ; (%s)" % (what, p))
    for what, p in (("source", SRC), ("compiler", VC8)):  # other settings can name other folders
        if repo.unfit(p):
            report(False, "the path of the %s must have only ASCII characters, but no %% and no ; (%s)" % (what, p))
    if not good:
        return False
    missing = [s for _, _, s in load_units() if not (SRC / s).is_file()]
    report(not missing, "%d source files%s" % (len(load_units()), ", missing: " + ", ".join(missing[:5]) if missing else ""))
    hidden = hidden_ends()
    if hidden:
        report(False, "the compiler would miss the end of a line or of a comment, and leave out code without an error: %s.\n"
                      "        Save such a file as UTF-8 with a byte order mark" % "; ".join(
                          hidden[:5] + ["and %d more" % (len(hidden) - 5)] * (len(hidden) > 5)))
    extra = ["dx8sdk/include/ddraw.h", "dx8sdk/lib/dxguid.lib", "ImageLib/j2k-codec/j2k-codec.h", "SexyAppFramework/bass.h",
             "SexyAppFramework/fmod.h", "SexyAppFramework/LawnProject.rc", "Cursor13.cur", "PlantsVsZombies.gdf",
             "PlantsVsZombies.ico", "PlantsVsZombies.manifest", "PlantsVsZombies_vista.ico"]
    missing = [s for s in extra if not (SRC / s).is_file()]
    report(not missing, "third-party files and resources of the source%s" % (
        ": missing " + ", ".join(missing) if missing else " are present"))
    missing = [p for p in ("VC/include/string", "VC/atlmfc/include/winres.h", "VC/PlatformSDK/Include/WinResrc.h",
                           "VC/PlatformSDK/Include/Windows.h", "VC/lib/libcmt.lib", "VC/PlatformSDK/Lib/kernel32.lib")
               if not (VC8 / p).is_file()]
    report(not missing, "headers and libraries of the toolchain%s" % (
        ": missing " + ", ".join(missing) if missing else " are present"))
    for tool, version, args in ((CL, "14.00.50727.762", ()), (LINK, "8.00.50727.762", ()), (RC, "5.2.3690.0", ("/?",))):
        text = banner(tool, *args) if tool.is_file() else "not found"
        report(version in text, "%s: %s" % (repo.show(tool), text))
        if version not in text and tool.is_file():
            print("        If Windows reports a side-by-side error, install toolchain/redist/vcredist_x86.exe.")
    return good


def run(cmd, log, cwd, first=None):
    """Runs one tool, writes its output to a log file and returns (exit code, output)."""
    p = subprocess.run(cmd, env=environment(Path(cmd[0])), cwd=str(cwd), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT)
    text = p.stdout.decode("mbcs", "replace").replace("\r\n", "\n")
    with open(log, "w", encoding="utf-8", newline="\n") as f:
        f.write((first or " ".join(cmd)) + "\n" + text)
    return p.returncode, text


def stop(step, text, log):
    print("%s failed:" % step)
    for line in [x for x in text.splitlines() if re.search(r"\berror\b", x)][:12] or text.splitlines()[:12]:
        print("  " + line[:300])
    print("The whole output is in %s.  Nothing can be continued from here: correct the cause and start again." % repo.show(log))
    raise SystemExit(1)


def response_file(path, rows):
    with open(path, "w", encoding="mbcs") as f:
        for x in rows:
            f.write('"%s"\n' % x)
    return "@" + str(path)


def files_of(folder, record):
    """The files that a record lists, {path from the folder: path}: all except the record itself and the debugging databases."""
    return {p.relative_to(folder).as_posix(): p for p in sorted(folder.rglob("*"))
            if p.is_file() and p.suffix.lower() not in DEBUG_DATA and p != record}


def write_record(folder, record):
    """Writes the size and the SHA-256 of every file of a folder."""
    rows = ["%s\t%d\t%s" % (name, p.stat().st_size, repo.sha256(p)) for name, p in files_of(folder, record).items()]
    record.write_text("\n".join([RECORD_HEAD, *rows, ""]), encoding="utf-8", newline="\n")


def read_record(record):
    """{path: (size, SHA-256)}, or None if there is no record.  A damaged record stops the tool."""
    if not record.is_file():
        return None
    found, names = {}, set()
    lines = record.read_bytes().decode("utf-8", "replace").split("\n")
    good = lines[0] == RECORD_HEAD and lines[-1] == "" and len(lines) > 2
    for line in lines[1:-1]:
        m = re.fullmatch(r"([^\t\\:\ufffd]+)\t([0-9]+)\t([0-9a-f]{64})", line)
        good = good and m is not None and not {"", ".", ".."} & set(m[1].split("/")) and m[1].lower() not in names
        if not good:
            break
        names.add(m[1].lower())
        found[m[1]] = (int(m[2]), m[3])
    if not good:
        raise SystemExit("%s is damaged.  Build again." % repo.show(record))
    return found


def changes(folder, record):
    """Compares a folder with a record in both directions.  Returns a list like ["cod/a.cod (missing)"], or None without one."""
    known = read_record(record)
    if known is None:
        return None
    files = files_of(folder, record)
    return ([name + " (missing)" for name in known if name not in files]
            + [name + " (changed)" for name, (size, digest) in known.items()
               if name in files and (files[name].stat().st_size != size or repo.sha256(files[name]) != digest)]
            + [name + " (added)" for name in files if name not in known])


def changed_outputs(out):
    """The files of a finished build that are missing, changed or added since, or None if the folder has no record."""
    return changes(out, out / OUTPUTS)


def changed_sources(out):
    """The files of the source that are missing, changed or added since the build, or None if the folder has no record."""
    return changes(SRC, out / SOURCES)


def finished(folder):
    """The plan of a finished build.  Stops if its files are not the ones that the build wrote."""
    plan = Plan(Path(folder).resolve())
    changed = changed_outputs(plan.out)
    if changed is None:
        raise SystemExit("%s is not a finished build: it has no %s.  Use tools/build/build.py." % (repo.show(plan.out), OUTPUTS))
    if changed:
        raise SystemExit(NOT_THE_BUILD % (len(changed), changed[0]))
    absent = [x for x in (NAME + ".exe", NAME + ".map", "final/" + NAME + ".exe", SOURCES) if not (plan.out / x).is_file()]
    if absent:                                          # neither in the folder nor in its record
        raise SystemExit("%s is not a complete build: it has no %s.  Build again." % (repo.show(plan.out), absent[0]))
    return plan


def compare(product):
    """Compares the product with the archived one that the settings name, or with its record.  None: they name neither."""
    import final_image
    known = final_image.recorded(repo.CONFIG["product"]) if "product" in repo.CONFIG else None
    reference = repo.path("product_exe") if "product_exe" in repo.CONFIG else None
    if reference and reference.is_file():
        if known and (str(reference.stat().st_size), repo.sha256(reference)) != (known["bytes"], known["sha256"]):
            raise SystemExit("%s is not the archived product %s: its size or its SHA-256 is another one.\n"
                             "The build itself is complete, but it was not compared." % (repo.show(reference), known["product"]))
        return final_image.compare_with_reference(product, reference)
    if reference:
        print("The archived product is missing: %s" % repo.show(reference))
    return final_image.compare_with_record(product, known) if known else None


def build(out, jobs, link_log):
    """Builds into the new folder out.  Returns the exit code."""
    import final_image
    started = time.time()
    plan = Plan(out, link_log)
    for d in ("obj", "cod", "log", "final"):
        (out / d).mkdir()
    print("output folder: %s" % repo.show(out))
    write_record(SRC, out / SOURCES)

    def compile_one(unit):
        _, kind, source = unit
        rc, text = run(plan.compile(kind, source), out / "log" / (object_name(source) + ".log"), (SRC / source).parent)
        return source, rc, text

    first = [u for u in plan.units if u[1] == "pch"]
    rest = [u for u in plan.units if u[1] != "pch"]
    for unit in first:
        source, rc, text = compile_one(unit)
        if rc:
            stop("compiling " + source, text, out / "log")
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        results = list(pool.map(compile_one, rest))
    failed = [r for r in results if r[1]]
    if failed:
        stop("compiling " + ", ".join(r[0] for r in failed[:8]), "\n".join(r[2] for r in failed), out / "log")
    print("compiled %d files, %.0f s" % (len(plan.units), time.time() - started))

    # /LIB must stand on the command line itself: the linker does not accept it in a response file.
    rc, text = run([str(LINK), "/LIB", response_file(out / "lib.rsp", plan.library())], out / "lib.log", out)
    if rc:
        stop("the librarian", text, out / "lib.log")
    rc, text = run(plan.resources(), out / "rc.log", out)
    if rc:
        stop("the resource compiler", text, out / "rc.log")
    rc, text = run([str(LINK), response_file(out / "link.rsp", plan.link(False))], out / "link.log", out)
    if rc:
        stop("linking the baseline image", text, out / "link.log")
    print("linked the baseline image, %.0f s" % (time.time() - started))

    # The linker names library members "library:object".  The verification tools expect the object name alone.
    map_file = out / (NAME + ".map")
    raw = map_file.read_bytes()
    (out / (NAME + ".map.raw")).write_bytes(raw)
    map_file.write_bytes(raw.replace((LIBRARY + ":").encode("ascii"), b""))

    rc, text = run([str(LINK), response_file(plan.final / "link.rsp", plan.link(True))], plan.final / "link.log", plan.final)
    if rc:
        stop("linking the product", text, plan.final / "link.log")
    product = plan.final / (NAME + ".exe")
    ok = final_image.finish(out / (NAME + ".exe"), product, SRC / "PlantsVsZombies_vista.ico")
    changed = changed_sources(out)
    if changed:
        print("The source changed while the build was running: %d files, such as %s.  Nothing shows which state was compiled."
              % (len(changed), changed[0]))
        ok = False
    if ok:
        write_record(out, out / OUTPUTS)
    print("product: %s, %d bytes, SHA-256 %s" % (repo.show(product), product.stat().st_size, repo.sha256(product)))
    same = compare(product)
    if same is None and ok:
        print("total %.0f s: BUILT, NOT COMPARED.  The settings name no product to compare with." % (time.time() - started))
        return 2
    if ok and not same:
        print("The build itself is complete.  Only the comparison with the archived product fails, which is normal after a "
              "change in the source." + ("\nNext: python -I -B -X utf8 tools/check_build.py %s" % repo.quoted(repo.show(out))
                                         if CHECK.is_file() else ""))
    ok, own = ok and same, repo.own_source()
    other = "" if SRC.resolve() == own.resolve() else "  The source was %s, not %s/." % (repo.show(SRC), repo.show(own))
    print("total %.0f s: %s%s" % (time.time() - started, "PASS" if ok else "FAIL", other))
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="check the tools and the inputs, build nothing")
    ap.add_argument("--print-commands", action="store_true", help="print every command, build nothing")
    ap.add_argument("--name", default="build", help="name of the output folder under work/ (default: build)")
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 4) - 2), metavar="N",
                    help="number of compilers that run at the same time (default here: %(default)s)")
    ap.add_argument("--link-log", action="store_true", help="let the first link write a detailed log for tools/ml5/link_log.py")
    a = ap.parse_args()
    sys.stdout.reconfigure(line_buffering=True)         # each line appears at once, also in a file or in another program
    if a.jobs < 1:
        ap.error("--jobs must be at least 1")
    if a.print_commands:
        print_commands(a.link_log)
        return 0
    if not check():
        return 1
    if a.check:
        return 0
    return build(repo.new_work_dir(a.name), a.jobs, a.link_log)


if __name__ == "__main__":
    repo.run(main)
