"""Records what the linker holds in memory while it merges identical functions.

usage, in the root folder of the repository:
    python -I -B -X utf8 tools/ml5/fold_capture.py --check       starts the linker without input: can it be observed?
    python -I -B -X utf8 tools/ml5/fold_capture.py work/build    links the objects of a finished build once more and records
options:
    --snap WHAT     stops at which all memory is saved: first (default), all, none, or names of stops separated by commas
    --mapped        save memory-mapped files too
    --timeout SEC   end the linker after this time (default 3600)

Why
  The linker sorts all candidates with a sort that does not keep the order of equal items.  Functions that it drops later
  take part as well.  So a log shows which member of a group was kept, but not why.  The data from before the sort are
  enough to compute every choice again.

What it does
  It starts the linker of the toolchain under the debugging interface of Windows and stops it at five places.  At a stop
  it reads registers and memory.  In the running process it changes one byte at each of these places and puts it back
  before the instruction runs.  The program file stays as it is.
  An object contains the path of its assembly listing, and the linker writes the listing there.  So the tool links copies of
  the objects and of the framework library, and gives them a listing path beside the copies.  They stand in a second new folder,
  such as work/same1 (about 110 MB), because its path must have the same length as that of the build.  Nothing needs this folder
  after the capture.  The files of the build are only read.  At the end, also after a failure, they are compared with the record
  of the build (outputs.tsv, which does not list .pdb and .idb files).

What it checks afterwards
    the image equals the baseline image of the build, except for the time stamp and the GUID
    the linker wrote one listing for each object that takes part, and they equal those of the build, except for the numbers
        of temporary names
    everything that fold_check.py checks: the stops, the saved memory, and the merging, computed again and compared with every
        list of candidates and every row of the log
  fold_export.py reads only the mode of this linker that a normal build uses, and only candidates that stand in the table of
  their module.  If a check fails for such a reason, the data are saved but the replay cannot use them.
  Without the memory of the first stop, for example with --snap none, nothing can be computed again.

Output, in a new folder work/fold-capture (about 140 MB, and more for a build with many new functions)
    inputs.tsv                        the objects and the library, with the digests of the originals and the copies
    link.log                          the detailed log, for link_log.py
    events.tsv                        one line for each stop, with the registers
    keys_<number>_<stop>.tsv          all candidates in the order of the linker, with the bytes of their records
    snap_<number>_<stop>.bin, .idx    the saved memory and the list of its blocks
    notes.txt                         what happened

Stops (addresses in link.exe 8.00.50727.762)
    45585B  pre_hash   the candidates are collected, their hashes are not computed yet
    455862  post_hash  the hashes are computed
    4558E2  pre_sort   before the sort of one bucket
    4558E8  post_sort  after it
    45598A  end        all groups are merged
"""
import argparse
import ctypes
import ctypes.wintypes as wt
import ntpath
import os
import re
import struct
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "build"), str(HERE)]
import build  # noqa: E402
import final_image  # noqa: E402
import fold_check  # noqa: E402
import link_log  # noqa: E402
import repo  # noqa: E402

if os.name != "nt" or ctypes.sizeof(ctypes.c_void_p) != 8:
    raise SystemExit("fold_capture.py needs Windows and a 64-bit Python")

LINKER = "16beda175e8e83f45187c0cd18eed06d0ec26a401d0bbc3544074c57eeebaff5"
# the byte that stands at each stop
STOP_BYTES = {"pre_hash": 0x8B, "post_hash": 0x83, "pre_sort": 0xFF, "post_sort": 0x8B, "end": 0x5F}
STOPS = {fold_check.STOPS[name]: (name, byte) for name, byte in STOP_BYTES.items()}
IMAGE_BASE = fold_check.IMAGE_BASE
BUCKETS, BUCKET_COUNT = fold_check.BUCKETS, 0x4B2D7C                        # global variables of the linker
CONTEXT, ROUND_LIMIT = fold_check.CONTEXT, 0x4A5304
USAGE_CODE = 1100                                                           # the linker ends with this code if it gets no input
LISTING = re.compile(rb"-Fa\0([^\0]*)\0")                                   # the path of the listing in an object
SOURCE_LINE = re.compile(rb"; \d+\s*:")                                     # a listing shows source lines as comments
TEMPORARY = re.compile(rb"(?<![\w$@?])(\$T|\$?[A-Za-z_]\w*\$)\d+(?![\w$@?])")    # $T1234 or _aName$1234

# ---------------------------------------------------------------------------------------------------------
# The debugging interface
k32 = ctypes.WinDLL("kernel32", use_last_error=True)

