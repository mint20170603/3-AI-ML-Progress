# Source tree

English | [简体中文](source.zh-CN.md)

This guide explains how the source in `ML4/src/` relates to the [progress report](../ML-Progress.md). See [Sources and notices](../SOURCES.md) for the upstream project and the pinned revision. The [patch guide](../patches/README.md) explains how the changes relate to that revision.

## Which version is being compared?

| Item | Version | What it identifies |
|---|---|---|
| Upstream baseline | `325b2229a7225d73870bb69322eefcda3a45bf8d` | The starting point for the source comparison |
| Regular build in the report | Round 464 | The executable `r464-regular` in [samples.tsv](../expected/samples.tsv) |
| Source files in `ML4/src/` | Round 464 | The files that this build was compiled from. The project had removed internal work notes and reworded many comments before. This changed no program code, line numbers or line breaks in the included files. |
| `sources/r464-exact.zip` | Round 464 | The same code as the project's working copy keeps it, with the internal notes |
| `src/` in `ML1/`, `ML3/`, `ML7/` and `ML9/` | Round 464 | Copies of `ML4/src/` with the changes for [these builds](builds.md). [A tool](../tools/README.md#general) makes them, so change `ML4/src/` instead, unless only one version shall have the change. |

The project counts its work in rounds. 16 files in `ML4/src/` differ from the source of round 423: 13 `.cpp` files, and 3 `.h` files that differ only in comments. The specification numbers in the progress report identify earlier revisions: specification 517 is the regular build of round 423, and specification 518 only added comments to `mdct.c`. [compare_sources.py](../tools/build/compare_sources.py) shows that `r464-exact.zip` and `ML4/src/` differ only in comments.

The project authors wrote some declarations, constants and other code themselves. Comments identify these additions and distinguish the authors’ choices from guesses about the original source. [The builds](builds.md#what-is-invented-in-the-regular-build) lists the additions.

For example, the project added two constant function pointers in `mdct.c` to affect which library members the linker selects. The choice of functions and the placement of the change are project decisions. The original build's exact selection remains unknown.

## Reading the source

- **Language.** The comments of this project are in Simplified Chinese, without a translation. The [terms](#terms-in-the-source-comments) below explain the words that come up most often. If you write such a comment, save the file with a byte order mark, see [working on the source](build.md#working-on-the-source).
- **Project changes.** A `[1051]` tag identifies evidence from the original English release. A note about the beta refers to a different source of evidence. A chosen name, a guess or a reconstruction can remain uncertain even when the code matches.
- **Line numbers.** The intentional blank lines keep most of the code on the lines that the beta's debug information records. Compiled like the beta, the assertions contain `__LINE__`. The regular build leaves them out. Keep the original encoding, line breaks and blank lines when comparing source snapshots. Formatting the files can change the line numbers.
- **External components.** Keep the provenance of each library, header, resource and tool separate from that of the project changes. Individual files can carry their own notices. [Sources and notices](../SOURCES.md) lists the components and their terms.
- **Verification.** The source tree alone does not establish which executable was measured. [samples.tsv](../expected/samples.tsv) identifies it by SHA-256. The [verification guide](verification.md) distinguishes a matching measurement from a passing level.

Compare the source tree and the changes against the same upstream revision. If you already have the modified source, do not apply the changes a second time.

To compile this tree, see [building the regular product](build.md). The tree also has 14 project files of the upstream project for Visual Studio and Visual C++ 6, such as `PlantsVsZombies.sln`. The build tool does not use them, and they do not have this project's settings.

## Terms in the source comments

| Term | Meaning |
|---|---|
| `[1051]` | The code or address marked here follows the machine code of the English release 1.0.0.1051. The code usually differs from the upstream here. |
| 原版, 1051 | The English release of version 1.0.0.1051, `popcapgame1.exe`. |
| 上游, upstream | The public decompilation that this source is based on, at the baseline revision above. |
| 原为 X, 原有 X | The upstream has X in this place. X can be shortened (`…`, or a name without its `GameMode::`), and it can have `NULL` where the upstream has `nullptr`. The [patches](../patches/README.md) show all differences. |
| 新增 | The upstream has nothing in this place. |
| `//0x46A780`, `46F60A` | Hexadecimal addresses in `popcapgame1.exe`. When the comment refers to the beta, use the beta executable instead. |
| 测试版, beta | Version 0.9.9.1029. Its debug information records names, types and source line numbers. 测试版 1014 is an older one, version 0.1.1.1014. |
| 测试版第 N 行, 行号表 | The beta’s line table associates instructions with source lines. Some blank lines here keep assertions on the corresponding lines. |
| 测试版模式 | Compiling with the options of the beta: `BETA_BUILD` is defined, and there is no link-time code generation. This only serves the comparison with the beta. The regular build does not define this macro. |
| 名字照测试版 PDB：A→B | The upstream calls this parameter or local variable A. The debug information of the beta calls it B, and so does the source here. Without an arrow, the note only says that the name here comes from the beta. |
| 说明见档尾（X） | The explanation is at the end of the same file, under the title X. This keeps the line numbers of the code. |
| 1.30, 公开框架 | The publicly released PopCap framework. 1.30 is its version 1.30. |
| 这里编出来 | What the compiler of this project makes of this source. It is an observation, not a rule of the compiler. |
| 单档编译, 单档实验 | Compiling one source file in isolation, without link-time code generation, to inspect the code it produces. |
| 小型实验, 小型 LTCG 实验 | A small test of a particular construct. The second term indicates that the test uses link-time code generation. |
| 对照建置 | A build of the whole project in which the place under study is written differently, sometimes together with places in other functions. It is compared with the build of this source. |
| 整个建置, 完整建置 | A build of the whole project. |
| 热度 | How often the compiler expects code to run. This estimate can affect inlining. |
| 推测, inferred, guess | A proposed explanation for which the evidence is incomplete. |
| 选的, chosen | A choice the project made where the evidence allows several possibilities. |
| 自编, invented | The project wrote this part. Even a matching result leaves the original wording uncertain. |
| 会改变行为, CHANGES BEHAVIOUR | The program behaves differently from the upstream here, in the conditions described. Check which build or configuration the comment names. |

The Chinese comments have two words for some things: 呼叫 and 调用 (call), 引数 and 参数 (argument), 建构 and 构造 (construct), 解构 and 析构 (destruct), 位址 and 地址 (address), 暂存器 and 寄存器 (register), 连结 and 链接 (link), 物件 and 对象 (object), 区域变数 and 局部变量 (local variable), 回圈 and 循环 (loop), 档 and 文件 (file).

## How to read a function grade

[fcmp.py](../tools/verify/fcmp.py) gives each function a grade when it compares a build with the original. [Working on the source](build.md#working-on-the-source) shows the commands. The comments in the source do not use these letters. The [progress report](../ML-Progress.md) gives the results for the build as a whole.

The tool normalizes addresses before comparing instructions. It checks what the references point to and compares jump tables separately.

| Grade | Meaning |
|---|---|
| `M` | The instruction sequences and jump tables match. All references checked by the tool agree. |
| `m` | The instruction sequences and jump tables match. Some references remain unresolved and none is known to differ. |
| `O` | The instruction sequences match, but a reference, a constant it points to or a jump table differs. |
| `D` | The normalized instruction sequences differ. |
| `X` | The tool found no separate function to pair with the annotated address. Inlining or removal can cause this. |

The output of `fcmp.py list` has a second letter after `D`: `L` for the same instructions in another order, `R` for the same instructions once registers and constants are ignored (possibly in another order), and `S` for other instructions. The other grades have `-` in this place. The percentage is the similarity of the instructions, which `fcmp.tsv` gives as a number from 0 to 1. `nd` is the number of different ones. `o` and `n` are the lengths in the original and in your build, in bytes.
