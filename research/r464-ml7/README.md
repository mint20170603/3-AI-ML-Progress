# The ML7 build

English | [简体中文](README.zh-CN.md)

This build has every function, all data and all imports at the original's addresses. It reaches **ML7**: only the build fields and the signature differ from the original. The folder [ML7](../../ML7/README.md) has its source, the program, and a `build.cmd` that makes it again. [The builds](../../docs/builds.md) compares it with the others.

**It does not show what the original source looked like.** It adds much text of our own to the source of the regular build. The functions of the program stay the same, and the linker drops nearly all of this text again. But it changes which library files the linker loads, how it numbers the names, and which one of several identical functions it keeps. That changes the order of everything else. [What is ours](#what-is-ours) lists this text.

| File | Content |
|---|---|
| [changes.patch](changes.patch) | The changes to 157 files and 11 new files. It fits `ML4/src/` exactly. With it alone, the build is at ML4, and what we can compare stands in the original's order, if we leave out the 273 groups of [identical functions](../../docs/folding.md). |
| [files.tsv](files.tsv) | SHA-256 of these 168 files before and after, and the numbers of added and removed lines. New files have `-` in the column `before`. One of the files is the list of compilation units, `tools/build/units.tsv`. |
| [functions.tsv](functions.tsv) | The 928 [small functions](#the-small-functions), one in each row. It stands behind the closing brace on `line` of `file` in the source of ML7, and lines count from 1. `behind` is the function that ends there, and `place` is the number of this place in the file, counted from 0. Several functions can share a place. `kind` is A, B or C. With them, all 6,231 paired functions start at the original's addresses, those of the groups included. If one of the functions in `behind` goes away or gets another head, the table gets one more column, `home`, with the function where the small one stood at first, see [Working on the source](../../docs/build.md#working-on-the-source). |
| [kept.tsv](kept.tsv) | For each of the 273 groups of identical functions, the members that may be kept. If one of them is kept, the function stands at `original`. `not_with` names a member of another group that must not be kept together with this one. The list belongs to this source: in the regular build, two of these members come from another object. |

## Check your own build

If you only want the program, use `build.cmd` in [ML7](../../ML7/README.md). The steps here also compare it with the original and measure the order. Use a copy. The new folder must be outside of this repository, for example beside it, and it must not exist yet. Its path must have fewer than 115 characters, only ASCII ones, but no `%` and no `;`.

```powershell
python -I -B -X utf8 tools/ml5/trial_copy.py research/r464-ml7 ../r464-ml7
cd ../r464-ml7
python -I -B -X utf8 tools/ml5/fold_fill.py list research/r464-ml7/functions.tsv
python -I -B -X utf8 tools/build/build.py --name ml7 --link-log
python -I -B -X utf8 tools/check_build.py work/ml7
python -I -B -X utf8 tools/ml5/measure.py --build work/ml7
python -I -B -X utf8 tools/ml5/check_link.py work/ml7
python -I -B -X utf8 tools/verify/check_levels.py work/ml7/final/PlantsVsZombies.exe
python -I -B -X utf8 tools/build/final_image.py work/ml7/final/PlantsVsZombies.exe ML7/product/PlantsVsZombies.exe
```

The commands take about five minutes, and more on a busy computer. **`build.py` ends with `FAIL`, and that is expected,** because the functions stand at other places than in the reference product. It has to say `The build itself is complete.` in front of that.

- **`check_build.py`** has to say `All static checks of ML3 and ML4 passed`.
- **`measure.py`** prints the first four figures of the [last table](#how-far-is-it-from-the-original), and **`check_link.py`** the next two. They have to agree with its last column. All figures of these two tools with `moves` in the name have to be 0.
- **`check_levels.py`** prints the last two figures of that table. In the line for ML7, it has to say `0 of 3002337 bytes differ`.
- **`final_image.py`** compares your file with the archived one, byte by byte. Its line has to end with `0 elsewhere`.

We built this version a second time, in a folder whose game, compiler and libraries we had added from other copies. The two files differ in 23 bytes, all in the build fields and the checksum.

If [our own products are missing](../../docs/prerequisites.md#without-the-archived-build), run the commands that `trial_copy.py` prints. In this case, `build.py` compares with [the record](../../tools/build/products.tsv) of the regular product. The last command is not among them, because it needs the archived file. In its place, `build.cmd` in `ML7` compares with the record of this build.

**Some figures look like errors, but they are expected:**

| What you see | What it means |
|---|---|
| `measure.py`: `same_bytes` 2,772,105 of 2,772,124, and `.rdata` 289,789 of 289,808 | The 19 missing bytes are build fields: one timestamp and the GUID stand in `.rdata`. These numbers can vary a little, because bytes can be equal by chance. |
| `check_levels.py`: 23 different bytes for ML8 and 30 for ML9 | These are build fields, and for ML9 also the header fields of the signature. These numbers can vary a little as well. |
| `check_link.py`: `19 figures, 13 differ from r464` | The tool compares with the regular build, and this build must differ from it. |
| `check_link.py`: `kept_as_archive` 106 of 269 | In 106 groups of identical functions, the linker keeps the same member as in the regular build. In the others, it keeps another one, so that the function stands at the original's address. The number is different if the small functions have another arrangement. |
| `check_link.py`: `discarded` 8,573, in the regular build 6,554 | The linker also drops most of the additions. |
| `work/ml7/link.log` and `work/ml7/final/link.log`: 698 warnings of the compiler in each | 684 have the number C4717, one for each small function of the kind B, because it calls itself. The other 14 have the number C4715, and the regular build has 13 of this kind. |

If you repeat a command, most of the tools write to a new folder, such as `work/pair-build-2`. Always use the names that they print. `trial_copy.py` needs a folder that does not exist yet. `fold_fill.py` works on `src/` of the copy again: it first takes out the small functions that it finds there.

## How can dropped content move the rest?

The linker sees much more than what remains in the program. In all builds that we have measured, three rules connect both:

| Order of | What decides it | More |
|---|---|---|
| The library members, and with them most of the framework | New names in an object take the next numbers, also those in code that nobody calls. When the linker looks for library members, the order depends on these numbers modulo 64. | [What is known about the numbers](../../docs/ml5-attempts.md#what-is-known-about-the-numbers) |
| Texts, constants, exception tables, imports | The first use. An object or a function counts even if it is dropped later. | [Code that left no instructions](../../docs/ml5-attempts.md#code-that-left-no-instructions) |
| The members of a group of identical functions: one is kept, and its place is where the program has the function | A sort that does not keep the order of equal keys. Discarded functions take part. | [Identical functions](../../docs/folding.md) |

## What the patch changes

The first version of this source was the [trial of round 461](../../docs/README.md#terms). For round 464, we took out what this build does not need, and wrote some of the rest in another way.

- **Names, types and order.** The debug information of the beta versions 0.1.1.1014 and 0.9.9.1029 records names, types, the source files of every object, and line numbers. The patch follows them where the original's machine code allows it: names of types, members, constants and parameters, the order of functions, and the headers that a file includes. `CursorPreview.h`, `DataReader.h` and `DataWriter.h` are new, but their classes stood in other headers before. The betas are not part of this repository.
- **Constants.** The beta 0.9.9.1029 records 179 names of plain constants. This source declares 171 of them as constants, and the regular source 143.
- **The list of compilation units.** `StackWalk.cpp` is new and stands between `SeedPacket.cpp` and `StoreScreen.cpp`. `TodList.cpp` is no longer in the list, but the file stays in `src/`.
- **The file list of the widgets.** `WidgetBuildBase.cpp` includes four more `.cpp` files. All four names stand in the `WidgetBuild.cpp` of the public framework 1.2. It also includes `HiddenPlace.h`, see [below](#what-is-ours). The text of `CursorWidget.cpp` is public. We wrote the other three as stand-ins, and they do much less than the real files must have done.
- **The character set of ImageLib.** `ImageLib.cpp` defines `_MBCS` in front of `<tchar.h>`. [This explains the order of its members](../../docs/ml5-attempts.md#imagelib-and-the-character-set).
- **One function less.** `UpdateScreenSaverInfo` is gone from `SexyAppBase.cpp`. In the regular build, nothing calls it. The public frameworks and the beta 0.9.9.1029 have it. For the trial of round 461, we tried seven ways to keep it. In calculations, each of them made the order worse.

The [ten items of the regular build](../../docs/builds.md#what-is-invented-in-the-regular-build) became these:

| Item of the regular build | In this source |
|---|---|
| The two queries in `FindStarFruitTarget`, `GetPathFrom` for wide characters, the variable in `ProjectileInitialize`, the block in `CreditScreen::Draw`, and the icon | The same |
| The code behind `return;` in the hesitation trace | Other statements, from an earlier version of our source |
| The class `UnusedIntMapOwner` | Gone. The member `mLabels` in `PopAnim.cpp` has the same type. The [public C# port](../../docs/ml5-attempts.md#the-longer-file-list-of-the-widgets) of the framework has this member as well |
| The structure `UnusedImageDrawer` | Gone. The public `CursorWidget.cpp` has the same effect |
| The three lines in `mdct.c` | Gone. `MkDir` and `Deltree` for wide characters and one call of `_unlink` have the same effect |
| The nine names | They are among the 171 constants above and the names of enumerations |

Some comments in the source still describe the regular build, above all those about line numbers of the beta 0.9.9.1029. The patch adds, removes and moves lines, so these comments do not fit it.

## What is ours

These tables list the main content that we wrote for this build. The regular build does not have it, except for the row of `Projectile.cpp`. The tables do not list every name of a local variable, every other form of a statement that does the same, or every line that moved. A clue supports a use, an order, or the object to which something belongs. It does not support the exact place, the number of functions or the statements. For some of the clues, we built a version of our source with the settings of the beta 0.9.9.1029. It has the same 13,971 public names as the beta, in the same order. It is not part of this repository.

To find the text of the first 14 rows and of the second table, search the source of the copy for `research/r464-ml7/README.md`. Comments with this path mark it, piece by piece or as a whole file. For the variables that only take numbers, they are in `HiddenPlace.h`. Search for `HIDDEN_PLACE` to find the uses.

| File | Content | Clue |
|---|---|---|
| `PopAnim.cpp` | The classes `PACommand`, `PAFrame`, `PASpriteDef`, `PASpriteInst`, `PAImage`, `PopAnim` and `PopAnimModParser`, and the function `StripName` | The name of the file is in the list of the framework 1.2. In the original, five messages and formats of a parser and two separators stand directly behind the texts of the other widgets, and both betas assign all seven to the same object. The names of the classes, of most members and of the commands come from [the C# port of the framework](../../docs/ml5-attempts.md#the-longer-file-list-of-the-widgets) |
| `PopAnimListener.{h,cpp}` | An interface with a constructor and three empty functions | The name of the file is in the same list. We chose the three functions from the C# port, where the interface has more |
| `UpdateCheckDialog.{h,cpp}` | The class. Two of its functions show one message each | The name of the file is in the same list. In the original, eight texts of such a dialog stand directly in front of those of the other widgets, and both betas assign them to the same object. This does not show what the class looked like |
| `ScrollbarWidget.cpp` | The bodies of eight functions | The type records of the betas declare them, and [a public C# version of the game](../port/README.md) has the same contents |
| `LawnApp.cpp` | The calls in `DoRegisterError` and `DoNeedRegisterDialog` | The functions are recorded, and the C# version of the game has these calls. In both betas, only the debug records of this object list the name `DIALOG_REGISTER_ERROR` |
| `Definition.cpp` | `HiddenDefinition852`, which calls `SMemW` | In the public names of the beta 0.9.9.1029, `SMemW` stands directly in front of `DefinitionGetArraySize`, and 37 lines in front of that function have no record. Another function there would fit both. But a change in one of the known callers of `SMemW` could also explain its place. In 0.1.1.1014, a known function explains it |
| `TodDebug.cpp` | The code in the two functions for the buffer of the hesitation trace, which is never reached | The load order of the original suggests that one of the objects from `TodDebug` to `TodStringFile` uses `fprintf`, and that one uses `_unlink`. The betas have the two functions, but they are empty there. In the betas' code of the game, we found no direct call of `fprintf`, and only one of `_unlink`, in `LawnApp::BetaSubmit`. The original does not contain the body of that function |
| `TodDebug.cpp` | A body of `TodCrashScreenshot` for the release build. In the regular source, it is empty there. For a debug or beta build, both sources have the text of the betas | It follows this function of the betas, but it takes the name of the file as it is, writes another kind of file and leaves out the messages for the log. The betas use seven functions of `DDImage` and `ImageLib::Image` here. In our calculation, with everything else unchanged, the load order of the original needs all seven before `SexyAppBase` uses them. It has no room there for `WriteJPEGImage`, which the betas call here as well. We found no code for this function in the original |
| `LawnCommon.cpp` | `HiddenLawnCommon92` and `HiddenLawnCommon183` | In the public names of both betas, four neighbours stand between the names of this object that our source does not need there: `Color(int)`, `GetFont`, `Intersection` and a constructor of `MemoryImage`. The line numbers leave 83 lines free. How many functions there were, and what they did, is open |
| `DataSync.cpp` | The bodies of the constructor without parameters, `SyncPointers`, `SyncPointer` and `RegisterPointer` | The type records of both betas declare them. With these bodies and the settings of the beta, the 24 functions of this object that we can compare have the order of both betas. What the bodies do is our guess |
| `DataReader.cpp` | `Rewind` throws if it would go back past the beginning. The regular source goes back as far as it can | With this and the settings of the beta, the 12 functions of this object that we can compare have the order of both betas. Neither program has code of `Rewind` |
| `TodList.h` | The bodies of `GetSize` and `GetHeadIter` | The type records declare them |
| `Common.cpp` | `MkDir` and `Deltree` for wide characters | Both betas load the library member with `_wmkdir`. Their debug records have 146 entries for what the linker read from KERNEL32, without names. In our own build of the beta 0.9.9.1029, there are 142 without these two functions, 143 with `MkDir`, and 146 with both. Other functions could give the same number. With them and `_unlink`, this build loads the same 379 members of the toolchain's libraries as both betas, and the counts in the Rich header are those of the original |
| `Projectile.cpp` | The variable in `ProjectileInitialize`, as in the regular source | See [the C# version of the game](../port/README.md#what-we-used) |
| `CreditScreen.cpp` | The small function `PreloadReanim`, which `PreLoadCredits` calls 34 times | The line numbers of the beta leave room for such a function, and the order of the exception tables in the original fits it. Nothing records its name |
| `PoolEffect.cpp`, `WinInetHTTPTransfer.cpp` | The bodies of `BilinearLookup(float, float)`, of both forms of `SetOutputFile`, and of `GetAbsURL` | The type records of the beta declare them. For `BilinearLookup`, there is another clue: in the original, the inline function `floorf` stands between the code of `PoolEffect` and that of `ProfileMgr`. So `PoolEffect` probably had a function that used it |

**Names with a source, in a form without one.** The names in this list are not ours. But the way in which the source writes them decides which numbers the names behind them get, and we chose what fits:

- The upstream source has 24 constants that the beta does not record. The regular source declares them in headers. Here, nine of them stand in the only file that uses them, `StoreScreen.cpp` or `Zombie.cpp`. The other 15 are macros.
- Four constants that the beta records are macros. `CAUSTIC_IMAGE_SIZE`, `ATLAS_PADDING` and `MAX_HESITATION_MESSAGE_SIZE` are macros in the regular source as well. `LAWN_IMAGE_AVE_MS_TO_LOAD` is only in this source.
- `DoRegisterError` passes the number 9 to `DoDialog`. That is the value of `DIALOG_REGISTER_ERROR`, a name of an enumeration. The copy still declares it, in `LawnApp.h`.

**No direct source.** Nothing shows that the original uses these names or this arrangement. We tried them out and kept what gives the original's order:

| File | Content |
|---|---|
| `HiddenPlace.h`, and six uses of it in `WidgetBuildBase.cpp`, `MiscBuildBase.cpp` and `CryptBuild.cpp` | 50 variables that only take numbers: 48 from the macro, and two more that stand behind two of its uses. By the rules in [name_numbers.py](../../tools/ml5/name_numbers.py), they take 98 numbers. We chose the files, the six places in the order of the names, and how many variables stand at each |
| `SexyAppBase.cpp` | The variable `gFPSImage` has the name `gFPSOverlay` |
| `UpdateCheckDialog.h` | The class is global, not in the namespace `Sexy` |
| `Zombie.cpp` | `HiddenPerf`. In our calculation, the load order of the original needs `_localtime64` and the two functions behind `SexyAutoPerf` earlier than the rest of our source uses them. In both betas, we found no direct call of these two functions in the code of the game. With this function, at least six names would have to move for the order of 0.9.9.1029. `isupper` is only there to take one more number |
| `Definition.cpp` | The use of `WriteTGAImage` in `HiddenDefinition852`, which brings in ImageLib. The load order of the original suggests that one of the objects from `Board` to `Definition` does so, but not which one. In the betas, this file does not include `imagelib.h` |

## The small functions

The linker keeps only one of several identical functions. Which one it keeps depends on the list of all candidates, and [the rules are known](../../docs/folding.md). In many of the 273 groups, only one member stands where the original has the function, and another choice moves it and what stands around it. The small functions make this list longer, and so they can change the choice. The linker drops all of them again.

There are 928 in 63 files: 190 of the kind A, 684 of B and 54 of C. [Another page](../../docs/folding.md#decide-which-members-are-kept) explains the kinds and shows how to repeat the search. It used the list of the wanted members, [kept.tsv](kept.tsv), and took 44 minutes in 12 processes. Before that, searches with 192 and 736 functions found nothing in the time that we gave them, so fewer may still be enough.

Their number and their places are the result of a calculation. **They say nothing about the original's source,** and they do not show which one of several identical functions its linker kept.

## Less than in the earlier trials

The source of [round 457](../../docs/README.md#terms) had 2,193 variables that only take numbers. The one of [round 461](../../docs/README.md#terms) had 43. Here there are 50 again, but 48 of them come from one short macro and six uses of it, and only two are written directly. In return, this text of the trial of round 461 is gone:

- bodies of functions in `DescParser.cpp`, `SexyCache.cpp` and `PerfTimer.cpp`, `StackWalkCaptureMiniStack` in `StackWalk.cpp`, `CountExpectedMowers` in `Zombie.cpp`, four transfers in `WinInetHTTPTransfer.cpp`, and three small bodies in `TodList.h` and `TodParticle.cpp`
- the additions to `BigInt.{h,cpp}` and `RegKey.cpp`
- 64 drawing functions, the function `HiddenString`, and nine functions that only served the variables
- a branch for the winter melon in `ProjectileInitialize`, two calls in `LoadingThreadProc`, a declaration in `LawnApp.h`, a line for the log in `TitleScreen.cpp`, and 23 calls of `TodTraceMemory`
- four functions that took code out of larger ones in `Definition.cpp`, and another way to compare in `Common.h`

**We have not proved that less is impossible.** With an earlier version of this source, we looked at six more changes: without `PopAnimListener`, with the public name `gFPSImage`, with the class `UpdateCheckDialog` in the namespace `Sexy`, without `HiddenPerf`, without `UpdateCheckDialog` and `CursorWidget`, and without `PopAnimListener` and the bodies in `ScrollbarWidget.cpp`. For each of them, we entered 960 arrangements of the variables into a calculation, and none fitted the original's order. Nothing was built for this. Other text at another place could still do it.

## How far is it from the original?

These are the figures of the archived file, and of a build with the patch alone.

| Figure | Regular build | The patch alone | With the small functions |
|---|---:|---:|---:|
| `outside_groups_moves`: functions that would have to move for the original's order, without the 273 groups, of 5,958 | 373 | 0 | 0 |
| `extended_moves`: the same with the groups, of 6,231 | 522 | 127 | 0 |
| `extended_same`: paired functions at the original's address, of 6,231 | 428 | 1,783 | 6,231 |
| `same_reference`: addresses in the code with the same place and value, of 20,979 | 514 | 6,443 | 20,979 |
| `import_slots_same`: imports at the original's address, of 276 | 101 | 276 | 276 |
| `text_same`: texts at the original's address, of 3,548 | 2 | 3,548 | 3,548 |
| ML6: fields of the section table that agree, of 40 | 39 | 40 | 40 |
| ML7: bytes that differ, without the build fields and the signature, of 3,002,337 | 2,392,809 | 1,797,681 | 0 |

Compared by the rules of ML3, the functions of the regular build agree with the original's as well, but they stand in another order. So this build is not a better match of the code. It shows that these inputs are enough for the original's order. An ordinary link gives it, without an order file and without a tool that moves functions.

**We found no record that anyone has played this file.** Its ML0 is inferred, see [the builds](../../docs/builds.md#which-levels-do-they-meet).