DEBUG_ONLY_THIS_PROCESS = 0x2
CREATE_UNICODE_ENVIRONMENT = 0x400
STARTF_USESTDHANDLES = 0x100
DBG_CONTINUE = 0x00010002
DBG_EXCEPTION_NOT_HANDLED = 0x80010001
EXCEPTION_DEBUG_EVENT, CREATE_THREAD_DEBUG_EVENT, CREATE_PROCESS_DEBUG_EVENT = 1, 2, 3
EXIT_THREAD_DEBUG_EVENT, EXIT_PROCESS_DEBUG_EVENT, LOAD_DLL_DEBUG_EVENT = 4, 5, 6
BREAKPOINT = (0x80000003, 0x4000001F)
SINGLE_STEP = (0x80000004, 0x4000001E)
MEM_COMMIT, MEM_MAPPED, MEM_IMAGE = 0x1000, 0x40000, 0x1000000
PAGE_NOACCESS, PAGE_GUARD = 0x01, 0x100
WOW64_CONTEXT_FULL = 0x00010007


class STARTUPINFOW(ctypes.Structure):
    _fields_ = [("cb", wt.DWORD), ("lpReserved", wt.LPWSTR), ("lpDesktop", wt.LPWSTR), ("lpTitle", wt.LPWSTR),
                ("dwX", wt.DWORD), ("dwY", wt.DWORD), ("dwXSize", wt.DWORD), ("dwYSize", wt.DWORD),
                ("dwXCountChars", wt.DWORD), ("dwYCountChars", wt.DWORD), ("dwFillAttribute", wt.DWORD),
                ("dwFlags", wt.DWORD), ("wShowWindow", wt.WORD), ("cbReserved2", wt.WORD),
                ("lpReserved2", ctypes.c_void_p), ("hStdInput", wt.HANDLE), ("hStdOutput", wt.HANDLE),
                ("hStdError", wt.HANDLE)]


class PROCESS_INFORMATION(ctypes.Structure):
    _fields_ = [("hProcess", wt.HANDLE), ("hThread", wt.HANDLE), ("dwProcessId", wt.DWORD), ("dwThreadId", wt.DWORD)]


class SECURITY_ATTRIBUTES(ctypes.Structure):
    _fields_ = [("nLength", wt.DWORD), ("lpSecurityDescriptor", ctypes.c_void_p), ("bInheritHandle", wt.BOOL)]


class EXCEPTION_RECORD(ctypes.Structure):
    _fields_ = [("ExceptionCode", wt.DWORD), ("ExceptionFlags", wt.DWORD), ("ExceptionRecord", ctypes.c_void_p),
                ("ExceptionAddress", ctypes.c_void_p), ("NumberParameters", wt.DWORD),
                ("ExceptionInformation", ctypes.c_void_p * 15)]


class EXCEPTION_DEBUG_INFO(ctypes.Structure):
    _fields_ = [("ExceptionRecord", EXCEPTION_RECORD), ("dwFirstChance", wt.DWORD)]


class CREATE_THREAD_DEBUG_INFO(ctypes.Structure):
    _fields_ = [("hThread", wt.HANDLE), ("lpThreadLocalBase", ctypes.c_void_p), ("lpStartAddress", ctypes.c_void_p)]


class CREATE_PROCESS_DEBUG_INFO(ctypes.Structure):
    _fields_ = [("hFile", wt.HANDLE), ("hProcess", wt.HANDLE), ("hThread", wt.HANDLE),
                ("lpBaseOfImage", ctypes.c_void_p), ("dwDebugInfoFileOffset", wt.DWORD),
                ("nDebugInfoSize", wt.DWORD), ("lpThreadLocalBase", ctypes.c_void_p),
                ("lpStartAddress", ctypes.c_void_p), ("lpImageName", ctypes.c_void_p), ("fUnicode", wt.WORD)]


class EXIT_PROCESS_DEBUG_INFO(ctypes.Structure):
    _fields_ = [("dwExitCode", wt.DWORD)]


class LOAD_DLL_DEBUG_INFO(ctypes.Structure):
    _fields_ = [("hFile", wt.HANDLE), ("lpBaseOfDll", ctypes.c_void_p), ("dwDebugInfoFileOffset", wt.DWORD),
                ("nDebugInfoSize", wt.DWORD), ("lpImageName", ctypes.c_void_p), ("fUnicode", wt.WORD)]


class DEBUG_UNION(ctypes.Union):
    _fields_ = [("Exception", EXCEPTION_DEBUG_INFO), ("CreateThread", CREATE_THREAD_DEBUG_INFO),
                ("CreateProcessInfo", CREATE_PROCESS_DEBUG_INFO), ("ExitProcess", EXIT_PROCESS_DEBUG_INFO),
                ("LoadDll", LOAD_DLL_DEBUG_INFO), ("pad", ctypes.c_byte * 160)]


class DEBUG_EVENT(ctypes.Structure):
    _fields_ = [("dwDebugEventCode", wt.DWORD), ("dwProcessId", wt.DWORD), ("dwThreadId", wt.DWORD), ("u", DEBUG_UNION)]


