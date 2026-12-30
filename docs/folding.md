# Replaying identical COMDAT folding

English | [简体中文](folding.zh-CN.md)

**Which member does the linker keep?** Identical COMDAT folding (ICF) lets the linker share one copy among equivalent candidates. In the recorded diagnostic link of the regular build, that of [round 464](README.md#terms), 273 groups contained 811 candidates. The linker replaced 538 of them, accounting for 32,149 bytes. Replaying the same input also recovers the order and the chosen member of each group.

## Replay the supplied tables

Run these commands at the repository root with Python 3.10 or later. [fold_replay.py](../tools/ml5/fold_replay.py) uses the standard library and the [two input tables](../data/r464/ml5/fold/). It needs no compiler, game file or raw capture. The first command only reads files. The second also creates a new `work/fold-replay` folder, with a numeric suffix if needed.

```powershell
python -I -B -X utf8 tools/ml5/fold_replay.py
python -I -B -X utf8 tools/ml5/fold_replay.py --write
```

The default run checks SHA-256 for both inputs and all three computed result tables. The program calculates the groups from the pre-hash records alone. The checks compare digests after the calculation.

| File | What to check |
|---|---|
| `inputs.tsv` | SHA-256 of the two inputs used in this run |
| `summary.tsv` | 13,461 candidates, 104,694 references and 87,142 relocations. Of the 538 replacements, 515 came from the group scan and 23 from recursion. |
| `order.tsv` | One row per candidate in sorted order. `input` and `sorted` start at 1 within each bucket. `direct` is the immediate replacement and `representative` is the end of the chain. An unchanged ID means no replacement. |
| `groups.tsv` | Position 1 gives the chosen member. The others follow in scan order. In six groups a recursive decision keeps a member that sorts after another member. |

## Change the candidate order

Candidate 1 is module 188, section 49. Its `dead` flag is 1. The table `order.tsv`, which `--write` saves, has this column. The linker sorts it before excluding it from the scan. No other candidate refers to it. Try removing it, then independently try moving it immediately before candidate 6. Each command starts with the supplied tables.

```powershell
python -I -B -X utf8 tools/ml5/fold_replay.py --drop 1 --write
python -I -B -X utf8 tools/ml5/fold_replay.py --move 1 6 --write
```

| Trial | IDs in both runs | IDs with a different representative | Groups with a different chosen member |
|---|---:|---:|---:|
| `--drop 1` | 13,460 | 539 | 162 |
| `--move 1 6` | 13,461 | 510 | 154 |

Both trials keep exactly the same 273 member sets, 538 replacements and 32,149 bytes. Compare groups by their sets of IDs because the row order can change. For example, the representative of candidate 190 is 491. After the drop it is 388. After the move it is 578. See [the recorded checks](../research/fold-checks-r464.tsv) for counts and output digests.

`baseline.tsv` gives the original counts for this input. `operations.tsv` records the edits. `changes.tsv` lists only IDs present in both runs whose representative changed. A change in a large group can affect many IDs. `no_longer_kept` counts IDs that used to represent themselves and now point elsewhere.

Repeat `--drop` to remove a set. No remaining reference may point into that set. For example, removing 9606 alone fails because 37 still refers to it. An ID belongs to one pair of tables: in the tables of another capture, the same function can have another one. All drops happen first, followed by the `--move ID BEFORE` operations in command order. Both IDs must remain in the same bucket. IDs always refer to positions in the initial capture.

## Export an existing capture

The following example assumes an existing `work/fold-capture` from the matching 32-bit VC8 SP1 linker. Substitute the folders printed by your tools. Capturing is a separate operation. `fold_capture.py work/try-1` needs a finished build and about 250 MB. [fold_capture.py](../tools/ml5/fold_capture.py) links copies of the build's objects again, so the linker writes its assembly listings beside the copies. The copies stand in a second new folder, such as `work/same1`, whose path is as long as that of the build. Nothing needs them after the capture. At the end, the tool checks that the build folder has not changed and that image and listings agree with the build. It saves the memory at the first stop, which is all that the replay needs. `--snap all` saves it at every stop.

Then the tool runs [fold_check.py](../tools/ml5/fold_check.py). It computes the merging again from the saved memory and compares the result with every recorded list of candidates, and with every merged group and the number of saved bytes in the link log. You can repeat this check at any time. All three commands below read the files of an existing capture. The first one writes nothing. The other two each write to a new folder.

```powershell
python -I -B -X utf8 tools/ml5/fold_check.py work/fold-capture
python -I -B -X utf8 tools/ml5/fold_export.py work/fold-capture
python -I -B -X utf8 tools/ml5/fold_replay.py --data work/fold-export --write
```

**Your own capture can differ from the supplied tables in two rows.** In round 423, we captured two new builds of the same source. Both gave the same `candidates.tsv`. But in `references.tsv`, two candidates had exchanged their targets. They are small functions of `Sexy::ControlSite`, which the compiler does not always write in the same order. In the present tables they are 7337 and 7338, with the targets 4668 and 4667. The replay still gives the same `summary.tsv`, `order.tsv` and `groups.tsv`.

[fold_export.py](../tools/ml5/fold_export.py) reads the files of the first stop: `keys_001_pre_hash.tsv`, `snap_001_pre_hash.idx` and `snap_001_pre_hash.bin`. It checks the key records against the snapshot. Native library members also need the exact copies of `libcmt.lib`, `libcpmt.lib` or `comsuppw.lib`. They must be in `VC/lib` of the folder that `vc8` in `tools/config.json` names. The exporter verifies their digests and rejects unsupported layouts. Keep raw captures local. They can include paths, memory contents and code.

- `candidates.tsv` assigns consecutive IDs in input order, starting at 1. The two buckets in the supplied capture contain 12,309 and 1,152 candidates. Module and section numbers locate a candidate within that capture. `area` distinguishes section identities. The exporter checks each body's size, CRC and relocation count. It also verifies that equal SHA-256 digests correspond to equal bodies in this sample.
- `references.tsv` preserves the order of references from each candidate. The low 16 flag bits give the relocation type. A value of 65535 indicates an auxiliary reference without a symbol class or value. Targets beyond the candidate count identify external records. The length and zero-seed CRC preserve their effect on a running CRC without storing the source bytes.

## In which order do the candidates come?

The IDs follow the linker's input, and this order matters whenever two sort keys are equal. In the supplied capture, the first bucket has three parts. The members of the C and C++ libraries come first, modules 188 to 817. Then comes module 1 with 10,031 candidates: all code that the compiler writes during the link, which is the game and the framework. Modules 836 to 848 come last.

Module 1 comes in several passes. The first pass has the functions that call no other function of the program. The second has those that only call functions of the first pass, and so on. In round 423 there were 36 passes, and the first had about 3,700 functions. We counted them in an evaluation of our own, and no tool of this repository repeats it. Within a pass, the last object comes first. Within an object, the last function comes first. The addresses in the finished program follow another order: object by object, and within an object in the order of its symbol table.

Discarded candidates sort behind all live ones, but they take part in the sort. It is a quicksort that does not keep the order of equal keys. So a discarded function can decide which member of a group comes first. We tested this with the first bucket of the supplied tables. In 100 random trials, we removed one of its 5,551 discarded candidates that no other candidate refers to. In another 100, we moved any candidate inside the bucket. The 273 groups always kept their members, but in 154 of these 200 trials, 140 to 170 of the groups had another chosen member. The lowest number was 0, the highest 173. In 200 more trials, we swapped two neighbors in the bucket, and 164 of these swaps had no effect. No tool of this repository makes all these trials at once, but `--drop` and `--move` make a single one, as shown [above](#change-the-candidate-order).

With the options of this build, a small function like those [below](#decide-which-members-are-kept) does not become a candidate at all if nothing refers to it: the link drops it before it writes the machine code. If only an unused table of pointers refers to it, it does become one, and `/OPT:REF` discards it.

## What the replay establishes

The model computes reference keys recursively and updates the 7,569 cycle-dependent candidates three times. Later buckets use earlier representatives, changing 1,126 sort keys in this capture. The sort can reorder equal keys. The comparison then checks flags, references, content digests, symbol classes and values before following replacement chains. Using only the sort keys misses these checks.

The model was developed with access to historical results. The unmodified replay agrees with the recorded intermediate order, replacement chains and linker reports. A custom `--data` run checks table structure and computes its own results. Trials keep the reference graph and liveness decisions fixed except for removed rows. A real link could change both. These experiments help explain choices within a recorded link. They cannot identify the original 1051 input order or establish [ML5](ml5.md).

## Decide which members are kept

Discarded functions take part in the sort, so with such functions one can decide which members the linker keeps. [The ML7 build](../research/r464-ml7/README.md#the-small-functions) does this for all 273 groups, with 928 functions. The trial of [round 457](README.md#terms) was the first one to do so. This needs two things:

- **The sort keys of the finished program.** A key contains a hash of the references. A reference to generated data counts with the number of its section, and new functions move these numbers. So the keys of a pilot build are not the final ones, but [fold_plan.py](../tools/ml5/fold_plan.py) computes those. In the trial of round 457, all 9,623 ranks were the computed ones. No tool of this repository repeats this comparison.
- **The wanted members.** If everything else has the original's order, a function stands at its original place only if the right member is kept. In 223 groups, only one member is right. In the other 50, several are, but six pairs exclude each other. [kept.tsv](../research/r464-ml7/kept.tsv) lists the members for the ML7 build.

There are three kinds of new functions: A returns a number, B calls itself, and C is empty. Only tables of pointers that nothing uses refer to them. So the compiler writes their machine code, they take part in the sort, and `/OPT:REF` drops them. A search finds their places:

1. **Where can functions stand?** `fold_fill.py pilot` puts a function of the kind A at every possible place, behind the functions of the sources. So that other names keep their [numbers modulo 64](ml5-attempts.md#what-is-known-about-the-numbers), every block of places gets a multiple of 32 functions, with some of all three kinds at its end. A build of this shows the order of all candidates, and so it shows where a function at each of these places would come.
2. **The plan.** `fold_plan.py` computes the sort keys for the finished program. It only uses blocks with enough places, and `--blocks` decides how many functions they get. It divides the places into segments. No key changes as long as every segment keeps its number of functions.
3. **The search.** `fold_search.py` moves functions inside the segments. For every step, it computes which members the linker would keep. It repeats only the parts of the sort that change, and from time to time it checks itself with the complete computation. It ends when every group is right and no excluded pair is left, or when the time is over.

With these commands, we made the small functions of the ML7 build:

```powershell
python -I -B -X utf8 tools/ml5/trial_copy.py research/r464-ml7 ../r464-search
cd ../r464-search
python -I -B -X utf8 tools/ml5/fold_fill.py pilot
python -I -B -X utf8 tools/build/build.py --name pilot --link-log
python -I -B -X utf8 tools/ml5/fold_capture.py work/pilot
python -I -B -X utf8 tools/ml5/fold_export.py work/fold-capture
python -I -B -X utf8 tools/ml5/fold_plan.py --wanted research/r464-ml7/kept.tsv --blocks "32:10 64:50"
python -I -B -X utf8 tools/ml5/fold_search.py work/fold-plan --branch 300 --minutes 45 --processes 12
python -I -B -X utf8 tools/ml5/fold_fill.py solution work/fold-plan work/fold-search/solution.txt
python -I -B -X utf8 tools/build/build.py --name trial --link-log
```

Both builds end with `FAIL` and exit code 1, because their functions stand at other places than in the reference product. In front of that, they have to say `The build itself is complete.` This also holds if the reference product is missing and the script compares with its record. Give the next commands the folders that the tools print. Then check the second build like [the ML7 build](../research/r464-ml7/README.md#check-your-own-build), from `check_build.py` on. Our search took 44 minutes. Later we followed all these commands again in another copy. This time the search ended after its 45 minutes with one wrong group, and the first of the two ways below then found a solution in less than 3 minutes. The arrangements are different, but the two products differ only in the build fields and the checksum. It was the same with two searches for the trial of round 457. On another computer or with other options, a search can take longer.

If a search ends without a solution, you can go on in two ways:

- **Only a few groups are wrong:** go on from the best arrangement, with `--again --start work/fold-search/best.txt`.
- **Such a run finds nothing better:** begin again with other random numbers, for example with `--seed 101`. `--again` keeps a part of the arrangement as it is, and with this part a solution can be impossible or very hard to find. At the start, the tool estimates how often each group is right in a random walk. If it says that one of them was hardly ever right, do not use `--again`.

Each run has a new folder, such as `work/fold-search-2`. Always use the name that the tool prints, also in the command of `fold_fill.py`.

**The arrangement is not unique.** In the trial of round 457, there were 31,307 different ways to move one function to another place in its segment, if functions of one kind at the same place count once. The model predicts that 6,610 of them still meet all conditions, and that 6,500 of these keep the same member in every group. These moves were calculated, not built, and no tool of this repository repeats the count.
