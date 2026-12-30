# Sources and notices

English | [简体中文](SOURCES.zh-CN.md)

## Starting point

- Upstream project: [ruslan831/PlantsVsZombies-decompilation](https://github.com/ruslan831/PlantsVsZombies-decompilation).
- The baseline is commit [`325b2229a7225d73870bb69322eefcda3a45bf8d`](https://github.com/ruslan831/PlantsVsZombies-decompilation/commit/325b2229a7225d73870bb69322eefcda3a45bf8d) (19 September 2026, UTC) on the upstream `master` branch. We compared our copy of this commit with its records: all 7,330 files have the recorded paths, byte counts and Git blob IDs. That copy is not part of this folder. The upstream project also contains files of the game, such as `main.pak`, and we found no permission to pass them on.
- The upstream [README](https://github.com/ruslan831/PlantsVsZombies-decompilation/blob/325b2229a7225d73870bb69322eefcda3a45bf8d/README.md) describes this as originally a project by kopie ([rspforhp](https://github.com/rspforhp)).
- Up to the baseline, the upstream history has 26 commits. GitHub links the author names `ruslan831` and `RusMus` to the account `ruslan831`. The other 15 commits came with [PR #4](https://github.com/ruslan831/PlantsVsZombies-decompilation/pull/4) and have the author name `Kilo`, which no GitHub account is linked to.
- The upstream [`LICENSE.txt`](https://github.com/ruslan831/PlantsVsZombies-decompilation/blob/325b2229a7225d73870bb69322eefcda3a45bf8d/LICENSE.txt) contains the MIT License. The copyright line still has placeholders for the year and copyright holder. A copy is in [ML4/src/LICENSE.txt](ML4/src/LICENSE.txt).

This is an independent project and does not represent the upstream project. [ML4/src/](docs/source.md) is based on the upstream source. Relative to the baseline commit, this project changed 161 files, added 23 and removed two. [patches/](patches/README.md) shows these changes. `ML4/src/` also has four resource files that were taken from the program of the game, see [how to make them again](docs/prerequisites.md#add-them). A fifth one, the cursor, is in the upstream project as well. The folders `ML1`, `ML3`, `ML7` and `ML9` have copies of this source with [a few or many changes](docs/builds.md).

## Third-party components in `src/`

Other authors wrote these parts, and each part keeps its own terms. The source in each of the five folders `ML1`, `ML3`, `ML4`, `ML7` and `ML9` contains all of them. The links lead to the files in `ML4`.

| Component | Location in `src/` | Terms |
|---|---|---|
| PopCap Games Framework | Most of `SexyAppFramework/`, parts of `ImageLib/` and `PakLib/` | [PopCap Games Framework License](licenses/PopCap-Games-Framework-License.txt). The upstream project and this project changed some of these files. |
| Independent JPEG Group library | `ImageLib/jpeg/` | [readme](ML4/src/ImageLib/jpeg/readme). [ansi2knr.c](ML4/src/ImageLib/jpeg/ansi2knr.c) contains its own terms. |
| JasPer | `ImageLib/jpeg2000/` | [LICENSE](ML4/src/ImageLib/jpeg2000/LICENSE) and [COPYRIGHT](ML4/src/ImageLib/jpeg2000/COPYRIGHT) |
| libpng | `ImageLib/png/` | [license](ML4/src/ImageLib/png/license) |
| zlib | `ImageLib/zlib/` | [readme](ML4/src/ImageLib/zlib/readme) |
| Ogg and Vorbis | `SexyAppFramework/ogg/` | [COPYING](ML4/src/SexyAppFramework/ogg/COPYING). This project changed `mdct.c`. |
| Mersenne Twister | `SexyAppFramework/MTRand.cpp` | The notice at the top of [the file](ML4/src/SexyAppFramework/MTRand.cpp) |
| Screen saver library by Anders Norlander | `SexyAppFramework/scrnsave.c` | Public domain, according to the notice at the top of [the file](ML4/src/SexyAppFramework/scrnsave.c). No build compiles it. |

The framework's license requires this notice:

> This product includes portions of the PopCap Games Framework, © 2005-2009 PopCap Games, Inc.  All rights reserved. (http://popcapframework.sourceforge.net/).

The license text comes from the public release of the framework. The upstream project does not include it, so we added a copy. Only the line breaks and the character encoding were changed.

## The game, the compiler and other parts

The builds, the checks and the research use these files. They are all in Git, so a clone has them too. If some are missing, see [where to get them](docs/prerequisites.md).

| Part | Location | Files | Origin and terms |
|---|---|---:|---|
| Game | `original/`, `ML9/original/`, the data files in each `product/`, the program in `ML9/product/`, five resource files in each `src/` | 58 | English release 1.0.0.1051. The resource files were taken from its program. The ML9 file is identical to it. |
| DirectX 8 SDK | `src/dx8sdk/` | 830 | Upstream project. We found no redistribution terms. |
| J2K-Codec | `src/ImageLib/j2k-codec/` | 85 | Upstream project. Its license forbids public distribution without a purchased license. |
| BASS | `src/bass.dll`, `src/SexyAppFramework/bass.dll`, `src/SexyAppFramework/bass.h` | 15 | Upstream project. We found no redistribution terms. |
| FMOD | `src/SexyAppFramework/fmod.h` | 5 | Upstream project. We found no redistribution terms. |
| Visual Studio 2005 SP1 | `toolchain/vc8sp1/`, `toolchain/redist/`, and a part of both in `toolchain/` of each level folder | 3,983 | Microsoft. The license of the product applies. |
| Python 3.12.2 | `python/` in each level folder, and `toolchain/python/` | 60 | [Python Software Foundation](https://www.python.org/). `LICENSE.txt` beside it has the terms of Python and of the libraries that come with it. We left out the parts that the tools do not need, put the standard library into one ZIP file and wrote the file that names it. |
| LLVM 15.0.0 | `toolchain/llvm15/` | 5 | [Apache License 2.0 with LLVM Exceptions](licenses/LLVM-LICENSE.txt) |
| Regular build and linker output | `PlantsVsZombies.exe` in `ML4/product/`, and the program, map and listings in `data/r464/` | 4 | Built by this project from the source of round 464. They contain code from the components above. The programs also contain the icon and the cursor of the game. |
| ML1, ML3 and ML7 builds | `PlantsVsZombies.exe` in `ML1/product/`, `ML3/product/` and `ML7/product/` | 3 | Built by this project from changed copies of the source, see [the builds](docs/builds.md). They contain the same components as the regular build. |
| Archived source | `sources/` | 2 | This project. `r464-exact.zip` has internal notes in its comments, and a list belongs to it. |
| Address tables | `docs/address-tables/`, and `docs/` in each level folder | 30 | This project, based on two tables from the community, see [below](#sources-of-the-address-tables). |

The paths with `src/` stand for this folder in each of the five level folders. Check the terms yourself before you publish any of these parts.

## Sources that we only consulted

These served as evidence. We copied no code from them for this. The first two belong to [the longer file list of the widgets](docs/ml5-attempts.md#the-longer-file-list-of-the-widgets).

- A [public copy of framework 1.2](https://github.com/sandboxmo-de/SexyAppFramework-v1.2/tree/3f57764c939444ad3a9bae6d81bc4e0b42732d81). Its `WidgetBuild.cpp` names source files, and some of them are not in this copy. Its project files are evidence for [the character set of ImageLib](docs/ml5-attempts.md#imagelib-and-the-character-set).
- A [public C# port](https://github.com/bombzj/pam-viewer-cs/tree/6e64b9441082332af3b083b679ccdc81903d3f71/SexyFramework/WidgetsLib) of a later version of the framework, in the repository of a viewer for its animations. It has no license, so do not copy its code.
- A [public C# version of the game](https://gitee.com/qutezsy001/plants-vs-zombies-dot-net). Its README says that the code originated from an old mobile version. [A page of its own](research/port/README.md) lists what we learned from it. The project has an MIT License, but the content of the game belongs to its owners.

## Sources of the address tables

[The address tables](docs/README.md#address-tables) of functions, variables, types and enumerations correct and complete two tables that other people made for the same version of the game:

- `原版函数 v3.733.xlsx`, a table of functions with addresses, parameters and Chinese descriptions. SHA-256 `aac6fd524ecb39f83400304f5de22be326ccf85b044516bdec5c845a44d14c52`.
- `内存基址.txt`, a list of memory addresses and offsets with Chinese descriptions. SHA-256 `1b1387ce401cf8ad2d28d84ccdd5894a91beb153a7d1eecabd4964e5eee58a4f`.

Many of the Chinese names and descriptions come from these two files. We found no license in them, and neither file is in this folder. Addresses, names and types that we added come from this project's source, from the original program and from the debug information of the betas. The last section of [the guide to the data](docs/address-tables/data/README.md) says which part comes from where.

## Rights

- All rights to the game and to its program, images, audio and other content belong to their respective owners. The source code was reconstructed from that program. The tables in `data/` hold addresses, lengths and similar facts measured from it. `data/r464/` also holds the baseline image of the regular build, its map file and its assembly listings. None of this changes those rights.
- The upstream's MIT License does not settle the rights of the game's owners or of the authors of the components above.
- No license has been selected for this project's own work: its changes to the source, its tools, its data and its documents. The MIT License mentioned above refers to the upstream project.
