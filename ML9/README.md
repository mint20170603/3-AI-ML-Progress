# ML9: from source code to the program in one folder

English | [简体中文](README.zh-CN.md)

This folder makes a version of Plants vs. Zombies 1.0.0.1051 from source code. The source, the compiler, the tools and the files of the game are all here, and the build uses nothing outside of this folder. So you can copy it to another place and use it alone. The complete repository of the project, `3-AI-ML-Progress`, also has the comparison with the original and the research. ML stands for Matching Level: the levels from ML0 to ML9 say how closely a program matches the original.

**This version is ML9, Bit-Identical.** The finished program is the same as the original, byte for byte. No compiler can do this alone. The build first makes the version ML7. It differs from the original only in the build fields and in the signature of the publisher. Then a tool copies these 5,463 bytes from `original/popcapgame1.exe`. Nearly all of them are the signature.

## Make the program

1. Put the folder at a short path, for example `D:\pvz\ML9`. The path must have fewer than 115 characters, only ASCII ones, but no `%` and no `;`.
2. Double-click `build.cmd`. It takes one to three minutes.
3. Read the last lines. They name the folder of your program, `work\product`, or `work\product-2` and so on if you build again. It also has copies of the files that the game needs.

| The last lines say | Meaning |
|---|---|
| `It is the ML9 product` | The program is right. It has the same SHA-256 as the original. |
| `IT IS NOT THE ML9 PRODUCT` | The build worked, but the program is another one. So the last step was left out, and the program has no byte of the original. This is normal after a change in `src/`. |
| `PROBLEM` | Something is missing or unsuitable. The line says what. |
| `failed` | A step of the build stopped. The lines say where its log is. |

In a terminal, `.\build.cmd --check` looks at the files and the compiler and builds nothing. Exit code 0 then only means that a build can start. `.\build.cmd --jobs 2` starts fewer compilers at the same time. Without an option, the window waits for a key at the end. After a build, the exit code is 0 if the program is right, and 1 if not. A wrong option gives 2, and 9009 means that there is no Python at all. Every build makes new folders in `work` and needs about 200 MB. You can delete `work` when you no longer need it. If Windows refuses, or if it does not let you move this folder, wait about ten minutes: a helper of the compiler ends later than the build.

## What you need

- Windows, 64-bit. We tested it on one computer with Windows 11.
- The runtime of Visual C++ 2005, because the compiler itself needs it. Many computers have it. If Windows reports a wrong side-by-side configuration, install `toolchain\redist\vcredist_x86.exe` and start again. This file comes from Visual Studio 2005 and has no digital signature, so Windows may warn you.

You do not need Visual Studio, Python or a network.

## What is in the folder

| Name | Content |
|---|---|
| `build.cmd` | Starts the build |
| `src/` | The complete source of this version |
| `toolchain/` | The files of the compiler that a build reads, and the installer of its runtime |
| `python/` | A small Python for the tools |
| `tools/` | The tools. `build.cmd` starts `make.py`, and this uses the others. |
| `product/` | The program as we made it, with the files of the game |
| `original/`, `expected/` | The program of the original release and two tables about it, for the last step. The tools read this program as data and never start it. |
| `docs/` | The function table and the memory table of the original, in Chinese. The addresses in this version are the same. A few links lead to other tables of the complete repository. If you have only this folder, they do not work. |
| `licenses/` | The license of the PopCap Games Framework |
| `package.tsv` | All files of this folder with their size and SHA-256, except itself and what is in `work/` |

## Play

You can start `PlantsVsZombies.exe` in `product` or in `work\product`. The tools here never start it. It uses the same saves and settings as an installed copy of the game: the folder `C:\ProgramData\PopCap Games\PlantsVsZombies\userdata`, and `HKEY_CURRENT_USER\Software\PopCap\PlantsVsZombies` in the registry. **Back up the saves first** if you also play an installed copy. Only one copy can run at a time.

The program in `product` is the same file as the original, byte for byte. So we did not start it for a test of our own.

## Change the source

