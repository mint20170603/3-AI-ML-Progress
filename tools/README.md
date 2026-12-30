# Tools

English | [简体中文](README.zh-CN.md)

All tools are Python programs that import only the standard library and each other. Run them with `python -I -B -X utf8 <tool>`, best in the root of the repository: a path that you give them, such as `work/build`, counts from the current folder. They read their other paths from [config.json](config.json) and write their results to `work/`. Only `manifest.py --fill`, `manifest.py --write`, `level_folders.py --write`, `check_tables.py --write`, `compare_sources.py --write` and `extract_resources.py` change other files. `trial_copy.py` writes a copy of the repository for a trial, and `fold_fill.py` changes the sources in such a copy. No tool starts the game: the original and all products are read as data. Many tools start programs from `toolchain/`, such as the disassembler or the linker. `manifest.py --write` and `level_folders.py --write` also start Git, and `fold_search.py` compiles its program `fold_search.cpp` and runs it. See the [guides](../docs/README.md) for complete examples.

The settings also name one archived build, `baseline`, and the tools compare with it. To use other files, [let `REPO_CONFIG` name other settings](../docs/environment.md#settings). Several tools compare the SHA-256 of archived files with [archive.tsv](../expected/archive.tsv) and stop if a file is another one.

## General

| Tool | Purpose |
|---|---|
| [check_all.py](check_all.py) | Runs every check that needs no compilation, eighteen steps in about three minutes |
| [check_build.py](check_build.py) | Runs all static checks of ML3 and ML4 for your own build: `verify.py`, `pair_all.py` and `constant_data.py`. Exit code 3 means that only ML3 passed |
| [manifest.py](manifest.py) | Compares all files with [MANIFEST.tsv](../MANIFEST.tsv). `--fill` adds missing files from copies of your own. In a level folder, the copy of this tool reads `package.tsv` there. |
| [level_folders.py](level_folders.py) | Checks that the folders `ML1`, `ML3`, `ML4`, `ML7` and `ML9` have what they should have. With `--write`, it makes them again after a change, and renews the patches that a change in `ML4/src/` concerns. `--take` takes over a change that only one version shall have. [levels/](levels/files.tsv) holds the list of the files that it copies, and the README, `build.cmd` and `make.py` of these folders. |
| [check_tables.py](check_tables.py) | Compares the [address tables](../docs/README.md#address-tables) with the original and all builds, and checks that the lines of the source that they name still have the same text |
| [renew_patches.py](renew_patches.py) | Used by `level_folders.py`: takes a change of the source over into the patches in `research/` and `patches/` |
| [repo.py](repo.py) | Shared by the other tools: paths, new output folders, SHA-256 |

## build/

| Tool | Purpose |
|---|---|
| [build.py](build/build.py) | Builds the regular product, see [building](../docs/build.md) |
| [final_image.py](build/final_image.py) | The last steps of the build: icon, checksum, checks. Alone, it compares two products and counts the build fields separately from all other bytes. |
| [release_bytes.py](build/release_bytes.py) | Completes a build that reaches ML7 with the [release bytes of the original](../docs/builds.md#the-bytes-of-the-original), which gives ML9 |
| [compare_sources.py](build/compare_sources.py) | Shows that `ML4/src/` and the project's working copy of the same round, which `sources/` keeps, differ only in comments, and can unpack this copy. Also checks that the tables in `sources/` and `patches/` describe the files in `ML4/src/`, and that the trials of the round start from them |
| [extract_resources.py](build/extract_resources.py) | Takes the five resource files of the source out of the original program |
| [products.tsv](build/products.tsv) | For each of our products below ML9, the size, the SHA-256, the places of the build fields, and a SHA-256 without these fields. A build is compared with it if the archived product is missing. |
| [units.tsv](build/units.tsv) | The 176 source files in link order |

## verify/

Start with these. [Verification](../docs/verification.md) explains their results.

| Tool | Purpose |
|---|---|
| [verify.py](verify/verify.py) | The main comparison for ML3 and ML4. It runs most of the tools below. Alone, it does not check where the functions without an address comment lead. |
| [check_levels.py](verify/check_levels.py) | Direct checks from ML4 to ML9 that need only two files. They do not compare each function and all data, so they do not replace `check_build.py`. |
| [pair_all.py](verify/pair_all.py) | Pairs all 11,496 functions of the archived build and repeats its table of pairs. With `--build`, it pairs the functions of your own build. All calls, jumps and addresses of code must lead to the paired functions. If the rules do not fit that build, it reports the first pass only and says why. |
| [compare_builds.py](verify/compare_builds.py) | Compares all functions and data of your build with the archived regular build, or with one of your own (`--against`). Use it when functions differ and `pair_all.py` stops after its first pass, as with the [ML1 build](../research/r464-ml1/README.md). |
| [static_refs.py](verify/static_refs.py) | Checks 18,253 references from code to data |
| [original_db.py](verify/original_db.py) | Prepares the databases about the original |

`verify.py` uses the first group of these. The second group is for a closer look at a difference. Each file starts with a description of its method and its arguments.

| Tool | Purpose |
|---|---|
| [fcmp.py](verify/fcmp.py) | Compares the functions that have an address comment. `list` finds functions by result, `show` prints one function, and `show --raw` also prints the bytes that hold addresses. `showpair` prints any pair of functions, also one without an address comment. |
| [fpair.py](verify/fpair.py) | Pairs functions without address comments |
| [litcmp.py](verify/litcmp.py) | Compares the strings, constants and tables that paired functions use |
| [dyninit_cmp.py](verify/dyninit_cmp.py) | Compares the static initializers |
| [datashift.py](verify/datashift.py), [datacmp.py](verify/datacmp.py) | Find where the data sections drift apart, and compare the initialized data |
| [ehcmp.py](verify/ehcmp.py), [ehtotal.py](verify/ehtotal.py), [ehorder.py](verify/ehorder.py) | Compare the exception-handling tables of paired functions, of the whole image, and their order |

| Tool | Purpose |
|---|---|
| [ehseg.py](verify/ehseg.py), [ehgaps.py](verify/ehgaps.py), [ehalign.py](verify/ehalign.py), [ehtext.py](verify/ehtext.py) | Locate differences in the area of the exception-handling tables and code |

These modules are used by the other tools: [pe.py](verify/pe.py) reads executables, [bindb.py](verify/bindb.py), [funcs.py](verify/funcs.py), [srcdb.py](verify/srcdb.py) and [funcmap.py](verify/funcmap.py) make the databases, [syms.py](verify/syms.py) names symbols, and [fpair_starts.py](verify/fpair_starts.py) finds the starts of functions. [fcmp_implicit.tsv](verify/fcmp_implicit.tsv) lists functions that the compiler generates.

## ml5/

[ML5 research](../docs/ml5.md) explains these tools. For the last eight rows, see also [Replaying identical COMDAT folding](../docs/folding.md).

| Tool | Purpose |
|---|---|
| [measure.py](ml5/measure.py) | Measures addresses and order, also for your own build with `--build`. |
| [check_link.py](ml5/check_link.py) | Checks whether the files of a link fit together, then compares it with the original and with the archived build, 19 figures |
| [map_order.py](ml5/map_order.py) | One of these checks: do the map and the log fit together? |
| [link_log.py](ml5/link_log.py) | Reads the detailed log of a link: loaded library members, dropped functions, merged functions. Compares two links. |
| [load_order.py](ml5/load_order.py) | Compares the load order of library members with the original. `--owners` finds members that another object must have brought in. `--scan` tests a change with 64 short links, `--show` evaluates an older scan again. |
| [inline_owner.py](ml5/inline_owner.py) | Compares which object holds each inline function. This finds references of the original that left no machine code. |
| [type_order.py](ml5/type_order.py) | Compares the order of the type data of classes. This can show classes of the original that left no code. |
| [name_numbers.py](ml5/name_numbers.py) | Computes the numbers that the linker gives to names, and from them the load order of the framework library. Shows which shift would give the original's order, and what an assumption about the original would change. |
| [name_order.py](ml5/name_order.py) | Computes from the spelling of a name at which place it stands in the table of an object. Tests the rule with all objects that have no precompiled header. |
| [name_gaps.py](ml5/name_gaps.py) | Computes how many numbers must differ at least inside an object to give the original's order, and in which places. [name_cases.py](ml5/name_cases.py) does the search. |
| [name_forms.py](ml5/name_forms.py) | Predicts from the numbers of the names which functions the compiler will write in another form. Works before the link. The rules are in `data/r464/ml5/forms.tsv`. |
| [name_table.py](ml5/name_table.py) | Reads the tables of names in objects compiled with `/GL` and in their archive, `names/tables.zip` in the folder `ml5_data` of the settings |
| [import_order.py](ml5/import_order.py), [string_order.py](ml5/string_order.py) | Compare the order of the imports and of the texts |
| [string_users.py](ml5/string_users.py) | Shows which functions and variables use a text, also those that the linker dropped, and tests the rule that gives a text its place |
| [constant_data.py](ml5/constant_data.py) | Finds the place of all data in the original and makes the original's data from them: texts, constants, function tables, exception tables and variables. Also checks where the addresses in the code lead. Lists what would have to move. |
| [table_places.py](ml5/table_places.py) | Computes from the load order where the constant tables stand, and compares this with a build and with the original |
| [fold_capture.py](ml5/fold_capture.py) | Links copies of the objects of a finished build again and records the linker's list of functions while it merges identical ones |
| [fold_check.py](ml5/fold_check.py) | Computes the merging of such a recording again and compares it with every recorded list and with the link log |
| [fold_export.py](ml5/fold_export.py) | Turns such a recording into two tables without code or paths |
| [fold_replay.py](ml5/fold_replay.py) | Computes from these tables which functions the linker keeps, also after a change of the list |
| [trial_copy.py](ml5/trial_copy.py) | Copies the repository to a new folder outside of it and applies the patch of a trial there. [bases.tsv](../research/bases.tsv) names the base of every trial and the checks that the tool prints as the next steps. With `--source r464`, it makes a plain copy for changes of your own. A trial can also start from an earlier regular build, if its source and settings are in the folder. There is none at present. |
| [fold_fill.py](ml5/fold_fill.py) | Writes small unused functions into the sources of such a copy, or takes them out |
| [fold_plan.py](ml5/fold_plan.py) | Prepares the search for their places from a pilot build: the possible places, the sort keys and the wanted members |
| [fold_search.py](ml5/fold_search.py), [fold_search.cpp](ml5/fold_search.cpp) | Searches the places, until the linker would keep a wanted member of every group. The script compiles the C++ program with the compiler in `toolchain/`. |

[sequence.py](ml5/sequence.py) and [pe32.py](ml5/pe32.py), which reads executables, are shared by these tools.
