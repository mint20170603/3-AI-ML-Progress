# Environment

English | [简体中文](environment.zh-CN.md)

This folder brings its own compiler, SDK and disassembler. You only need Windows, Python and one Microsoft runtime. **To make one version with `build.cmd`, you do not even need Python:** each of the folders `ML1`, `ML3`, `ML4`, `ML7` and `ML9` has a small one. This page is for the tools of the whole repository. If files are missing, [add them](prerequisites.md) first.

## What you need

| Item | Version | Notes |
|---|---|---|
| Windows | 64-bit | Tested on Windows 11. The compiler and the disassembler are Windows programs, and one build step uses the resource functions of Windows. |
| Python | 3.10 or later | Tested with 3.12.2. The tools use the standard library only. |
| Visual C++ 2005 runtime | 8.0.50727.762 or later | The compiler itself needs `MSVCR80.dll` and `MSVCP80.dll`. If they are missing, install `toolchain/redist/vcredist_x86.exe`. |
| Free disk space | about 3 GB | The folder takes about 810 MB, and about 100 MB of this for each of the five versions. One round of building, verifying and pairing takes about 550 MB, and a complete run of the checks about 320 MB. The database of the original in `work/original-db/` takes 70 MB more; it is made once. Results stay in `work/` until you delete them. Each copy for a trial needs its own space as well. |
| Git | any recent version | Only for tracking changes, for [the patches](../patches/README.md), and for `tools/level_folders.py --write` and `tools/manifest.py --write` after a change. |

An installed Visual Studio, SDK or LLVM is not needed, and the tools never start one. The compiler starts a helper of its own, `mspdbsrv.exe`, which also comes from `toolchain/`. The [build guide](build.md#what-the-script-does) says more about it.

## Check it

All commands in these guides are written for PowerShell. Run both of these from the root of the repository. Neither one compiles anything.

```powershell
python -I -B -X utf8 tools/manifest.py
python -I -B -X utf8 tools/build/build.py --check
```

The first command compares every file with [MANIFEST.tsv](../MANIFEST.tsv) by size and SHA-256. Files that the list does not have only give a note. The second starts the compiler, the linker and the resource compiler to read their version lines, and looks for the files that it compiles and a few others. It prints ten lines that start with `ok`. The last three are:

```text
ok      toolchain/vc8sp1/VC/bin/cl.exe: Microsoft (R) 32-bit C/C++ Optimizing Compiler Version 14.00.50727.762 for 80x86
ok      toolchain/vc8sp1/VC/bin/link.exe: Microsoft (R) Incremental Linker Version 8.00.50727.762
ok      toolchain/vc8sp1/VC/bin/rc.exe: Microsoft (R) Windows (R) Resource Compiler Version 5.2.3690.0
```

| If you see | Do this |
|---|---|
| `cannot start: ...` with a message about the side-by-side configuration, in the language of your Windows | Install `toolchain/redist/vcredist_x86.exe`, then run the check again. |
| `PROBLEM the path of this folder must be short and have only ASCII characters, but no % and no ;` | Move the folder to a short path without such characters, for example `D:\pvz`. This path and that of the folder `work` in it must each have fewer than 120 characters. In a level folder, its own path and its own `work` count. The compiler does not keep `%` and other characters than ASCII in its assembly listings, and the checks of a build look for the path there. A `;` separates folders in the variables that the compiler reads. |
| `missing: ...` | Compare with the manifest, and see [where missing files come from](prerequisites.md). |

## What is in toolchain/

| Folder | Contents | Origin |
|---|---|---|
| `vc8sp1/` | Compiler `cl` 14.00.50727.762, linker 8.00.50727.762, resource compiler, C and C++ runtime libraries with source, and the Platform SDK that came with them | Visual Studio 2005 Professional, English, with Service Pack 1 (KB926601) |
| `redist/` | The runtime installer of the same version, and the loose runtime files for reference | The same installation |
| `llvm15/` | `llvm-objdump` and `llvm-readobj` 15.0.0 with their libraries | LLVM-MinGW for i686, from the `MinGW/bin` folder of an installed [AsmVsZombies](https://github.com/vector-wlc/AsmVsZombies) 2 |
| `python/` | The small Python that the five level folders get. The tools here do not use it. | [Python](https://www.python.org/) 3.12.2 for Windows, 64-bit. We left out the parts that no tool needs, put the standard library into `python312.zip`, and wrote `python312._pth`, which names this file |

Each level folder has a `toolchain/` of its own with the 218 files of `vc8sp1/` that a build reads, and the runtime installer. They are copies of the files here.

**Versions matter.**

- The code generator of Visual Studio 2005 without Service Pack 1 gives different machine code.
- The comparison tools read the text that `llvm-objdump` prints. Other versions can write operands differently. Use 15.0.0 to repeat the published figures.

## Settings

All paths are in [tools/config.json](../tools/config.json) and are relative to the root of the repository. The five level folders have settings of their own, and `build.cmd` always uses these. The repository can be in any folder with a path of fewer than 115 characters, only ASCII ones, but no `%` and no `;`. Spaces are fine. In another folder, for example one with a Chinese name, you can check the supplied files, but not build. The step `toolchain` of `check_all.py` fails there because of the path. To use other files, copy `config.json`, change the copy and name it in the environment variable `REPO_CONFIG`:

```powershell
$env:REPO_CONFIG = "D:\pvz\work\my-config.json"
```

Write the folders in it with `/`, as in `D:/pvz/ML4/src`. While the variable is set, `build.py` and the checks begin with a note that names the settings and the source. An empty value goes back to the normal settings. A [trial copy](../tools/ml5/trial_copy.py) has settings of its own, so clear the variable before you work there. Verify a build with the same settings that made it. Results that depend on fixed inputs stay tied to them. Several tools stop if an input has an unexpected SHA-256.

The build script passes only a few system variables and the folders of `toolchain/` and of the source to the compiler. `INCLUDE`, `LIB` and `PATH` of your shell have no effect.

## The work folder

The tools write their results into `work/`, and `build.cmd` into `work/` of its level folder. Git ignores these folders, and you can delete them at any time. If you choose another `work` folder inside the repository, check that Git ignores that one as well. In the steps of these guides, only eight commands change other files: `manifest.py --fill` adds missing files, `manifest.py --write` renews `MANIFEST.tsv` and the list `package.tsv` in each level folder, `level_folders.py --write` renews the copies in the level folders, the patches and tables in `research/` and `patches/` that your change concerns, and the rows of all these files in `MANIFEST.tsv`, `check_tables.py --write` renews a table in `docs/address-tables/data/`, `compare_sources.py --write` renews the table in `sources/`, `extract_resources.py` writes into the folder that you name, `trial_copy.py` makes a new folder outside of the repository, and `fold_fill.py` changes `src/` in such a copy. The option `-B` in the commands keeps Python from storing its own cache in `tools/`. The tools never write into an existing result folder: a second run of the same tool makes `verify-2`, a third `verify-3`. The one exception is `work/original-db/`, a set of databases about the original that is made once and used again. The tools check it before use and make it again if an input, a tool or one of its files has changed.

Next: [run the checks](verification.md) or [build the regular product](build.md).
