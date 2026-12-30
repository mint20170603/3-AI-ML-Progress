# Instructions for AI agents

You are in a self-contained research folder. The project reconstructs the source code of the game program Plants vs. Zombies (PvZ) 1.0.0.1051, English release. The goal is source code that the original toolchain compiles to the same bytes as the original.

**State:** [five builds](docs/builds.md) reach ML1, ML3, ML4, ML7 and ML9. Each has a folder with this name, which holds its source and everything that its build needs. The research continues with the regular build of round 464, which is at ML4 and has its source in `ML4/src/`. ML5, equal addresses, is its next step. Read [README.md](README.md) for the levels and [docs/README.md](docs/README.md) for the guides and the terms.

## First steps

Run everything from the root of the folder, with Python 3.10 or later on Windows. A path that you give to a tool, such as `work/NAME`, counts from the current folder.

```powershell
python -I -B -X utf8 tools/check_all.py
```

All eighteen steps must say `ok`. They repeat the archived results and compile nothing. The tool continues after a failed step, so read the whole list. Solve a failure first, because later comparisons depend on the same inputs.

A Git clone has all files. If some are missing, read [docs/prerequisites.md](docs/prerequisites.md) first.

| Task | Command | Guide |
|---|---|---|
| Make the product of one level and compare it with the archived one | `python -I -B -X utf8 ML4/tools/make.py`, or the same tool in `ML1`, `ML3`, `ML7` or `ML9`. `build.cmd` starts it as well, but without an option it waits for a key at the end. | [ML4](ML4/README.md) |
| Build the regular product for the checks below | `python -I -B -X utf8 tools/build/build.py --name NAME` | [build](docs/build.md) |
| Check a build, ML3 and ML4 | `python -I -B -X utf8 tools/check_build.py work/NAME` | [build](docs/build.md#check-your-build) |
| List all functions and data that differ from the regular build, after `check_build.py` | `python -I -B -X utf8 tools/verify/compare_builds.py work/pair-build` | [build](docs/build.md#working-on-the-source) |
| List only the differing functions that have an address comment in the source | `python -I -B -X utf8 tools/verify/fcmp.py list --dir work/verify --st DO` | [build](docs/build.md#working-on-the-source) |
| Look at one function with an address comment | `python -I -B -X utf8 tools/verify/fcmp.py show --dir work/verify NAME_OR_ADDRESS_IN_THE_ORIGINAL` | [build](docs/build.md#working-on-the-source) |
| Look at any other function | `python -I -B -X utf8 tools/verify/fcmp.py showpair --dir work/verify ADDRESS_IN_THE_ORIGINAL NAME_OR_ADDRESS_IN_THE_BUILD` | [build](docs/build.md#working-on-the-source) |
| Pair all functions of a build | `python -I -B -X utf8 tools/verify/pair_all.py --build work/NAME` | [verification](docs/verification.md) |
| Measure the distance of a build to ML5 | `python -I -B -X utf8 tools/ml5/measure.py --build work/NAME --pairs work/pair-build` | [ml5](docs/ml5.md) |
| See what the linker did | `python -I -B -X utf8 tools/ml5/check_link.py work/NAME`, after a build with `--link-log` | [ml5](docs/ml5.md#look-into-the-link) |
| Complete an ML7 build with the original's release bytes. The result is `work/release-bytes/completed.exe`. | `python -I -B -X utf8 tools/build/release_bytes.py work/NAME/final/PlantsVsZombies.exe --write` | [builds](docs/builds.md#the-bytes-of-the-original) |
| Make a copy to check the ML7 build | `python -I -B -X utf8 tools/ml5/trial_copy.py research/r464-ml7 NEW_FOLDER` | [r464-ml7](research/r464-ml7/README.md) |
| Make a copy to check the ML1 or the ML3 build | The same with `research/r464-ml1` or `research/r464-ml3` | [r464-ml1](research/r464-ml1/README.md), [r464-ml3](research/r464-ml3/README.md) |
| Make a plain copy for changes of your own | The same with `--source r464` | [ml5-attempts](docs/ml5-attempts.md#where-to-start) |

NEW_FOLDER must be outside of this folder and must not exist yet.

`check_build.py` runs `verify.py`, `pair_all.py` and `constant_data.py`. Its exit code is 0 after ML3 and ML4, 3 after ML3 without ML4, and 1 otherwise. Do not report ML3 or ML4 for a build from `verify.py` alone: it does not check where the functions without an address comment lead.

The settings in `tools/config.json` name the tables of the regular build. To use other files, set the environment variable `REPO_CONFIG` to the full path of another settings file, and clear the variable afterwards. See [environment](docs/environment.md#settings).

Use the output folder that each tool prints. A second run makes a new folder, such as `work/verify-2`. Several checks can run at the same time.

A build whose code or data differ from the archived product ends with `FAIL` and exit code 1, although it is complete. Go on with `check_build.py` then. Without the archived product, `build.py` compares with its record in `tools/build/products.tsv`, and the exit codes are the same. A build that stopped before its end has no `outputs.tsv`. It cannot be continued, so start a new one.

## Where to find things

- `work/original-db/funcmap.txt` lists all functions of the original: start, size, how they are referenced and their name in the source. `work/original-db/original.dis` is the disassembly. The first check makes both, and so does `tools/verify/original_db.py`.
- `data/r464/fpair_extended.tsv` assigns every function of the archived regular build to its address in the original. It has 11,496 rows. 5,265 of them are fragments of exception handling. The figures for ML5 use the other 6,231.
- `docs/address-tables/README.md` leads to the [address tables](docs/README.md#address-tables): the functions, global data, classes, enumerations and pointer paths of the original. Those in ML1, ML3 and ML4 have other addresses, and `docs/` of these three folders lists them. ML7 and ML9 have the same ones, and their `docs/` only has copies. The descriptions are Chinese, but names and addresses are easy to search, and `data/columns.tsv` there explains the columns in English. Search the pages and do not read them whole: `functions.md` has 1.9 MB. `memory-pointers-tree.txt` draws the objects as trees, with the whole offset in front of every member. The files in `data/` have the same contents with tabs between the columns.
- [docs/ml5-attempts.md](docs/ml5-attempts.md) lists what was tried for ML5, with the results. Read it before you test an idea.
- The source of the regular build is in `ML4/src/`. Search only there: the other four level folders have copies of it with some changes. Patches, tables and the pages in `research/` begin the paths of source files with `src/`, whichever folder has them. A few tables leave `src/` out, such as `tools/build/units.tsv`, `patches/files.tsv` and `functions.tsv`.
- `//0x46A780` in the line above a function in the source, or behind its head, is its address in the original. [docs/source.md](docs/source.md) explains the other terms in the comments.
- `work/original-db/original.dis` and the tables use virtual addresses. The image base is `0x400000`.

## Rules for results

1. **Keep the builds apart.** Always say which one a result belongs to, which round it comes from, and what is invented in it. The ML7 build has far more invented content than the regular build (ML4), and the ML9 file takes bytes from the original. Neither counts as progress of the regular build.
2. **Levels are cumulative.** A build that passes one check of ML6 but fails ML5 is not at ML6.
3. **Open is not equal, and not different.** Report open cases as open.
4. **Report what a tool printed.** A step that you skipped, or that stopped with an error, has not passed.
5. **Measure before you conclude.** Predict the effect of a change, build it, then compare all figures, not only the function that you changed. The code is generated while linking, so a change in one file can alter others.

## Rules for changes

1. Change the source in `ML4/src/`, and keep all checks of ML3 and ML4 `ok`. The other four sources, and nearly all other files of the five level folders, are copies that `tools/level_folders.py` makes. **Do not edit a copy**, unless only that version shall have the change. [Working on the source](docs/build.md#working-on-the-source) says how to renew them, how to take over a change of one version, and how to go back.
2. Keep line numbers, line endings, encodings and blank lines. The blank lines keep the code on the lines that the beta's debug information records.
3. Say in a comment what the evidence is, and mark a guess as a guess.
4. Do not edit `data/`, `expected/`, `research/` or the `outputs.tsv` of a build to make a check pass. They hold measurements of fixed inputs. Only `level_folders.py --write` changes the patches and tables in `research/`, after a change of the source.
5. Write temporary files to `work/` only. Only a copy made with `trial_copy.py` needs a folder outside.
6. After a deliberate change of the files, look through all changes first. Then run `python -I -B -X utf8 tools/level_folders.py --write` and `python -I -B -X utf8 tools/manifest.py --write`. If the first one stops, correct what it names. Use its option `--nearest` only after you have looked at the places that it lists, and say so in your report. It names the patches, tables and copies that it has written. The last one records all files as they are, including mistakes, and names those that the first one has not recorded yet.

## Limits

- No tool here starts the game. The tools read executables as data. They start the programs in `toolchain/`, Git (`manifest.py --write` and `level_folders.py --write`) and the search program that `fold_search.py` compiles. Do not start an executable of the game, in whatever folder it is, unless the user asks for it. The game shares its saves and settings with an installed copy.
- Do not commit, push or publish unless the user asks for it. [SOURCES.md](SOURCES.md) lists the parts of other authors with their terms.