class WOW64_FLOATING_SAVE_AREA(ctypes.Structure):
    _fields_ = [("ControlWord", wt.DWORD), ("StatusWord", wt.DWORD), ("TagWord", wt.DWORD), ("ErrorOffset", wt.DWORD),
                ("ErrorSelector", wt.DWORD), ("DataOffset", wt.DWORD), ("DataSelector", wt.DWORD),
                ("RegisterArea", ctypes.c_byte * 80), ("Cr0NpxState", wt.DWORD)]


class WOW64_CONTEXT(ctypes.Structure):
    _fields_ = [("ContextFlags", wt.DWORD), ("Dr0", wt.DWORD), ("Dr1", wt.DWORD), ("Dr2", wt.DWORD), ("Dr3", wt.DWORD),
                ("Dr6", wt.DWORD), ("Dr7", wt.DWORD), ("FloatSave", WOW64_FLOATING_SAVE_AREA),
                ("SegGs", wt.DWORD), ("SegFs", wt.DWORD), ("SegEs", wt.DWORD), ("SegDs", wt.DWORD),
                ("Edi", wt.DWORD), ("Esi", wt.DWORD), ("Ebx", wt.DWORD), ("Edx", wt.DWORD), ("Ecx", wt.DWORD),
                ("Eax", wt.DWORD), ("Ebp", wt.DWORD), ("Eip", wt.DWORD), ("SegCs", wt.DWORD), ("EFlags", wt.DWORD),
                ("Esp", wt.DWORD), ("SegSs", wt.DWORD), ("ExtendedRegisters", ctypes.c_byte * 512)]


class MEMORY_BASIC_INFORMATION(ctypes.Structure):
    _fields_ = [("BaseAddress", ctypes.c_void_p), ("AllocationBase", ctypes.c_void_p), ("AllocationProtect", wt.DWORD),
                ("PartitionId", wt.WORD), ("RegionSize", ctypes.c_size_t), ("State", wt.DWORD),
                ("Protect", wt.DWORD), ("Type", wt.DWORD)]


assert ctypes.sizeof(WOW64_CONTEXT) == 716

k32.CreateProcessW.argtypes = [wt.LPCWSTR, wt.LPWSTR, ctypes.c_void_p, ctypes.c_void_p, wt.BOOL, wt.DWORD,
                               ctypes.c_void_p, wt.LPCWSTR, ctypes.POINTER(STARTUPINFOW),
                               ctypes.POINTER(PROCESS_INFORMATION)]
k32.CreateProcessW.restype = wt.BOOL
k32.WaitForDebugEvent.argtypes = [ctypes.POINTER(DEBUG_EVENT), wt.DWORD]
k32.WaitForDebugEvent.restype = wt.BOOL
k32.ContinueDebugEvent.argtypes = [wt.DWORD, wt.DWORD, wt.DWORD]
k32.ContinueDebugEvent.restype = wt.BOOL
k32.ReadProcessMemory.argtypes = [wt.HANDLE, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_size_t,
                                  ctypes.POINTER(ctypes.c_size_t)]
k32.ReadProcessMemory.restype = wt.BOOL
k32.WriteProcessMemory.argtypes = [wt.HANDLE, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_size_t,
                                   ctypes.POINTER(ctypes.c_size_t)]
k32.WriteProcessMemory.restype = wt.BOOL
k32.FlushInstructionCache.argtypes = [wt.HANDLE, ctypes.c_void_p, ctypes.c_size_t]
k32.FlushInstructionCache.restype = wt.BOOL
k32.Wow64GetThreadContext.argtypes = [wt.HANDLE, ctypes.POINTER(WOW64_CONTEXT)]
k32.Wow64GetThreadContext.restype = wt.BOOL
k32.Wow64SetThreadContext.argtypes = [wt.HANDLE, ctypes.POINTER(WOW64_CONTEXT)]
k32.Wow64SetThreadContext.restype = wt.BOOL
k32.VirtualQueryEx.argtypes = [wt.HANDLE, ctypes.c_void_p, ctypes.POINTER(MEMORY_BASIC_INFORMATION), ctypes.c_size_t]
k32.VirtualQueryEx.restype = ctypes.c_size_t
k32.CreateFileW.argtypes = [wt.LPCWSTR, wt.DWORD, wt.DWORD, ctypes.POINTER(SECURITY_ATTRIBUTES), wt.DWORD, wt.DWORD,
                            wt.HANDLE]
k32.CreateFileW.restype = wt.HANDLE
k32.CloseHandle.argtypes = [wt.HANDLE]
k32.TerminateProcess.argtypes = [wt.HANDLE, wt.UINT]
k32.VirtualProtectEx.argtypes = [wt.HANDLE, ctypes.c_void_p, ctypes.c_size_t, wt.DWORD, ctypes.POINTER(wt.DWORD)]
k32.VirtualProtectEx.restype = wt.BOOL


def die(text):
    raise SystemExit("fold_capture.py: %s (Windows error %d)" % (text, ctypes.get_last_error()))