Change files in `src/` and start `build.cmd` again. Copy `src/` to another place first, because nothing else in this folder has the old text. `build.cmd` first lists the files that differ from `package.tsv`. At the end it says whether your program is still this version: a change in a comment usually alters nothing, a change in the code usually does. A new `.cpp` file also needs a line in `tools/build/units.tsv`, which has all files to compile in link order. For a file of the game, this line is `image`, `game` and the path in `src/`, with a tab between them, and the file must begin with `#include "Precompile.h"`. Save a file with other characters than ASCII, such as a Chinese comment, as UTF-8 with a byte order mark (BOM). Without this mark, the compiler can leave out code. `build.cmd` looks for such places before it builds.

In the complete repository, a tool makes this source from `ML4/src/` and a patch in `research/`. ML7 and ML9 share this patch. A change for all versions belongs into `ML4/src/`. If only ML7 and ML9 shall have it, change this copy. `docs/build.md` there has the commands for both.

## If files are missing

If the repository was committed as a whole, Git has all files of this folder, and a clone has them too. If some are missing, take them again from where you got this folder. If that is not possible, for example because somebody has passed the folder on without the game or the compiler, add them from copies of your own. First install Python 3.10 or later. This command lists what is missing:

```powershell
python -I -B -X utf8 tools/manifest.py
```

You need the English release 1.0.0.1051 of the game, Visual Studio 2005 Professional in English with Service Pack 1, and the upstream project. Put your own folders into these commands:

```powershell
git clone -c core.autocrlf=input https://github.com/ruslan831/PlantsVsZombies-decompilation D:\upstream
git -C D:\upstream checkout --detach 325b2229a7225d73870bb69322eefcda3a45bf8d
python -I -B -X utf8 tools/manifest.py --fill "D:\Games\Plants vs. Zombies" "C:\Program Files (x86)\Microsoft Visual Studio 8" "D:\upstream"
python -I -B -X utf8 tools/build/extract_resources.py "D:\Games\Plants vs. Zombies\popcapgame1.exe" src
.\build.cmd --check
```

`--fill` looks for the missing files by their size and SHA-256, copies them here and never replaces a file. It ends with exit code 1 as long as anything is missing. The next command makes the resource files of the source, and the build does not need the rest:

- Without `python/`, `build.cmd` uses the Python that you have installed.
- Without the other files in `product/`, your program is made and compared, but it cannot run.
- Without `docs/`, you only lack two tables for looking things up.

## Origin and terms

Each part keeps the terms of its authors. Check them before you publish any of it.

| Part | Origin and terms |
|---|---|
| The game: `original/`, `product/` and five resource files in `src/` | English release 1.0.0.1051. All rights belong to their owners. |
| `src/` | Based on the [upstream project](https://github.com/ruslan831/PlantsVsZombies-decompilation), which has the MIT License in `src/LICENSE.txt`, without a name or a year, and changed by this project. The code was reconstructed from the program of the game. This does not change the rights to the game. |
| PopCap Games Framework, in `src/` | `licenses/PopCap-Games-Framework-License.txt` |
| Independent JPEG Group library, JasPer, libpng, zlib, Ogg, Vorbis, Mersenne Twister and a screen saver library, in `src/` | Their terms stand beside their files or at the top of them |
| J2K-Codec, `src/ImageLib/j2k-codec/` | From the upstream project. Its license forbids public distribution without a purchased license. |
| DirectX 8 SDK, BASS and FMOD, in `src/` | From the upstream project. We found no redistribution terms. |
| `toolchain/` | Visual Studio 2005 with Service Pack 1, by Microsoft. The license of the product applies. |
| `python/` | Python 3.12.2 with the terms in `python/LICENSE.txt`. We left out parts that the tools do not need, and put the standard library into one ZIP file. |
| `docs/` | Tables of this project, based on two tables from the community in which we found no license. `SOURCES.md` of the complete repository names them. |

> This product includes portions of the PopCap Games Framework, © 2005-2009 PopCap Games, Inc.  All rights reserved. (http://popcapframework.sourceforge.net/).

No license has been selected for this project's own work: its changes to the source, its tools and its texts.
