# The ML1 build

English | [简体中文](README.zh-CN.md)

This is the source of the regular build without the [items that we invented](../../docs/builds.md#what-is-invented-in-the-regular-build). Only the icon stays, because the build needs it. The result shows which level the source reaches without them: **ML1**. The folder [ML1](../../ML1/README.md) has this source, the program, and a `build.cmd` that makes it again. [The builds](../../docs/builds.md) compares it with the others, and lists [what stays](../../docs/builds.md#what-stays-in-the-plain-build). An earlier build of this kind, made in [round 458](../../docs/README.md#terms), started from the source of round 423 and kept two more of the invented items.

| File | Content |
|---|---|
| [changes.patch](changes.patch) | The changes to 11 source files. It fits `ML4/src/` exactly. Nine files keep their number of lines, with empty lines in place of what is gone. `Projectile.cpp` has 10 lines less in its middle, so the lines behind them have lower numbers there. `mdct.c` has 20 lines less at its end. |
| [files.tsv](files.tsv) | SHA-256 of these files before and after, and the numbers of added and removed lines |
| [functions.tsv](functions.tsv) | The 42 entries of the tool's summary: 25 have other instructions, 6 are gone, and 11 have equal code. `result` has the terms of [compare_builds.py](../../tools/verify/compare_builds.py), `original` is the place of the regular build's function in the original, and it is empty where the pairing table has no place. `cause` refers to the table below. |
| [data.tsv](data.tsv) | The 66 places in the data where the tool finds a difference, with an explanation. The addresses are those of the regular build, or of the new one where `build` says `new`. |

## Check your own build

If you only want the program, use `build.cmd` in [ML1](../../ML1/README.md). The steps here also compare it with the original and with the regular build. Use a copy. The new folder must be outside of this repository, for example beside it, and it must not exist yet. Its path must have fewer than 115 characters, only ASCII ones, but no `%` and no `;`.

```powershell
python -I -B -X utf8 tools/ml5/trial_copy.py research/r464-ml1 ../ml1
cd ../ml1
python -I -B -X utf8 tools/build/build.py --name ml1
python -I -B -X utf8 tools/check_build.py work/ml1
python -I -B -X utf8 tools/verify/compare_builds.py work/pair-build --expect research/r464-ml1
python -I -B -X utf8 tools/build/final_image.py work/ml1/final/PlantsVsZombies.exe ML1/product/PlantsVsZombies.exe
```

The commands take three to five minutes, and more on a busy computer. **Two of them end with an error, and that is expected.** Go on with the next command if you see this:

- **`build.py`** says that the length differs, `2998272 and 3002368 bytes`, and then `The build itself is complete.`
- **`check_build.py`** has `FAILED` for `comparison` and `pairing`, because it compares with the original and finds different functions. Its step `data` has `not run`.
- **`compare_builds.py`** compares your build with the regular one. It has to say `the same rows` twice, once for `functions.tsv` and once for `data.tsv`. This means that your build differs from the regular build in the places that these two tables list, and nowhere else. It does not compare the instructions of a different function with ours.
- **`final_image.py`** compares your file with the archived one, byte by byte. Its line has to end with `0 elsewhere`. Then your file has the same code and data, so the [reasons for ML1](#why-ml1-and-not-ml2) hold for it as well.

We built it twice, in two copies. The files differ in 22 bytes. They all belong to the timestamps, the debug GUID and the checksum.

If [our own products are missing](../../docs/prerequisites.md#without-the-archived-build), first build and check a regular product of your own, and then run the commands that `trial_copy.py` prints. In this case, `compare_builds.py` uses your regular build, and `build.py` compares with [the record](../../tools/build/products.tsv) of the regular product. The last command is not among them, because it needs the archived file. In its place, `build.cmd` in `ML1` compares with the record of this build.

## How far is it from the original?

These are the figures of the archived file. In the last rows, your own build can differ from them by a few bytes.

| Level | Check | Result |
|---|---|---|
| ML3 | Functions with an address comment | 1,857 of 1,875 are equal, 17 differ, and 1 has no code of its own in either program |
| ML4 | Bytes in front of the PE header | 148 of 248 are equal. The [Rich header](../../docs/README.md#terms) has other counts, and its key depends on them. |
| ML4 | Fields of the PE header | All 85 fixed fields are equal |
| ML4 | Imports | All 276 are the same |
| ML4 | Resources | All 18 are the same. The section also holds their addresses, so 21 of its 221,184 bytes differ. |
| ML5 | Entry point | 975 bytes lower |
| ML6 | Section table | 30 of 40 fields are equal. The code section is 2,208 bytes shorter, and `.rdata` 640. |
| ML7 | Bytes outside the build fields and the signature | 2,745,421 of 2,998,241 differ |
| ML8 | Bytes outside the signature | 2,745,445 of 2,998,265 differ |
| ML9 | All bytes | 2,745,451 of 2,998,272 differ, and the original is 9,528 bytes longer |

The high numbers in the last rows do not mean that most of the program is different. Shorter functions move everything behind them, and moved code has other addresses in it.

## What changes

| `cause` | What we took out | What the build does without it |
|---|---|---|
| `trace` | The code behind `return;` in three functions of `TodDebug.cpp` | The compiler sees that these functions ignore their arguments. So their callers pass fewer texts, and 10 of them have one local object less. The code also calls `TodVsnprintf`, which uses `__try`. Without this call, five functions of the runtime library are not loaded. |
| `map` | `UnusedIntMapOwner` in `Graphics.cpp` | The functions of `std::map<string, int>` lose a parameter for which the program only passes 0, and `erase` contains `_Min`. |
| `image` | `UnusedImageDrawer` in `Graphics.cpp` | Two forms of `Graphics::DrawImage` no longer align their stack frames. |
| `wide` | The form of `GetPathFrom` for wide characters in `Common.cpp` | The linker takes a function for wide texts from the runtime library. |
| `goto` | The variable that is always false in `Projectile.cpp`, which replaced the `goto` of an earlier source | The shared end of two branches stands in the other branch. |
| `query` | The two queries in `Plant.cpp` | Two squares are computed in the other order. |
| `block` | The block that never runs in `CreditScreen.cpp` | A table for exceptions has 6 states instead of 14. |
| `rich` | Three lines in `mdct.c` | No function changes. The Rich header counts two objects in C and four imports less. |
| `tie` | [Nine names](../../docs/builds.md#the-nine-names) for numbers, perhaps also names of the other items | In four functions, the compiler chooses another one of several equally good solutions. |
| `order` | Nothing in these functions | Their code is equal. The linker has put something else beside their data, or it names another one of several equal functions. |

The other changes of the patch leave no trace in the program.

## Why ML1 and not ML2

**ML2 allows no other differences than registers and addresses.** Of the 25 functions with other instructions, only `PlayerInfo::LoadDetails` meets this. In the other 24, instructions are missing, have another order or another form.

**ML1 needs the same behavior and the same data.** The functions and data of the regular build match the original, so we compared the ML1 build with the regular one:

- **Functions.** 11,425 are the same, and what they lead to is the same as well. 11 more have equal code: 4 have another name or come from another object file, 5 have something else beside their data, 1 uses the shorter table for exceptions of `CreditScreen::Draw`, and behind 1 there are 8 bytes less. They are the start of another object file, `exsup3.obj`, which is not loaded here. The tool writes 72 rows. Its summary counts 30 of them, small functions for exceptions, with the functions that they belong to. The other 42 include the one of `CreditScreen::Draw`, at `64EB0F`.
- **Other instructions.** We read all 25 functions, instruction by instruction, in two separate reviews. Both found the same behavior. For 24 of them, this was done with the earlier build of round 458. Here they have the same instructions, apart from addresses and the distances of branches. The 25th is `GameSelector::GameSelector`. `functions.tsv` describes each difference.
- **Missing functions.** `_Min` is now a part of its only caller. The other five are the ones of the runtime library. In the regular build, only these five functions and a table of one of them lead to them. We found no direct branch and no relocation of other code that does.
- **Data.** The tool compared the data in two ways. First, it looked up every part of the data in the other build. 52 rows of `data.tsv` list what has no equal part of 12 bytes or more there: 17 texts that were only passed to functions that do nothing, tables for exceptions, a table of `__ValidateEH3RN`, and a few numbers and a pointer that both builds have between other neighbors. Second, it followed 8,600 pairs of addresses and compared what stands there, 327,050 bytes in all, with a few of them counted twice. These addresses have a name, equal functions use them, or such data point to them. Pairs with only zeros in both builds are not counted. The 14 rows `behind` show where this second comparison finds a difference. None of them matters: they are tables for exceptions of the functions above, or they stand in front of a table, or behind a table or a pointer.
- **Exceptions.** The regular build has 1,089 records for exceptions, and the ML1 build has 1,086: three are gone, and eight others have fewer states. What is missing either did nothing or belonged to a local object that is gone.
- **Imports and resources.** All 276 imports and all 18 resources are the same.

The result has these conditions:

- The functions are called as this program calls them: with valid objects and texts, with finite coordinates, and with the same input from outside. For example, a function of the map no longer has the parameter for which the program only passes 0.
- Windows returns valid time zone data, with the details that [the progress report](../../ML-Progress.md#scope-of-verification) names. Otherwise the month could be 0, and `_cvtdate` would read the value in front of a table. That value is 6,975 here and in the original, and 16 in the regular build.
- The processor calculates with its usual settings. Two calls of `floor` go through `floorf` here, which makes the same conversions.
- The game reads PNG files without gamma correction and without a conversion to gray. The row `69C914` of `data.tsv` explains why this matters.
- A review of files cannot follow every address that the program computes while it runs.
- **We found no record that anyone has played this file.** Its ML0 is inferred, see [the builds](../../docs/builds.md#which-levels-do-they-meet).
