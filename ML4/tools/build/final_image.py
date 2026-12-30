"""The last steps of a product: icon, checksum and checks.  build.py calls finish().

usage for the comparison with a reference product alone, the last step of a build:
    python -I -B -X utf8 tools/build/final_image.py <product.exe> <reference product.exe>

The original got its icon after linking: its icon images have the numbers 105 to 116, which follow the
highest number that the linker had written, and its resource section has the form that the Windows resource
functions write.  finish() repeats that step with the same functions.

products.tsv has a record of every archived product that a build can make: its length, its SHA-256, the places of its build
fields, and the SHA-256 of the file with zeros in these fields.  So a new build can be compared even if the archived file is
missing.  The record only says whether something differs, not where.
"""
import ctypes
import hashlib
import os
import struct
import sys
from ctypes import wintypes
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import repo  # noqa: E402

RT_ICON, RT_GROUP_ICON = 3, 14
ICON_GROUP, LANGUAGE = "IDI_MAIN_ICON", 1033
CODE, DATA = 0x20, 0x40                                 # the flags of a section with code or with data
SECTIONS = (".text", ".rdata", ".data", ".rsrc")        # of the product.  The baseline image also has the relocation table
RELOC, RELOC_FLAGS = ".reloc", 0x42000040               # data that is only read and can be discarded
STRIPPED = 0x0001                                       # the flag of a program without a relocation table

# All fields of the headers behind the PE signature, in the order of the file: (name, bytes)
FILE_HEADER = (("Machine", 2), ("NumberOfSections", 2), ("TimeDateStamp", 4), ("PointerToSymbolTable", 4),
               ("NumberOfSymbols", 4), ("SizeOfOptionalHeader", 2), ("Characteristics", 2))
OPTIONAL_HEADER = (
    ("Magic", 2), ("MajorLinkerVersion", 1), ("MinorLinkerVersion", 1), ("SizeOfCode", 4), ("SizeOfInitializedData", 4),
    ("SizeOfUninitializedData", 4), ("AddressOfEntryPoint", 4), ("BaseOfCode", 4), ("BaseOfData", 4), ("ImageBase", 4),
    ("SectionAlignment", 4), ("FileAlignment", 4), ("MajorOperatingSystemVersion", 2), ("MinorOperatingSystemVersion", 2),
    ("MajorImageVersion", 2), ("MinorImageVersion", 2), ("MajorSubsystemVersion", 2), ("MinorSubsystemVersion", 2),
    ("Win32VersionValue", 4), ("SizeOfImage", 4), ("SizeOfHeaders", 4), ("CheckSum", 4), ("Subsystem", 2),
    ("DllCharacteristics", 2), ("SizeOfStackReserve", 4), ("SizeOfStackCommit", 4), ("SizeOfHeapReserve", 4),
    ("SizeOfHeapCommit", 4), ("LoaderFlags", 4), ("NumberOfRvaAndSizes", 4))
DIRECTORIES = ("export", "import", "resource", "exception", "certificate", "relocation", "debug", "architecture",
               "global pointer", "thread storage", "load configuration", "bound import", "import address", "delayed import",
               "CLR", "last")
SECTION_HEADER = (("Name", 8), ("VirtualSize", 4), ("VirtualAddress", 4), ("SizeOfRawData", 4), ("PointerToRawData", 4),
                  ("PointerToRelocations", 4), ("PointerToLinenumbers", 4), ("NumberOfRelocations", 2),
                  ("NumberOfLinenumbers", 2), ("Characteristics", 4))
BEHIND = "bytes behind the section table"
RECORDS = Path(__file__).resolve().parent / "products.tsv"
RECORD = "product", "bytes", "sha256", "build_fields", "content_sha256"


def u16(d, o):
    return struct.unpack_from("<H", d, o)[0]


def u32(d, o):
    return struct.unpack_from("<I", d, o)[0]


