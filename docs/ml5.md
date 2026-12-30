# Continuing ML5 research

English | [简体中文](ml5.zh-CN.md)

**The regular build remains at ML4.** ML5 requires matching addresses for functions, variables and references. Of 6,231 paired function entries, 428 match in address. Moving 522 items could restore their relative order, yet 5,803 addresses differ. The ML9 file contains bytes of the original and must stay out of this measurement.

[What has been tried](ml5-attempts.md) lists the ideas that were tested so far and says where to start. [The ML7 build](../research/r464-ml7/README.md) shows that the same toolchain can put all functions and data at the original's addresses, if the source has other content and many small functions that nobody calls. Part of this content follows the records of the beta. Even without the small functions, none of the 5,958 functions outside the groups of identical ones has to move there. But part of the text is ours. So the next task is to find what the original had in these places.

## Reproduce the baseline

Run either command at the repository root with Python 3.10 or later and the standard library. The first only reads files. The second also exports the evidence to a new folder under `work/`. Both compare the baseline with [ml5-baseline-r464.tsv](../research/ml5-baseline-r464.tsv).

```powershell
python -I -B -X utf8 tools/ml5/measure.py
python -I -B -X utf8 tools/ml5/measure.py --write
```

[measure.py](../tools/ml5/measure.py) uses the [shared configuration](../tools/config.json), [PE reader](../tools/ml5/pe32.py), archived regular build, companion linker image with relocations, original and `pairs`. No compilation or game execution is involved. [archive.tsv](../expected/archive.tsv) has the digests of the archived files, and the tool stops if one of them differs.

| Export | Interpretation |
|---|---|
| `summary.tsv` | Entry point RVA delta is −319 bytes. Across three sections, 379,298 of 2,772,108 bytes agree at the same RVA. |
| `entries.tsv` | Build and original virtual addresses in hex, signed byte delta and membership in one longest increasing subsequence (LIS). The 5,803 nonzero deltas have 321 different values, which rules out one uniform shift. |
| `references.tsv` | Match each absolute operand by offset from its preceding paired entry. Of 20,979 sites, 2,408 match in location, 2,684 in value and 514 in both. Relative calls are excluded. Counted from this table and the starts of all functions and exception-handling fragments in `data/r464/fpair_extended.tsv`, only 3,313 of the 6,231 functions contain such an operand or are the target of one. So even if all operands matched, that would not prove that all entries do. |

