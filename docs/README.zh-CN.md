# 说明文件

[English](README.md) | 简体中文

| 说明 | 回答的问题 |
|---|---|
| [environment.zh-CN.md](environment.zh-CN.md) | 需要准备什么？怎么检查环境？`toolchain/` 里有什么？ |
| [verification.zh-CN.md](verification.zh-CN.md) | 每一级怎么检查？应该看到什么结果？ |
| [builds.zh-CN.md](builds.zh-CN.md) | 有哪些版本？各达到哪些等级？自编了什么？ |
| [ML1](../ML1/README.zh-CN.md)、[ML3](../ML3/README.zh-CN.md)、[ML4](../ML4/README.zh-CN.md)、[ML7](../ML7/README.zh-CN.md)、[ML9](../ML9/README.zh-CN.md) 各文件夹里的 README | 怎么只做出这一个版本？ |
| [build.zh-CN.md](build.zh-CN.md) | 构建怎么进行？怎么检查自己的构建？用了哪些编译选项？怎么修改源码？ |
| [source.zh-CN.md](source.zh-CN.md) | 源码的注释是什么意思？这是哪一个版本的源码？ |
| [ml5.zh-CN.md](ml5.zh-CN.md) | 剩下的地址差异目前了解多少？怎么验证一个想法？ |
| [ml5-attempts.zh-CN.md](ml5-attempts.zh-CN.md) | ML5 已经试过什么？从哪里开始？ |
| [folding.zh-CN.md](folding.zh-CN.md) | 代码相同的函数，链接器怎样选择保留哪一个？怎样影响它的选择？ |
| [prerequisites.zh-CN.md](prerequisites.zh-CN.md) | 缺了文件吗？到哪里找？ |
| [地址表](#地址表) | 这是哪个函数、变量、类型或枚举？它在原版和各个版本的什么地址？ |

**第一次来？** 先读[总览](../README.zh-CN.md)，检查[环境](environment.zh-CN.md)，再运行 `tools/check_all.py`。然后按你的任务选择对应的说明。

另见[补丁](../patches/README.zh-CN.md)、[工具](../tools/README.zh-CN.md)、[预期结果](../expected/README.zh-CN.md)和[进度表](../ML-Progress.zh-CN.md)。

## 地址表

`docs/address-tables/` 列出原版的函数、全局数据、类和枚举，以及从基址到各个对象的路径。请从[那里的 README](address-tables/README.zh-CN.md) 开始看。那里的函数表和内存指针表写的是原版的地址，ML7 和 ML9 的地址也相同；`data/` 里是给程序用的同样内容。ML4、ML3、ML1 的地址在这三个文件夹各自的 `docs/` 里。各栏的含义见 [data/README.zh-CN.md](address-tables/data/README.zh-CN.md)。

内容的来历见[来源](../SOURCES.zh-CN.md#地址表的来源)，核对用 [check_tables.py](../tools/check_tables.py)。

## 用语

| 用语 | 含义 |
|---|---|
| 原版（original） | `original/popcapgame1.exe`，英文版 1.0.0.1051 的程序 |
| 完整的文件夹（complete folder） | 这个仓库的全部文件，也就是 `MANIFEST.tsv` 列出的那些，和 Git 克隆里的一样 |
| 级别文件夹（level folder） | `ML1`、`ML3`、`ML4`、`ML7`、`ML9` 这五个文件夹之一。里面有程序的一个版本和构建它所需的全部内容，没有仓库的其他部分也能用。 |
| `src/` | 放源码的文件夹。级别文件夹里的是那一版的源码，`ML4/src/` 就是一般版的源码。[补丁](../patches/README.zh-CN.md)、各个表和 `research/` 里的说明，写源码文件的路径时以 `src/` 开头，不管它实际在哪个文件夹。少数表省略了 `src/`，例如 `units.tsv` 和 `functions.tsv`。 |
| 一般构建、一般成品、一般版（regular build） | 编译器和链接器用 `ML4/src/` 的源码生成的可执行文件。第 464 轮归档的那一份达到 ML4。讲较早的工作时，页面会写明轮次，例如“第 423 轮的一般构建”。 |
| 归档构建（archived build） | 本文件夹保存了文件和测量结果的那一份一般成品，工具拿其他构建和它比较。[设置](../tools/config.json)里的 `baseline` 是它的名称，目前是 `r464`。 |
| 基准映像（baseline image） | 一次构建要链接两次，这是第一次的输出。它保留重定位表，比较工具靠这张表知道哪些字节是地址。 |
| 精简版、ML1 版（plain build） | 用拿掉大部分[自编内容](builds.zh-CN.md)的源码副本构建出来的结果。它在 `ML1/product/`。各个表里的 `plain-build` 也包括 ML3 版。 |
| ML3 版（ML3 build） | 用[自编内容比一般版少一些](../research/r464-ml3/README.zh-CN.md)的源码副本构建出来的结果。它在 `ML3/product/`。 |
| 试验构建、ML7 版（trial build） | 用加了[更多自编内容](builds.zh-CN.md#ml7-版另外加了什么)的源码副本构建出来的结果。它在 `ML7/product/`。 |
| 第 461 轮试验版（trial of round 461） | 一份 ML4 的构建，[库按原版的次序加载](../research/r464-ml7/README.zh-CN.md#补丁改了什么)。再加上 1,856 个小函数，就达到 ML7。现在的 ML7 版由它而来，自编内容较少。 |
| 补全文件（completed file） | 补入[原版 5,463 个字节](builds.zh-CN.md#取自原版的字节)的 ML7 版，也就是 ML9 文件 |
| 重排文件（relaid file） | 把第 423 轮一般成品的代码和数据搬到原版对应位置后得到的文件，和补全文件逐字节相同。它已经不在这个文件夹里。 |
| ML | 匹配等级，从 ML0 到 ML9，见[总览](../README.zh-CN.md) |
| 第 464 轮、第 423 轮（round 464, round 423） | 本项目按轮次记录工作。第 464 轮为每一级寻找最少的自编内容，现在的一般成品是这一轮做的。在它之前当作基准的那一份，来自第 423 轮。 |
| 第 457、458、461 轮（rounds 457, 458, 461） | 上面两轮之间的几轮。第 457 轮做出第一个 ML7 版，第 458 轮做出第一个 ML1 版。第 461 轮做出上面说的试验版。这些构建都以第 423 轮的代码为底本。 |
| 第 423 轮的旧文件夹（folder of round 423） | 这个文件夹较早的状态，有第 423 到 461 轮的构建、源码、测量结果和说明，以及制作重排文件的工具。项目把它留作记录，但它不属于现在的文件夹。有些页面会提到它里面的内容。这里的检查和构建都用不到它。它的 `MANIFEST.tsv` 的 SHA-256 是 `0d795876268fde1c35a212187c0278c0ced4776569bb5d7f587c561b6c91d540`。 |
| 规格 517、518（specification） | 第 464 轮以前源码修改的编号记录。517 是第 423 轮构建所用的源码，518 只增加了注释行。 |
| 426 轮配对、439 轮配对（pass 426, pass 439） | 把一份构建里的每个函数对应到原版地址的两个阶段，编号是最早做出这种表的轮次。前一个阶段判定大部分函数，后一个补上其余的。`data/r464/fpair_extended.tsv` 有归档构建的两次结果。 |
| 带地址注释的函数（annotated function） | 注释里写有原版地址的函数，例如 `//0x46A780`。注释在函数的上一行，或在函数头的后面。 |
| RVA | 相对虚拟地址，也就是地址减去映像基址 `0x400000` |
| Rich 头（Rich header） | 链接器写在 PE 头之前的一段记录，分别统计每种工具生成了多少目标文件，以及有多少导入项 |
| LTCG | 链接时代码生成。链接器一次为所有文件生成机器码。 |
| ICF | 相同 COMDAT 折叠。代码相同的函数，链接器只保留一份。保留哪一份会影响地址。 |
| 停顿追踪（hesitation trace） | `Sexy.TodLib/TodDebug.cpp` 里的调试辅助功能。从名字判断，它记录时间，用来找出游戏在哪里出现停顿。在原版里，它的函数都是空的。 |
| 测试版（beta） | 0.9.9.1029 版。它的调试信息提供了名称、类型和行号。这个文件夹不包含测试版。 |
