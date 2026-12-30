# Missing files

English | [简体中文](prerequisites.zh-CN.md)

**A Git clone has all files,** so you can start at once. We compared a clone and a ZIP archive of a local commit with the complete folder, and all files are the same. This page is for a folder that lacks some of them, for example because somebody has passed it on without the game or the compiler. If you only want to complete one of the folders `ML1`, `ML3`, `ML4`, `ML7` and `ML9`, read its README instead: the same commands work there, with fewer files.

## Find out what is missing

```powershell
python -I -B -X utf8 tools/manifest.py
```

The tool compares the folder with [MANIFEST.tsv](../MANIFEST.tsv), which lists every file with its size, SHA-256 and group. The column `git` says `yes` for all of them, because they come with the repository. So first take missing files again from where you got this folder. If that is not possible, add them from copies of your own, as the next sections say.

## Where to get the files

The numbers belong to one example: a folder that lacks all 5,080 files of this table. Some groups have more files in the manifest, such as `source`.

| Group in the manifest | Files | Belongs in | Where it comes from |
|---|---:|---|---|
| original game | 32 | `original/`, `product/` of each level folder, and one copy in `ML9/original/` | Your own copy of the English release 1.0.0.1051. The program `popcapgame1.exe` has 3,007,800 bytes, see [samples.tsv](../expected/samples.tsv). |
| compiler | 3,973 | `toolchain/vc8sp1/`, and 218 of these files in each level folder | Visual Studio 2005 Professional, English, with Service Pack 1 (`VS80sp1-KB926601-X86-ENU.exe`) |
| compiler runtime | 10 | `toolchain/redist/`, and the installer in each level folder | The same installation. An installed runtime works as well. |
| disassembler | 5 | `toolchain/llvm15/` | The `MinGW/bin` folder of an installed [AsmVsZombies](https://github.com/vector-wlc/AsmVsZombies) 2. It holds LLVM-MinGW with LLVM 15.0.0 for i686. [LLVM-MinGW 20220906](https://github.com/mstorsjo/llvm-mingw/releases/tag/20220906) has the same LLVM version, but we have not compared its files. |
| DirectX 8 SDK | 830 | `src/dx8sdk/` of each level folder | [Upstream project](../SOURCES.md), same path without `src/` |
| J2K-Codec | 85 | `src/ImageLib/j2k-codec/` of each level folder | Upstream project, same path without `src/` |
| BASS, FMOD | 20 | `src/` and `src/SexyAppFramework/` of each level folder | Upstream project, same paths without `src/` |
| source | 25 | `src/` of each level folder | Made from your copy of the game, see below |
| Python | 60 | `python/` of each level folder, and `toolchain/python/` | Not needed for a build if you have installed Python 3.10 or later, because `build.cmd` then uses that one. Two of the ten files are our own. |
| regular build, linker output | 4 | `ML4/product/`, `data/r464/` | These exact files cannot be made again. Your own [build](build.md) takes their place, see below. |
| ML9 file | 1 | `ML9/product/` | It is identical to `popcapgame1.exe`, so the command below copies it from there. You can also [make one](builds.md#the-bytes-of-the-original) from an ML7 build of your own. |
| plain build, trial build | 3 | `ML1/product/`, `ML3/product/`, `ML7/product/` | Not needed. You can [make new ones](builds.md#make-them-yourself). |
| archived source | 2 | `sources/` | Not needed for the builds of the level folders, because the regular build was made from [`ML4/src/`](source.md). Only `compare_sources.py` and a build from this source need them. Take them from another copy of this repository. |
| address tables | 30 | `docs/address-tables/`, and `docs/` of each level folder | Not needed for a build or a check of one. Take them from another copy of this repository. The tools here can only make the copies in ML7 and ML9. |

## Add them

First get the upstream project. Keep its line endings and check out the revision that this project started from:

```powershell
git clone -c core.autocrlf=input https://github.com/ruslan831/PlantsVsZombies-decompilation D:\upstream
git -C D:\upstream checkout --detach 325b2229a7225d73870bb69322eefcda3a45bf8d
```

Then name the folders that hold your copies. The tool looks for the missing files by size and SHA-256, so names and subfolders do not matter. It copies only files with exactly the recorded contents, never replaces a file and changes nothing in the other folders. Every folder that you name must exist. Leave out what you do not have yet, and run the command again later. If you must use a file with other contents, for example another copy of the disassembler, copy it by hand. `manifest.py` then lists it as changed. The upstream project contains files of the game too, such as `main.pak`, and the tool finds them there. We found no permission to pass them on.

```powershell
python -I -B -X utf8 tools/manifest.py --fill "D:\Games\Plants vs. Zombies" "C:\Program Files (x86)\Microsoft Visual Studio 8" "D:\AsmVsZombies\MinGW\bin" "D:\upstream"
```

The command ends with exit code 1 as long as anything is missing. If the folder lacked all parts of the table, these are still missing now: the address tables, the small Python and nine others that only this repository has, and four of the five resource files. The fifth one, `Cursor13.cur`, is in the upstream project as well. So exit code 1 does not mean that copying failed. Last, make the resource files from the game. The second command copies them to the other four sources:

```powershell
python -I -B -X utf8 tools/build/extract_resources.py original\popcapgame1.exe ML4/src
python -I -B -X utf8 tools/manifest.py --fill ML4\src
```

If all sources were at hand, only the address tables, the small Python and nine other files are missing now: the two files of `sources/`, our four builds below ML9, and three files of the linker's output. So `manifest.py` still ends with exit code 1. We tested this with a folder that lacked all parts of the table. After this, `build.cmd` works in every level folder.

## Without the archived build

A new build has other timestamps and another debug GUID, so normally it does not have the recorded SHA-256. But [products.tsv](../tools/build/products.tsv) also has a SHA-256 of each product without these fields. `build.cmd` and `build.py` compare with this record if our program is missing, so you learn whether your program is the same as ours. For more, build the regular product, then check your own files. [trial_copy.py](../tools/ml5/trial_copy.py) also works, so you can make the ML1, ML3 and ML7 builds as well:

```powershell
python -I -B -X utf8 tools/build/build.py
python -I -B -X utf8 tools/check_build.py work/build
```

The build ends with `PASS`. `check_build.py` makes all static checks of ML3 and ML4 and pairs all functions of your build with the original. One more command compares their addresses and order. Use the folders that the tools print:

```powershell
python -I -B -X utf8 tools/ml5/measure.py --build work/build --pairs work/pair-build
```

These commands need your build, the original and the environment only. For seven tools of the ML5 research, you do not even need a build: `load_order.py`, `link_log.py`, `name_numbers.py`, `name_order.py`, `name_gaps.py`, `name_forms.py` and `fold_replay.py`. The following ones need the files that are still missing, and they stop without them:

- `static_refs.py`, and `verify.py`, `pair_all.py` and `measure.py` without `--build`. They repeat the archived measurements.
- `compare_sources.py`. It reads the archive in `sources/`.
- `check_tables.py`. It reads the address tables.
- `compare_builds.py` without `--against`. With this option, a regular build of your own takes the place of the archived one: name the folder that `check_build.py` made for it, for example `work/pair-build`. For a trial, make and check this regular build first. Then `trial_copy.py` prints the whole command.
- `check_levels.py`, `release_bytes.py`, `check_link.py`, `map_order.py`, `import_order.py`, `string_order.py`, `type_order.py`, `string_users.py`, `table_places.py`, `inline_owner.py` and `constant_data.py` without a file or folder. They look at the archived files. Give them your own build. `check_link.py`, `map_order.py`, `string_users.py` and `table_places.py` need one made with `--link-log`, and `map_order.py` takes its map and its log. `constant_data.py` and `inline_owner.py` need the output of `pair_all.py --build`. `check_levels.py` only reports on your file, so exit code 0 does not mean that a level is reached.

For this reason, only five of the eighteen steps of `check_all.py` can pass in the folder of the example: `toolchain`, `commands`, `numbers`, `names` and `merging`. Before you add the files, `commands`, `names` and `merging` pass. The step `level folders` stops because the small Python is missing, and so does `level_folders.py --write`. So if you want to [take a change of the source over into the other versions](build.md#take-a-change-over-into-the-other-versions), get `toolchain/python/` from another copy of this repository.

## Keeping files out of Git

The rules are in [.gitignore](../.gitignore). If your own copy of this repository shall not pass on a part, such as a library, write a rule that fits all its copies, for example `**/src/ImageLib/j2k-codec/`. Then run `tools/manifest.py --write`, so that the column `git` says what a clone lacks. [Keep a file out of Git](build.md#keep-a-file-out-of-git) says what to do if Git already has it. Check the list of files before each commit, and see [SOURCES.md](../SOURCES.md) for the terms of each component.
