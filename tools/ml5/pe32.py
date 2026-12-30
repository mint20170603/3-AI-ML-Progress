"""A small reader of PE32 files, and helpers for tables."""
import io
import csv
import struct
from dataclasses import dataclass

def need(test, message):
    if not test:
        raise ValueError(message)

def u16(b, p):
    return struct.unpack_from("<H", b, p)[0]

def u32(b, p):
    return struct.unpack_from("<I", b, p)[0]

def table(data):
    with io.StringIO(data.decode("utf-8-sig"), newline="") as f:
        yield from csv.DictReader(f, delimiter="\t")


def encode(headings, rows):
    with io.StringIO(newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(headings.split())
        writer.writerows(rows)
        return stream.getvalue().encode("utf-8")


@dataclass(frozen=True)
class Section:
    name: str
    rva: int
    vs: int
    raw: int
    size: int
    flags: int

class PE:
    def __init__(self, data):
        self.b = data
        need(len(data) >= 64 and data[:2] == b"MZ", "bad headers")
        self.nt = u32(data, 60)
        self.opt = self.nt + 24
        need(self.opt+224 <= len(data) and data[self.nt:self.nt+4] == b"PE\0\0", "bad headers")
        need(u16(data, self.nt+4) == 0x14c and u16(data, self.opt) == 0x10b, "requires i386 PE32")
        need(u32(data, self.opt+92) == 16, "expected 16 data directories")
        self.base = u32(data, self.opt+28)
        self.hsize = u32(data, self.opt+60)
        self.image_size = u32(data, self.opt+56)
        self.fa = u32(data, self.opt+36)
        self.sa = u32(data, self.opt+32)
        self.st = self.opt + u16(data, self.nt+20)
        self.dirs = [struct.unpack_from("<II", data, self.opt+96+i*8) for i in range(u32(data,self.opt+92))]
        self.sections = {}
        need(self.st+40*u16(data, self.nt+6) <= len(data), "truncated section table")
        for i in range(u16(data, self.nt+6)):
            p = self.st + 40*i
            name = data[p:p+8].rstrip(b"\0").decode("ascii")
            vs, rva, size, raw = struct.unpack_from("<4I", data, p+8)
            need(name not in self.sections and raw+size <= len(data), "invalid section " + name)
            self.sections[name] = Section(name, rva, vs, raw, size, u32(data,p+36))

    def offset(self, va, length=1):
        rva = va - self.base
        if 0 <= rva and rva+length <= self.hsize:
            return rva
        for s in self.sections.values():
            d = rva-s.rva
            if 0 <= d and d+length <= s.size:
                return s.raw+d
        raise ValueError(f"unbacked VA {va:X}, length {length}")

    def read32(self, va):
        return u32(self.b, self.offset(va,4))

    def relocs(self):
        rva, size = self.dirs[5]
        if not size:
            return
        p = self.offset(self.base+rva,size)
        end = p+size
        while p < end:
            page, length = struct.unpack_from("<II", self.b,p)
            need(page%4096 == 0 and 8 <= length <= end-p and length%2 == 0, "bad relocation block")
            for j in range(p+8,p+length,2):
                entry = u16(self.b,j)
                if entry>>12:
                    need(entry>>12 == 3,"unexpected relocation kind")
                    yield self.base+page+(entry & 4095)
            p += length
