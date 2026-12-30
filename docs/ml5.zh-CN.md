# 如何继续研究 ML5

[English](ml5.md) | 简体中文

**一般成品仍为 ML4。** ML5 要求函数、变量和引用的地址相符。6,231 对函数入口中，428 对地址相同。恢复相对次序至少要移动 522 项，而地址不同的有 5,803 对。ML9 文件含有原版的字节，不能用于这项测量。

[已经试过什么](ml5-attempts.zh-CN.md)列出到目前为止测试过的想法，并说明从哪里开始。[ML7 版](../research/r464-ml7/README.zh-CN.md)说明，源码换成另外的内容，再加上许多没有人调用的小函数之后，同一套工具链能把全部函数和数据放在原版的地址。其中一部分内容是照测试版的记录写的。即使不加小函数，相同函数以外的 5,958 个函数在那里也没有一个需要移动。但是有一部分内容是我们写的。所以接下来要找出原版在这些地方有什么。

## 复核基线

在仓库根目录使用 Python 3.10 或更高版本运行任一命令，只需标准库。第一条只读文件，第二条还会将证据导出到 `work/` 下的新目录。两条命令都拿基线和 [ml5-baseline-r464.tsv](../research/ml5-baseline-r464.tsv) 核对。

```powershell
python -I -B -X utf8 tools/ml5/measure.py
python -I -B -X utf8 tools/ml5/measure.py --write
```

[measure.py](../tools/ml5/measure.py) 使用[共用配置](../tools/config.json)、[PE 读取器](../tools/ml5/pe32.py)、归档的一般成品、保留重定位的配套链接结果、原版和 `pairs`，无需编译或运行游戏。[archive.tsv](../expected/archive.tsv) 有归档文件的摘要，只要有一个不同，工具就会停止。

| 导出文件 | 读法 |
|---|---|
| `summary.tsv` | 入口点 RVA 差为 −319 字节。三个区段在同一 RVA 上有 379,298 / 2,772,108 字节相同。 |
| `entries.tsv` | 两侧的十六进制虚拟地址、带符号字节差和一条最长严格递增子序列（LIS）的成员标记。5,803 个非零差值共有 321 种，排除了整体平移。 |
| `references.tsv` | 按绝对操作数相对前一个配对入口的偏移进行比对。20,979 处中，位置相同 2,408 处，值相同 2,684 处，两者都相同 514 处。不含相对调用。按这张表和 `data/r464/fpair_extended.tsv` 里全部函数和异常处理片段的起点计算，6,231 个函数里只有 3,313 个含有这样的操作数或是它的目标，所以即使操作数全部吻合，也不能证明所有入口都吻合。 |

