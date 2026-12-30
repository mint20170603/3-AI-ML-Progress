"""Take the five resource files that the build needs out of your own copy of the game.

usage:  python extract_resources.py popcapgame1.exe FOLDER

popcapgame1.exe is the game program of the English release 1.0.0.1051; expected/samples.tsv lists its size and
SHA-256.  The script reads the file and never runs it.  FOLDER is the folder of the source: ML4/src in the whole
repository, or src if you work in only one of the folders ML1, ML3, ML4, ML7 and ML9.

The .gdf and .manifest files are copied unchanged.  The cursor and PlantsVsZombies_vista.ico get the header that a
.cur or .ico file needs.  PlantsVsZombies.ico is made from PlantsVsZombies_vista.ico: the resource compiler of
Visual Studio 2005 does not accept the PNG image in that icon, so the image is stored as a plain bitmap here.

All five files are compared with their known SHA-256 before anything is written.  The script never overwrites a
file.  A file that is already correct stays as it is; if one has other contents, nothing is written at all.

Exit status: 0 if all five files are in place, 1 if the script had to stop, 2 if the command is incomplete.
Tested with Python 3.12; no other package is needed.
"""
import hashlib
import struct
import sys
import zlib
from pathlib import Path

CURSOR, ICON, GROUP_CURSOR, GROUP_ICON, MANIFEST = 1, 3, 12, 14, 24  # resource types
PNG_START = b"\x89PNG\r\n\x1a\n"
PNG_SIDE = 256  # width and height of the PNG image in the icon

EXPECTED = {
    "Cursor13.cur": "9b99bddc70952f81092b3ef57ab6adadfc7c256c127c6abee2736c453058f217",
    "PlantsVsZombies.gdf": "b0e7082b1a53b38362a63e4932b3f597d3470827fbbf8c23e7f1f17b24a3c11e",
    "PlantsVsZombies.ico": "763f0f5701a300591bfc1c872da7c7d906fddd68ac75cf1a0131f21e7499325b",
    "PlantsVsZombies.manifest": "9f4b418013f868597243471be8da0cef6b5fc276177112b0b076326359452ac0",
    "PlantsVsZombies_vista.ico": "8b7be97aac27d3e88bd579527522ed80ffa6d222a032dcf642d255f21efdcebb",
}


class Problem(Exception):
    """Something the reader has to know; the text says what."""


def read_resources(data):
    """Return {(type, name, language): contents} for every resource of a 32-bit Windows program."""
    if data[:2] != b"MZ":
        raise Problem("this is not a Windows program")
    pe, = struct.unpack_from("<I", data, 0x3C)
    optional = pe + 24
    if data[pe:pe + 4] != b"PE\0\0" or struct.unpack_from("<H", data, optional)[0] != 0x10B:
        raise Problem("this is not a 32-bit Windows program")
    section_count, = struct.unpack_from("<H", data, pe + 6)
    optional_size, = struct.unpack_from("<H", data, pe + 20)
    resources_rva, = struct.unpack_from("<I", data, optional + 96 + 2 * 8)
    sections = [struct.unpack_from("<8sIIII", data, optional + optional_size + 40 * i) for i in range(section_count)]

    def cut(rva, size):
        for _, _, start, raw_size, raw_start in sections:
            if start <= rva and rva + size <= start + raw_size and raw_start + raw_size <= len(data):
                return data[raw_start + rva - start:raw_start + rva - start + size]
        raise Problem("the resource section is missing or damaged")

    table = cut(resources_rva, 16)
    for _, _, start, raw_size, _ in sections:
        if start <= resources_rva < start + raw_size:
            table = cut(resources_rva, start + raw_size - resources_rva)
    found = {}

    def walk(position, path):
        named, numbered = struct.unpack_from("<HH", table, position + 12)
        for i in range(named + numbered):
            key, child = struct.unpack_from("<II", table, position + 16 + 8 * i)
            if key & 0x80000000:
                start = key & 0x7FFFFFFF
                length, = struct.unpack_from("<H", table, start)
                key = table[start + 2:start + 2 + 2 * length].decode("utf-16-le")
            if not child & 0x80000000:
                found[path + (key,)] = cut(*struct.unpack_from("<II", table, child))
            elif len(path) < 2:  # type, name and language: never more than three levels
                walk(child & 0x7FFFFFFF, path + (key,))
            else:
                raise Problem("the resource section is missing or damaged")

    walk(0, ())
    return found


def only(resources, kind, name=None):
    """Return the one resource of this type (and name)."""
    match = [blob for key, blob in resources.items() if key[0] == kind and name in (None, key[1])]
    if len(match) != 1:
        raise Problem("this is not the expected program: it has %d resources of type %s instead of one"
                      % (len(match), kind))
    return match[0]


def icon_images(resources):
    """Return [(first eight bytes of the directory entry, image)] for the program's icon."""
    group = only(resources, GROUP_ICON)
    entries = [group[6 + 14 * i:20 + 14 * i] for i in range(struct.unpack_from("<H", group, 4)[0])]
    return [(entry[:8], only(resources, ICON, struct.unpack_from("<H", entry, 12)[0])) for entry in entries]


def icon_file(images):
    """Put images into the layout of an .ico file: directory first, then the images in the same order."""
    position = 6 + 16 * len(images)
    directory = struct.pack("<HHH", 0, 1, len(images))
    for start_of_entry, image in images:
        directory += start_of_entry + struct.pack("<II", len(image), position)
        position += len(image)
    return directory + b"".join(image for _, image in images)