class Image:
    def __init__(self, path):
        with open(path, "rb") as f:
            self.data = d = f.read()
        self.pe = u32(d, 0x3C) if d[:2] == b"MZ" and len(d) >= 0x40 else len(d)
        if d[self.pe:self.pe + 4] != b"PE\0\0" or len(d) < self.pe + 0xF8:
            raise SystemExit("not a Windows program: %s" % path)
        self.optional = self.pe + 24
        self.sections = {}
        for i in range(u16(d, self.pe + 6)):
            o = self.optional + u16(d, self.pe + 20) + 40 * i
            vsize, va, rsize, raw = struct.unpack("<IIII", d[o + 8:o + 24].ljust(16, b"\xFF"))
            if raw + rsize > len(d):
                raise SystemExit("section %d of the program lies outside the file: %s" % (i + 1, path))
            self.sections[d[o:o + 8].rstrip(b"\0").decode("latin-1")] = (va, vsize, raw, rsize)

    def section(self, name):
        """(address, size in memory, place in the file, size in the file)"""
        if name not in self.sections:
            raise SystemExit("the program has no section %s" % name)
        return self.sections[name]

    def body(self, name):
        va, vsize, raw, rsize = self.section(name)
        return self.data[raw:raw + min(vsize, rsize)]

    def directory(self, i):
        return struct.unpack_from("<II", self.data, self.optional + 96 + 8 * i)

    def offset(self, rva):
        for va, vsize, raw, rsize in self.sections.values():
            if va <= rva < va + max(vsize, rsize):
                return raw + rva - va
        raise SystemExit("the header leads to the address %X, but no section of the program holds it" % rva)

    def address(self, rva):
        """An address as the disassembly shows it"""
        return u32(self.data, self.optional + 28) + rva

    def place(self, at):
        """The place of a byte of the file, as text"""
        for va, _, raw, rsize in self.sections.values():
            if raw <= at < raw + rsize:
                return "the file position 0x%X, which is the address %X" % (at, self.address(va + at - raw))
        first = min((raw for _, _, raw, rsize in self.sections.values() if rsize), default=0)
        return "the file position 0x%X, %s" % (at, "in the header" if at < first else "behind the sections")

    def resources(self):
        """Every resource: ((type, name, language), address, size)."""
        try:
            return self._resources()
        except (struct.error, IndexError, UnicodeDecodeError, RecursionError) as e:
            raise SystemExit("the resources of the program are damaged: %s" % e) from None

    def _resources(self):
        d, base, out = self.data, self.offset(self.directory(2)[0]), []

        def value(v):
            if v & 0x80000000:
                o = base + (v & 0x7FFFFFFF)
                return d[o + 2:o + 2 + 2 * u16(d, o)].decode("utf-16le")
            return v

        def walk(at, path):
            for i in range(u16(d, base + at + 12) + u16(d, base + at + 14)):
                name, to = struct.unpack_from("<II", d, base + at + 16 + 8 * i)
                here = path + (value(name),)
                if to & 0x80000000:
                    walk(to & 0x7FFFFFFF, here)
                else:
                    out.append((here, u32(d, base + to), u32(d, base + to + 4)))

        walk(0, ())
        return out

    def build_fields(self):
        """File positions that differ between two builds of the same source: {name: (offset, length)}."""
        o = self.offset(self.directory(6)[0])          # the first entry of the debug directory
        record = u32(self.data, o + 24)                # file position of the PDB record
        if self.data[record:record + 4] != b"RSDS" or self.offset(u32(self.data, o + 20)) != record:
            raise SystemExit("the debug entry does not lead to the name of the debugging database")
        return {"COFF timestamp": (self.pe + 8, 4), "checksum": (self.optional + 64, 4),
                "debug timestamp": (o + 4, 4), "debug GUID": (record + 4, 16)}