两组入口样本均排除异常处理片段。配对表的前几列是初步配对，其中 6,004 对有 289 对同址，LIS 长度为 5,493。补全后的列在输出里称为 `439`，有 6,231 对，LIS 长度为 5,709。按成品地址排序后，从样本数减去原版地址的严格 LIS 长度，分别得到 511 和 522 项移动。这些数字和第 423 轮的对照见[进度表](../ML-Progress.zh-CN.md#从第-423-轮到第-464-轮有什么变化)。

## 比较自己的一般构建

请使用[构建工具](build.zh-CN.md)和[配对工具](verification.zh-CN.md)各自输出的文件夹名。下面以 `work/build` 和 `work/pair-build` 为例。如果已经运行过 [check_build.py](build.zh-CN.md#检查你的构建)，其中的 `pairing` 那一步就是第一条命令，不用重做。这里的比较不能代替那项检查。

```powershell
python -I -B -X utf8 tools/verify/pair_all.py --build work/build
python -I -B -X utf8 tools/ml5/measure.py --build work/build --pairs work/pair-build --write
```

使用 `--build` 时，工具读取原版、你构建的两份映像和链接映射表、配对结果以及已公布的基线数字。这种模式不需要归档的构建映像。省略 `--pairs` 时，它会在 `work/pair-build*` 中按上述四个输入的 SHA-256 查找对应的结果。多个结果不一致时，请指定一个。旧版配对工具没有记录扩展表的摘要。如果看到这条警告，请重新配对。

- `comparison.tsv` 并排列出本次和归档数据的计数及样本大小。`first_` 和 `extended_` 分别把本次初配和扩展配对与 426、439 列比较。最长递增子序列只统计已匹配的入口，排除异常处理片段。比较命中数或移动数之前，请先比较覆盖范围。如果全部函数都已配对，`outside_groups_same` 和 `outside_groups_moves` 会给出不算 273 组[相同函数](folding.zh-CN.md)的数字，共 5,958 个入口。看进展以它们为准，因为任何小改动都可能改变这些组的取舍。在归档的构建里，5,958 个中有 420 个和原版同址，373 个需要移动。每个区段只比较两份文件在相同 RVA 上都有文件内容的虚拟范围。
- `counts.tsv` 列出已完成的各轮配对。`entries.tsv` 和 `references.tsv` 采用最后一轮可用的配对。`inputs.tsv` 记录配对摘要。`--write` 把这些文件保存到新建的 `work/ml5*` 文件夹。
- 退出码 0 表示测量了完整配对，2 表示只覆盖了一部分，或两个程序不是从同一个函数开始运行。请查看 `incomplete.txt` 和记录跳过的操作数的 `gaps.tsv`。完整配对把两个相邻入口之间的区域归给前一个入口，包括其间的表。配对不完整时，操作数还必须在两边记录的长度以内。未匹配的入口及其操作数会被跳过。工具拒绝冲突的配对。两种退出码都不代表达到 ML5。

## 查看链接过程

地址取决于链接器加载、丢弃和合并了什么，以及先后次序。构建时加上 `--link-log` 会留下详细日志，然后可以把你的链接和归档构建的那一次比较。如果要修改源码，又想让这个文件夹保持原样，请先[制作副本](ml5-attempts.zh-CN.md#从哪里开始)：

```powershell
python -I -B -X utf8 tools/build/build.py --name try-1 --link-log
python -I -B -X utf8 tools/ml5/check_link.py work/try-1
```

[check_link.py](../tools/ml5/check_link.py) 先用 `outputs.tsv` 核对各个文件，这份清单是构建完成时留下的。它还检查日志、映射文件和两个映像是否相符，日志不完整时会停止。如果映射文件里有它无法判断的地址，它会把这些地址打印出来，因为日志可能在那里少了一组。接着列出 19 个数字，旁边是 [ml5-link-r464.tsv](../research/ml5-link-r464.tsv) 里的记录。不指定文件夹时，它用 `data/r464/ml5/link/` 里归档的表重现这些记录。归档的映像没有 `outputs.tsv`。所以对归档文件来说，工具只能说明这些文件彼此相符。

要看细节，请用下面的工具。最后一栏是检查自己的构建时要给的参数：大多数要构建的文件夹 `work/try-1`，有的要它里面 `final/` 的程序。不给这个参数时，工具读取归档的文件。

| 问题 | 工具 | 第 464 轮 | 检查自己的构建 |
|---|---|---|---|
| 加载、丢弃、合并了什么？两次链接差在哪里？ | [link_log.py](../tools/ml5/link_log.py) | 加载 789 个库成员，丢弃 6,554 项，合并 273 组相同的函数 | `work/try-1` |
| 各目标文件带进来的库成员和原版同序吗？ | [load_order.py](../tools/ml5/load_order.py) | 链接行上的目标文件 18 组中有 16 组同序，库成员 94 组中有 64 组同序 | `work/try-1`，看第二个数字要加 `--members` |
| 各个名字得到什么编号？链接器按什么次序加载框架库？ | [name_numbers.py](../tools/ml5/name_numbers.py) | 算出的 97 个成员的次序和日志相同，能确定原版位置的 92 个中有 37 个需要移动 | `work/try-1`，加上 `--object` 可列出一个目标文件的所有名字 |
| 哪些成员在原版里由别的目标文件带进来？ | [load_order.py](../tools/ml5/load_order.py) `--owners` | 358 个中有 5 个 | `work/try-1` |
| 哪些内联函数在原版里来自别的目标文件？ | [inline_owner.py](../tools/ml5/inline_owner.py) | 971 个中有 5 个 | `--build work/try-1`，要先执行 `pair_all.py --build` |
| 各个类的类型数据和原版同序吗？ | [type_order.py](../tools/ml5/type_order.py) | 135 个描述符中有 3 个、671 张表和记录中有 15 个需要移动 | `work/try-1/final/PlantsVsZombies.exe` |
| 一个名字排在目标文件符号表的什么位置？ | [name_order.py](../tools/ml5/name_order.py) | 119 个目标文件的 9,726 个名字全部符合规则 | `--build work/try-1`，加上 `--object` 可列出一个目标文件的名字 |
| 一个目标文件内部的编号要差多少个，差在哪里？ | [name_gaps.py](../tools/ml5/name_gaps.py) | `SexyAppBase` 至少 72 个，`WidgetBuildBase` 至少 6 个 | 目标文件的名字和 `--build work/try-1` |
| 名字的编号改变后，会不会有函数变成另一种写法？ | [name_forms.py](../tools/ml5/name_forms.py) | 已知规则的 19 个函数都是原版的写法。规则来自 873 次链接，其中有一次，这 19 个函数所记录的名字，位置都和这份构建相同 | `work/try-1`，链接之前也能检查。`--objects` 指定新编译的目标文件所在的文件夹 |
| 导入项和原版同序吗？ | [import_order.py](../tools/ml5/import_order.py) | 276 个槽位中 101 个和原版同址 | `work/try-1/final/PlantsVsZombies.exe` |
| 字符串和原版同序吗？ | [string_order.py](../tools/ml5/string_order.py) | 3,548 个中有 100 个需要移动 | `work/try-1/final/PlantsVsZombies.exe` |
| 字符串的位置由哪个函数或变量决定？ | [string_users.py](../tools/ml5/string_users.py) | 规则对 3,587 个字符串全部成立 | `--build work/try-1`，加上字符串的一部分会列出用到它的函数和变量，加上 `--original` 会列出原版的位置 |
| 原版的数据，例如常量、各种表和变量初值，构建里都有吗？ | [constant_data.py](../tools/ml5/constant_data.py) | 都有，也没有多出别的。构建的数据可以分成 199 块。工具把它们照原版的次序排好，让其中的指针指向新的位置，把异常处理函数表重新排序，再补上对齐用的零，结果就和原版的数据逐字节相同，只有调试数据里每次链接都会变的几个字段除外。数据里的指针和代码里的地址，指向的函数、数据和导入函数也都相同。以移动的字节最少来算，其中 79 块需要移动。在游戏和框架的前五个目标文件（`WidgetBuildBase`、`SexyAppBase`、`GraphicsBuild`、`MiscBuildBase` 和 `SoundBuild`）里，要移动的是界面控件的 15 个字符串、`https://` 这个字符串，以及 zlib 和 libjpeg 的一些表 | `--build work/try-1`，要先运行 `pair_all.py --build` |
| 常量表是否都在加载次序决定的位置？ | [table_places.py](../tools/ml5/table_places.py) | 是。30 个目标文件的 80 张表全部符合，原版也一样 | `--build work/try-1` |
| 相同的函数保留了哪一个？ | [fold_replay.py](../tools/ml5/fold_replay.py) | 见[重播说明](folding.zh-CN.md) | 需要先[采集](folding.zh-CN.md#转换已有的快照) |

**不做完整构建就能测试想法。** 一个目标文件里的名字决定它按什么次序带进库成员，也会影响排在它后面的目标文件。扫描会使用一次已完成的构建里的目标文件，链接 64 次。每次加入一个小目标文件，让所有名字的编号再多移动一位。每次链接都在第一次搜索完程序库后停止。`--source` 会先重新编译一个改过的文件。不指定时，扫描用的是旧的目标文件：

```powershell
python -I -B -X utf8 tools/ml5/load_order.py --scan work/try-1 --members
python -I -B -X utf8 tools/ml5/load_order.py --scan work/try-1 --members --source SexyAppFramework/WidgetBuildBase.cpp
```

扫描会列出每一组在哪些位移上和原版同序，而且项目和位移 0 相同。位移 0 就是你的构建，包括 `--source` 重新编译的目标文件。在某些位移上，一部分项目会改由别的目标文件带进来。这样的组已经是另一个问题，所以扫描把这些位移分开列出。在归档的链接里，第一次搜索中，链接行上的目标文件有 18 组，其中 16 组和原版同序。加上 `--members` 是 110 组，其中 78 组同序。上面的表多两组，因为它也计入后面几次搜索。如果某一组只在别的位移上吻合，可能是排在这个目标文件前面的名字数目不对。如果它在任何位移上都不吻合，请先检查这个目标文件内部的名字。这两点都只是有待检验的方向，因为在原版里，某个库成员也可能由别的目标文件带进来。

加上 `--behind` 时，多加的目标文件排在最后一个的后面。库成员的编号接在链接行上全部目标文件之后，所以这样只有库成员的编号会移动。在我们对第 423 轮和第 464 轮的扫描里，链接行上的 18 组在每个位移都保持原来的项目和次序，符合[编号规则](ml5-attempts.zh-CN.md#关于编号已知的事)。第 464 轮的 110 组中，在同一个位移既有位移 0 的项目、又和原版同序的，最多有 79 组。

**不构建也能试算假设。** [name_numbers.py](../tools/ml5/name_numbers.py) 只用目标文件里的名字就能算出框架库的加载次序，约需一秒。你可以用选项询问：如果原版在某处不同，结果会怎样改变。`--add` 在一个目标文件前面多加几个编号，`--without` 去掉一些名字，`--with` 假设目标文件用到某个名字，`--need` 增加一处对库成员的引用，`--names` 从文件读取一批改动，`--original` 让一个目标文件按原版的次序带进成员。`--scan` 会试算 64 个 `--add` 的值，每个值都要重新计算一次，所以下面的命令大约需要一分钟：

```powershell
python -I -B -X utf8 tools/ml5/name_numbers.py --need lawn_cutscene=ImageLib_ImageLib --names data/r464/ml5/names/imagelib-mbcs.tsv --add SoundBuild=15 --scan CryptBuild
```

这条命令的结果见[试过哪些方法](ml5-attempts.zh-CN.md#关于编号已知的事)。不指定文件夹时，工具使用 `data/r464/ml5/names/` 里一般成品的归档表。[name_gaps.py](../tools/ml5/name_gaps.py) 接受同样的假设，但只看一个目标文件的内部。它能算出那里的编号至少要差多少个，得到的是确切的最小值，并打印出一个解。大多数目标文件只需几秒。不加假设的 `SexyAppBase`，有一次约十分钟后得到答案，另一次电脑很忙，用了 23 分钟。工具的每一步都有时限，默认是 300 秒，所以这样的问题要多给时间，例如 `--seconds 1500`。如果先到了时限，工具会打印一个以 `at least` 开头的下限。得到答案之后，工具还会计算 `possible` 一栏。这一步也可能用满时限，那时这一栏显示 `?`。

**可以先看归档的扫描。** `data/r464/ml5/scan/` 里有用第 464 轮目标文件做的 64 次链接的加载记录。下面的命令重新统计这些记录，不需要构建，也不启动链接器：

```powershell
python -I -B -X utf8 tools/ml5/load_order.py --show data/r464/ml5/scan --members
```

在位移 0，110 组中有 32 组和原版不同序，和归档的链接一样。在其他位移，一组要既有位移 0 的项目、又和原版同序，工具才计入。这样的组最多有 79 组，32 组里有 21 组从来没有计入。其中 1 组在某些位移能和原版同序，但项目不同。`name_numbers.py --links data/r464/ml5/scan` 会算出这 64 次链接中框架库的加载次序，并和这份扫描比较。

## 什么证据能改变结论

- **ICF。** 用诊断链接中记录的折叠前状态重播，重现了 273 组和 538 次替换。保留者也可以事先算出来：[fold_plan.py](../tools/ml5/fold_plan.py) 根据一次先导构建，推算换成其他会被丢弃的函数之后的排序输入，第 457 轮的试验构建有 9,623 个名次，全部和它相符。但这需要链接器会丢弃的一切内容，而原版的这部分我们没有。候选数组的其他部分发生变化，包括后来被丢弃的函数，都可能改变同键成员顺序。测试新规则前，优先寻找同一目标构建的排序前候选、丢弃决定和排序键的独立证据。
- **模块顺序。** 寻找原版加载记录或对应的内部框架版本。核对目标前先记录预测，在独立样本上与沿用上次保留者的结果比较。仅凭命中数上升无法判断原因。
- **地址。** 检查第一个错位的数据对象、对齐及所有已观察到的引用。一般成品的只读区段虚拟长度少 16 字节，[ML7 版](../research/r464-ml7/README.zh-CN.md)的则和原版相同，不加小函数时也一样。区段尺寸另按 ML6 跟踪。验证解释时保留原基线。新实验前先读[研究记录](../ML-Progress.zh-CN.md)、[环境](environment.zh-CN.md)和[构建说明](build.zh-CN.md)。