# ---------------------------------------------------------------------------------------------------------
# Reading the memory of the linker
class Target:
    def __init__(self, process):
        self.h = process
        self.pages = {}

    def flush(self):
        self.pages = {}

    def raw(self, addr, size):
        buf = ctypes.create_string_buffer(size)
        got = ctypes.c_size_t(0)
        ok = k32.ReadProcessMemory(self.h, ctypes.c_void_p(addr), buf, size, ctypes.byref(got))
        return buf.raw if ok and got.value == size else None

    def page(self, base):
        if base not in self.pages:
            self.pages[base] = self.raw(base, 4096) or b""
        return self.pages[base]

    def read(self, addr, size):
        out = b""
        while size > 0:
            base = addr & ~0xFFF
            page = self.page(base)
            if not page:
                raise OSError("unreadable %08X" % addr)
            at = addr - base
            take = min(size, 4096 - at)
            out += page[at:at + take]
            addr += take
            size -= take
        return out

    def u32(self, addr):
        return struct.unpack("<I", self.read(addr, 4))[0]

    def write_byte(self, addr, value):
        """Writes one byte of a stop: the breakpoint or the byte that belongs there."""
        done = ctypes.c_size_t(0)
        buf = ctypes.create_string_buffer(bytes([value]), 1)
        ok = k32.WriteProcessMemory(self.h, ctypes.c_void_p(addr), buf, 1, ctypes.byref(done))
        if not ok or done.value != 1:
            old = wt.DWORD(0)
            if not k32.VirtualProtectEx(self.h, ctypes.c_void_p(addr), 1, 0x40, ctypes.byref(old)):
                die("cannot make the byte at %08X writable" % addr)
            ok = k32.WriteProcessMemory(self.h, ctypes.c_void_p(addr), buf, 1, ctypes.byref(done))
            k32.VirtualProtectEx(self.h, ctypes.c_void_p(addr), 1, old.value, ctypes.byref(old))
            if not ok or done.value != 1:
                die("cannot write the byte at %08X" % addr)
        k32.FlushInstructionCache(self.h, ctypes.c_void_p(addr), 1)
        self.pages.pop(addr & ~0xFFF, None)


def stops_to_save(option):
    """The names of the stops that --snap asks for, or None if it is not understood.  first, all and none stand alone."""
    alone = {"first": {"pre_hash"}, "all": set(STOP_BYTES), "none": set()}
    names = set(option.split(","))
    return alone[option] if option in alone else names if names <= set(STOP_BYTES) else None


def snapshot(t, path, image_size, mapped):
    """Saves all private memory, the image of the linker itself and, if asked for, memory-mapped files.

    Returns (number of bytes, [what could not be read]).
    """
    index, lost = [], []
    addr = 0x10000
    info = MEMORY_BASIC_INFORMATION()
    total = 0
    with open(path + ".bin", "wb") as f:
        while addr < 0xFFFF0000:
            found = k32.VirtualQueryEx(t.h, ctypes.c_void_p(addr), ctypes.byref(info), ctypes.sizeof(info))
            if not found or not info.RegionSize:
                lost.append("everything from %08X on" % addr)
                break
            base = info.BaseAddress or 0
            size = info.RegionSize
            want = info.State == MEM_COMMIT and not (info.Protect & (PAGE_NOACCESS | PAGE_GUARD)) and info.Protect
            if want and info.Type == MEM_IMAGE:
                want = IMAGE_BASE <= base < IMAGE_BASE + image_size
            elif want and info.Type == MEM_MAPPED:
                want = mapped
            at = base
            while want and at < base + size:
                n = min(base + size - at, 1 << 24)
                data = t.raw(at, n)
                if data is None:                        # some pages of the block cannot be read: page by page
                    parts = [(p, t.raw(p, 4096)) for p in range(at, at + n, 4096)]
                else:
                    parts = [(at, data)]
                for where, data in parts:
                    if data is None:
                        lost.append("the page at %08X" % where)
                    else:
                        index.append((where, len(data), info.Protect, info.Type, f.tell()))
                        f.write(data)
                        total += len(data)
                at += n
            addr = base + size
    with open(path + ".idx", "w", encoding="utf-8", newline="\n") as f:
        f.write("base\tsize\tprotect\ttype\toffset\n")
        for row in index:
            f.write("%08X\t%d\t%X\t%X\t%d\n" % row)
    return total, lost


def second_record(t, candidate, modules):
    """The address of the 20 bytes that belong to a candidate, found in the same way as the linker does it.

    They stand in a table of its module, or directly behind a candidate that is not in the module's table of candidates.
    fold_export.py accepts only the first form.
    """
    module = t.u32(candidate + 16)
    if module not in modules:
        modules[module] = (t.u32(module + 148), t.u32(module + 156), t.u32(module + 188))
    records, candidates, count = modules[module]
    if candidates <= candidate <= candidates + (count << 6):
        return records + 20 * ((candidate - candidates) >> 6)
    return candidate + 64