Both entry samples exclude exception-handling fragments. The first columns of the pairing table hold the first pass, with 289 equal addresses and an LIS of 5,493 among 6,004 pairs. The completed columns, `439` in the output, give an LIS of 5,709 among 6,231 pairs. Sort by build address, then subtract the strict LIS length of the original addresses from the sample size. This gives 511 and 522 moves respectively. [The progress report](../ML-Progress.md#what-changed-from-round-423-to-round-464) puts these figures beside those of round 423.

## Compare your own regular build

Use the folder printed by the [build tool](build.md) and the output folder printed by the [pairing tool](verification.md). Here they are `work/build` and `work/pair-build`. If you have run [check_build.py](build.md#check-your-build), its step `pairing` has already done the first command. This comparison does not replace that check.

```powershell
python -I -B -X utf8 tools/verify/pair_all.py --build work/build
python -I -B -X utf8 tools/ml5/measure.py --build work/build --pairs work/pair-build --write
```

With `--build` the tool reads the original, your two images and linker map, the pairing output and the published baseline figures. This mode needs no archived build images. Without `--pairs` it looks under `work/pair-build*` for matching SHA-256 values of the four inputs. If runs disagree, specify one. Older pairing runs do not record a digest for the extended table. Rerun the pairing tool if you see that warning.

- `comparison.tsv` puts your counts and sample sizes beside the archive. `first_` and `extended_` use the current first and extended passes, compared with the 426 and 439 columns respectively. Only matched entries outside exception-handling fragments enter the LIS. Compare coverage before comparing hits or moves. If all functions are paired, `outside_groups_same` and `outside_groups_moves` count the matched entries without the 273 groups of [identical functions](folding.md), 5,958 in all. They show progress best, because every small edit can change the choice in these groups. In the archived build, 420 of the 5,958 have the original's address, and 373 would have to move. The byte counts use the intersection of file-backed virtual ranges at the same RVA in each named section.
- `counts.tsv` gives both passes when available. `entries.tsv` and `references.tsv` use the last available pass. `inputs.tsv` records the pairing digests. `--write` saves these files under a new `work/ml5*` folder.
- Exit 0 means a full pairing was measured. Exit 2 means partial coverage, or that the two programs do not start at the same function. Read `incomplete.txt` and, for skipped operands, `gaps.tsv`. A complete table uses the preceding entry up to the next boundary, including intervening tables. With gaps in the pairing, an operand must also fit both recorded lengths. Unmatched owners are skipped. The tool rejects conflicting assignments. Neither code awards ML5.

## Look into the link

The addresses follow from what the linker loads, drops and merges, and in which order. Build with `--link-log` to keep a detailed log, then compare your link with that of the archived build. For changes in the source, [make a copy](ml5-attempts.md#where-to-start) first if this folder should stay as it is:

```powershell
python -I -B -X utf8 tools/build/build.py --name try-1 --link-log
python -I -B -X utf8 tools/ml5/check_link.py work/try-1
```

[check_link.py](../tools/ml5/check_link.py) first compares the files with `outputs.tsv`, the list that a finished build leaves behind. It also checks whether the log, the map and both images fit together, and it refuses a log that ends early. If it cannot decide some addresses of the map, it prints them, because the log could lack a group there. Then it prints 19 figures beside the recorded ones in [ml5-link-r464.tsv](../research/ml5-link-r464.tsv). Without a folder, it repeats the recorded figures from the archived tables in `data/r464/ml5/link/`. The archived images have no `outputs.tsv`. So for the archive, the tool can only show that the files fit together.

These tools show the details. The last column says what to give them for your own build: its folder `work/try-1`, or the program in the folder `final/` below it. Without that argument, they read the archived files.

| Question | Tool | Round 464 | For your build |
|---|---|---|---|
| What was loaded, dropped and merged? Where do two links differ? | [link_log.py](../tools/ml5/link_log.py) | 789 library members loaded, 6,554 items dropped, 273 groups of identical functions | `work/try-1` |
| Do the objects bring in library members in the original's order? | [load_order.py](../tools/ml5/load_order.py) | 16 of 18 groups for the objects on the link line, 64 of 94 for the library members | `work/try-1`, with `--members` for the second figure |
| Which numbers did the names get? In which order does the linker load the framework library? | [name_numbers.py](../tools/ml5/name_numbers.py) | The computed order of the 97 members equals the log. 37 of the 92 with a known place would have to move | `work/try-1`, with `--object` for all names of an object |
| Which members come from another object in the original? | [load_order.py](../tools/ml5/load_order.py) `--owners` | 5 of 358 | `work/try-1` |
| Which inline functions come from another object in the original? | [inline_owner.py](../tools/ml5/inline_owner.py) | 5 of 971 | `--build work/try-1`, after `pair_all.py --build` |
| Do the type data of the classes stand in the original's order? | [type_order.py](../tools/ml5/type_order.py) | 3 of 135 descriptors and 15 of 671 tables and records would have to move | `work/try-1/final/PlantsVsZombies.exe` |
| At which place does a name stand in the table of an object? | [name_order.py](../tools/ml5/name_order.py) | The rule holds for all 9,726 names in 119 objects | `--build work/try-1`, with `--object` for the names of an object |
| How many numbers must differ inside an object, and where? | [name_gaps.py](../tools/ml5/name_gaps.py) | At least 72 in `SexyAppBase`, at least 6 in `WidgetBuildBase` | The name of the object and `--build work/try-1` |
| Will functions get another form because names get other numbers? | [name_forms.py](../tools/ml5/name_forms.py) | All 19 functions with a known rule get the original's form. The rules come from 873 links. In one of them, the names recorded for these 19 functions had the same places as in this build | `work/try-1`, also before the link. `--objects` for a folder with newly compiled objects |
| Do the imports stand in the original's order? | [import_order.py](../tools/ml5/import_order.py) | 101 of 276 slots have the original's address | `work/try-1/final/PlantsVsZombies.exe` |
| Do the texts stand in the original's order? | [string_order.py](../tools/ml5/string_order.py) | 100 of 3,548 would have to move | `work/try-1/final/PlantsVsZombies.exe` |
| Which function or variable gives a text its place? | [string_users.py](../tools/ml5/string_users.py) | The rule holds for all 3,587 texts | `--build work/try-1`, with a part of a text for its users, or with `--original` for the places in the original |
| Does the build have all data of the original, such as constants, tables and initial values? | [constant_data.py](../tools/ml5/constant_data.py) | Yes, and no others. The build's data consist of 199 parts. The tool puts them in the original's order, leads their pointers to the new places, sorts the table of exception handlers again and adds the zeros for the alignment. Then they equal the original's data byte by byte, apart from a few fields of the debug data that change with every link. The pointers in the data and the addresses in the code lead to the same functions, data and imports. To move as few bytes as possible, 79 parts would have to move. In the game and the first five framework objects (`WidgetBuildBase`, `SexyAppBase`, `GraphicsBuild`, `MiscBuildBase` and `SoundBuild`), these are 15 texts of the widgets, the text `https://` and some tables of zlib and libjpeg | `--build work/try-1`, after `pair_all.py --build` |
| Do the constant tables stand where the load order puts them? | [table_places.py](../tools/ml5/table_places.py) | Yes, all 80 tables of 30 objects, and in the original as well | `--build work/try-1` |
| Which of the identical functions is kept? | [fold_replay.py](../tools/ml5/fold_replay.py) | See [the replay](folding.md) | Needs a [capture](folding.md#export-an-existing-capture) |

**Test an idea without a complete build.** The names in an object decide in which order it brings in library members. They also affect the objects behind it. The scan takes the objects of a finished build and links 64 times. Each time, a small additional object shifts the numbers of all names by one more. Every link stops after the first library search. `--source` compiles one changed file again first. Without it, the scan uses the old objects:

```powershell
python -I -B -X utf8 tools/ml5/load_order.py --scan work/try-1 --members
python -I -B -X utf8 tools/ml5/load_order.py --scan work/try-1 --members --source SexyAppFramework/WidgetBuildBase.cpp
```

For each group, the scan prints the shifts at which it has the original's order and the same items as at shift 0. Shift 0 is your build, with the new objects of `--source`. At some shifts, another object brings in a part of the items. Such a group is a different question, so the scan lists these shifts separately. In the archived link, the first search has 18 groups for the objects on the link line, and 16 of them have the original's order. With `--members` it has 110, and 78 of them agree. The table above has two groups more, because it also counts the later searches. If a group fits only at other shifts, the number of names in front of its object may be wrong. If it fits at no shift, look at the names inside the object first. Both are ideas to test, because an item can also belong to another object in the original.

With `--behind`, the additional object stands behind the last one. The library members get their numbers after all objects on the link line, so only their numbers shift then. In our scans of rounds 423 and 464, all 18 groups of the objects on the link line kept their items and their order at every shift, as the [rule](ml5-attempts.md#what-is-known-about-the-numbers) says. For round 464, at most 79 of the 110 groups had both the items of shift 0 and the original's order at one shift.

**Test an assumption without a build.** [name_numbers.py](../tools/ml5/name_numbers.py) computes the load order of the framework library from the names in the objects, in about a second. With options, you can ask what a difference in the original would change. `--add` puts more numbers in front of an object, `--without` takes names away, `--with` says that the object uses a name, `--need` adds a reference to a library member, `--names` reads many changes from a file, and `--original` lets an object bring in its members in the original's order. `--scan` tries 64 values of `--add` and computes the order again for each of them, so this command takes about a minute:

```powershell
python -I -B -X utf8 tools/ml5/name_numbers.py --need lawn_cutscene=ImageLib_ImageLib --names data/r464/ml5/names/imagelib-mbcs.tsv --add SoundBuild=15 --scan CryptBuild
```

[What has been tried](ml5-attempts.md#what-is-known-about-the-numbers) explains the result of this command. Without a folder, the tool uses the archived tables of the regular build in `data/r464/ml5/names/`. [name_gaps.py](../tools/ml5/name_gaps.py) takes the same assumptions and looks inside one object. It computes exactly how many numbers must differ there at least, and it prints a solution. Most objects take a few seconds. For `SexyAppBase` without an assumption, the answer came after about ten minutes in one run, and after 23 minutes in another on a busy computer. Each step of the tool has a time limit, 300 seconds by default, so give it more time for such a question, for example `--seconds 1500`. If the time is over first, the tool prints a lower limit that begins with `at least`. After the answer, it computes the column `possible`. This step can use its whole time limit as well, and then the column shows `?`.

**An archived scan to start with.** `data/r464/ml5/scan/` holds the loads of 64 links with the objects of round 464. This command evaluates them again. It needs no build and starts no linker:

```powershell
python -I -B -X utf8 tools/ml5/load_order.py --show data/r464/ml5/scan --members
```

At shift 0, 32 of the 110 groups differ from the original, as in the archived link. At the other shifts, the tool counts a group only if it has both the items of shift 0 and the original's order. There are never more than 79 such groups, and 21 of the 32 are never among them. One of these 21 does reach the original's order at some shifts, but with other items. `name_numbers.py --links data/r464/ml5/scan` computes the order of the framework library for all 64 links and compares it with this scan.

## Which evidence would change the conclusion?

- **ICF.** Replaying the captured pre-fold state reproduced 273 groups and 538 replacements in the diagnostic link. The choice can also be computed in advance: from one pilot build, [fold_plan.py](../tools/ml5/fold_plan.py) derives the input of the sort for a program with other discarded functions, and the trial build of round 457 agreed with it in all 9,623 ranks. This needs everything that the linker discards, and for the original, we do not have that. A change elsewhere in the candidate array, including functions later discarded, can change equal-key ordering. Obtain independent evidence for the pre-sort candidates, discard decisions and sort keys from the same target build before testing a new rule.
- **Module order.** Seek original load records or the matching internal framework revision. Record predictions before checking targets. Compare with reusing the previous survivors on a separate sample. A higher hit count alone does not identify the cause.
- **Addresses.** Check the first displaced data object, its alignment and all observed references. The regular read-only section is 16 bytes shorter in virtual size. In [the ML7 build](../research/r464-ml7/README.md), it has the original's size, also without the small functions. Track section dimensions separately under ML6. Keep the baseline fixed while testing an explanation. See [research history](../ML-Progress.md), [environment](environment.md) and [build instructions](build.md) before a new experiment.