def cursor_file(resources):
    """Put the program's cursor into the layout of a .cur file."""
    group = only(resources, GROUP_CURSOR)
    if struct.unpack_from("<H", group, 4)[0] != 1:
        raise Problem("the cursor has more than one image")
    width, double_height, _, _, _, number = struct.unpack_from("<HHHHIH", group, 6)
    image = only(resources, CURSOR, number)
    hot_x, hot_y = struct.unpack_from("<HH", image, 0)  # the hot spot stands in front of the image
    return struct.pack("<HHHBBBBHHII", 0, 2, 1, width, double_height // 2, 0, 0, hot_x, hot_y, len(image) - 4, 22) + image[4:]


def png_to_bitmap(png):
    """Turn the PNG image of the icon into the 32-bit bitmap with a mask that icons used before PNG."""
    position, packed, header = len(PNG_START), b"", None
    while position < len(png):
        length, kind = struct.unpack_from(">I4s", png, position)
        body = png[position + 8:position + 8 + length]
        if kind == b"IHDR":
            header = struct.unpack(">IIBBBBB", body)
        elif kind == b"IDAT":
            packed += body
        position += 12 + length
    if header != (PNG_SIDE, PNG_SIDE, 8, 6, 0, 0, 0):  # 8 bits each of red, green, blue and alpha, not interlaced
        raise Problem("the PNG image in the icon has an unexpected format")

    stride = 4 * PNG_SIDE
    full_size = PNG_SIDE * (stride + 1)  # every line starts with one byte that names its filter
    unpacker = zlib.decompressobj()
    raw = unpacker.decompress(packed, full_size + 1)  # the limit keeps a damaged image from filling the memory
    if len(raw) != full_size or not unpacker.eof or max(raw[::stride + 1]) > 4:
        raise Problem("the PNG image in the icon is damaged")

    rows, above = [], bytearray(stride)
    for y in range(PNG_SIDE):
        start = y * (stride + 1)
        rule, line = raw[start], bytearray(raw[start + 1:start + 1 + stride])
        for i in range(stride):  # undo the filter of this line
            left = line[i - 4] if i >= 4 else 0
            corner = above[i - 4] if i >= 4 else 0
            up = above[i]
            if rule == 0:
                guess = 0
            elif rule == 1:
                guess = left
            elif rule == 2:
                guess = up
            elif rule == 3:
                guess = (left + up) // 2
            else:
                to_left, to_up, to_corner = abs(up - corner), abs(left - corner), abs(left + up - 2 * corner)
                guess = left if to_left <= to_up and to_left <= to_corner else up if to_up <= to_corner else corner
            line[i] = (line[i] + guess) & 255
        rows.append(line)
        above = line

    pixels, mask = bytearray(), bytearray()
    for line in reversed(rows):  # bitmaps start with the bottom line
        bits = bytearray((PNG_SIDE + 31) // 32 * 4)
        for x in range(PNG_SIDE):
            red, green, blue, alpha = line[4 * x:4 * x + 4]
            pixels += bytes((blue, green, red, alpha))
            if alpha == 0:
                bits[x // 8] |= 0x80 >> x % 8
        mask += bits
    header = struct.pack("<IiiHHIIiiII", 40, PNG_SIDE, 2 * PNG_SIDE, 1, 32, 0, len(pixels) + len(mask), 0, 0, 0, 0)
    return header + bytes(pixels) + bytes(mask)


def make_files(data):
    """Return {file name: contents} for the five files."""
    resources = read_resources(data)
    images = icon_images(resources)
    plain = [(entry, png_to_bitmap(image) if image.startswith(PNG_START) else image) for entry, image in images]
    return {
        "Cursor13.cur": cursor_file(resources),
        "PlantsVsZombies.gdf": only(resources, "DATA", "__GDF_XML"),
        "PlantsVsZombies.ico": icon_file(plain),
        "PlantsVsZombies.manifest": only(resources, MANIFEST),
        "PlantsVsZombies_vista.ico": icon_file(images),
    }


def main(arguments):
    if {"-h", "--help"} & set(arguments):
        print(__doc__)
        return 0
    if len(arguments) != 2:
        print(__doc__)
        return 2
    program, folder, created = Path(arguments[0]), Path(arguments[1]), []
    try:
        if not folder.is_dir():
            raise Problem("the folder %s does not exist" % folder)
        try:
            files = make_files(program.read_bytes())
        except (struct.error, IndexError, UnicodeDecodeError, zlib.error):
            raise Problem("the file is damaged or incomplete") from None
        wrong = [name for name, blob in files.items() if hashlib.sha256(blob).hexdigest() != EXPECTED[name]]
        if wrong:
            raise Problem("this is not the expected program; these files would differ: " + ", ".join(wrong))

        missing, other = [], []
        for name, blob in files.items():
            try:
                if (folder / name).read_bytes() != blob:
                    other.append(name)
            except FileNotFoundError:
                missing.append(name)
        if other:
            raise Problem("nothing was written, because the folder holds other versions of: " + ", ".join(other))
        for name in missing:
            with open(folder / name, "xb") as new_file:  # stops if the file has appeared in the meantime
                created.append(name)
                new_file.write(files[name])
    except (OSError, Problem) as problem:
        print("Stopped: %s" % problem, file=sys.stderr)
        if created:
            print("Created before that, the last one possibly incomplete: " + ", ".join(created), file=sys.stderr)
        return 1
    for name, blob in files.items():
        print("%-26s %7d bytes  %s" % (name, len(blob), "created" if name in created else "already there"))
    print("All five files match their expected SHA-256.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
