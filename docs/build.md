# Building the regular product (ML4)

English | [简体中文](build.zh-CN.md)

**If you only want the program, use `build.cmd` in the [folder of its level](../ML4/README.md).** This guide is for changes in the source and for a thorough check of a build. It uses the tools of the whole repository, which compile [`ML4/src/`](source.md) into an executable that reaches **ML4**. They need the [environment](environment.md) but no installed Visual Studio. [The builds](builds.md) compares the result with the other versions.

## Build

Run these commands from the root of the repository:

```powershell
python -I -B -X utf8 tools/build/build.py --check
python -I -B -X utf8 tools/build/build.py
```

The output goes to a new folder `work/build/`. If that exists, it is `work/build-2/` and so on. The script prints the name. Use the printed name wherever these guides say `work/build`. The other tools number their output folders in the same way. A path that you give to a tool, such as `work/build`, counts from the current folder, so run all commands from the root. The product is `work/build/final/PlantsVsZombies.exe`. The build never changes the source and never starts the program that it made.

| Option | Effect |
|---|---|
| `--check` | Checks the tools and looks for the files to compile, builds nothing |
| `--print-commands` | Prints every command, builds nothing |
| `--name NAME` | Another name for the output folder under `work/` |
| `--jobs N` | How many compilers run at the same time |
| `--link-log` | Makes `link.log` a detailed log of the link of the baseline image, for [ML5 research](ml5.md#look-into-the-link). It does not change the image. |

Exit code 0 means that all checks of the script passed. 1 means that a step or a check failed. 2 means that the build worked, but the settings name no product to compare it with. If you changed the code, 1 is the normal result of a complete build, see [working on the source](#working-on-the-source).

The commands must equal the recorded ones in [build-commands.txt](../expected/build-commands.txt). This line compares them. No output means that they are equal. After you have changed the list of the source files, they differ, which is normal:

```powershell
Compare-Object -SyncWindow 0 (Get-Content expected\build-commands.txt) (python -I -B -X utf8 tools/build/build.py --print-commands)
```

## What the script does

1. **Compile 176 source files.** [units.tsv](../tools/build/units.tsv) lists them in link order with their kind. The precompiled header comes first. Before that, `sources.tsv` records the files of the source, so that later tools can tell whether the source has changed since the build.
2. **Make a library.** 117 framework and third-party objects go into `sexyappframework.lib`. The other 59 objects are linked directly. The debug information of the beta and the import order of the original point to this arrangement. It affects the order of the code.
3. **Compile the resource script** `SexyAppFramework/LawnProject.rc`.
4. **Link the baseline image** `work/build/PlantsVsZombies.exe`. It keeps its relocation table (`/FIXED:NO`), which tells the comparison tools which bytes are addresses. During this step, the linker also writes an assembly listing to `cod/` for each object that it uses. There are 156: nothing refers to the other 20 members of the library, so the linker leaves them out.
5. **Link the product** with the same command without `/FIXED:NO`, and without the `/VERBOSE` that `--link-log` adds to step 4. The linker writes the listings again, so the files in `cod/` come from this step. Both links use the option `/PDBALTPATH`. It writes the original's path of the debugging database into the program, `c:\Popcap\Lawn\releasefinal\PlantsVsZombies.pdb`. No such file has to exist.
6. **Replace the icon and write the checksum.** The resource numbers show that the icon of the original was replaced after linking. The script repeats this with the same Windows functions. Then it checks three things: the code and the data of the product equal the baseline image, the headers of both files fit, and the source has not changed in the meantime. This finishes the build, and `outputs.tsv` lists its files with their SHA-256. Other tools compare the folder with this list and stop if a file is missing, changed or new. So leave the folder as it is. The recorded files exclude .pdb and .idb, because the compiler's helper `mspdbsrv.exe` can still have them open.
7. **Compare with the reference product** `ML4/product/PlantsVsZombies.exe`. If it is missing, the script uses its record in [products.tsv](../tools/build/products.tsv): the length, and the SHA-256 of the file without the build fields. This shows whether anything else differs, but not where. If the file is there but is not the archived one, the script stops.

The code is generated while linking (`/GL` and `/LTCG`), so a change in one file can alter code in others. Always build everything.

**The helper `mspdbsrv.exe`.** The compiler starts this program to write the PDB files. Normally, all builds of one user with Visual C++ 2005 share it, also builds in other folders. `build.py` gives each build its own helper, with the environment variable `_MSPDBSRV_ENDPOINT_`, so it always comes from the `toolchain/` of that build. The helper ends by itself about ten minutes after the build. Until then, this folder cannot be deleted or moved.

### Compiler options

The game and the framework of the original were separate projects with different options. All files use `/O2 /GL /MT /GF /Gy`. Stack checks (`/GS`) are on by default, and only the kinds with `/GS-` turn them off.

| Kind | Files | Further options |
|---|---:|---|
| `c` | 105 | Third-party C code: `/Ob1` |
| `framework` | 11 | `/GR /EHsc /Ob1` |
| `game` | 57 | `/EHsc /Zi /GS- /GR-` and the macros `_CRT_SECURE_NO_DEPRECATE`, `_VC80_UPGRADE=0x0700` and `_MBCS`, with the precompiled header `Precompile.h` |
| `pch` | 1 | Creates the precompiled header, otherwise like `game` |
| `plain` | 1 | `Resources.cpp`: like `game` without the precompiled header |
| `drm` | 1 | `PopDRMComm.cpp`: a game file with the options of the framework, plus `/Zi` |

[build-commands.txt](../expected/build-commands.txt) has every command in full.

## What to expect

The script ends with `PASS`. **The SHA-256 differs each time**, because the linker writes the current time and a new GUID into the file. Only these fields may differ from the reference product:

| Field | Bytes |
|---|---:|
| Timestamp in the file header | 4 |
| Timestamp of the debug entry | 4 |
| GUID of the debug entry | 16 |
| Checksum of the file | 4 |

The script checks both checksums and compares all other bytes one by one. The product has 3,002,368 bytes.

## If a step fails

The script prints the first error lines and says where the whole output is. All logs are in the output folder: `log/<object>.log` for each source file, `lib.log`, `rc.log`, `link.log` for the baseline image and `final/link.log` for the product. A build cannot be continued. Correct the cause and start again. The new build gets its own folder.

- **The compiler or the linker reports an error, and you changed nothing.** Run `tools/manifest.py` and `build.py --check`. If the message is about a PDB file, try `--jobs 1`. 58 source files write to the same PDB file.
- **The build ends with `FAIL`, and you changed nothing in the source.** The lines above it say what is wrong: the checksum, the length, the places of the build fields, or how many other bytes differ. For the first of these bytes, they give the position in the file and the address in the program, unless the reference product is missing. If the length or the places of the build fields are different, a part of the program has moved, and the script does not count single bytes. In all cases, `check_build.py` shows which functions or data differ.

## Check your build

```powershell
python -I -B -X utf8 tools/check_build.py work/build
```

This compares your build with the original. Nothing is compiled. It takes two to three minutes, but longer on a busy computer. The first run also makes the databases of the original, which takes up to a minute more. For ML4, all three steps must say `ok`. If the build passes only the checks of ML3, the command says so and returns 3:

| Step | Tool | What it checks |
|---|---|---|
| `comparison` | [verify.py](../tools/verify/verify.py) | The functions with an address comment, and where they lead. The machine code of the other functions that it can pair. Texts, constants, initial values, exception tables, the fields of the file header, imports and resources |
| `pairing` | [pair_all.py](../tools/verify/pair_all.py) | The machine code of all functions, and where the entry point, their calls, their jumps and their addresses of code lead |
| `data` | [constant_data.py](../tools/ml5/constant_data.py) | All data, and where all other addresses lead: to data, to imports or to the header of the file. The places in the data that the header names |

You need all three. We tested them with 44 copies of the regular build of round 423, each with one wrong value. `verify.py` alone did not notice 16 of them, such as a wrong call in a function of the framework. See [verification](verification.md) for the meaning of the results.

## Working on the source

1. Commit this folder with Git, or copy it, so that you can go back later. If that is too much, at least copy `ML4/src/` to `work/old/src` and `MANIFEST.tsv` to `work/old/`. Then change files in `ML4/src/`. If only one version shall have the change, see [below](#change-only-one-version). Save a file with other characters than ASCII, such as a Chinese comment, as UTF-8 with a byte order mark (BOM). Without this mark, the compiler can take the end of a line for a part of a character and leave out the next line. `build.py` looks for such places before it starts. Only `LawnProject.rc` must not have the mark, because the resource compiler does not know it.
2. See what you have changed. `tools/manifest.py` lists the files. `tools/build/compare_sources.py` prints `code:` for those in which you changed more than comments at the ends of lines or on lines of their own. It compares them with the archive in `sources/`. Both then end with exit code 1, because they check the folder as supplied. For the lines, run `git -c core.autocrlf=false diff --no-index work/old/src ML4/src`. The old copy must be called `src` as well, or Git may also show the line endings of some files as changes. A plain `git diff` only shows changes of files that Git already has, from a commit or from `git add`, and never a new file.
3. Build with a name of its own, for example `build.py --name try-1`. If your change alters the machine code or the data, the build ends with `FAIL` and exit code 1, because your product no longer equals the reference product. This is normal. The script then says that the build itself is complete, and prints the command for the next step. A change that alters no byte passes. If a build stops before its end, its folder has no `outputs.tsv`.
4. Run `check_build.py work/try-1`. The step `pairing` names the functions with other code and the places of wrong calls and jumps, with the addresses in your build and in the original. The step `data` names wrong data and all other wrong addresses, but it only runs if `pairing` passes. The output of the first step is in `comparison.log`, in the folder that stands behind `Logs:`. It lists every figure that differs from the archived build. If fewer functions are identical, look at the other counts as well. More differences mean that the change moved the code away from the original. More functions without a partner only mean that less could be compared. The result `fewer` says that a count of this check is lower than for the archived build. If you changed the source again after the build, some checks are `incomplete`, because the tools find the functions through the source. Then build again.
5. Do not wonder if functions that you never touched have changed. Even a new function that nobody calls can do this, and the build can lose ML3 and ML4. Every new name shifts the numbers that the linker gives to names, and the code of 20 functions depends on these numbers, see [what is known about the numbers](ml5-attempts.md#what-is-known-about-the-numbers).
6. Find the exact places of different texts, constants, initial values and exception tables. They are in `litcmp.txt`, `datacmp.txt` and `ehcmp.txt`, in the folder that the step `comparison` printed. [Verification](verification.md#find-the-place-of-a-difference) explains these files.
7. List the functions that differ. If a step has failed, `check_build.py` ends with the command for this: `tools/verify/compare_builds.py` with the folder that the step `pairing` made. It compares all functions and data with the archived regular build and prints the addresses in the original. If that one is missing, `--against` names the folder that `pairing` made for a regular build of your own. `tools/verify/fcmp.py list --dir work/verify --st DO` only knows the 1,875 functions that have an address comment in the source. `D` stands for different instructions, and `O` for the same instructions with another target or constant, see [the grades](source.md#how-to-read-a-function-grade).
8. Look at one function. `fcmp.py show --dir work/verify <name or address>` prints it and marks where the two versions differ. The address is the one in the original. If the function has no address comment, use `fcmp.py showpair --dir work/verify <address in the original> <name or address in your build>`. When `show` knows both addresses, it prints this command for you. Otherwise, take the address and the name from the list of `compare_builds.py`, and put the name in quotation marks if it has spaces or special characters. The result `M` allows other bytes where an instruction holds an address or a distance, and `--raw` prints them.

If this folder should stay as it is, let a tool make another one for your trials: `tools/ml5/trial_copy.py --source r464 ../try-r464`. The new folder must be outside of this one and must not exist yet. It has only one source, in `src/`.

`check_all.py` checks the folder as supplied. After any change in `ML4/src/`, even in a comment, at least its steps `files`, `level folders` and `sources` fail. This is expected, so check your own build with the commands above.

### Take a change over into the other versions

**The other four sources do not follow by themselves.** `ML1/src/`, `ML3/src/`, `ML7/src/` and `ML9/src/` are copies of `ML4/src/` with the changes of a patch in `research/`. ML9 has the same source as ML7. If you want to keep your change, run these commands. They need Git, and this folder must be a Git repository. If it is none, run `git init` first. This only makes a hidden folder `.git/`, and you can delete it later if you have committed nothing:

```powershell
python -I -B -X utf8 tools/level_folders.py --write
python -I -B -X utf8 tools/manifest.py --write
```

The first one makes the copies again. Most files of the game are changed by a patch as well, above all by the one for ML7. Then the tool also renews this patch, and [patches/](../patches/README.md) follows too. If you and a patch have changed the same lines, or lines beside each other, only you can decide what is right: the tool changes nothing, writes both versions of these lines into `work/conflicts`, and says how to go on. The second command brings `MANIFEST.tsv` up to date. Afterwards, start `build.cmd` in the other folders to see whether their programs are still the same.

### Add a file or take it away

Put a new file into `ML4/src/`. A `.cpp` file also needs a line in `tools/build/units.tsv`, not in the copy of this list in `ML4/`. For a file of the game, this line is `image`, `game` and the path in `src/`, with a tab between them, and the file must begin with `#include "Precompile.h"`. The list has the link order, so the place of the line decides where the code stands in the program. Then run both commands.

If you no longer want a file that you have added, delete it in all five folders, and its line in `tools/build/units.tsv`. Then run both commands again.

### Keep a file out of Git

If Git leaves out a file that you have added to `ML4/src/` or changed there, by a rule in `.gitignore` or by one of your own, the tool makes the copies, but no patch in `patches/`, because Git would keep this patch. So write the rule before you run the two commands. It must fit all copies: begin it with `**/src/`, use `/` and not `\`, and write nothing else in this line. If the rule works, the first command prints a note with the words `Git leaves out` and the name of the file. If the rule no longer works when you change the file again, both commands stop and say so. The names, sizes and SHA-256 of the five files still stand in `MANIFEST.tsv` and in the lists `package.tsv`. A rule for one of the four folders that the tools make, such as `/ML9/`, is something else. It only keeps this folder out of Git, and its patch in `research/` stays there. After such a rule, run `tools/manifest.py --write`. In a clone, `tools/level_folders.py --write` makes the folder again, but not its `product/`.

- **Git already has the file,** because you have committed it, or because this folder is a clone. A rule does not change that, and Git goes on taking your changes. One of the two commands stops and names these files. `git rm --cached` with their names takes them out of Git, and they stay in this folder. If Git refuses that, `git add` has kept a version of the file that is neither the present one nor a committed one. `git show :PATH` prints it, so that you can save what you need of it. Then `git reset -- PATH` drops this version, and the file in this folder stays as it is. If the tool still names the file, try again. Earlier commits keep the contents that they have.
- **You write the rule later.** Run both commands again. If Git already keeps a patch or a table with lines of the file, one of them stops and says what to do.
- **You no longer want the file.** Delete the five files and their five rows in `MANIFEST.tsv`, and run both commands.
- **You keep the file, and Git may have it now.** Take the rule away, delete only the five rows, and run both commands. Then the tool makes the patch. A file that was here from the beginning is different: put its first contents back and run both commands. Then take the rule away, run both commands again, and make your change again.

### Change only one version

**Do not change a copy**, unless only that version shall have the change. The tool finds changes in the copies, names them and stops. For a change of one version, work on the source in its folder, for example in `ML7/src/`, and add `--take ML7` to the first command. The tool then writes the patch in `research/` again, so that it leads to this source. ML7 and ML9 share one patch, so both get the change. If ML1 and ML3 shall have it, make it in both folders and add `--take ML1 --take ML3`.

The tool takes over everything that is different in this folder. So if you have deleted a file there that only the patch adds, it goes away. A new `.cpp` file for one version has its line in the list of this version, for example in `ML7/tools/build/units.tsv`. The tool refuses changes of the small functions and of files that Git leaves out. The other files of the five folders are copies too, apart from `product/` and from `docs/` in ML1, ML3 and ML4, which has tables of the addresses there. [tools/levels/files.tsv](../tools/levels/files.tsv) lists the files that are copied without a change. The tool writes four files itself: the two READMEs, `tools/config.json` and `package.tsv`. The two tables in `docs/` of ML7 and ML9 come from `docs/address-tables/`, and the tool only changes their links.

### The small functions of ML7

They stay behind the functions where they were. If you have taken such a function away, written a new one in its place or changed several names, the tool names all these functions, shows the nearest place for each, and stops. This is a place in front, or one behind if there is none in front. A function between `#if` and `#endif` counts as gone. Either put the functions back, or accept the places with `--write --nearest`. At another place, small functions can move other code. Then ML7 and ML9 can lose their level, so build them and look. In four files, a new group of small functions begins at a certain function. If that one is gone, `--nearest` does not help, and the tool says what to do.

If such a function is gone or has another head, `research/r464-ml7/functions.tsv` gets one more column, `home`. It keeps the whole head of the function where the small ones stood at first. As soon as a function with this head is there again, `--write` puts them back behind it. When all of them are back, the column is gone. If the new places shall stay for good, take the column out of the table yourself.

### What is different afterwards

`manifest.py` now takes your files for the supplied ones and no longer lists your change. `compare_sources.py` still does. `check_all.py` still fails at `sources`, because this step looks whether the source is the one that we supplied. `comparison` and `tables` can fail as well, because they look for certain lines of the supplied source. The address tables name such lines, and no tool corrects their numbers: `check_tables.py --write` only records a checksum of the text that stands there now. If the first command notes that a README names another number now, correct this number by hand. If your change alters the program, every later build ends with `FAIL`, because the reference product is still the archived one. To see whether one more change alters anything, compare two builds of your own with [final_image.py](builds.md#make-them-yourself).

### Go back

If you have committed the folder before your change, with `git add -A` and `git commit -m before`, then `git stash -u` takes it back to this state, and `git stash pop` gives you your change again. This concerns the files that Git already tracks, and new files that no rule leaves out. The rules leave out, for example, everything in `work/`, conflicts that you have solved included, so save these yourself. Without a commit, take the change back by hand and run both commands again:

- **A change of all versions:** put the old text back into `ML4/src/`.
- **A change of one version:** put the old text back into the source of this version, and use `--take` again.
- **A file that you have added:** delete it as described above.
- **Lines that you and a patch had both changed:** the tool can stop there again, or the lines of the patch are gone. Take these lines from another copy of this repository. Put them into the file with the conflict, or into the source of this version, with `--take`.

The folder is as before if `MANIFEST.tsv` is the same as your old one, and `manifest.py` counts no file as changed or not listed, and none as missing that you had before. `work/` and `.git/` do not count.

### Line numbers

The blank lines in the source are deliberate. They keep most of the code on the lines that the debug information of the beta 0.9.9.1029 records, so that both can be compared. If you compile the source like the beta, the assertions contain `__LINE__`, and a moved line changes the machine code. The regular build leaves the assertions out, so there it does not.

## Which source was used

The archived product was compiled from the source files in [`ML4/src/`](source.md), in [round 464](README.md#terms). `sources/r464-exact.zip` has the same code as the project's working copy keeps it, with internal notes in the comments. [compare_sources.py](../tools/build/compare_sources.py) shows that the two differ only in comments:

```powershell
python -I -B -X utf8 tools/build/compare_sources.py
```

Of the 683 files that both have, 513 are identical and 170 differ only in comments. A build from the files of the archive gives the same product. To try it, unpack them and use the configuration that the tool writes:

```powershell
python -I -B -X utf8 tools/build/compare_sources.py --unpack
$old = $env:REPO_CONFIG
$env:REPO_CONFIG = "$PWD\work\src-exact\config.json"
python -I -B -X utf8 tools/build/build.py --name build-exact
python -I -B -X utf8 tools/check_build.py work/build-exact
$env:REPO_CONFIG = $old
```

Use the names that the tools print: if `work/src-exact` or `work/build-exact` exists already, the new folder is called `src-exact-2` or `build-exact-2`. The check needs the same configuration as the build. So keep `REPO_CONFIG` set until you are done. The last line gives it back its old value. Without it, every later build in this window still uses this other source, and a change in `ML4/src/` seems to have no effect. While `REPO_CONFIG` is set, `build.py` and the checks begin with a note. Only the `build.cmd` of a level folder does not use the variable. The tools find the functions through the source paths in the assembly listings, and they stop if the configured source is another one.

The other builds do not need the archive.

## Running the products

Each level folder has a folder `product/` with everything the game needs to start: `PlantsVsZombies.exe`, `main.pak`, `bass.dll` and `properties/`. [The builds](builds.md) explains how they differ. `build.cmd` puts your own program beside copies of these files, in `work/product/` of its level folder. To run a program that `build.py` made, copy it into a copy of `ML4/product/`.

The original and all builds use the same saves in `C:\ProgramData\PopCap Games\PlantsVsZombies\userdata` and the same settings in the registry under `HKEY_CURRENT_USER\Software\PopCap\PlantsVsZombies`. **Back up the saves first** if you also play an installed copy. Only one copy can run at a time.

## Status of this guide

The printed commands equal the commands that built the archived product. We followed every `#include` and every library name, and the files that this build needs are all in this folder. 21 header names have no file here. They stand only in branches for other systems, compilers or options, such as `_MAC`, `__TURBOC__` and `ZYLOM`.

We ran every step that needs the compiler or the linker on one computer with Windows 11. These are the steps with the source of this folder:

| What we ran | Result |
|---|---|
| `build.cmd` in each of the five level folders, after we had copied each folder alone to another place. No Python was in the search path, except in one run without the small Python of the folder | The ML1, ML3, ML4 and ML7 programs differ from the archived ones in 23 to 25 bytes, all in the fields [above](#what-to-expect). The ML9 program is the same as the original, byte for byte. |
| The same without `product/`, twice in the same folder, and with files left out or damaged | Without `product/`, the comparison with the record passes, and the last lines name the files of the game that are missing. The second run makes new folders. If a file is missing that the build needs, nothing is built. |
| `build.py --link-log` with `ML4/src/` | `PASS`. In several runs, the product differed from the archived one in 23 to 25 bytes, all in the fields [above](#what-to-expect). |
| `check_build.py`, `measure.py` and `check_link.py` for this build | Every check `ok`. The 37 figures of `figures.tsv`, the 19 measurements that have an archived value and the 19 link figures are the same as for the archived build. |
| `build.py` with the files of `sources/r464-exact.zip` | `PASS`, with 23 to 25 bytes in the same fields. `check_build.py` gives the same 37 figures. |
| `load_order.py --scan`, in three forms | 64 links each. At shift 0, the first search loads the same members as in the full link. The first form gives the tables of `data/r464/ml5/scan/` byte for byte, and so does the one with `--source` and a new object. |
| `fold_capture.py`, then `fold_check.py` and `fold_export.py` | All checks `ok`. The exported tables equal `data/r464/ml5/fold/`, apart from two rows that [can exchange their targets](folding.md#export-an-existing-capture). `fold_replay.py` gives the same results with both. |
| In one clone of a local commit: `build.cmd` in each of the five level folders, then `check_all.py` | The programs of ML1, ML3, ML4 and ML7 differ from the archived ones in 23 to 25 bytes, not always as many, but all in the same fields, and the ML9 program is the same as the original. All eighteen steps of `check_all.py` are `ok`. |
| [The guide for missing files](prerequisites.md#without-the-archived-build), in a folder without the game, the compiler, some libraries and our products, after we had added what this guide names | It gives the regular build, and with the commands that `trial_copy.py` prints there also the ML1, ML3 and ML7 builds. `build.cmd` in each of the five level folders gives its product as well. Each of our builds of ML1, ML3, ML4 and ML7 differs from the archived product in 23 to 25 bytes, all in the same fields, and the finished ML9 program is the same as the original. The checks end as the guides say. |
| All commands of [the search for the small functions](folding.md#decide-which-members-are-kept), in a new copy | Another arrangement of the 928 functions. The ML7 build with it differs from the archived one in 25 bytes, all in the same fields, and passes the same checks. |

This computer has 8 processor cores with 16 threads. One complete build took one to three minutes, and one scan or capture about a minute. The checks come on top. We have not tried another computer.
