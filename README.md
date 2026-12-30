# 3 AI ML Progress

English | [简体中文](README.zh-CN.md)

This repository reports progress on a matching decompilation of Plants vs. Zombies (PvZ) 1.0.0.1051. The goal is to reconstruct source code that reproduces the original executable byte for byte when compiled with the original toolchain. We use a scale called Matching Level (ML) to describe how closely each build matches the original.

This repository holds what others need to repeat and continue the work: the source code, the build and comparison tools, the measured data, the expected results and guides in English and Chinese. **Each of the folders `ML1`, `ML3`, `ML4`, `ML7` and `ML9` has one version of the program and everything that its build needs,** so you can also take only one of them. The original game, [our builds](docs/builds.md), the compiler and the third-party SDKs are here as well. A Git clone has all of this. If your folder lacks something, see [missing files](docs/prerequisites.md). Unless a guide says otherwise, it assumes the complete folder.

## Start here

**To make one version,** open its folder, for example `ML4`, and double-click `build.cmd`. This needs 64-bit Windows and a Microsoft runtime that many computers already have, but no Python and no Visual Studio. After one to three minutes, your program is in `work\product` there. The README in that folder says more, and [the builds](docs/builds.md) compares the versions.

**To check the published results,** run these commands in the root of the repository. They need Python 3.10 or later. The [environment guide](docs/environment.md) has the details.

```powershell
python -I -B -X utf8 tools/check_all.py
```

This repeats every check in about three minutes. Nothing is compiled and the game does not start. All eighteen steps must say `ok`. If some do not, see whether [files are missing](docs/prerequisites.md).

```powershell
python -I -B -X utf8 tools/build/build.py
python -I -B -X utf8 tools/check_build.py work/build
```