def save_keys(t, path):
    """Every bucket: its candidates in order, with their 64 bytes and the 20 bytes of the second record."""
    t.flush()
    buckets, table = t.u32(BUCKET_COUNT), t.u32(BUCKETS)
    modules = {}
    total = 0
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("bucket\tpos\tcon\tcon_bytes\trec\trec_bytes\n")
        for b in range(buckets):
            bucket = t.u32(table + 4 * b)
            array, count = t.u32(bucket + 4), t.u32(bucket + 8)
            f.write("#bucket\t%d\t%08X\t%s\t%08X\t%d\n" % (b, bucket, t.read(bucket, 16).hex(), array, count))
            for i, candidate in enumerate(struct.unpack("<%dI" % count, t.read(array, 4 * count)) if count else ()):
                if candidate == 0:
                    f.write("%d\t%d\t00000000\t-\t00000000\t-\n" % (b, i))
                    continue
                r = second_record(t, candidate, modules)
                f.write("%d\t%d\t%08X\t%s\t%08X\t%s\n" % (b, i, candidate, t.read(candidate, 64).hex(), r, t.read(r, 20).hex()))
                total += 1
        f.write("#modules\t%d\n" % len(modules))
        for module in sorted(modules):
            f.write("#mod\t%08X\t%s\n" % (module, t.read(module, 200).hex()))
    return buckets, total


