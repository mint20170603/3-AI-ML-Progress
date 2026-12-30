# Guides

English | [简体中文](README.zh-CN.md)

| Guide | Questions it answers |
|---|---|
| [environment.md](environment.md) | What do I need? How do I check my setup? What is in `toolchain/`? |
| [verification.md](verification.md) | How is each level checked, and which results should I see? |
| [builds.md](builds.md) | Which builds are there? Which levels do they meet, and what is invented in them? |
| The README in each of the folders [ML1](../ML1/README.md), [ML3](../ML3/README.md), [ML4](../ML4/README.md), [ML7](../ML7/README.md) and [ML9](../ML9/README.md) | How do I make this version, and nothing else? |
| [build.md](build.md) | How does the build work, and how do I check mine? Which compiler options were used? How do I change the source? |
| [source.md](source.md) | What do the comments in the source mean? Which version of the source is this? |
| [ml5.md](ml5.md) | What is known about the remaining address differences? How do I test an idea? |
| [ml5-attempts.md](ml5-attempts.md) | What has been tried for ML5? Where should I start? |
| [folding.md](folding.md) | How does the linker choose between identical functions, and how can one decide this choice? |
| [prerequisites.md](prerequisites.md) | Is a file missing, and where do I get it? |
| [Address tables](#address-tables) | Which function, variable, type or enumeration is this, and where is it in the original and in each build? |

**New here?** Read the [overview](../README.md), check your [environment](environment.md) and run `tools/check_all.py`. Then follow the guide for your task.

See also the [patches](../patches/README.md), the [tools](../tools/README.md), the [expected results](../expected/README.md) and the [progress report](../ML-Progress.md).

## Address tables

`docs/address-tables/` lists the functions, global data, classes and enumerations of the original, and the paths from the base address to the objects. Start with [the README there](address-tables/README.md). The function table and the memory table there have the addresses of the original, which are also those of ML7 and ML9, and `data/` has the same contents for programs. The addresses in ML4, ML3 and ML1 are in `docs/` of these three folders. The tables are in Chinese, but names, types and addresses are the same in every language, and [data/README.md](address-tables/data/README.md) explains the columns in English.

[The sources](../SOURCES.md#sources-of-the-address-tables) say where the contents come from, and [check_tables.py](../tools/check_tables.py) checks them.

## Terms

| Term | Meaning |
|---|---|
| original | `original/popcapgame1.exe`, the program of the English release 1.0.0.1051 |
| complete folder | This repository with all files that `MANIFEST.tsv` lists, as in a Git clone |
| level folder | One of the folders `ML1`, `ML3`, `ML4`, `ML7` and `ML9`. It has one version of the program and everything that its build needs, so it also works without the rest of the repository. |
| `src/` | The folder of a source. In a level folder it has the source of that version, and `ML4/src/` is the one of the regular build. [Patches](../patches/README.md), tables and the pages in `research/` begin the paths of source files with `src/`, whichever folder has them. A few tables leave `src/` out, for example `units.tsv` and `functions.tsv`. |
| regular build, regular product | An executable that the compiler and linker make from the source code in `ML4/src/`. The archived one of round 464 reaches ML4. Where a page describes earlier work, it names the round, for example the regular build of round 423. |
| archived build | The regular build whose files and measurements this folder keeps. The tools compare every other build with it. The key `baseline` in [the settings](../tools/config.json) names it, `r464` at present. |
| baseline image | The first of the two links of a build. It keeps its relocation table, which tells the comparison tools which bytes are addresses. |
| plain build, ML1 build | The build from a copy of the sources without most of the [invented content](builds.md). It is in `ML1/product/`. In the tables, `plain-build` also marks the ML3 build. |
| ML3 build | The build from a copy of the sources with [a little less invented content](../research/r464-ml3/README.md) than the regular one. It is in `ML3/product/`. |
| trial build, ML7 build | The build from a copy of the sources with [more invented content](builds.md#what-the-ml7-build-adds). It is in `ML7/product/`. |
| trial of round 461 | A build at ML4 that has [the libraries in the original's order](../research/r464-ml7/README.md#what-the-patch-changes). With 1,856 small functions, it reached ML7. The present ML7 build comes from this trial, with less invented content. |
| completed file | The ML7 build with [5,463 bytes of the original](builds.md#the-bytes-of-the-original). It is the ML9 file. |
| relaid file | The regular product of round 423 with its code and data moved to the positions that they have in the original. It had the same bytes as the completed file. It is not in this folder any more. |
| ML | Matching Level, the scale from ML0 to ML9 in the [overview](../README.md) |
| round 464, round 423 | The project counts its work in rounds. Round 464 looked for the least invented content for each level, and it made the present regular build. Round 423 made the one that was the baseline before. |
| rounds 457, 458, 461 | Rounds between these two. Round 457 made the first ML7 build, round 458 the first ML1 build, and round 461 the trial above. All these builds start from the code of round 423. |
| folder of round 423 | An earlier state of this folder. It has the builds, sources, measurements and guides of rounds 423 to 461 and the tools for the relaid file. The project keeps it as a record, and it is not a part of this folder. Some pages name what it contains. No check and no build here needs it. Its `MANIFEST.tsv` has the SHA-256 `0d795876268fde1c35a212187c0278c0ced4776569bb5d7f587c561b6c91d540`. |
| specification 517, 518 | Numbered records of source changes before round 464. 517 is the source of the build of round 423. 518 only adds comment lines. |
| pass 426, pass 439 | Two stages in which each function of a build is assigned to its address in the original. The numbers are the rounds that made the first tables of this kind. Pass 426 decides most functions, and pass 439 the rest. `data/r464/fpair_extended.tsv` has the results of both for the archived build. |
| annotated function | A function whose address in the original stands in a comment, such as `//0x46A780`, in the line above it or behind its head |
| RVA | Relative virtual address: an address minus the image base `0x400000` |
| Rich header | A record that the linker writes in front of the PE header. It counts the object files, separately for each tool that made them, and the imports. |
| LTCG | Link-time code generation. The linker creates the machine code for all files at once. |
| ICF | Identical COMDAT folding. The linker keeps one copy of functions with the same code. Which copy it keeps affects addresses. |
| hesitation trace | A debugging aid in `Sexy.TodLib/TodDebug.cpp`. Judging by its names, it noted times to find out where the game hesitates. In the original, its functions are empty. |
| beta | Version 0.9.9.1029. Its debug information gave names, types and line numbers. The beta is not in this folder. |
