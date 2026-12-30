# -*- coding: utf-8 -*-
r"""Where does a data section of our image get longer or shorter than that of the original?  Read-only.

fcmp.py learns from matching code which data symbol of ours is at which address of the original (s2a.pkl: symbol ->
original address; a2a.pkl: unnamed address of ours -> original address).  In address order, the shift
(original address minus our address) stays constant while both images hold the same bytes in the same order.  Every
change of the shift is a place where something is missing, extra, of another size or in another order.

Printed: the runs of constant shift inside one section (first and last symbol, object, number of symbols), and for every
change the difference of the shift (+N = the original has N bytes more between the two runs, -N = ours has).
In the output, 1051 means the original executable, version 1.0.0.1051.

usage: python -I -B -X utf8 datashift.py <folder> [--sect .data|.rdata] [--min N] [--items LO HI] [--inspect]
  <folder>      : the output folder of verify.py, such as work/verify
  --min N       : print only changes of at least N bytes (default 1)
  --items LO HI : list every paired item between two addresses of our image (hexadecimal)
  --inspect     : print what the two pickles look like and stop
"""
import bisect
import os
import pickle
import re
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import repo  # noqa: E402
ORIG = str(repo.path("original_exe"))


def sections(path):
    data = open(path, "rb").read()
    pe = struct.unpack_from("<I", data, 0x3C)[0]
    nsec = struct.unpack_from("<H", data, pe + 6)[0]
    optsz = struct.unpack_from("<H", data, pe + 20)[0]
    base = struct.unpack_from("<I", data, pe + 24 + 28)[0]
    off = pe + 24 + optsz
    out = {}
    for i in range(nsec):
        name = data[off:off + 8].rstrip(b"\0").decode("latin-1")
        vsize, va = struct.unpack_from("<II", data, off + 8)
        out[name] = (base + va, base + va + vsize)
        off += 40
    return out


def load_map(path):
    syms = []
    pat = re.compile(r"^\s*000[0-9a-f]:[0-9a-f]{8}\s+(\S+)\s+([0-9a-f]{8})\s+(?:f\s+)?(?:i\s+)?(\S.*)$")
    with open(path, "r", encoding="mbcs", errors="replace") as f:
        for line in f:
            m = pat.match(line)
            if m:
                syms.append((int(m.group(2), 16), m.group(1), m.group(3).strip()))
    syms.sort()
    return syms


def main():
    args = repo.arguments(__doc__, 1)
    sect = ".data"
    minn = 1
    if "--sect" in args:
        i = args.index("--sect")
        sect = args[i + 1]
        del args[i:i + 2]
    if "--min" in args:
        i = args.index("--min")
        minn = int(args[i + 1])
        del args[i:i + 2]
    inspect = "--inspect" in args
    items = None
    if "--items" in args:          # --items LO HI (hex, our addresses): list every paired item in the range
        i = args.index("--items")
        items = (int(args[i + 1], 16), int(args[i + 2], 16))
        del args[i:i + 3]
    args = [a for a in args if not a.startswith("--")]
    build = os.path.abspath(args[0])
    if not os.path.isfile(os.path.join(build, "s2a.pkl")):
        sys.exit("%s has no s2a.pkl.  Give the output folder of verify.py, such as work/verify." % repo.show(build))
    s2a = pickle.load(open(os.path.join(build, "s2a.pkl"), "rb"))
    a2a = pickle.load(open(os.path.join(build, "a2a.pkl"), "rb"))
    if inspect:
        for nm, obj in (("s2a", s2a), ("a2a", a2a)):
            print(nm, type(obj), len(obj))
            if isinstance(obj, dict):
                for k in list(obj)[:5]:
                    print("   ", repr(k)[:80], "->", repr(obj[k])[:80])
        return
    ours_sec = sections(os.path.join(build, "PlantsVsZombies.exe"))
    orig_sec = sections(ORIG)
    lo, hi = ours_sec[sect]
    olo, ohi = orig_sec[sect]
    print("%s: ours %X..%X (%d bytes), 1051 %X..%X (%d bytes), difference %+d" % (
        sect, lo, hi, hi - lo, olo, ohi, ohi - olo, (hi - lo) - (ohi - olo)))
    syms = load_map(os.path.join(build, "PlantsVsZombies.map"))
    by_addr = {}
    for a, n, o in syms:
        by_addr.setdefault(a, (n, o))
    addrs = [s[0] for s in syms]
    rows = []
    # s2a: address of a symbol of ours -> 1051 address (functions and data; only the data of this section is used)
    for a, oaddr in s2a.items():
        if not isinstance(a, int) or not isinstance(oaddr, int):
            continue
        if lo <= a < hi and olo <= oaddr < ohi:
            n, o = by_addr.get(a, ("(%X)" % a, "?"))
            rows.append((a, oaddr, n, o))
    if isinstance(a2a, dict):
        for a, oaddr in a2a.items():
            if isinstance(a, int) and isinstance(oaddr, int) and lo <= a < hi and olo <= oaddr < ohi:
                i = bisect.bisect_right(addrs, a) - 1
                o = syms[i][2] if i >= 0 else "?"
                rows.append((a, oaddr, "(unnamed %X)" % a, o))
    rows.sort()
    print("paired data items in the section: %d" % len(rows))
    if items:
        for a, oa, name, o in rows:
            if items[0] <= a < items[1]:
                print("   ours %X  1051 %X  shift %+d  %-44s %s" % (a, oa, oa - a, name[:44], o[:40]))
        return
    runs = []
    for a, oa, name, o in rows:
        sh = oa - a
        if runs and runs[-1][0] == sh:
            runs[-1][2] = (a, oa, name, o)
            runs[-1][3] += 1
        else:
            runs.append([sh, (a, oa, name, o), (a, oa, name, o), 1])
    print("runs of constant shift: %d" % len(runs))
    prev = None
    for sh, first, last, n in runs:
        if prev is not None:
            d = sh - prev[0]
            if abs(d) >= minn:
                print("   change %+d bytes (%s) between ours %X and %X" % (
                    d, "1051 has more" if d > 0 else "ours has more", prev[2][0], first[0]))
        print("shift %+7d  %4d items  ours %X..%X  %-34s .. %-34s  [%s .. %s]" % (
            sh, n, first[0], last[0], first[2][:34], last[2][:34], first[3][:28], last[3][:28]))
        prev = (sh, first, last)


if __name__ == "__main__":
    main()