# ---------------------------------------------------------------------------------------------------------
def observe(arguments, folder, out, snap, mapped=False, timeout=3600.0):
    """Runs the linker under the debugging interface.  Returns (exit code, {stop: number of hits})."""
    linker = str(build.LINK)
    with open(linker, "rb") as f:
        head = f.read(4096)
    image_size = struct.unpack_from("<I", head, struct.unpack_from("<I", head, 0x3C)[0] + 24 + 56)[0]
    env = dict(build.environment())
    env["_NO_DEBUG_HEAP"] = "1"                         # the same heap as without the debugging interface
    block = "".join("%s=%s\0" % kv for kv in sorted(env.items(), key=lambda kv: kv[0].upper())) + "\0"
    inherit = SECURITY_ATTRIBUTES(ctypes.sizeof(SECURITY_ATTRIBUTES), None, True)
    raw_log = out / "link.log.raw"
    log = k32.CreateFileW(str(raw_log), 0x40000000, 1, ctypes.byref(inherit), 2, 0x80, None)
    nothing = k32.CreateFileW("NUL", 0x80000000, 3, ctypes.byref(inherit), 3, 0, None)
    if log in (None, wt.HANDLE(-1).value) or nothing in (None, wt.HANDLE(-1).value):
        die("cannot open the log file")
    start = STARTUPINFOW()
    start.cb = ctypes.sizeof(start)
    start.dwFlags = STARTF_USESTDHANDLES
    start.hStdInput, start.hStdOutput, start.hStdError = nothing, log, log
    process = PROCESS_INFORMATION()
    command = ctypes.create_unicode_buffer(" ".join(['"%s"' % linker] + arguments))
    began = time.time()
    if not k32.CreateProcessW(linker, command, None, None, True, DEBUG_ONLY_THIS_PROCESS | CREATE_UNICODE_ENVIRONMENT,
                              ctypes.create_unicode_buffer(block), str(folder), ctypes.byref(start), ctypes.byref(process)):
        die("cannot start the linker")
    k32.CloseHandle(log)
    k32.CloseHandle(nothing)

    threads = {process.dwThreadId: process.hThread}
    t = Target(process.hProcess)
    armed = False
    rearm = {}                                          # thread: the stop to set again after one single step
    hits = {}
    number = 0
    event = DEBUG_EVENT()
    events = open(out / "events.tsv", "w", encoding="utf-8", newline="\n")
    events.write("seq\ttime\tstop\tname\thit\teax\tebx\tecx\tedx\tesi\tedi\tebp\tesp\tstack16\tbuckets\tcons\tsnap_bytes"
                 "\titer_limit\tctx\tctx_162\tsort_bucket\tsort_iter\tsort_base\tsort_count\n")
    notes = open(out / "notes.txt", "w", encoding="utf-8", newline="\n")
    notes.write("linker %s\nfolder %s\nimage size %X\n" % (repo.show(linker), repo.show(folder), image_size))
    while True:
        if not k32.WaitForDebugEvent(ctypes.byref(event), 1000):
            if time.time() - began > timeout:
                notes.write("ERROR time limit: ending the linker\n")
                k32.TerminateProcess(process.hProcess, 99)
                timeout = float("inf")
            continue
        code = event.dwDebugEventCode
        answer = DBG_CONTINUE
        if code == CREATE_PROCESS_DEBUG_EVENT:
            info = event.u.CreateProcessInfo
            base = info.lpBaseOfImage or 0
            found = {a: (t.raw(a, 1) or b"\0")[0] for a in STOPS} if base == IMAGE_BASE else {}
            notes.write("image base %08X\nbytes at the stops: %s\n" % (
                base, " ".join("%X=%02X" % x for x in sorted(found.items()))))
            if found != {a: byte for a, (_, byte) in STOPS.items()}:
                notes.write("ERROR unexpected image: ending the linker\n")
                k32.TerminateProcess(process.hProcess, 98)
            else:
                for a in STOPS:
                    t.write_byte(a, 0xCC)
                armed = True
            if info.hFile:
                k32.CloseHandle(info.hFile)
        elif code == CREATE_THREAD_DEBUG_EVENT:
            threads[event.dwThreadId] = event.u.CreateThread.hThread
        elif code == EXIT_THREAD_DEBUG_EVENT:
            threads.pop(event.dwThreadId, None)
        elif code == LOAD_DLL_DEBUG_EVENT:
            if event.u.LoadDll.hFile:
                k32.CloseHandle(event.u.LoadDll.hFile)
        elif code == EXIT_PROCESS_DEBUG_EVENT:
            exit_code = event.u.ExitProcess.dwExitCode
            k32.ContinueDebugEvent(event.dwProcessId, event.dwThreadId, DBG_CONTINUE)
            break
        elif code == EXCEPTION_DEBUG_EVENT:
            record = event.u.Exception.ExceptionRecord
            what = record.ExceptionCode & 0xFFFFFFFF
            where = record.ExceptionAddress or 0
            if what in BREAKPOINT and armed and where in STOPS:
                thread = threads.get(event.dwThreadId)
                c = WOW64_CONTEXT()
                c.ContextFlags = WOW64_CONTEXT_FULL
                if not k32.Wow64GetThreadContext(thread, ctypes.byref(c)):
                    die("cannot read the registers")
                name, byte = STOPS[where]
                hits[name] = hits.get(name, 0) + 1
                number += 1
                t.flush()
                buckets = candidates = saved = 0
                extra = ["-"] * 7
                try:
                    stack = t.read(c.Esp, 16).hex()
                    context = t.u32(CONTEXT)
                    extra[0] = "%d" % t.u32(ROUND_LIMIT)
                    extra[1] = "%08X" % context
                    if context:
                        extra[2] = "%02X" % t.read(context + 0x162, 1)[0]
                    if name in ("pre_sort", "post_sort"):
                        # local variables of the function at 455830, seen from the stack pointer at the call
                        extra[3] = "%d" % t.u32(c.Esp + 40)
                        extra[4] = "%d" % t.u32(c.Esp + 52)
                        extra[5] = "%08X" % t.u32(c.Esp)
                        extra[6] = "%d" % t.u32(c.Esp + 4)
                    buckets, candidates = save_keys(t, str(out / ("keys_%03d_%s.tsv" % (number, name))))
                    if name in snap:
                        saved, lost = snapshot(t, str(out / ("snap_%03d_%s" % (number, name))), image_size, mapped)
                        if lost:
                            notes.write("ERROR at stop %d, not saved: %s\n" % (number, ", ".join(lost[:20])))
                except Exception as e:                  # let the link go on; main() sees the note
                    stack = "ERR"
                    notes.write("ERROR at stop %d: %r\n" % (number, e))
                events.write("%d\t%.2f\t%X\t%s\t%d\t%08X\t%08X\t%08X\t%08X\t%08X\t%08X\t%08X\t%08X\t%s\t%d\t%d\t%d\t%s\n" % (
                    number, time.time() - began, where, name, hits[name], c.Eax, c.Ebx, c.Ecx, c.Edx, c.Esi, c.Edi,
                    c.Ebp, c.Esp, stack, buckets, candidates, saved, "\t".join(extra)))
                events.flush()
                t.write_byte(where, byte)
                c.Eip = where
                c.EFlags |= 0x100                       # one single step, then the stop is set again
                c.ContextFlags = WOW64_CONTEXT_FULL
                if not k32.Wow64SetThreadContext(thread, ctypes.byref(c)):
                    die("cannot write the registers")
                rearm[event.dwThreadId] = where
            elif what in SINGLE_STEP and event.dwThreadId in rearm:
                t.write_byte(rearm.pop(event.dwThreadId), 0xCC)
            elif what in BREAKPOINT:
                notes.write("breakpoint of Windows %08X at %08X\n" % (what, where))
            else:
                notes.write("exception %08X at %08X, passed on\n" % (what, where))
                answer = DBG_EXCEPTION_NOT_HANDLED
        k32.ContinueDebugEvent(event.dwProcessId, event.dwThreadId, answer)
    events.close()
    notes.write("exit code %d after %.1f s, stops: %s\n" % (
        exit_code, time.time() - began, " ".join("%s=%d" % (n, hits.get(n, 0)) for n, _ in STOPS.values())))
    notes.close()
    with open(out / "link.log", "w", encoding="utf-8", newline="\n") as f:
        f.write(raw_log.read_bytes().decode("mbcs", "replace").replace("\r\n", "\n"))
    return exit_code, hits


# ---------------------------------------------------------------------------------------------------------
# Private copies of the inputs
def listing_paths(data, where):
    """The paths of the listings in an object or a library, in their order"""
    found = LISTING.findall(data)
    if len(found) != data.count(b"-Fa"):
        raise SystemExit("%s has a listing option of an unknown form" % where)
    return [x.decode("mbcs") for x in found]