This builds the regular product from `ML4/src/` with the tools of the whole repository, and compares it with the original. If the build prints another folder than `work/build`, use that one in the second command. We tried it with a copy of this folder, see the [status of the build guide](docs/build.md#status-of-this-guide).

| You want to | Read |
|---|---|
| Make one version of the program | The README in its folder: [ML1](ML1/README.md), [ML3](ML3/README.md), [ML4](ML4/README.md), [ML7](ML7/README.md) or [ML9](ML9/README.md) |
| Set up a computer or solve a problem with the tools | [Environment](docs/environment.md) |
| Compare the builds, and see what is invented in them | [The builds](docs/builds.md) |
| Change the source, or check a build of your own | [Building](docs/build.md) |
| Know what the ML1 build and the ML3 build leave out | [The ML1 build](research/r464-ml1/README.md) and [the ML3 build](research/r464-ml3/README.md) |
| Know what the ML7 build adds for the original's order | [The ML7 build](research/r464-ml7/README.md) |
| See what is invented, and what speaks for it | [The invented items](docs/builds.md#what-is-invented-in-the-regular-build) and [a public port of the game](research/port/README.md) |
| Check the reported levels | [Verification](docs/verification.md) |
| Continue the research towards ML5 | [ML5 research](docs/ml5.md) and [what has been tried](docs/ml5-attempts.md) |
| Understand the source and its comments | [Source tree](docs/source.md) |
| Find a function, variable, type or enumeration by its address or name | [Address tables](docs/README.md#address-tables) |
| Work here as an AI agent | [AGENTS.md](AGENTS.md) |

## AI agents used in this project

Arrows show the order of use in this project.

- GPT 6 Astra → 6.2 Astra → 6.3 Astra
- GPT 6.1 Sol → 6.2 Sol
- Claude Fable 5.2 → Mythos 5.2
- Claude Opus 5.5 → Opus 5.6
- Gemini 4 Argon → 4 Neon
- Gemini 4 Hydrogen → 4 Helium

## Current status

**The five present builds reach ML1, ML3, ML4, ML7 and ML9.** The level only says how closely a file matches the original. The table also shows what is invented in the source, and which bytes come from the original. Among our trials, each of the first four needs the least invented content for its level, by [our way of counting](docs/builds.md):

| File | Level | Invented content | How it is made |
|---|---|---|---|
| `ML1/product/PlantsVsZombies.exe` | **ML1** | 1 of the 10 items: the icon file, which only the build uses | Built from a [copy of the source without the rest](research/r464-ml1/README.md) |
| `ML3/product/PlantsVsZombies.exe` | **ML3** | 8 of the 10 items | Built from a [copy of the source without the other two](research/r464-ml3/README.md) |
| `ML4/product/PlantsVsZombies.exe` | **ML4** | [10 items](docs/builds.md#what-is-invented-in-the-regular-build) | The regular build, made from `ML4/src/` in [round 464](docs/README.md#terms) of our work |
| `ML7/product/PlantsVsZombies.exe` | **ML7** | 7 of the 10 items, much [other text of our own](research/r464-ml7/README.md#what-is-ours), 50 variables that only take numbers, and 928 small functions in 63 files | Built from a copy of the source with [these additions](research/r464-ml7/README.md) |
| `ML9/product/PlantsVsZombies.exe` | **ML9** | The same as for ML7 | The ML7 file, in which [5,463 bytes of the original](docs/builds.md#the-bytes-of-the-original) replace the build fields and add the signature |

[The builds](docs/builds.md) lists the invented items and says what was checked for each file.

**The research continues with the regular build at ML4.** Under the project's rules for pairing functions and normalizing addresses, its machine code matches, as does the position-independent content of the executable. Its entry point is still 319 bytes lower than in the original. The next step is ML5, if possible with real content instead of invented content. [The ML7 build](research/r464-ml7/README.md) shows how near the sources can come: even without its small functions, 5,958 of the 6,231 functions that we can compare stand in the original's order there. Each of the other 273 stands for a group of identical functions. But part of its text is ours. The [full progress report](ML-Progress.md) gives the evidence and limits for each level.

## The ten Matching Levels

Each level includes all earlier requirements. The last column names the builds that meet it, within the scope of the project's checks.

| Level | Name | What does this level check? | Met by |
|---|---|---|---|
| ML0 | Gameplay Parity | Does normal play feel the same? | All five. For the first four, this is inferred. |
| ML1 | Semantic Equivalence | Do individual functions behave the same way, and do the relevant data match, for the specified inputs and states? | All five, within that scope |
| ML2 | Effective Match | Are the only machine code differences those explicitly allowed for register allocation and addresses? | ML3, ML4, ML7 and ML9 build |
| ML3 | Machine Code Match | Once we check what the addresses point to and normalize them, does each function match byte for byte? | ML3, ML4, ML7 and ML9 build |
| ML4 | PE Content Match | Does the position-independent content of the Windows executable (PE) also match, including data, imports, resources and the counts in the [Rich header](docs/README.md#terms)? | ML4, ML7 and ML9 build |
| ML5 | Address Match | Do the addresses of functions, variables and references all match the original? | ML7 and ML9 build |
| ML6 | Section Layout Match | Do section order, starting addresses, virtual sizes, sizes on disk and file offsets also match? | ML7 and ML9 build |
| ML7 | Normalized Binary Match | Does every byte, including padding, match outside the specified build and signature locations? | ML7 and ML9 build |
| ML8 | Unsigned Binary Match | Does every byte match when we exclude only the specified signature-related locations? | ML9 build |
| ML9 | Bit-Identical | Are the files the same length and identical down to the last byte? | ML9 build |

The first four files start and show the main menu. Playtest records extend through round 422, and we found none for any of these files. The ML9 file has the same bytes as the original. ML1 assumes valid time zone data, among other conditions. ML3 uses the project's matching rules. A separate static review still has 2,376 unresolved references.

## What changes from one level to the next?

- **ML0 → ML1** Seeing the same screen after loading a save tells us about that playtest. To check the function's behavior within the specified scope, we also need to compare what it returns and what it writes to memory.
- **ML1 → ML2** Adding a 32-bit unsigned number to itself and shifting it left one bit give the same low 32 bits. If only that result matters, the behavior can match. But if one build uses an add instruction and the other a shift, the pair fails ML2.
- **ML2 → ML3** ML2 can accept a temporary value in a different register if that change is allowed and preserves behavior. If it changes the instruction bytes, the pair fails ML3.
- **ML3 → ML4** Even if every function matches, a single changed byte in the program icon would fail the resource check at ML4.
- **ML4 → ML5** A matching function can sit at a different address. The entry point's relative virtual address (RVA) is `0x21EAB3` in the regular build and `0x21EBF2` in the original. That difference alone rules out ML5.
- **ML5 → ML6** Even if all function, variable and reference addresses matched, a section could still end at a different point. For example, `.rdata` takes up the same space on disk in both files, but its virtual size is 16 bytes smaller in the regular build.
- **ML6 → ML7** Two sections can start and end at the same offsets but contain different padding. One changed padding byte between two functions would fail ML7.
- **ML7 → ML8** Every build gets a new timestamp, which stands in two places, a new debug GUID and a checksum that fits the file. A file that differs only in these fields would pass ML7 and fail ML8. Both timestamps and the GUID must match the original at ML8.
- **ML8 → ML9** A file that differs only in the certificate at its end and in the checksum that belongs to it would pass ML8. At ML9 those bytes must match too.

At fixed offsets in the original file, ML7 excludes only 24 build-related bytes and 5,439 signature-related bytes. ML8 excludes only the latter, which include the certificate and specified bytes of the certificate directory and checksum. Signature validity is outside the scope of this byte comparison.

## What is in this folder

A build of one version uses only the folder of this version. Everything else serves the comparison with the original and the research.

| Path | Contents |
|---|---|
| `ML1/`, `ML3/`, `ML4/`, `ML7/`, `ML9/` | One version each: `build.cmd`, the source, the compiler, a small Python, the tools of the build, the finished program with the files that it needs to run, and two tables of its addresses |
| `ML4/src/` | The [source code](docs/source.md) of the regular build, 851 files. A change for all versions belongs here: [a tool](tools/README.md#general) makes the sources of the other four folders from it. |
| `original/` | The original game, English release 1.0.0.1051 |
| `sources/` | The source files of round 464 with the project's working notes in the comments. The five level folders build without them. Only the check of the source and a build from these files need them. |
| [`patches/`](patches/README.md) | Our changes to the upstream project, one patch for each file |
| `toolchain/` | The whole compiler with its SDK, the disassembler, the runtimes, and the small Python that the five folders get |
| [`tools/`](tools/README.md) | Programs for building, verification and ML5 research |
| `data/` | Measured inputs of the tools, such as function pairs and the numbers of names, and the linker's output |
| [`expected/`](expected/README.md) | The results to expect |
| `research/` | Short records of the main measurements, the changes for the [ML1](research/r464-ml1/README.md), [ML3](research/r464-ml3/README.md) and [ML7 build](research/r464-ml7/README.md), and a comparison with [a public port of the game](research/port/README.md) |
| [`docs/`](docs/README.md) | Guides, and the [address tables](docs/README.md#address-tables) of the original |
| `licenses/` | License texts |
| `work/` | Created by the tools. You can delete it. |

| File | Contents |
|---|---|
| [ML-Progress.md](ML-Progress.md) | Matching Level progress report, data as of 28 December 2026 |
| [SOURCES.md](SOURCES.md) | Starting point of the research, attribution and licensing |
| [AGENTS.md](AGENTS.md) | Short instructions for AI agents |
| [MANIFEST.tsv](MANIFEST.tsv) | Every file with its size, SHA-256 and group, and whether Git may track it |

All guides are available in English and Simplified Chinese, except `AGENTS.md`, which is in English.

## What the checks can show

The tools compare files, so you can repeat the results for ML3 to ML9 yourself. ML0 needs playtests, and ML1 rests on stated assumptions. Some results for ML3 use judgments that we recorded, and 2,376 references remain open. The [verification guide](docs/verification.md) says what the tools confirm and what needs your own judgment.

## What Git leaves out

- The folders for the output of the tools, above all `work/`
- What Windows, editors and Python write for themselves

The rules are in [.gitignore](.gitignore). A clone has every file that `MANIFEST.tsv` lists, also the parts of other authors, such as the game, the compiler, Python and the third-party libraries. [SOURCES.md](SOURCES.md) gives the origin and the terms of each part. Check them yourself before you pass any of these parts on. This project's own work has no license yet.
