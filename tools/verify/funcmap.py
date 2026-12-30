# -*- coding: utf-8 -*-
"""Writes the function table of the binary: start, size, how the function is referenced, and the name in the source.
usage: python -I -B -X utf8 funcmap.py <folder of the databases> <exe> <out.txt>
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import repo
from syms import Ctx


def main():
    args = repo.arguments(__doc__, 3)
    ctx = Ctx(args[0], args[1])
    if not ctx.fdb.starts:
        sys.exit("%s has no functions" % os.path.join(args[0], "funcs.pkl"))
    with open(args[2], "w", encoding="utf-8") as f:
        for i, s in enumerate(ctx.fdb.starts):
            e = ctx.fdb.end[s]
            nm = ctx.func_name(s) or ""
            f.write("%08X %6d %-14s callers=%-4d ptrs=%-3d %s\n" % (s, e - s, ctx.fdb.kind[s], len(ctx.fdb.callers[s]), len(ctx.fdb.ptr_refs[s]), nm))
    print("ok")


if __name__ == "__main__":
    repo.run(main)
