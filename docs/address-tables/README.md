# Address tables: functions and memory pointers

English | [简体中文](README.zh-CN.md)

This folder has the function table (6,231 rows) and the memory table (3,597 pieces of global data, 248 classes, 117 enumerations) of the original, the English release 1.0.0.1051 (`original/popcapgame1.exe`). The addresses in the builds of this project are in `docs/` of the folder of each build. The tables are in Chinese, but names, types and addresses are the same in every language.

## Choose the folder first

In two programs, the same address is often a different thing. So first find out which program your address belongs to:

| Program | Functions | Objects, global data, enumerations |
|---|---|---|
| Original (1051), ML7, ML9 | [Function table](functions.md) | [Memory table](memory-pointers.md) |
| ML4 (regular build) | [Functions in ML4](../../ML4/docs/functions.md) | [Main base and data in ML4](../../ML4/docs/memory-pointers.md) |
| ML3 (it also stands for ML2) | [Functions in ML3](../../ML3/docs/functions.md) | [Main base and data in ML3](../../ML3/docs/memory-pointers.md) |
| ML1 | [Functions in ML1](../../ML1/docs/functions.md) | [Main base and data in ML1](../../ML1/docs/memory-pointers.md) |

- The two tables in this folder have the addresses of the original, and also the parameters, return values, offsets of members and descriptions. ML7 and ML9 have the same addresses, so look them up directly. Their folders have copies of both tables.
- The tables in `ML4/docs/`, `ML3/docs/` and `ML1/docs/` only lead from the addresses of that build to those of the original. Use them first, and then the two tables here. For what these builds are, see [the guides](../README.md#terms).
- [functions.xlsx](functions.xlsx) is the same function table, with types, registers and `this` set apart by the color of the text and by bold type.
- [memory-pointers-tree.txt](memory-pointers-tree.txt) is the same memory table, drawn as trees: from the main base down, level by level, with the offsets of nested structures added up. [memory-pointers-tree.md](memory-pointers-tree.md) has the same trees below headings, with links to jump to them.
- [data/](data/README.md) has the same contents for programs, and explains the columns, the evidence and what is uncertain. You rarely need it. It also has [the columns in English](data/README.md#the-columns-of-the-function-table).

Both tables are long pages that take a moment to open. If a website does not show them as tables, search in the raw or the downloaded file.

## How to look something up

- **You have an address**: search the function table and then, if it is not a function, the memory table. Both list only starts. If the address is not there, find the nearest start in front of it, and check that the distance is less than the size of the function (大小, hexadecimal) or of the data (字节, a decimal number).
- **You have a name**: search for it. If several functions are merged at one address, the column 函数 has only one of them, and the note (备注) has up to five others. If you do not find a name, search [data/function-names.tsv](data/function-names.tsv), which has all names at each address. Several pieces of global data can have the same name, for example if a class has two virtual tables, so look at the address as well.
- **You want to read or change a member of an object**: find the address of the object in [the paths](memory-pointers.md#基址与路径), and then the offset in the section of its class. Or follow [the tree](memory-pointers-tree.md) down from the main base. Where a line says 就在这里 (right here), there is no pointer to read, so add the offset directly. An example, the x position of the zombie in place number i:
  1. Check that `[6A9EC0]` (`LawnApp`), `[[6A9EC0]+768]` (`Board`) and `[[[6A9EC0]+768]+90]` (the memory of the zombie array) are not 0, and that i is less than `[[[6A9EC0]+768]+94]` (the most places that were ever used).
  2. The address of this item is p = `[[[6A9EC0]+768]+90]` + i×15C.
  3. Check that the high 16 bits of the ID `[p+158]` are not 0. If they are 0, the place is empty.
  4. The x position `mPosX` is at `[p+2C]`, a floating-point number.

  For ML4 and ML3 replace `6A9EC0` with `6A9EC8`, for ML1 with `6A8EC8`. Everything else is the same. A valid ID only says that the place is in use. Whether the zombie is already dead is in its own members.
- **You want to know where a function or data of the original is in ML4, ML3 or ML1**: search the two tables of that build for the original's address or for the name.

Addresses and offsets are hexadecimal, without `0x`. Something like `0x4` is a value. `[x]` stands for the four bytes that are stored at the address x. All addresses in the descriptions are those of the original.
