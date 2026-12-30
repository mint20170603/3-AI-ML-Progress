# The builds

English | [简体中文](builds.zh-CN.md)

There are five versions of the program, each in a folder with everything that its build needs. [Round 464](README.md#terms) made many trials for ML1, ML3, ML4 and ML7. **For each of these levels, we chose the trial that has the least invented content by our way of counting:** first the items without any clue, then the items with a clue whose wording is ours. We cannot prove that less is impossible.

**The level of a file only says how closely it matches the original.** The table also shows how much of the source is invented, and how many bytes of the original program were put in to reach the level. As far as we checked them, all of them behave the same.

| Folder | Level | Invented content | How it was made | Bytes put in from the original |
|---|---|---|---|---|
| [`ML1/`](../ML1/README.md) | **ML1** | [The icon, which is one of the 10 items below, and some choices](#what-stays-in-the-plain-build) | Built from a copy of `ML4/src/` with [a patch](../research/r464-ml1/README.md) | None |
| [`ML3/`](../ML3/README.md) | **ML3** | 8 of the 10 items | Built from a copy of `ML4/src/` with [a patch](../research/r464-ml3/README.md) | None |
| [`ML4/`](../ML4/README.md) | **ML4** | [10 items](#what-is-invented-in-the-regular-build) | [Built](build.md) from `ML4/src/`. This is the regular build. The research continues with it. | None |
| [`ML7/`](../ML7/README.md) | **ML7** | [More text of our own, and small functions that nothing uses](#what-the-ml7-build-adds) | Built from a copy of `ML4/src/` with [a patch](../research/r464-ml7/README.md) | None |
| [`ML9/`](../ML9/README.md) | **ML9** | The same as for ML7 | The ML7 file, completed with bytes of the original. A compiler and a linker alone cannot make this file. | [5,463 bytes](#the-bytes-of-the-original): build fields and signature |

The last column leaves out the resources of the original that every build contains in the same way: the pictures of the icon, the cursor, the game definition file and the manifest. Their files are in `src/` of each folder.

`product/` in every folder has the finished program and all files that the game needs: `PlantsVsZombies.exe`, and the original's `bass.dll`, `main.pak` and `properties/`.

## Which levels do they meet?

Each level includes all earlier ones, so the level of a build is the one in front of its first “no”. A file without a “no” is at ML9.

| Level | ML1 build | ML3 build | Regular build | ML7 build | ML9 file |
|---|---|---|---|---|---|
| ML0 Gameplay Parity | Inferred | Inferred | Inferred | Inferred | Same bytes as the original |
| ML1 Semantic Equivalence | **Yes** | Yes | Yes | Yes | Yes |
| ML2 Effective Match | No | Yes | Yes | Yes | Yes |
| ML3 Machine Code Match | No | **Yes** | Yes | Yes | Yes |
| ML4 PE Content Match | No | No | **Yes** | Yes | Yes |
| ML5 Address Match | No | No | No | Yes | Yes |
| ML6 Section Layout Match | No | No | No | Yes | Yes |
| ML7 Normalized Binary Match | No | No | No | **Yes** | Yes |
| ML8 Unsigned Binary Match | No | No | No | No | Yes |
| ML9 Bit-Identical | No | No | No | No | **Yes** |

- **ML0.** The first four start and show the main menu, but we found no record that anyone has played one of these files. The playtests were made with [earlier regular builds](../ML-Progress.md#scope-of-verification), up to round 422. The ML0 of the first four files is inferred from these tests and from ML1.
- **ML1.** For the ML1 build, this is the result of [a static review](../research/r464-ml1/README.md#why-ml1-and-not-ml2). For the regular build, see [the progress report](../ML-Progress.md#progress-across-the-ten-levels). Both hold for the inputs and states that are stated there. For example, Windows has to return valid time zone data.
- **ML2.** The ML3 build meets ML2 as well. We made no separate file for ML2. In our trials, versions with less than the ML3 build differed from the original in more than registers and addresses.
- **ML3.** After the addresses are normalized, the functions of the ML3 build equal those of the original under the rules of round 464. But one table for exceptions has 6 states instead of 14, and the Rich header has other counts. Both belong to ML4. Under [the rules for ML3](verification.md#function-comparisons), 2,376 references of the regular build are still open.
- **ML4 to ML7.** Tools compared these files with the original. [check_levels.py](../tools/verify/check_levels.py) repeats the direct checks from ML4 to ML9 for all of them. This tool alone cannot confirm ML4 to ML6: it does not compare the functions and the data, and for ML5 it only looks at the entry point. [Verifying the archived build](verification.md) has the other checks.
- **ML8 and ML9.** The last file reaches them only with bytes from the original.

## What is invented in the regular build

For most of these items, the original or the beta shows that something is missing in the source, but not what it was. So we wrote something that has the same effect. **Other text could have this effect too, so the third column does not prove our wording, names or places.** None of the items changes what the program does. The number 10 only counts the rows. The evidence is stronger for some of them than for others. We searched the original, the two betas 0.1.1.1014 and 0.9.9.1029 with their debug information, and the public versions 1.2 and 1.3 of the framework. The betas are not in this folder.

The last column says which level a build lost first when we took this item out in our trials. Without an item marked ML2, at least one function had other instructions than the original, and not only other registers. Without an item marked ML4, all functions were the same, but a table for exceptions or the Rich header was not. This does not prove that the level needs the item: another text, another place or a change elsewhere may do as well.

| Place in `ML4/src/` | What we wrote | What speaks for it | First level lost without it |
|---|---|---|---|
| `Lawn/Plant.cpp`, `FindStarFruitTarget` | Two queries whose results are not used | Without them, two squares are computed in another order than in the original. **No record says what stood there,** and the line numbers of the beta 0.9.9.1029 leave no room for our two queries. | ML2 |
| `Sexy.TodLib/TodDebug.cpp`, three functions of the [hesitation trace](README.md#terms) | The code behind `return;` | The original's functions are empty, but most callers still pass them texts. The beta records names and line numbers, but not the code. | ML2 |
| `SexyAppFramework/Common.cpp` | The form of `GetPathFrom` for wide characters, its helper class, and small changes in shared code | The original has a function for wide texts at the place where this form would need it first. The beta names the helper class of the other form. | ML2 |
| `SexyAppFramework/Graphics.cpp` | The class `UnusedIntMapOwner` | In our trials, four functions of `std::map<string, int>` only got the original's form when unused code copied such a map. The public framework only searches such a map and adds to it. | ML2 |
| The same file | The structure `UnusedImageDrawer` | In our trials, two functions `Graphics::DrawImage` only got the original's form when unused code called one of them. The public `CursorWidget.cpp` has such code, and the two functions also match with it. | ML2 |
| `Lawn/Projectile.cpp`, `ProjectileInitialize` | A variable that is always false, and a condition at the end that tests it | Two branches share their last instructions, and the original has these in the first of the two. Behind the branches, the line numbers of the beta leave room for 12 lines. A [public C# version of the game](../research/port/README.md) has this variable and this condition at the same place. The name is our choice. | ML2 |
| `CutScene.cpp`, `MessageWidget.cpp`, `Plant.cpp`, `StoreScreen.cpp`, `TodDebug.cpp` | The declarations of six constants, and the use of three names of an enumeration, see [the nine names](#the-nine-names) | The beta records all nine names with their types and values, but not where they were used. In some functions, the compiler chooses between equally good solutions, and its choice depends on the names in the source. Which of the recorded names the source uses, and where, is our choice. | ML2 |
| `Lawn/Widget/CreditScreen.cpp`, `Draw` | A block that never runs | The original's table for exceptions has 14 states. The rest of the code explains only 6. The other eight are four pairs, each with one state inside the other. | ML4 |
| `SexyAppFramework/ogg/mdct.c` | An `#include` and two unused pointers to functions of the runtime library | The [Rich header](README.md#terms) of the original counts 220 objects in C and 302 imports. Without these lines, it is 218 and 298. This does not show which library members the original used. The ML7 build gets the same counts without these lines. | ML4 |
| `PlantsVsZombies.ico` | One of the twelve pictures has another format than in the original | The resource compiler rejects the original's format. A program converted the icon from the original, and the last step of the build puts in the original's pictures. | No build without it |

Comments in the source mark these places, see [the terms there](source.md#terms-in-the-source-comments).

**Less than in round 423.** The source of that round had 14 items and the bodies of four functions that were only inferred. Four items and all four bodies are gone: the name `PreloadReanim`, statements in `Board.cpp` and `LawnApp.cpp` that only a debug or beta build compiles, the form of five calls in `TodDebug.cpp`, and a branch that no build compiles. Two items have another form now: the variable in `Projectile.cpp` took the place of a `goto`, and the recorded names took the place of seven constants of our own.

### The nine names

| File | Names |
|---|---|
| `MessageWidget.cpp` | `MIN_MESSAGE_TIME`, `SLIDE_OFF_TIME` |
| `Plant.cpp` | `RENDER_GROUP_PUMPKIN_BACK`, `WAKE_UP_TIME` |
| `TodDebug.cpp` | `gTraceHesitationEnabled`, `MAX_HESITATION_BUFFER_SIZE` |
| `CutScene.cpp`, `StoreScreen.cpp` | `PACKET_UPGRADE_6_MAX`, `PACKET_UPGRADE_7_MAX`, `PACKET_UPGRADE_10_MAX` |

The debug information of the beta 0.9.9.1029 lists more constants that the source writes as plain numbers or as macros. Every name takes a number in the link, so one more name changes the numbers of the names behind it. In about 20 functions, these numbers decide which of several equally good solutions the compiler takes. With this group of names, it makes the original's choice in all of the 21 functions that we know to depend on them. **Which names the original source used is still unknown.** Nothing uses `MIN_MESSAGE_TIME` here. Only its declaration counts.

## What stays in the plain build

The ML1 build has none of the items above except the icon. **This does not prove that everything else is the original's wording.** The following stays, because there is evidence for it, or because it only affects names or the build process:

- The icon file. The last step of the build puts in the original's pictures.
- Code in `Zombie.cpp`, `GameSelector.cpp` and other files that only a debug or beta build compiles. The beta has this code, and the original does not.
- A condition in `SWTri_Pixel565.cpp` and `SWTri_Pixel888.cpp` that is always true. The line numbers of the beta show a condition there, but not its content.
- The use of the table of colors in `ScrollbarWidget.cpp`. The original has the table, but none of the code that uses it.
- Names that we chose where no record has one, such as `LawnApp::BuyGame`, and places or forms of code where the evidence allows more than one.

## What the ML7 build adds

The ML7 build is made from a copy of `ML4/src/` with [a patch for 168 files and 928 small functions](../research/r464-ml7/README.md). Nearly all of this text disappears again in the link, but it decides the order of everything else. It has four kinds of content:

- **From records and public files:** names, types, the order of functions and the included headers, as far as the debug information of the betas shows them, and one public file of the framework.
- **Our own, with a clue:** for example the classes in a file whose name stands in a public list of the framework, or the bodies of functions that the type records declare.
- **Our own, without a source:** 50 variables that only take numbers, a changed name, a changed scope of a class, a function that uses some library functions early, and one more use of this kind.
- **The result of a calculation:** the small functions. They only decide which of several identical functions the linker keeps.

Of the ten items above, seven are in this source as well, one of them with other statements. The other three are not needed, because other content has the same effect. [What is ours](../research/r464-ml7/README.md#what-is-ours) lists the details.

## The bytes of the original

The build process of this repository writes its own timestamps and its own debug GUID, and it makes no signature. So its files get no further than ML7. [release_bytes.py](../tools/build/release_bytes.py) first confirms that a file reaches ML7. Then it copies the [seven ranges](../expected/exclusions.tsv) that ML7 leaves out from the original. They have 5,463 bytes: 24 of build fields, 7 in the header that belong to the signature, and 5,432 at the end. A few of them can be equal already. At last, the tool compares the whole file. This command does it with the archived ML7 build, `r464-ml7` in [samples.tsv](../expected/samples.tsv):

```powershell
python -I -B -X utf8 tools/build/release_bytes.py ML7/product/PlantsVsZombies.exe
```

This shows that the program of the ML7 build needs no other byte of the original. The files for its resources were already taken from there. About the source, this says nothing new. The signature is only copied as data. The tool does not check whether it is valid.

## Make them yourself

**Start `build.cmd` in the folder of the version.** It builds, compares your program with the archived one and puts it into `work/product/` of this folder, together with the files of the game. The last lines must say, for example, `It is the ML1 product`. The folder also works alone: you can copy it to another place first.

Your files have other timestamps than the archived ones, so their SHA-256 differs. Only the ML9 file is the same every time. Its folder builds the ML7 program first and then does [the step above](#the-bytes-of-the-original).

`build.cmd` compares bytes. That is enough to show that your program is the same as ours outside the build fields, so everything that was checked for ours holds for yours. To repeat these checks with a build of your own, follow a guide that uses the tools of the whole repository:

| Build | Guide |
|---|---|
| ML1 | [Check it in a copy](../research/r464-ml1/README.md#check-your-own-build) |
| ML3 | [Check it in a copy](../research/r464-ml3/README.md#check-your-own-build) |
| ML4 | Run `python -I -B -X utf8 tools/check_build.py ML4/work/build`. The last line must say `All static checks of ML3 and ML4 passed`. The [build guide](build.md#check-your-build) explains the steps. |
| ML7 | [Check it in a copy](../research/r464-ml7/README.md#check-your-own-build) |
| ML9 | Run `python -I -B -X utf8 tools/verify/check_levels.py ML9/work/product/PlantsVsZombies.exe`. The line `ML9` must say `0 of 3007800 bytes differ`. The second line of the output has the SHA-256. It must be the one of the original, `1051-en` in [samples.tsv](../expected/samples.tsv). |

To compare two programs of the same version, run `python -I -B -X utf8 tools/build/final_image.py <your file> <the other file>`. If the output ends with `0 elsewhere`, only the build fields differ. In two different versions, these fields can stand at different places. Then the tool says so and stops.

All builds use the saves and settings of an installed game. [Back up the saves](build.md#running-the-products) before you play.