def private_copy(plan):
    """Copies the objects and the library to a new folder and sends their listings there.

    Every path must have the form that build.py gives it: <folder>\\cod\\<object>.cod.  Each one is replaced as a whole, and then
    the copy is read again.  Returns ({original: copy}, the new folder, the rows of inputs.tsv).
    """
    def names(target):
        return [build.object_name(s).lower() + ".cod" for t, _, s in plan.units if t == target]

    inputs = [(Path(x), [n]) for x, n in zip(plan.objects("image"), names("image"))]
    inputs.append((plan.out / (build.LIBRARY + ".lib"), names("library")))
    data, paths = {}, {}
    for path, expected in inputs:
        data[path] = path.read_bytes()
        paths[path] = listing_paths(data[path], repo.show(path))
        if sorted(ntpath.basename(x).lower() for x in paths[path]) != sorted(expected):
            raise SystemExit("%s names other listings than expected.  Build again with tools/build/build.py." % repo.show(path))
    folders = {ntpath.dirname(x) for found in paths.values() for x in found}
    old = min(folders)
    if (len(folders) != 1 or ntpath.basename(old).lower() != "cod" or ntpath.normpath(old) != old or not ntpath.isabs(old)
            or any(x != old + "\\" + ntpath.basename(x) for found in paths.values() for x in found)):
        raise SystemExit("the listings of the objects do not belong to one cod folder: %s" % ", ".join(sorted(folders)[:4]))
    twin = repo.twin_dir(ntpath.dirname(old))
    new = str(twin / "cod")
    code = "mbcs"
    if (ntpath.normpath(new) != new or new.encode(code).decode(code) != new or len(new.encode(code)) != len(old.encode(code))
            or Path(os.path.realpath(twin)).is_relative_to(os.path.realpath(plan.out))):
        raise SystemExit("%s cannot take the place of %s in an object" % (new, old))
    for d in ("obj", "cod"):
        (twin / d).mkdir()

    def moved(found):
        return b"-Fa\0" + (new + found.group(1).decode(code)[len(old):]).encode(code) + b"\0"

    copies, rows = {}, []
    for path, expected in inputs:
        changed = LISTING.sub(moved, data[path])
        rest = changed.lower().replace(b"/", b"\\")
        if (listing_paths(changed, "a copy") != [new + "\\" + ntpath.basename(x) for x in paths[path]]
                or len(changed) != len(data[path])
                or any((old.lower() + "\\").encode(x) in rest for x in (code, "utf-16le"))):
            raise SystemExit("cannot give the copy of %s another listing path" % repo.show(path))
        copy = twin / ("obj" if path.suffix.lower() == ".obj" else "") / path.name
        copy.write_bytes(changed)
        copies[str(path)] = str(copy)
        rows.append((path.name, len(changed), repo.sha256(path), repo.sha256(copy), len(expected)))
    return copies, twin, rows


# ---------------------------------------------------------------------------------------------------------
# Checks after the link.  Each returns None if all is well, or a text that says what is wrong.
def compare_images(a, b):
    """The linker leaves the checksum of this image at 0 and writes one time stamp to two places."""
    a, b = final_image.Image(a), final_image.Image(b)
    fields = a.build_fields()
    if len(a.data) != len(b.data) or fields != b.build_fields():
        return "the sizes or the places of the build fields differ"
    free = set()
    for name, (at, n) in fields.items():
        if name != "checksum":
            free.update(range(at, at + n))
        elif any(a.data[at:at + n]) or any(b.data[at:at + n]):
            return "a checksum is not 0"
    for image in (a, b):
        if len({image.data[at:at + n] for name, (at, n) in fields.items() if name.endswith("timestamp")}) != 1:
            return "the two time stamps of one image differ"
    other = [i for i, (x, y) in enumerate(zip(a.data, b.data)) if x != y and i not in free]
    return "%d other bytes differ, the first at %X" % (len(other), other[0]) if other else None


def without_numbers(path):
    """The lines of a listing without the numbers of temporary names, which depend on the whole link.

    Source lines and texts in quotes stay as they are.
    """
    out = []
    for line in path.read_bytes().split(b"\n"):
        if b"$" in line and not SOURCE_LINE.match(line):
            parts = line.split(b"'")
            parts[::2] = [TEMPORARY.sub(rb"\1", x) for x in parts[::2]]
            line = b"'".join(parts)
        out.append(line)
    return out


