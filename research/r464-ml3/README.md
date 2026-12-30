# The ML3 build

English | [简体中文](README.zh-CN.md)

This is the source of the regular build without two of its ten [invented items](../../docs/builds.md#what-is-invented-in-the-regular-build). These two only matter for ML4: a block that never runs in `CreditScreen.cpp`, and three lines at the end of `mdct.c`. The result reaches **ML3**, and so ML2 as well. The folder [ML3](../../ML3/README.md) has this source, the program, and a `build.cmd` that makes it again. [The builds](../../docs/builds.md) compares it with the others.

| File | Content |
|---|---|
| [changes.patch](changes.patch) | The changes to 4 source files. It fits `ML4/src/` exactly. Three files keep their number of lines, and `mdct.c` has 20 lines less at its end. |
| [files.tsv](files.tsv) | SHA-256 of these files before and after, and the numbers of added and removed lines |
| [functions.tsv](functions.tsv) | The 2 entries of the tool's summary. The code of both functions is equal. `result` has the terms of [compare_builds.py](../../tools/verify/compare_builds.py), `original` is the place of the regular build's function in the original. `cause` refers to the table below. |
| [data.tsv](data.tsv) | The 6 places in the data where the tool finds a difference. All of them belong to one table for exceptions. |

## Check your own build

If you only want the program, use `build.cmd` in [ML3](../../ML3/README.md). The steps here also compare it with the original and with the regular build. Use a copy. The new folder must be outside of this repository, for example beside it, and it must not exist yet. Its path must have fewer than 115 characters, only ASCII ones, but no `%` and no `;`.

```powershell
python -I -B -X utf8 tools/ml5/trial_copy.py research/r464-ml3 ../ml3
cd ../ml3
python -I -B -X utf8 tools/build/build.py --name ml3
python -I -B -X utf8 tools/check_build.py work/ml3
python -I -B -X utf8 tools/verify/compare_builds.py work/pair-build --expect research/r464-ml3
python -I -B -X utf8 tools/build/final_image.py work/ml3/final/PlantsVsZombies.exe ML3/product/PlantsVsZombies.exe
```

The commands take three to five minutes, and more on a busy computer. **`build.py` ends with `FAIL`, and that is expected,** because the file differs from the reference product. It has to say `The build itself is complete.` in front of that.

- **`check_build.py`** has to say `All static checks of ML3 passed, but THOSE OF ML4 DID NOT`. Its exit code is 3.
- **`compare_builds.py`** has to say `the same rows` twice. This means that your build differs from the regular build in the places that the two tables list, and nowhere else.
- **`final_image.py`** compares your file with the archived one, byte by byte. Its line has to end with `0 elsewhere`.

We built it twice, in two copies. The files differ in 22 bytes. They all belong to the timestamps, the debug GUID and the checksum.

If [our own products are missing](../../docs/prerequisites.md#without-the-archived-build), first build and check a regular product of your own, and then run the commands that `trial_copy.py` prints. In this case, `compare_builds.py` uses your regular build, and `build.py` compares with [the record](../../tools/build/products.tsv) of the regular product. The last command is not among them, because it needs the archived file. In its place, `build.cmd` in `ML3` compares with the record of this build.

## What changes

| `cause` | What the patch does | What the build does then |
|---|---|---|
| `block` | Takes out the block that never runs in `CreditScreen.cpp` | The table for exceptions of `CreditScreen::Draw` has 6 states instead of 14. The other 8 have no action, so nothing happens in them. |
| — | Takes out the three lines in `mdct.c` | No function changes. The Rich header counts two objects in C and four imports less. |
| — | Writes two more numbers in `StoreScreen.cpp` with names from the records of the beta, `PACKET_UPGRADE_8_MAX` and `PACKET_UPGRADE_9_MAX`. In return, `MAX_HESITATION_BUFFER_SIZE` in `TodDebug.cpp` is a macro again. | Without the two items, the numbers of the names shift. With this exchange, the compiler still makes the original's choice in all functions. So this build has [ten names](../../docs/builds.md#the-nine-names) instead of nine. |
| `order` | Nothing in this function | Its code is equal. The linker names another one of two equal functions. |

## How far is it from the original?

These are the figures of the archived file. In the last rows, your own build can differ from them by a few bytes.

| Level | Check | Result |
|---|---|---|
| ML3 | All functions | All 11,496 are paired with a function of the original that has the same code, after address normalization |
| ML3 | Texts, constants and addresses that these functions use | No difference under the rules of the tools. They looked up 17,053 addresses of data in the code. 17,049 lead to the same data, 2 stand for the end of a table, and 2 for the place in front of one. The last two are the [month-based lookups](../../ML-Progress.md#scope-of-verification), which need a valid month. |
| ML4 | Exception tables | Of the 884 pairs of functions with a table, 883 have equal tables. The one of `CreditScreen::Draw` has 6 states instead of 14. In the whole file, 1,089 records have 4,473 states instead of 4,481. |
| ML4 | Bytes in front of the PE header | 146 of 248 are equal. The [Rich header](../../docs/README.md#terms) counts 218 objects in C and 298 imports instead of 220 and 302, and its key depends on the counts. |
| ML4 | Fields of the PE header | 84 of 85 fixed fields are equal. The PE header stands 8 bytes further back than in the original, so the unused space behind it is shorter. |
| ML4 | Imports and resources | All 276 imports and all 18 resources are the same |
| ML5 | Entry point | 319 bytes lower |
| ML5 | Functions at the original's address | 694 of the 6,231 that this comparison can use |
| ML6 | Section table | 39 of 40 fields are equal. `.rdata` is 80 bytes shorter. |
| ML7 | Bytes outside the build fields and the signature | 2,307,077 of 3,002,337 differ |
| ML8 | Bytes outside the signature | 2,307,101 of 3,002,361 differ |
| ML9 | All bytes | 2,307,108 of 3,002,368 differ, and the original is 5,432 bytes longer |

**Two rules for the pairing matter here.** `pair_all.py` goes on if two exception tables only differ in states without an action at their end. It also goes on if a function has a second entry in its middle, and a call behind this entry has another distance to a function that is paired. Both occur in this build, once each. The tool notes them in `evidence/idle_states.tsv` and `evidence/ends.tsv`. We added the rules in round 464. With the earlier rules, the pairing would have stopped there and left the question open.

**We found no record that anyone has played this file.** Its ML0 is inferred, see [the builds](../../docs/builds.md#which-levels-do-they-meet).
