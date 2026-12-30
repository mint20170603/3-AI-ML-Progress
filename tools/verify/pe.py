# -*- coding: utf-8 -*-
"""A small PE32 reader without third-party libraries, imported by the other tools."""
import struct


class Section:
    __slots__ = ("name", "vaddr", "vsize", "raw_off", "raw_size", "chars")

    def __init__(self, name, vaddr, vsize, raw_off, raw_size, chars):
        self.name = name
        self.vaddr = vaddr
        self.vsize = vsize
        self.raw_off = raw_off
        self.raw_size = raw_size
        self.chars = chars

    def __repr__(self):
        return "<%s va=%08X vs=%X raw=%X rs=%X ch=%08X>" % (
            self.name, self.vaddr, self.vsize, self.raw_off, self.raw_size, self.chars)


class PE:
    def __init__(self, path):
        with open(path, "rb") as f:
            self.data = f.read()
        d = self.data
        self.e_lfanew = struct.unpack_from("<I", d, 0x3C)[0] if d[:2] == b"MZ" and len(d) >= 0x40 else len(d)
        if d[self.e_lfanew:self.e_lfanew + 4] != b"PE\0\0" or len(d) < self.e_lfanew + 0xF8:
            raise SystemExit("not a Windows program: %s" % path)
        coff = self.e_lfanew + 4
        (self.machine, self.nsec, self.timestamp, _, _, self.opt_size,
         self.characteristics) = struct.unpack_from("<HHIIIHH", d, coff)
        opt = coff + 20
        self.opt_off = opt
        self.magic = struct.unpack_from("<H", d, opt)[0]
        if self.magic != 0x10B:
            raise SystemExit("not a 32-bit program (PE32): %s" % path)
        self.linker_major, self.linker_minor = struct.unpack_from("<BB", d, opt + 2)
        (self.size_code, self.size_idata, self.size_udata, self.entry_rva,
         self.base_code, self.base_data, self.image_base) = struct.unpack_from("<IIIIIII", d, opt + 4)
        self.section_align, self.file_align = struct.unpack_from("<II", d, opt + 32)
        self.size_image, self.size_headers, self.checksum = struct.unpack_from("<III", d, opt + 56)
        self.subsystem = struct.unpack_from("<H", d, opt + 68)[0]
        self.num_dirs = struct.unpack_from("<I", d, opt + 92)[0]
        if self.num_dirs > 16 or len(d) < opt + self.opt_size + 40 * self.nsec:
            raise SystemExit("the header of the program is damaged: %s" % path)
        self.dirs = []
        for i in range(self.num_dirs):
            self.dirs.append(struct.unpack_from("<II", d, opt + 96 + i * 8))
        sec_off = opt + self.opt_size
        self.sections = []
        for i in range(self.nsec):
            o = sec_off + i * 40
            name = d[o:o + 8].rstrip(b"\0").decode("latin1")
            vsize, vaddr, raw_size, raw_off = struct.unpack_from("<IIII", d, o + 8)
            chars = struct.unpack_from("<I", d, o + 36)[0]
            if raw_off + raw_size > len(d):
                raise SystemExit("section %d of the program lies outside the file: %s" % (i + 1, path))
            self.sections.append(Section(name, vaddr, vsize, raw_off, raw_size, chars))

    # ---- address conversion ----
    def rva2off(self, rva):
        for s in self.sections:
            if s.vaddr <= rva < s.vaddr + max(s.vsize, s.raw_size):
                delta = rva - s.vaddr
                if delta < s.raw_size:
                    return s.raw_off + delta
                return None  # in the uninitialised part (bss)
        return None

    def va2off(self, va):
        return self.rva2off(va - self.image_base)

    def section_of_va(self, va):
        rva = va - self.image_base
        for s in self.sections:
            if s.vaddr <= rva < s.vaddr + max(s.vsize, s.raw_size):
                return s
        return None

    def read(self, va, n):
        off = self.va2off(va)
        if off is None:
            return None
        return self.data[off:off + n]

    def u8(self, va):
        b = self.read(va, 1)
        return None if b is None or len(b) < 1 else b[0]

    def u16(self, va):
        b = self.read(va, 2)
        return None if b is None or len(b) < 2 else struct.unpack("<H", b)[0]

    def u32(self, va):
        b = self.read(va, 4)
        return None if b is None or len(b) < 4 else struct.unpack("<I", b)[0]

    def i32(self, va):
        b = self.read(va, 4)
        return None if b is None or len(b) < 4 else struct.unpack("<i", b)[0]

    def f32(self, va):
        b = self.read(va, 4)
        return None if b is None or len(b) < 4 else struct.unpack("<f", b)[0]

    def f64(self, va):
        b = self.read(va, 8)
        return None if b is None or len(b) < 8 else struct.unpack("<d", b)[0]

    def cstr(self, va, maxlen=4096):
        off = self.va2off(va)
        if off is None:
            return None
        end = self.data.find(b"\0", off, off + maxlen)
        if end < 0:
            return None
        return self.data[off:end]

    def wstr(self, va, maxlen=4096):
        off = self.va2off(va)
        if off is None:
            return None
        out = []
        for i in range(maxlen):
            c = struct.unpack_from("<H", self.data, off + i * 2)[0]
            if c == 0:
                break
            out.append(chr(c))
        return "".join(out)

    # ---- import table ----
    def imports(self):
        """Returns {iat_va: (dll, name or ordinal)}."""
        res = {}
        rva, size = self.dirs[1]
        if rva == 0:
            return res
        off = self.rva2off(rva)
        while True:
            oft, _, _, name_rva, ft = struct.unpack_from("<IIIII", self.data, off)
            if name_rva == 0 and ft == 0:
                break
            dll = self.cstr(self.image_base + name_rva).decode("latin1")
            thunk_rva = oft if oft else ft
            i = 0
            while True:
                t = self.u32(self.image_base + thunk_rva + i * 4)
                if not t:
                    break
                if t & 0x80000000:
                    nm = "#%d" % (t & 0xFFFF)
                else:
                    nm = self.cstr(self.image_base + t + 2).decode("latin1")
                res[self.image_base + ft + i * 4] = (dll, nm)
                i += 1
            off += 20
        return res
