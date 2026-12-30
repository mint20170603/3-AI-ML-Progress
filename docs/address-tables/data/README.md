# The data behind the address tables

English | [简体中文](README.zh-CN.md)

You do not need this page to look something up, see [how to do that](../README.md). This folder has the same contents for programs. This page explains the columns, how the contents were checked, and what is uncertain.

## Files

All of them are text in UTF-8, with a tab between two columns. [columns.tsv](columns.tsv) explains the columns and the fixed words in English.

| File | Each row is |
|---|---|
| `functions.tsv` | A function with its address in each build, its parameters, registers and description |
| `function-names.tsv` | A name at an address. An address has several names if several functions are merged there |
| `merged-functions.tsv` | An address where several functions are merged, with the copy that the original, ML7 and ML4 kept |
| `globals.tsv` | A piece of global data with its address in each build |
| `classes.tsv`, `class-members.tsv` | A class, a member |
| `enums.tsv` | A value of an enumeration |
| `paths.tsv` | The path from the base address to an object |
| `addresses-in-notes.tsv` | An address that a description mentions, with its place in each build. Some lie inside of a function |
| `columns.tsv` | A column of the files above or a fixed word in it, with an English explanation |
| `source-lines.tsv` | A place in the source that the files above name, with a digest of its text for [the checking tool](#check-the-tables) |

## The programs

The tables hold for the original and for the products of round 464:

| Program | File | Functions | Global data | SHA-256 |
|---|---|---|---|---|
| 1051, ML9 | `original/popcapgame1.exe`, `ML9/product/PlantsVsZombies.exe` | 6,231 | 3,597 | `f9669af338964787a3785a7895791297d599295b8bb669b0db49443f736a1322` |
| ML7 | `ML7/product/PlantsVsZombies.exe` | All have the same machine code and address | 3,597 | `3ff950bc9310d511a9466a47093fbde3883c21db5c8a2f18e8e35e2d503d33cf` |
| ML4 | `ML4/product/PlantsVsZombies.exe` | All have the same machine code, 428 also the same address | 3,597 | `31bc898185d80e7ec3c9774724e976f81ee3b3d19d74aa34aef587d945e16611` |
| ML3 | `ML3/product/PlantsVsZombies.exe` | All have the same machine code, 694 also the same address | 3,597 | `17dd9e2c149daa4056f4f790b6f88b82ebbe81c1bf4047ad3a792ff6e02d27f7` |
| ML1 | `ML1/product/PlantsVsZombies.exe` | 6,200 have the same machine code, 21 of them also the same address. 25 are different, and 6 do not exist | 3,592 | `be672ed0dcfcacf413bccc0015ce784edfe8cee4dbf5c90627e82ec8029a871e` |

- The same machine code means: the same apart from addresses inside of it. In ML7, these addresses are the same as well. ML3 and ML1 have a few differences outside of the functions. The pages with their function addresses list them.
- ML7 has one remark: `5AFC50` has the same code, but also a second name, `Sexy::ToString`, which was merged there. The beta version 0.9.9.1029 has it, too. In the other builds nothing uses this function, so the linker left it out.
- The regular build (ML4) has a second file, `data/r464/PlantsVsZombies.exe`, which the linker made and whose resources were not replaced. Code (`.text`) and writable data (`.data`) are the same in both files. The constant data (`.rdata`) differ in only 17 bytes, all of them build times and an identifier of the debug information, so the ML4 addresses hold for both files.
- The main base and the addresses of many functions and data differ between the builds. The sizes of the classes and the offsets of their members are the same in the debug information of ML7, ML4, ML3 and ML1.
- For any other build, these addresses do not hold, and the tables have to be made again.

## The columns of the function table

| Column | Meaning |
|---|---|
| 地址 (address) | Address of the function in the original, and also in ML7 and ML9. Those of the other builds are in their folders and in `functions.tsv` |
| 大小 (size) | Length of the main part of the function, hexadecimal. A few functions have further parts elsewhere, for example `5C4C21` jumps to `5C4CD0`. Eight functions of the runtime library, such as `_ceil`, have a second entry inside. That entry has a row of its own, so the size in these rows reaches beyond the next start |
| 函数 (function) | The name and the parameters **as they are really passed**. `ecx = X* this` means passed in `ecx`. A parameter without a register is passed on the stack. From left to right, stack parameters are in the order in which they are pushed, so the last one is nearest to the return address. This is usually the reverse of the order in the source, with `this` at the end. 42 functions are exceptions: the optimization while linking changed the order of their stack parameters, and the table has the real order. `_Out_` marks a parameter that receives a result. If a function returns an object in the source, the caller passes an address for it, written as `_Out_ X&& _Result` |
| 返回值及影响的寄存器 (return value and registers) | In front of the semicolon the return value, behind it the other registers that may change. Without a return value, only the registers |
| 清栈 (stack) | The number of bytes that the caller has to remove from the stack after the call. Empty if there are none, because the function has no stack parameters or removes them itself. `0x4(+N)` means that any number of further parameters can follow. `(ebp)` means that the stack pointer stays lower until the caller restores it from `ebp` |
| 备注 (notes) | Purpose, places in virtual tables, other functions at this address, and differences from the old table. For library functions without a source, the object file |
| 源码文件 (source file) | Name of the file. The whole path and the line are in `functions.tsv` |

The original was built with optimization at link time (LTCG). The compiler then changes how parameters are passed: some go into registers, and some parameters of the source are not passed at all. The tables describe the machine code as it is. The notes name the parameters that exist only in the source.

All 6,231 functions of ML7, ML4 and ML3 have the same machine code as the original, apart from the addresses inside of it in ML4 and ML3. So these descriptions hold for them, too. In ML1, [25 functions are different](../../../ML1/docs/functions.md#机器码不同的函数), and [6 do not exist](../../../ML1/docs/functions.md#不存在的函数).

In the notes, `[[[(class*)]+0]+68]` means: the object starts with the address of its virtual table, and this table has the address of the function at +68. In `[[[(class*)]+88]+4]`, the address of the virtual table is at +88 of the object, which belongs to another base class. The `this` of such a function points to that part of the object and not to its start.

Two of the 6,231 rows are not functions of their own but parts of functions of the C runtime (`61C690`, `63BDD0`). They are kept so that the table fits the other data. The MAP file of the linker names another 40 places in the C runtime without marking them as functions, so they have no row. Two of them are in the note of the function in front: `631F46` (`_alloca_probe_8`) and `63A094` (the entry of the C function `sqrt`).

### How we checked the parameters

- The register or the place on the stack comes from the assembly listing that the regular build got while linking. The machine code is the same as in the original, so it holds there as well.
- We compared the total size of the stack parameters with the number in the original's `ret` instruction. All 4,219 functions that have a listing and remove their own parameters agree.
- We compared the register parameters with the machine code of the original, that is, with the registers that a function reads first. 55 rows of the old table had wrong registers, and all of them are corrected.
- Some functions of the C runtime have no listing. Their parameters come from the headers and sources of Visual C++ 2005 SP1, compared with the machine code.
- A few internal functions of the C runtime do not take parameters in a usual way, for example `63B247` and `63C100`. Their parentheses are empty, and the description names the input.

### Where the registers come from

Two independent programs analyzed the machine code. The tables list a register only if both found that it may change. Calls count as well: whatever the called function may change belongs to the caller, too. We looked at 12 helper functions of the C runtime that are written in assembly language separately.

- This is a **static analysis**. It says what may change. For indirect calls, through a pointer or a virtual table, it assumes the usual calling convention.
- **A register that is not listed is not guaranteed to keep its value.** Save the registers that you need.
- For 363 functions, the old table had other registers: it had too many for 237, too few for 125, and both for 1.

### Where the names come from

The original has no debug information, so there is only indirect evidence for what a function was called in it. `function-names.tsv` gives the evidence for each name. Several names at one address count separately, which makes 6,928 names:

| Evidence | Names | Meaning |
|---|---:|---|
| `beta-map` | 4,226 | The MAP file of the beta version 0.9.9.1029 has exactly this name |
| `VC8-library` | 1,379 | A name in the runtime library of Visual C++ 2005 SP1 |
| `VC8-header` | 1,211 | A template in the headers of Visual C++ 2005 SP1, such as those of the standard library |
| `prior-reconstruction` | 62 | A name that an earlier reconstruction project used, presumed |
| `system-library` | 22 | A library of the Windows development kit |
| `beta-type` | 13 | The type information of the beta version has this member function |
| `generated` | 8 | A function that the compiler makes by itself |
| `project-name` | 3 | A name that this project chose |
| `public-source` | 2 | The public source of the PopCap framework |
| `placeholder` | 2 | No name, only a place (`61C690`, `63BDD0`) |

This only tells where a name comes from. It does not prove that the original's source had it. The names of parameters come from the reconstructed source. They follow the debug information of the beta version where it has them, and are presumed elsewhere.

If the old table used another name, the note says “原表作……”.

### Merged functions

The linker keeps only one of several functions with the same machine code, so one address can have many names, up to 38. There are 273 such addresses. The builds did not always keep the same copy, and this is one reason for the different addresses. `merged-functions.tsv` says for each address which copy the original, ML7 and ML4 kept. It also has the decorated names, because different functions can look the same otherwise, for example two constructors of one class.

- For ML7 and ML4 the linker recorded which copy it kept, so this is certain. For ML3 and ML1 there is no such record, so the table does not name their copies.
- For the original there is no record, so we can only infer it from the order. The functions of one object file stand together in the program, so it matters which functions are around the address. We compared the original with a trial build whose object files already had the same order, and looked for the copies that leave the fewest functions to be moved. For 223 addresses only one copy fits. But for 2 of them (`5145A0`, `541960`), ML7 kept another copy from the same object file, although all functions of ML7 are at the original's addresses, too. So for these 2 only the object file is certain, and the other 221 are marked as inferred. For the remaining 50 addresses several copies fit, and the question is open.
- This is an inference. It does not prove what the source of the original or its linker really did. ML7 was arranged according to this inference, so the copies in ML7 are no additional evidence.

The column 源码文件 has the file of the copy that the original kept. If this is open, it has the file of the copy in ML7 (only `4459B0` and `511510` keep the name of the old table), and the note says “没有定论”. The column 函数 has only one of the names. It is the one of the old table if that has one, so 30 names differ from the copy that `merged-functions.tsv` gives for the original. For 21 of them, the note names that copy as well. For the other 9, it is open which copy the original kept. For how the linker chooses, see [the guide about merged functions](../../folding.md).

## About the memory table

- Integer types have 4 bytes if nothing else is said. `bool` has 1 byte. The types are those of the reconstructed source. Default arguments of `std` templates are left out.
- `std::string` has 1C (28) bytes: at `+4` a buffer of 16 bytes or a pointer, at `+14` the length, at `+18` `_Myres` (the capacity). If `_Myres` is less than 10 (16), the text is in the buffer. Otherwise `+4` has the address of the text. Look at the capacity and not at the length, because a string that became shorter can still use the pointer.
- `DataArray<X>` is the array for zombies, plants, projectiles and other objects:
  - `+0` address of the memory; `+4` the most places that were ever used, so a loop ends here; `+8` capacity; `+10` present number of items; `+18` address of the name of the array.
  - `+C` start of the list of freed places, that is, the place for the next new item. If it is equal to `+4`, there is no freed place, and a new one is used.
  - `+14` serial number for the next new item. It goes into the high 16 bits of the ID. It starts with a value that is computed from the name of the array, so it differs between arrays, see [the containers](../memory-pointers.md#容器).
  - Each item is the object itself, followed by its ID of 4 bytes. So a zombie has the size 158, and two neighbors are 15C apart. There can also be padding at the end: `Coin` has the size D0, its ID is at `+D0`, and two neighbors are D8 apart. In a loop, use the size of the whole item, see [the containers](../memory-pointers.md#容器).
  - The ID of a used place has the serial number in the high 16 bits (never 0) and the number of the place in the low 16 bits. The ID of an empty place has 0 in the high 16 bits and the next empty place in the low ones.
- `class-members.tsv` and other files say in the column 来历 (origin) where a description comes from: 沿用 (from the old table, which was right), 补充 (extended), 改正 (corrected), 新写 (new), 推断 (inferred) and 规则 (written for all of a kind). Inferred means that there is only indirect evidence, for example only the contents or the use.
- The sizes of the classes and the offsets and types of the members come from the debug information of this project's builds. All 248 classes are the same in ML7, ML4, ML3 and ML1. The original has no debug information, so it proves only what its machine code uses: where a function reads or writes a member through an offset, the same machine code means the same offset. For members without a function that uses them, the offset, the name and the type are presumed. The two Windows structures `_RTL_CRITICAL_SECTION` and `_RTL_CRITICAL_SECTION_DEBUG` follow the public definitions.
- Most names of members come from the debug information of the beta version and from an earlier reconstruction project.
- The values of the enumerations are those in the source of the regular build, except for `CreditLayer`, see the next point. Only numbers remain after compiling, so the original can prove the numbers that it uses but no names. In `enums.tsv`, the column 测试版1029的值 has the value that the debug information of the beta version 0.9.9.1029 gives for the same name. Compared with it, 1,603 of the 2,356 values in the table (including those of `CreditLayer`) are the same, 694 are different, and 59 are not recorded. The different ones all come from items that 1051 has in addition or no longer has, which move the numbers behind them: 617 resource numbers, 67 values of `ParticleEffect`, 7 of `MessageStyle`, and the three totals `NUM_ADVICE_TYPES`, `NUM_GAME_MODES` and `NUM_REANIMS`.
- `CreditLayer` is the exception: the source gives no numbers for this enumeration, which makes them 0, 1 and 2, and does not use it. The 1, 2 and 3 in the table are those of the beta version, and the code of 1051 uses the same three numbers for the same three layers.
- There are 3,597 pieces of global data. The original has no names for them, so we used ML7: it differs from the original only in build information and signature, and its linker wrote down a name for each place. The column 定位依据 of `globals.tsv` says how the place in the original was found:

| Evidence | Number | Meaning |
|---|---:|---|
| `引用` (reference) | 3,380 | The code or other data have its address, and the original and ML7 have the same address in the same place. For 10 of them, only addresses inside of the data were found, and none of its start |
| `名称和内容` (name and contents) | 179 | ML7 has this name, and the contents there are the same as in the original. We found nothing that uses it |
| `名称` (name) | 2 | ML7 has this name. The place has no contents before the program starts, and we found nothing that uses it |
| `相同的几个之一` (one of several equal ones) | 3 | `_bad_alloc_Message`, of which several object files have a copy with the same contents. The three addresses are in the order of ML7, so it is not certain which object file each one belongs to |
| `推定` (presumed) | 33 | We found no address that leads to it, and the contents do not help: 19 have only zeros in the file, and 14 have no contents in it. The place in the original is only presumed from ML7. The column 1051地址 has `-`, and the memory table has these rows at the end of each kind. That we found no address does not mean that the program never uses the data |

- 第423轮的依据 is older evidence, from the time when the regular build of round 423 was in use: `anchor` (3,296) is the start of a block in the list for the relaid file of that time, and `span` (265) lies inside of such a block. `gap-same-delta` (30) and `gap` (3) lie between two pieces of data that were already matched. The other 3 were matched by their contents or by references inside of them, which is weaker evidence.
- The object file `CIL library: CIL module` stands for code that was only made while linking, so there is no object file to name.

## Results of the check

The tables started from two older tables of the community. We checked and corrected them item by item with the source of this project, the machine code of the original and of the builds, and the debug information, and added what was missing:

| | Function table | Memory table |
|---|---|---|
| Rows of the old table | 3,733 rows with functions | 2,351 rows |
| Unchanged | 2,183 rows | 1,905 rows whose offset or value is right |
| Corrected or extended | 1,548 rows, 2 of them with a wrong address | Offset, value or name in 57 rows, description in 101 rows |
| Without a row of their own | 2 rows: entries in the C runtime with names of their own that the MAP file does not mark as functions, now in the note of the function in front | 286 rows: headings, remarks, empty rows, Windows structures, places inside of a member and so on |
| Not usable | None | 2 rows: places outside of `LawnApp`, without evidence |
| New | 2,505 functions | Descriptions of 1,474 members and 1,260 values of enumerations, and nearly all of the global data |
| Now | 6,231 rows | 4,245 members of 248 classes, 2,356 values of 117 enumerations, 3,597 pieces of global data |

## What is still uncertain

- Everything that the notes mark with 推断 (inferred) or 待考 (open).
- The old memory table claims that two places behind the `LawnApp` object have a purpose. We found no machine code that uses them, so they are not in these tables.
- Which copy of merged functions the original kept is an inference. For 50 addresses it is open, and for 2 only the object file is certain.
- For the 33 pieces of global data without a reference, the place in the original is only presumed. The 3 copies of `_bad_alloc_Message` are only in a presumed order.
- The names of enumeration values, and the offset, name and type of members that no function was found to use.
- The descriptions are based on the reconstructed source, the machine code and the debug information. The functions built from this source are the same as in the original, but names of variables, comments and the way it is written can differ from the author's.

## Check the tables

`tools/check_tables.py` compares these tables with the programs of the five builds, the original, and the MAP file and the source of the regular build. It only reads, and it takes less than 10 seconds:

```powershell
python -I -B -X utf8 tools/check_tables.py
```

- In each build it checks the machine code of the functions and the contents of the global data. It also checks that the pages, the Excel file and the files of this folder say the same, where the addresses that the descriptions mention are in each build, the links, and the lines of the source that the tables name. Texts, jump tables and the code for exceptions have no rows here. For them it only compares the text or 16 bytes, which is weaker evidence. It cannot tell whether a description is right.
- The repository does not have the programs that made the tables. If you correct something, change the same item in `functions.md`, `functions.xlsx`, `memory-pointers.md`, `memory-pointers-tree.txt`, `memory-pointers-tree.md` and in this folder, and also in `docs/` of ML1, ML3 and ML4 if it stands there. Then run the tool. It lists what still differs. At the end, `tools/level_folders.py --write` makes the copies in `docs/` of ML7 and ML9 again.
- After a change in `ML4/src/`, it lists the lines whose text is different now. Look at the descriptions that name them, correct the line numbers, and run it with `--write` to record the present text.

## Where the content comes from

- `内存基址.txt`: its first row names wiki.pvz1.com as the source. SHA-256 `1b1387ce401cf8ad2d28d84ccdd5894a91beb153a7d1eecabd4964e5eee58a4f`. The column 来历 marks what we kept with 沿用, and what we extended or corrected with 补充 or 改正.
- `原版函数 v3.733.xlsx`: a function table by other authors. Most of the descriptions that we kept come from it. SHA-256 `aac6fd524ecb39f83400304f5de22be326ccf85b044516bdec5c845a44d14c52`. Every function with a 原表行号 (row in the old table) in `functions.tsv` was in it.
- The colors in `functions.xlsx` come from this old table as well. Text that also stands in the old table keeps its color. Only a word with several colors or fonts gets the one that most of it has, and colors that are very close to each other became one. For names that are new or do not match, we looked at the class of `this`, and at the type of other pointers and references. If the old table has the same at two or more addresses, and at least nine in ten have the same color, the name gets this color. Otherwise it is black. The old table does not say what its colors mean. So they do not tell whether a parameter is read or written, or who has to free an object.
- This project wrote everything else. It is based on the reconstructed source, the files of round 464's builds (MAP files, debug information, assembly listings and records of the linker), the machine code of the original, the MAP file and the debug information of the beta version 0.9.9.1029, and the sources that come with Visual C++ 2005 SP1.
- Neither of the two old tables is in the repository. For the terms of use, see [the sources](../../../SOURCES.md#sources-of-the-address-tables).