def checksum(data, at):
    """The checksum of a PE file: 16-bit words added with carry, plus the length; its own field counts as 0."""
    d = bytearray(data)
    d[at:at + 4] = bytes(4)
    if len(d) & 1:
        d.append(0)
    total = sum(struct.unpack("<%dH" % (len(d) // 2), bytes(d)))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return (total + len(data)) & 0xFFFFFFFF


def record(path):
    """What products.tsv says about a program, without its name"""
    image = Image(path)
    fields = image.build_fields()
    return {"bytes": str(len(image.data)), "sha256": hashlib.sha256(image.data).hexdigest(),
            "build_fields": ", ".join("%s %d+%d" % (name, at, n) for name, (at, n) in fields.items()),
            "content_sha256": content(image.data, fields.values())}


def content(data, places):
    """The SHA-256 of a program with zeros at some places, [(offset, length)]"""
    data = bytearray(data)
    for at, n in places:
        data[at:at + n] = bytes(n)
    return hashlib.sha256(data).hexdigest()


def recorded(name):
    """The row of products.tsv for a product"""
    found = [r for r in repo.table(RECORDS, RECORD, 1) if r["product"] == name]
    if not found:
        raise SystemExit("%s has no product %s" % (repo.show(RECORDS), name))
    return found[0]


# ---------------------------------------------------------------------------------------------------------
def headers(image):
    """All fields behind the PE signature up to the end of the headers: {name: value}"""
    found, at = {}, image.pe + 4

    def take(start, fields):
        nonlocal at
        for name, n in fields:
            found[start + name] = int.from_bytes(image.data[at:at + n], "little")
            at += n
    take("", FILE_HEADER + OPTIONAL_HEADER)
    for name in DIRECTORIES:
        take(name + " directory, ", (("address", 4), ("size", 4)))
    at = image.optional + found["SizeOfOptionalHeader"]
    for i in range(min(found["NumberOfSections"], 96)):
        take("section %d, " % (i + 1), SECTION_HEADER)
    found[BEHIND] = image.data[at:found["SizeOfHeaders"]].hex()
    return found


def section_headers(h):
    """The section table: one dictionary for each section"""
    return [{name: h["section %d, %s" % (i, name)] for name, _ in SECTION_HEADER}
            for i in range(1, 97) if "section %d, Name" % i in h]


def misfits(image, linked=False):
    """The header fields that do not fit the content and the length of the file.  linked: for an image as the linker writes it.
    It leaves the checksum out and counts the data by its size in memory.  The functions for the icon count the size in the file.
    """
    h = headers(image)
    sections = section_headers(h)

    def up(n, step):
        return -(-n // max(step, 1)) * max(step, 1)

    def leads_to(name):
        """The place in the file to which this directory leads, or the end of the file if no section holds its address"""
        try:
            return image.offset(h[name + " directory, address"])
        except SystemExit:
            return len(image.data)
    want = {"CheckSum": 0 if linked else checksum(image.data, image.optional + 64),
            "TimeDateStamp": int.from_bytes(image.data[leads_to("debug") + 4:][:4], "little")}      # the linker writes it twice
    address = place = h["SizeOfHeaders"]
    for i, s in enumerate(sections):
        want["section %d, VirtualAddress" % (i + 1)] = up(address, h["SectionAlignment"])
        want["section %d, PointerToRawData" % (i + 1)] = place
        address, place = s["VirtualAddress"] + s["VirtualSize"], place + s["SizeOfRawData"]
    want["SizeOfImage"] = up(address, h["SectionAlignment"])
    for flag, size, base in (CODE, "SizeOfCode", "BaseOfCode"), (DATA, "SizeOfInitializedData", "BaseOfData"):
        found = [s for s in sections if s["Characteristics"] & flag]
        want[size] = sum(up(s["VirtualSize"], h["FileAlignment"]) if linked else s["SizeOfRawData"] for s in found)
        want[base] = found[0]["VirtualAddress"] if found else 0
    bad = ["%s %X instead of %X" % (name, h[name], value) for name, value in want.items() if h[name] != value]
    for i, s in enumerate(sections):                    # the resources fill their section, and zeros fill the end of the others
        resources = s["VirtualAddress"] == h["resource directory, address"]
        if resources and s["VirtualSize"] != h["resource directory, size"]:
            bad.append("section %d, VirtualSize %X instead of %X" % (i + 1, s["VirtualSize"], h["resource directory, size"]))
        if s["SizeOfRawData"] != up(s["SizeOfRawData"], h["FileAlignment"]):
            bad.append("section %d, SizeOfRawData %X" % (i + 1, s["SizeOfRawData"]))
        if (linked or not resources) and image.data[s["PointerToRawData"]:][:s["SizeOfRawData"]][s["VirtualSize"]:].strip(b"\0"):
            bad.append("something stands behind the end of section %d" % (i + 1))
    if h["relocation directory, size"]:                 # the table consists of blocks.  Each starts with an address and its size
        at = leads_to("relocation")
        end = at + h["relocation directory, size"]
        while at + 8 <= min(end, len(image.data)) and u32(image.data, at + 4) >= 8:
            at += u32(image.data, at + 4)
        if at != end or image.data[end:place].strip(b"\0"):     # zeros fill the rest of its section
            bad.append("the size of the relocation table, %X, does not fit its blocks" % h["relocation directory, size"])
    # a signature stands behind the last section, and nothing else
    start, size = h["certificate directory, address"], h["certificate directory, size"]
    if (start, start + size) != ((place, len(image.data)) if start or size else (0, 0)) or not start and place != len(image.data):
        bad.append("the file has %X bytes, and its sections%s end at %X" % (
            len(image.data), " and its certificate" if start or size else "", start + size if start or size else place))
    return bad


def same_header(a, b):
    """Compares the headers of the baseline image and of the finished product of one build.  Returns what differs but should not,
    and what does not fit in the first one.  Only the first has a relocation table, and only the second has the icon of the
    original.  misfits() judges the product alone."""
    x, y = headers(a), headers(b)
    s, t = section_headers(x), section_headers(y)
    names = [tuple(z["Name"].to_bytes(8, "little").rstrip(b"\0").decode("latin-1") for z in table) for table in (s, t)]
    if names != [(*SECTIONS, RELOC), SECTIONS]:
        return ["the sections (%s in the baseline image, %s in the product)" % tuple(" ".join(n) for n in names)]
    bad = [] if a.data[:a.pe] == b.data[:b.pe] else ["the bytes in front of the PE header"]
    last, zero = s[-1], ("PointerToRelocations", "PointerToLinenumbers", "NumberOfRelocations", "NumberOfLinenumbers")
    if (last["VirtualAddress"] != x["relocation directory, address"] or last["Characteristics"] != RELOC_FLAGS
            or not 0 < x["relocation directory, size"] <= last["VirtualSize"] or any(last[n] for n in zero)):
        bad.append("the section with the relocation table")
    want = {k: v for k, v in x.items() if not k.startswith("section %d, " % len(s))}
    want.update({"NumberOfSections": x["NumberOfSections"] - 1, "Characteristics": x["Characteristics"] + STRIPPED,
                 "relocation directory, address": 0, "relocation directory, size": 0})
    # one section less makes the empty space behind the table longer
    want[BEHIND], y[BEHIND] = x[BEHIND].strip("0"), y[BEHIND].strip("0")
    # the two links have their own times, and the rest follows from the relocation table and from the other icon
    own = {"TimeDateStamp", "SizeOfInitializedData", "SizeOfImage", "CheckSum", "resource directory, size",
           *("section %d, %s" % (SECTIONS.index(".rsrc") + 1, name) for name in ("VirtualSize", "SizeOfRawData"))}
    bad += [name for name in dict.fromkeys([*want, *y]) if name not in own and want.get(name) != y.get(name)]
    return bad + [text + " in the baseline image" for text in misfits(a, linked=True)]


def same_code_and_data(baseline, product):
    """The product may differ from the baseline image only in the relocation data, the resources and the build fields."""
    a, b = Image(baseline), Image(product)
    good = a.directory(5)[1] > 0 and b.directory(5) == (0, 0)
    print("the baseline image has a relocation table and the product has none: %s" % ("yes" if good else "NO"))
    other = same_header(a, b)
    print("the other header fields of the product, such as the entry point, equal the baseline image: %s" % (
        "yes" if not other else "NO: " + ", ".join(other[:4])))
    good = good and not other
    for name in ".text", ".rdata", ".data":             # the bytes behind the end of a section, up to the next one in the file
        x, y = (i.data[i.section(name)[2]:][:i.section(name)[3]][i.section(name)[1]:] for i in (a, b))
        if x != y:
            print("the bytes behind the end of %s are not the ones of the baseline image" % name)
            good = False
    for name in (".text", ".data"):
        same = a.section(name)[:2] == b.section(name)[:2] and a.body(name) == b.body(name)
        print("%-6s of the product equals the baseline image: %s" % (name, "yes" if same else "NO, " + first_other(a, b, name)))
        good = good and same
    va, _, raw, _ = b.section(".rdata")
    allowed = set()
    for at, n in b.build_fields().values():
        allowed.update(range(at - raw, at - raw + n))
    x, y = a.body(".rdata"), b.body(".rdata")
    other = [i for i, (p, q) in enumerate(zip(x, y)) if p != q and i not in allowed]
    same = a.section(".rdata")[:2] == b.section(".rdata")[:2] and len(x) == len(y) and not other
    print(".rdata of the product equals the baseline image except the timestamp and the GUID: %s" % (
        "yes" if same else "NO, " + first_other(a, b, ".rdata", allowed)))
    return good and same


def first_other(a, b, name, allowed=()):
    """Says where a section of two images differs first"""
    if a.section(name)[0] != b.section(name)[0]:
        return "the section has another address"
    at = next((i for i, (p, q) in enumerate(zip(a.body(name), b.body(name))) if p != q and i not in allowed), None)
    return "the section has another size" if at is None else "the first different byte is at the address %X" % (
        a.address(a.section(name)[0] + at))


def replace_icon(product, icon_file):
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.BeginUpdateResourceW.restype = wintypes.HANDLE
    kernel.BeginUpdateResourceW.argtypes = [wintypes.LPCWSTR, wintypes.BOOL]
    kernel.UpdateResourceW.restype = wintypes.BOOL
    kernel.UpdateResourceW.argtypes = [wintypes.HANDLE, ctypes.c_void_p, ctypes.c_void_p, wintypes.WORD,
                                       ctypes.c_void_p, wintypes.DWORD]
    kernel.EndUpdateResourceW.restype = wintypes.BOOL
    kernel.EndUpdateResourceW.argtypes = [wintypes.HANDLE, wintypes.BOOL]

    image = Image(product)
    items = image.resources()
    highest = max([p[1] for p, _, _ in items if isinstance(p[1], int)] or [0])
    groups = [(rva, size) for p, rva, size in items if p == (RT_GROUP_ICON, ICON_GROUP, LANGUAGE)]
    if len(groups) != 1:
        raise SystemExit("the icon group %s was found %d times" % (ICON_GROUP, len(groups)))
    at = image.offset(groups[0][0])
    group = image.data[at:at + groups[0][1]]
    old = [u16(group, 6 + 14 * i + 12) for i in range(u16(group, 4))]

    with open(icon_file, "rb") as f:
        icon = f.read()
    count = u16(icon, 4)
    new_group, images = struct.pack("<HHH", 0, 1, count), []
    for i in range(count):
        entry = icon[6 + 16 * i:22 + 16 * i]
        size, start = struct.unpack_from("<II", entry, 8)
        new_group += entry[:12] + struct.pack("<H", highest + 1 + i)
        images.append((highest + 1 + i, icon[start:start + size]))

    keep = []                                            # buffers must live until the update has ended

    def ident(v):
        if isinstance(v, int):
            return ctypes.c_void_p(v)
        keep.append(ctypes.create_unicode_buffer(v))
        return ctypes.cast(keep[-1], ctypes.c_void_p)

    handle = kernel.BeginUpdateResourceW(str(product), False)
    if not handle:
        raise SystemExit("BeginUpdateResource failed: %d" % ctypes.get_last_error())

    def update(kind, name, data):
        pointer = None
        if data is not None:
            keep.append(ctypes.create_string_buffer(data, len(data)))
            pointer = ctypes.cast(keep[-1], ctypes.c_void_p)
        if not kernel.UpdateResourceW(handle, ident(kind), ident(name), LANGUAGE, pointer, len(data) if data is not None else 0):
            raise SystemExit("UpdateResource failed: %d" % ctypes.get_last_error())

    for number in old:
        update(RT_ICON, number, None)
    for number, data in images:
        update(RT_ICON, number, data)
    update(RT_GROUP_ICON, ICON_GROUP, new_group)
    if not kernel.EndUpdateResourceW(handle, False):
        raise SystemExit("EndUpdateResource failed: %d" % ctypes.get_last_error())
    print("icon: %d images removed, %d added with the numbers %d to %d" % (len(old), count, highest + 1, highest + count))


def write_checksum(product):
    with open(product, "rb") as f:
        d = bytearray(f.read())
    at = u32(d, 0x3C) + 24 + 64
    struct.pack_into("<I", d, at, checksum(bytes(d), at))
    with open(product, "wb") as f:
        f.write(d)
    print("checksum: %08X" % u32(d, at))


def finish(baseline, product, icon_file):
    """Steps after the second link.  Returns True if every check passes."""
    replace_icon(product, icon_file)
    write_checksum(product)
    wrong = misfits(Image(product))
    print("the header of the product fits its content: %s" % ("yes" if not wrong else "NO: " + ", ".join(wrong[:4])))
    return same_code_and_data(baseline, product) and not wrong


def compare_with_reference(product, reference):
    """Two builds of the same source may differ only in the timestamps, the GUID and the checksum."""
    a, b, other_file = Image(product), Image(reference), repo.show(reference)
    for name, image in (("the product", a), (other_file, b)):
        at = image.optional + 64
        if u32(image.data, at) != checksum(image.data, at):
            print("the checksum in %s is wrong: %08X, computed %08X" % (name, u32(image.data, at), checksum(image.data, at)))
            return False
    if len(a.data) != len(b.data):
        print("against %s: different length, %d and %d bytes" % (other_file, len(a.data), len(b.data)))
        return False
    fields = a.build_fields()
    if fields != b.build_fields():
        print("against %s: the build fields are in different places" % other_file)
        return False
    allowed, counts = {}, {}
    for name, (at, n) in fields.items():
        for i in range(at, at + n):
            allowed[i] = name
    other = []
    for i, (p, q) in enumerate(zip(a.data, b.data)):
        if p != q:
            if i in allowed:
                counts[allowed[i]] = counts.get(allowed[i], 0) + 1
            else:
                other.append(i)
    print("against %s: %d bytes differ in the build fields (%s), %d elsewhere%s" % (
        other_file, sum(counts.values()), ", ".join("%s %d" % x for x in sorted(counts.items())) or "none", len(other),
        ", the first at " + a.place(other[0]) if other else ""))
    return not other


def compare_with_record(product, row):
    """The same without the reference: compares the product with its row of products.tsv.  The record says which bytes are the
    build fields, not the product."""
    image, own = Image(product), record(product)
    at = image.optional + 64
    places = [tuple(map(int, x.rpartition(" ")[2].split("+"))) for x in row["build_fields"].split(", ")]
    wrong = [text for text, same in (
        ("the checksum in the product is wrong", u32(image.data, at) == checksum(image.data, at)),
        ("its length is %s and not %s bytes" % (own["bytes"], row["bytes"]), own["bytes"] == row["bytes"]),
        ("its build fields are in different places", own["build_fields"] == row["build_fields"]),
        ("bytes outside of the build fields are different", content(image.data, places) == row["content_sha256"])) if not same]
    print("against the record of %s in %s: %s" % (row["product"], repo.show(RECORDS), "every byte outside of the build fields is "
          "the same" if not wrong else "NO, " + ", ".join(wrong) + ".  Only the archived product itself can show where"))
    return not wrong


if __name__ == "__main__":
    if {"-h", "--help"} & set(sys.argv[1:]):
        print(__doc__)
        sys.exit(0)
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    for name in sys.argv[1:]:
        if not os.path.isfile(name):
            sys.exit(("a file is expected, but this is a folder: %s" if os.path.isdir(name) else "missing: %s") % name)
    sys.exit(0 if compare_with_reference(sys.argv[1], sys.argv[2]) else 1)
