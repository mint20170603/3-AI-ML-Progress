"""Prepares the databases of the original executable that the comparison tools read.

usage, from any folder: python -I -B -X utf8 tools/verify/original_db.py [--again]

Writes to work/original-db/:
    bindb.pkl     every instruction and jump table of the original's .text section
    funcs.pkl     function starts and ends, found from calls, pointers and padding
    srcdb.pkl     functions, addresses and constants read from the source tree
    funcmap.txt   the functions as text: start, size, how they are referenced, name from the source
    original.dis  the disassembly that the pairing tools read
The disassembler is llvm-objdump 15.  Other versions print operands in other ways, and the tools compare text.
The files are made once.  They are made again if the original, the source tree, a tool or the disassembler has changed,
or if one of them no longer has the recorded digest.  The original executable is only read as data and never run.
Several tools can use the files at the same time.  A tool that has to make them again waits until the others have ended.
fcmp.py only reads them.  It stops if they are missing or damaged, or if another version of the tools has made them.
"""
import contextlib
import ctypes
import hashlib
import io
import json
import msvcrt
import subprocess
import sys
from ctypes import wintypes
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import repo  # noqa: E402

FILES = ("bindb.pkl", "funcs.pkl", "srcdb.pkl", "funcmap.txt", "original.dis")
TOOLS = ("pe.py", "bindb.py", "funcs.py", "srcdb.py", "syms.py", "funcmap.py", "original_db.py")
SOURCE = (".cpp", ".h", ".inc", ".inl")            # the kinds of files that srcdb.py reads


def objdump(exe, out, raw_bytes):
    """Disassembles .text with the options that all tools expect."""
    tool = repo.need("llvm_bin") / "llvm-objdump.exe"
    cmd = [str(tool), "-d", "--x86-asm-syntax=intel", "--print-imm-hex", "--section=.text"]
    if not raw_bytes:
        cmd.append("--no-show-raw-insn")
    with open(out, "wb") as f:
        subprocess.run(cmd + [str(exe)], stdout=f, check=True)


def programs():
    """One digest over the original and all programs that make the databases."""
    h = hashlib.sha256(sys.version.encode())
    h.update(repo.sha256(repo.need("original_exe")).encode())
    for name in TOOLS:
        h.update(name.encode() + repo.sha256(HERE / name).encode())
    for p in sorted(repo.need("llvm_bin").iterdir()):
        if p.is_file() and p.suffix.lower() in (".exe", ".dll"):
            h.update(p.name.lower().encode() + repo.sha256(p).encode())
    return h.hexdigest()


def fingerprint():
    """Digests of everything that the databases depend on."""
    h, src = hashlib.sha256(), repo.need("src")
    for p in sorted(src.rglob("*")):
        if p.suffix.lower() in SOURCE and p.is_file():
            h.update(p.relative_to(src).as_posix().encode() + repo.sha256(p).encode())
    return {"programs": programs(), "source": h.hexdigest()}


def make(folder):
    import bindb
    import funcs
    import srcdb
    exe = str(repo.need("original_exe"))
    text = folder / "text.asm"
    objdump(exe, text, True)
    bindb.build(str(text), exe, str(folder / "bindb.pkl"), str(repo.path("llvm_bin") / "llvm-objdump.exe"))
    text.unlink()
    funcs.build(str(folder / "bindb.pkl"), exe, str(folder / "funcs.pkl"))
    srcdb.build(str(repo.path("src")), str(folder / "srcdb.pkl"))
    subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", str(HERE / "funcmap.py"), str(folder), exe,
                    str(folder / "funcmap.txt")], check=True, stdout=subprocess.DEVNULL)
    objdump(exe, folder / "original.dis", False)


def digests(folder):
    return {f: repo.sha256(folder / f) for f in FILES if (folder / f).is_file()}


