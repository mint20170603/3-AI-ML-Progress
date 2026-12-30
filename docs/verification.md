# Verifying the archived build

English | [简体中文](verification.zh-CN.md)

**The regular build reaches ML4 under the project rules.** This is the build of [round 464](README.md#terms). Its entry point is 319 bytes below the original, which rules out ML5. See the [level definitions](../README.md) and the [scope of the evidence](../ML-Progress.md). [The builds](builds.md) shows the levels of the other builds.

## Run the checks

Use Windows and Python 3.10 or later at the root of the complete local repository. See [environment setup](environment.md). If files are missing, see [where they come from](prerequisites.md) first. Check the files in [samples.tsv](../expected/samples.tsv) by size and full SHA-256. Paths come from [config.json](../tools/config.json).

```powershell
python -I -B -X utf8 tools/check_all.py
```

[check_all.py](../tools/check_all.py) checks the file manifest, the build tools, the commands and the source, then runs the comparisons below. It starts the build tools to read their versions. It compiles nothing and treats the game files as data. Use `--list` to preview all eighteen steps. Allow about three minutes. Exit code 0 requires all eighteen steps to pass. Read the individual logs under the printed `work/check-all` folder. Each run gets a new folder, with a numeric suffix if needed. If a step fails because files are missing, see [where to get them](prerequisites.md).

For the main comparison alone, run the following command. It needs the supplied LLVM 15 disassembler and does not start a compiler or linker.

```powershell
python -I -B -X utf8 tools/verify/verify.py
```

Expect **14 of 14** checks for the archive and exit code 0. These include two checks against the published results. The **37 figures** should match [verification.tsv](../expected/verification.tsv). `work/verify*/results.tsv` also shows the expected differences at ML5 through ML9. `figures.tsv` contains the 37 values. A reproduced difference confirms the measurement. A missing input, a tool error or a skipped check leaves that question open. A cumulative level requires all preceding levels.

The first check compares two executables linked from the same object files. The **baseline** in `data/r464/` retains relocations that identify address operands. The **product** in `ML4/product/` is the regular executable used for the direct comparisons. Check the code, the data and the headers of the two images before using baseline results for the product. The comparison allows the debug timestamp and GUID in `.rdata` to change. In the headers, only fields for the relocation table, the icon, the time and the checksum may differ. The entry point must be the same. The header of the baseline image must also fit its own content, and the sizes of its sections must be the ones in the link map. If this check fails, the tool stops there, because the other checks would say nothing about the product.

## Function comparisons

[verify.py](../tools/verify/verify.py) uses [original_db.py](../tools/verify/original_db.py) to prepare `work/original-db/`. This includes the original disassembly, the function map and the source annotations. Use `python -I -B -X utf8 tools/verify/original_db.py --again` to rebuild this cache. Several checks can run at the same time. If one of them has to rebuild the cache, for example because the source has changed, it waits until the others have ended. If the source or a tool changes in the meantime, it stops, and you can run it again. [fcmp.py](../tools/verify/fcmp.py) only reads the cache. It stops if the cache is missing or damaged, or if another version of the tools has made it. The archive supplies a linker map and 156 assembly listings in `data/r464/cod.zip`. The linker wrote one for each object that it used: the 59 on the link line and 97 members of the framework library. Verification stops if one of them is missing, or if there is a listing without a source file in [units.tsv](../tools/build/units.tsv).

| ML3 check | Expected result |
|---|---|
| `fcmp.py`, annotated functions | 1,875 rows. 1,874 matches. `MessageWidget::MessageWidget` has zero length on both sides. No missing function, unconfirmed reference, other reference or mismatch in this set. |
| `fpair.py`, first pass | 11,496 rows. 7,196 matches, 0 differences, 4,300 unpaired here. The extended pairing below finds their partners. For round 423, a review also examined those 4,300 by use. |
| `litcmp.py` | The 7,196 pairs cover 4,562 strings, 3,337 constants and 104 tables. Zero differences. No comparison stopped at another instruction, and none is incomplete. |
| `dyninit_cmp.py` | 85 static initializers. 47 matches and 38 with unconfirmed references. Zero different or unpaired. |

Run the extended pairing separately. It normalizes address operands and uses code structure, calls, tables and the order of initialization calls.

```powershell
python -I -B -X utf8 tools/verify/pair_all.py
```

In `work/pair-all*/fpair_extended.tsv`, read `st` for the first pass and `st_439` for the extended rules. `ours` is the address in the build and `orig_439` the address in the original. The column `orig` has only `-` in the 4,300 rows that the first pass left open. `group` follows the object file that the linker map names. `CRT/libs` stands for the runtime and other libraries, but also for functions without an object file in the map, such as `SyncDataArray<Zombie>` of the game. `funclet` marks fragments of exception handling. `how` names the kind of evidence, which the top of [fpair.py](../tools/verify/fpair.py) explains. The columns that end in `_439` give the same values for the extended rules, named after the round that made them, and the columns from `length_rule` on record which rules decided. These rules give **11,496 matches, 0 differences and 0 unpaired**. Removing the order rule leaves multiple candidates for 53 rows. Cross-checking aliases still leaves 22 of these ambiguous. See `evidence/` for the startup loop, slot checks, swaps and length decisions. The tool compares the result with [the archived table](../data/r464/fpair_extended.tsv) after generating it. [archive.tsv](../expected/archive.tsv) has the SHA-256 of this table and of the other archived files.

## Static references

```powershell
python -I -B -X utf8 tools/verify/static_refs.py
```

[static_refs.py](../tools/verify/static_refs.py) examines 18,253 references from code to locations outside the code section. It derives the first row below from the original, baseline, linker map and disassembly. It then checks the recorded evidence in [data/references/](../data/references/) for 215 further decisions. It rechecks the paths, table slots and bytes in use. The evidence names only places in the original, so it holds for every baseline. The tool finds the partners in the build by following the pointers, and every region must have exactly the pointers that the table lists. The historical choice of boundaries and the manual judgments still matter.

| Cumulative stage | Supported | Disproved | Open |
|---|---:|---:|---:|
| `independent` | 15,662 | 0 | 2,591 |
| `typed` (+23) | 15,685 | 0 | 2,568 |
| `tables` (+106) | 15,791 | 0 | 2,462 |
| `bounded` (+85) | 15,876 | 0 | **2,377** |
| `conditional` (+1, P4) | 15,877 | 0 | **2,376** |

**P4 applies to one site, `0x60615E`.** On each side the accumulator must start at zero and the initial loop count must be a positive integer `D`. The divisor must stay equal to `D`. Only the decrement by one at each iteration's end may change the count. Output writes must overlap neither the divisor nor the count. The code alone does not rule out such overlap. Under these assumptions the absolute signed quotient is at most 65,534 and the index is in 0–127. All 128 initial entries at `0x65AF44` agree over 512 bytes. Use the `bounded` row if you cannot assume P4.

Compare `work/static-refs*/counts.tsv` with [static-counts-r464.tsv](../research/static-counts-r464.tsv). Inspect `references.tsv` in the output folder for each site. An open case means the available evidence does not settle it. These findings cover specific uses of fields. They cannot establish whole-object identity, runtime values or coverage of all paths.

## PE content

The remaining main checks cover these parts of ML4. Read the detailed logs before extending a result beyond its sample.

| Check | Regular build against the original |
|---|---|
| `datashift.py` and `datacmp.py` | 8,580 32-bit words in 10 regions. The 541 pointers to texts and 7,186 plain values have zero differences. The remaining 853 pointers were counted but excluded from this comparison. Pointers to code that do not start at a multiple of 4 would be followed as well, but these regions hold none. |
| `ehcmp.py` | All 884 pairs with exception tables agree, including 3,888 unwind functions and 98 catch handlers. The log also lists 147 distinct targets outside the earlier pairing. |
| `ehtotal.py` and `ehorder.py` | 1,089 records, 4,481 states, 109 try blocks and 78,976 bytes. All seven totals agree. `ehorder.txt` reports ordering separately. |
| PE prefix | All 248 bytes before the PE header agree, including the Rich header. |
| PE header | All 85 fields that do not depend on addresses, sizes or the time agree. The sizes, the places of the sections and the checksum fit the file, and the timestamp is the same as in the debug directory. If the two timestamps are not equal, or if the checksum does not fit, this check fails and the file is below ML4. The entry point counts at ML5. |
| Imports | All 276 entries across 10 DLLs match, with multiplicity. 259 are by name and 17 by ordinal. |
| Resources | All 18 resources agree by type, name, language and content. All 221,184 bytes of `.rsrc` also agree. |

## Addresses and sections

```powershell
python -I -B -X utf8 tools/verify/check_levels.py
python -I -B -X utf8 tools/ml5/measure.py
```

With no arguments, [check_levels.py](../tools/verify/check_levels.py) checks the identities of [all builds](builds.md) and 13 measurements per file against [metrics.tsv](../expected/metrics.tsv). Every key, value and denominator must agree for exit code 0. A discrepancy returns 1. It reads the PE prefix, the PE header, imports, resources, entry point, section table and file bytes. With an explicit path it reports measurements only. An exit code of zero for such a path means the tool could read the file. If the original is not the file in [samples.tsv](../expected/samples.tsv), the tool stops. A finished file alone is not enough to compare each function and all data, so the lines for ML4 to ML6 say nothing about them. A changed byte of code only shows in the lines for ML7 to ML9, and the line `First difference` gives its place. [Check a new build](#check-a-new-build) with its whole folder.

- **ML5.** The original entry point RVA is `0x21EBF2` and the regular build's is `0x21EAB3`. Both image bases are `0x400000`. An equal entry alone would leave all other addresses to check. [measure.py](../tools/ml5/measure.py) finds 428 of 6,231 paired function entries at equal addresses, excluding exception-handling fragments. Of 20,979 absolute references in code, 514 agree in both location and value. Relative calls are excluded. Comparing the import dictionaries from `pe.PE.imports()` by slot and target gives 101 of 276 slots with the same address and 175 with another one. [import_order.py](../tools/ml5/import_order.py) counts something else: 103 slots would have to move to give the original's order. See [ML5 research](ml5.md).
- **ML6.** Compare all ten fields per section in order. Both files contain `.text`, `.rdata`, `.data` and `.rsrc`. 39 of 40 fields agree. The regular build's `.rdata` has a `VirtualSize` smaller by 16 bytes.

## Byte comparisons

[exclusions.tsv](../expected/exclusions.tsv) gives fixed, zero-based file offsets in the original. Apply them to both files without moving the ranges to follow a field in the other file. Compare all remaining positions, including padding. Here are the counts in the common range.

| Level | Omitted positions within the common range | Compared | Different |
|---|---|---:|---:|
| ML7 | 7 signature bytes and 24 build bytes | 3,002,337 | 2,392,809 |
| ML8 | 7 signature bytes | 3,002,361 | 2,392,833 |
| ML9 | None | 3,002,368 | 2,392,839 |

The original has 5,432 more bytes. They hold the certificate and count separately at ML9. ML7 and ML8 exclude this tail, four certificate directory bytes and three checksum bytes, a total of 5,439 bytes across the original. ML7 also excludes the two timestamps and the 16-byte debug GUID. These are file comparisons. They do not validate the signature.

## Check a new build

After a [build](build.md), replace `work/build` with the folder printed by the build tool. Leave this folder as the build wrote it: do not change, add or remove files. If you built with other settings in `REPO_CONFIG`, use the same settings here.

```powershell
python -I -B -X utf8 tools/check_build.py work/build
python -I -B -X utf8 tools/verify/check_levels.py work/build/final/PlantsVsZombies.exe
```

The first command runs three tools and returns 0 only when none of them finds a difference. Exit code 3 means that the build passes only the checks of ML3: its four checks are `ok`, all functions are paired, and the data are the same, or they differ only in a few states without an action at the end of exception tables. [Building](build.md#check-your-build) shows what each of them checks. The first tool is `verify.py`. All of its 14 main checks must be `ok`. The first two compare the folder with the records of the build:

- `outputs.tsv` lists the files that the build made. The recorded files exclude .pdb and .idb. If a file is missing, changed or new, the tool stops before it compares anything.
- `sources.tsv` lists the files of the source. The tools find the functions through the source, and even a new comment can lead them to another function. So if a file that they read has changed since the build, the six checks that depend on it are `incomplete`. Restore the source, or build again. For other files, such as third-party C files, the tool only prints a note.

The tool also stops if the assembly listings name another source folder than the configured one.

| Result | Meaning |
|---|---|
| `ok` | Something was compared, and all of it agrees. |
| `differs` | A part does not agree, or there was nothing to compare. |
| `fewer` | What was compared agrees, but at least one count is lower than in the archived build. The line names it. The rest remains open. |
| `incomplete` | The source has changed since the build, so the check says nothing. The line still shows its figures and what the result would be. |
| `unknown` | The record of the build is missing, so nothing shows whether the files belong together. |

Changes from the archived figures are listed separately. The second command only reports the direct measurements. Its exit code 0 does not mean that a level is reached. Timestamps and debug identifiers can change on rebuilding. Record the input digests, tool versions, differences and any skipped steps. The default pairing replay, static reference review and ML5 baseline measure the archived inputs.

### Find the place of a difference

The output folder of `verify.py`, such as `work/verify`, has the exact places. In its text files, the address after `ours` belongs to your build and the address after `1051` to the original.

| File | What it lists |
|---|---|
| `litcmp.txt` | Texts, constants and tables that differ, with the bytes of both versions in hexadecimal. A row that starts with `stopped` shows where the instructions of a function begin to differ. The comparison of its texts ends there. |
| `datacmp.txt` | Initial values that differ |
| `ehcmp.txt` | Exception tables that differ |
| `fpair.tsv` | All functions of the build. In the column `st`, `D` means that the partner in the original has other code, and `-` that this step found no partner. |

You need these files most when the step `pairing` of `check_build.py` fails, because the step `data` does not run then. [Working on the source](build.md#working-on-the-source) shows how to list the functions that differ, and how to look at one of them.

### Measure pairing after a change

```powershell
python -I -B -X utf8 tools/verify/pair_all.py --build work/build
```

This is the second tool of `check_build.py`. You can also run it alone. It uses the configured source and original with the specified build. It starts with the same checks of the files and the source, and stops if a file of the source that it reads has changed since the build. Then it regenerates annotations and disassembly and uses the current function boundaries throughout. No archived pairing table, expected digest or historical split is used. Inspect `work/pair-build*/inputs.tsv` for the input and intermediate digests.

Read `counts.tsv` alongside `fpair.tsv` (first pass) and, when available, `fpair_extended.tsv` (extended pass, `st_439`). `M` counts matches after address normalization, `D` counts paired differences and `unpaired` counts rows with no partner. `same_address` uses only `matched_entries`, excluding exception-handling fragments. Compare the denominators as well as the hit counts.

Exit code 0 means the extended pairing completed with every row matched, and that both programs start at the same function. It does not assign a Matching Level. Two differences do not stop the pairing. If a function has another entry in the middle, the calls and jumps behind this entry can have another distance to a function that is paired. Two exception tables can differ only in a few states without an action at their end: the tool prints a note about it, and `verify.py` counts it as a difference of ML4. The files `ends.tsv` and `idle_states.tsv` in `work/pair-build*/evidence/` show where this was the case. We added both rules in round 464. The archived build of that round needs the first one at one function of the runtime library, `__CallSettingFrame@12`. The build of round 423 needed neither. A partial result returns 2 and explains the limit in `incomplete.txt`. For example, a code difference or an incompatible partition can prevent extension. Keep the first-pass counts in that case. `pair_all.py` prints the functions whose code the original does not have. If a call, a jump or an address of code leads to another function than in the original, it prints the place and both functions. If the exception data are wrong, it names the exception handler or the exception table. It prints up to 20 places, and `incomplete.txt` has all of them. After a partial result, run [compare_builds.py](../tools/verify/compare_builds.py). It compares all functions and data of your build with the archived regular build. Missing inputs and tool errors stop the run.

## What still requires judgment

- **ML0.** The recorded playtests extend through round 422. No record of a playtest of a later build was found. A new playtest would supply new evidence.
- **ML1.** Behavior depends on the specified inputs and states. For example, two month-based lookups assume valid Windows time zone data, normal runtime initialization and unchanged settings between the test and the read. Static counts cannot settle these assumptions.
- **ML2 and ML3.** The stricter ML3 comparison covers the project's ML2 criterion. Reproducing the tables checks the stated rules. It leaves the historical use-by-use judgments, the P4 assumptions and the unresolved references open to review.