def compare_listings(plan, tables, written, known):
    """There must be one listing for each object on the link line and for each member that the link loaded from the library."""
    expected = {build.object_name(s).lower() + ".cod" for target, _, s in plan.units if target == "image"}
    expected |= {ntpath.splitext(member)[0].lower() + ".cod" for _, _, library, member, _, _ in tables["loads"]
                 if library.lower() == build.LIBRARY + ".lib"}
    found = {p.name.lower(): p for p in written.iterdir()}
    if found.keys() != expected:
        return "%d listings are missing, %d were not expected: %s" % (
            len(expected - found.keys()), len(found.keys() - expected), ", ".join(sorted(expected ^ found.keys())[:3]))
    other = sorted(p.name for p in found.values()
                   if not (known / p.name).is_file() or without_numbers(p) != without_numbers(known / p.name))
    return "%d of %d listings differ, such as %s" % (len(other), len(found), ", ".join(other[:3])) if other else None


# ---------------------------------------------------------------------------------------------------------
def check():
    out = repo.new_work_dir("fold-capture-check")
    code, hits = observe([], out, out, snap=set())
    text = (out / "link.log").read_text(encoding="utf-8")
    notes = (out / "notes.txt").read_text(encoding="utf-8")
    ok = code == USAGE_CODE and "Incremental Linker Version 8.00.50727.762" in text and not hits and "ERROR" not in notes
    print("the linker can be observed.  Without input it reached none of the stops and ended with code %d, as expected" % code
          if ok else "the linker cannot be observed, see %s" % repo.show(out / "notes.txt"))
    return 0 if ok else 1


def capture(folder, a):
    if not build.check():
        return 1
    plan = build.finished(folder)
    image = plan.out / (build.NAME + ".exe")
    good = True

    def report(what, wrong):
        nonlocal good
        good = good and not wrong
        print("PROBLEM  %s: %s" % (what, wrong) if wrong else "ok       " + what)

    try:
        copies, twin, inputs = private_copy(plan)
        out = repo.new_work_dir("fold-capture")
        print("output folder: %s, copies of the inputs: %s" % (repo.show(out), repo.show(twin)))
        with open(out / "inputs.tsv", "w", encoding="utf-8", newline="\n") as f:
            f.write("file\tbytes\tsha256\tsha256_copy\tlistings\n")
            f.writelines("\t".join(map(str, r)) + "\n" for r in inputs)
        rows = ["/VERBOSE"]
        for x in plan.link(False):
            for key, end in (("/OUT:", ".exe"), ("/PDB:", ".pdb"), ("/MAP:", ".map")):
                if x.startswith(key):
                    x = key + str(out / (build.NAME + end))
            rows.append(copies.get(x, x))
        response = build.response_file(out / "link.rsp", rows)
        code, hits = observe(['@"%s"' % response[1:]], out, out, a.stops, a.mapped, a.timeout)
        print("the linker ended with code %d, stops: %s" % (code, " ".join("%s %d" % x for x in hits.items()) or "none"))
        if code:
            build.stop("the link", (out / "link.log").read_text(encoding="utf-8"), out / "link.log")
        tables, savings, wrong = link_log.parse(out / "link.log")
        link_log.totals("log", tables, savings, [])
        report("the log is complete", "; ".join(wrong))
        report(fold_check.ALL_READ, fold_check.attempt(fold_check.check_notes, out))
        report("the image equals the one of the build, except for the time stamp and the GUID",
               compare_images(out / (build.NAME + ".exe"), image))
        report("the expected listings were written, and they equal those of the build",
               compare_listings(plan, tables, twin / "cod", plan.out / "cod"))
        report(fold_check.STOPS_FINE, fold_check.attempt(fold_check.check_stops, out))
        if a.stops:
            report(fold_check.MEMORY_FINE, fold_check.attempt(fold_check.check_memory, out, a.stops))
        if "pre_hash" not in a.stops:
            print("--       the memory of the first stop was not saved, so fold_export.py cannot use this capture")
        elif good:
            for what, wrong in fold_check.check_replay(out, tables, savings)[0]:
                report(what, wrong)
        else:
            print("--       the merging was not computed again, because another check failed")
    finally:
        changed = build.changed_outputs(plan.out)
        report("the recorded files of the build have not changed", "%s is missing" % build.OUTPUTS if changed is None else
               ", ".join(changed[:5]))
    return 0 if good else 1


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("build", nargs="?", help="the folder of a finished build, for example work/build")
    p.add_argument("--check", action="store_true", help="only start the linker without input: can it be observed?")
    p.add_argument("--snap", default="first", metavar="WHAT",
                   help="the stops at which all memory is saved: first (default), all, none, or names separated by commas")
    p.add_argument("--mapped", action="store_true", help="save memory-mapped files too")
    p.add_argument("--timeout", type=float, default=3600.0, metavar="SEC", help="end the linker after this time (default: 3600)")
    a = p.parse_args()
    a.stops = stops_to_save(a.snap)
    if a.stops is None:
        p.error("--snap takes first, all, none or a list out of: %s" % ",".join(STOP_BYTES))
    if bool(a.build) == a.check:
        p.error("give the folder of a build, or --check")
    if repo.sha256(build.LINK) != LINKER:
        raise SystemExit("%s is another version of the linker.  The stops fit only one version." % repo.show(build.LINK))
    return check() if a.check else capture(a.build, a)


if __name__ == "__main__":
    repo.run(main)