class Lock:
    """A lock of the folder for this process.  Many can have it to read, but only one can have it alone.  Closing its file or the
    end of the process ends it."""
    ALONE, NOW, TAKEN = 2, 1, 33                        # two flags of LockFileEx, and its error if another process has the lock

    def __init__(self, folder):
        self.file = open(folder / "lock", "a+b")
        self.handle = wintypes.HANDLE(msvcrt.get_osfhandle(self.file.fileno()))
        self.kernel = ctypes.WinDLL("kernel32", use_last_error=True)

    def call(self, function, *args):
        place = (ctypes.c_uint64 * 4)()                 # an OVERLAPPED structure for the first byte
        return function(self.handle, *args, wintypes.DWORD(0), wintypes.DWORD(1), wintypes.DWORD(0), place)

    def take(self, alone):
        flags = self.ALONE if alone else 0
        if self.call(self.kernel.LockFileEx, wintypes.DWORD(flags | self.NOW)):
            return
        if ctypes.get_last_error() != self.TAKEN:
            raise ctypes.WinError(ctypes.get_last_error())
        print("another tool %s the databases of the original; waiting" % ("uses" if alone else "makes"), flush=True)
        if not self.call(self.kernel.LockFileEx, wintypes.DWORD(flags)):
            raise ctypes.WinError(ctypes.get_last_error())

    def release(self):
        """If this process has both locks, this ends the one that it has alone."""
        if not self.call(self.kernel.UnlockFileEx):
            raise ctypes.WinError(ctypes.get_last_error())


held = None                                             # the lock of this process, after the first ensure() or use()


@contextlib.contextmanager
def locked(folder):
    """A lock that this process keeps after the block, unless the block fails."""
    global held
    lock = Lock(folder)
    try:
        yield lock
    except BaseException:
        lock.file.close()
        raise
    held = lock


def record(folder):
    """What the databases were made from, or None if they are not complete or no longer as they were made."""
    try:
        have = json.loads((folder / "made-from.json").read_text(encoding="utf-8"))
        now = digests(folder)
        return have["inputs"] if len(now) == len(FILES) and have["outputs"] == now else None
    except (OSError, ValueError, KeyError, TypeError):
        return None


def current(folder, want):
    return record(folder) == want


def place():
    folder = repo.path("work") / "original-db"
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def ensure(again=False):
    """Returns the folder of the databases, after making them if necessary.  They stay as they are until this process ends.
    Later calls return the same files.  Only one thread of a process may call this."""
    folder = place()
    if held:
        if again:
            raise RuntimeError("this process uses the databases already")
        return folder
    want = fingerprint()

    def unchanged():                                    # after waiting and after making them: nothing may mix two states
        if fingerprint() != want:
            raise SystemExit("The original, the source, a tool or the disassembler changed while this command was running.\n"
                             "Run it again.")
    with locked(folder) as lock:
        lock.take(alone=False)
        unchanged()
        if again or not current(folder, want):
            lock.release()
            lock.take(alone=True)
            unchanged()
            if again or not current(folder, want):      # another tool can have made them in the meantime
                remake(folder, want, unchanged, again)
            lock.take(alone=False)
            lock.release()
    return folder


def remake(folder, want, unchanged, again):
    """Makes the databases.  The record comes last, and only if they are complete and nothing has changed since the start."""
    stamp = folder / "made-from.json"
    if stamp.exists():
        print("making the databases of the original again, as --again asks" if again else
              "the databases of the original are out of date or damaged; making them again", flush=True)
        stamp.unlink()
    else:
        print("making the databases of the original", flush=True)
    log = io.StringIO()
    with contextlib.redirect_stdout(log):
        make(folder)
    (folder / "log.txt").write_text(log.getvalue(), encoding="utf-8", newline="\n")
    unchanged()
    made = digests(folder)
    if len(made) < len(FILES):
        raise SystemExit("Not all databases of the original were made.  See %s" % repo.show(folder / "log.txt"))
    stamp.write_text(json.dumps({"inputs": want, "outputs": made}, indent=1) + "\n", encoding="utf-8", newline="\n")


def use():
    """For a tool that only reads the databases: returns the same folder, but never makes them.  The source can be newer."""
    folder = place()
    if not held:
        with locked(folder) as lock:
            lock.take(alone=False)
            have = record(folder)
            if not isinstance(have, dict) or have.get("programs") != programs():
                raise SystemExit("The databases of the original in %s are missing or damaged, or another version of the tools "
                                 "has made them.\nRun tools/verify/original_db.py, and then this command again."
                                 % repo.show(folder))
    return folder


if __name__ == "__main__":
    args = repo.arguments(__doc__, 0)
    if args not in ([], ["--again"]):
        sys.exit(__doc__)
    made = ensure(args == ["--again"])
    for name in FILES:
        print("%-13s %10d bytes" % (name, (made / name).stat().st_size))
