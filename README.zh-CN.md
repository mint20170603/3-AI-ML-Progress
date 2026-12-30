# 三家会诊匹配进度 3 AI ML Progress

[English](README.md) | 简体中文

这里记录《植物大战僵尸》（Plants vs. Zombies，简称 PvZ）1.0.0.1051 匹配式反编译研究的阶段性成果。目标是还原源码，用原版工具链编译出与原版逐字节相同的可执行文件。本项目用匹配等级（Matching Level，ML）说明构建结果与原版一致到什么程度。

本仓库收录重现和继续这项研究所需的内容：源码、构建和比对工具、测量数据、预期结果，以及中英文说明。**`ML1`、`ML3`、`ML4`、`ML7`、`ML9` 这五个文件夹，各有程序的一个版本和构建它所需的全部内容，** 所以也可以只拿走其中一个。原版游戏、[各个版本的成品](docs/builds.zh-CN.md)、编译器和第三方 SDK 也都在这里。这些在 Git 克隆里都有。如果你的文件夹缺了什么，见[缺少文件时](docs/prerequisites.zh-CN.md)。除非另外写明，各份说明都假定你有完整的文件夹。

## 从这里开始

**想做出某一个版本，** 请打开它的文件夹，例如 `ML4`，双击 `build.cmd`。这需要 64 位的 Windows 和一个很多电脑里已有的微软运行库，不需要 Python 或 Visual Studio。一到三分钟后，你的程序就在那里的 `work\product`。更多说明见该文件夹里的 README，各版本的比较见[各个版本](docs/builds.zh-CN.md)。

**想核对公布的结果，** 请在仓库根目录运行下面的命令。它们需要 Python 3.10 或更高版本，详见[环境说明](docs/environment.zh-CN.md)。

```powershell
python -I -B -X utf8 tools/check_all.py
```

这会用大约三分钟重做全部检查。它不编译任何东西，也不启动游戏。十八个步骤都必须显示 `ok`。如果有几步没有，请看看是不是[缺少文件](docs/prerequisites.zh-CN.md)。

```powershell
python -I -B -X utf8 tools/build/build.py
python -I -B -X utf8 tools/check_build.py work/build
```

这会用整个仓库的工具从 `ML4/src/` 构建一般成品，再和原版比较。如果构建打印的文件夹不是 `work/build`，第二条命令请改用打印的名称。我们用这个文件夹的副本实际做过，见[构建说明的状态](docs/build.zh-CN.md#这份说明的状态)。

| 你想要 | 请看 |
|---|---|
| 做出程序的某一个版本 | 该文件夹里的 README：[ML1](ML1/README.zh-CN.md)、[ML3](ML3/README.zh-CN.md)、[ML4](ML4/README.zh-CN.md)、[ML7](ML7/README.zh-CN.md) 或 [ML9](ML9/README.zh-CN.md) |
| 准备电脑，或解决工具的问题 | [环境](docs/environment.zh-CN.md) |
| 比较各个版本，看各自编了什么 | [各个版本](docs/builds.zh-CN.md) |
| 修改源码，或检查自己的构建 | [构建](docs/build.zh-CN.md) |
| 了解 ML1 版和 ML3 版拿掉了什么 | [ML1 版](research/r464-ml1/README.zh-CN.md)和 [ML3 版](research/r464-ml3/README.zh-CN.md) |
| 了解 ML7 版为了原版的次序加了什么 | [ML7 版](research/r464-ml7/README.zh-CN.md) |
| 查看哪些内容是自编的，各有什么依据 | [自编的项目](docs/builds.zh-CN.md#一般版自编了什么)和[一个公开的游戏移植版](research/port/README.zh-CN.md) |
| 核对报告的等级 | [验证](docs/verification.zh-CN.md) |
| 继续朝 ML5 研究 | [ML5 研究](docs/ml5.zh-CN.md)和[已经试过什么](docs/ml5-attempts.zh-CN.md) |
| 了解源码和注释 | [源码树](docs/source.zh-CN.md) |
| 按地址或名称查找函数、变量、类型或枚举 | [地址表](docs/README.zh-CN.md#地址表) |
| 以 AI 智能体的身份在这里工作 | [AGENTS.md](AGENTS.md) |

## 本项目使用的 AI 智能体

箭头表示本项目的使用顺序。

- GPT 6 Astra → 6.2 Astra → 6.3 Astra
- GPT 6.1 Sol → 6.2 Sol
- Claude Fable 5.2 → Mythos 5.2
- Claude Opus 5.5 → Opus 5.6
- Gemini 4 Argon → 4 Neon
- Gemini 4 Hydrogen → 4 Helium

## 当前状态

**现在的五个版本，分别达到 ML1、ML3、ML4、ML7 和 ML9。** 等级只说明文件和原版有多接近。表里另外列出源码里自编了什么，以及哪些字节取自原版。前四个版本，都是我们的试验里、按[我们的计算方法](docs/builds.zh-CN.md)，达到那一级而自编内容最少的一份：

| 文件 | 等级 | 自编内容 | 制作方法 |
|---|---|---|---|
| `ML1/product/PlantsVsZombies.exe` | **ML1** | 10 项里的 1 项：只用于构建的图标文件 | 用[拿掉其余内容的源码副本](research/r464-ml1/README.zh-CN.md)构建 |
| `ML3/product/PlantsVsZombies.exe` | **ML3** | 10 项里的 8 项 | 用[拿掉另外两项的源码副本](research/r464-ml3/README.zh-CN.md)构建 |
| `ML4/product/PlantsVsZombies.exe` | **ML4** | [10 项](docs/builds.zh-CN.md#一般版自编了什么) | 也就是一般成品，由本项目在[第 464 轮](docs/README.zh-CN.md#用语)用 `ML4/src/` 构建 |
| `ML7/product/PlantsVsZombies.exe` | **ML7** | 10 项里的 7 项，许多[其他自编内容](research/r464-ml7/README.zh-CN.md#哪些是我们写的)，50 个只用来占编号的变量，以及放在 63 个文件里的 928 个小函数 | 用加了[这些内容](research/r464-ml7/README.zh-CN.md)的源码副本构建 |
| `ML9/product/PlantsVsZombies.exe` | **ML9** | 和 ML7 相同 | 在 ML7 文件上用[原版的 5,463 个字节](docs/builds.zh-CN.md#取自原版的字节)换掉构建字段，并补上签名 |

[各个版本](docs/builds.zh-CN.md)列出自编的项目，并说明每个文件核对过什么。

**后续研究以一般成品为准，它在 ML4。** 按项目的配对和地址规范化规则，它的机器码和与位置无关的可执行文件内容已经匹配，程序入口仍比原版低 319 字节。下一步是 ML5，并尽可能用真正的内容代替自编的内容。[ML7 版](research/r464-ml7/README.zh-CN.md)说明源码能接近到什么程度：即使不算其中的小函数，能比较的 6,231 个函数里也有 5,958 个是原版的次序，其余 273 个各代表一组内容相同的函数。但其中有一部分内容是我们写的。[完整进度表](ML-Progress.zh-CN.md)列出各级的证据和限制。

## 十个匹配等级

每升一级，都要满足前面各级的要求。最后一栏按本项目的验收范围，列出达到这一级的版本。

| 等级 | 名称 | 这一级检查什么 | 达到的版本 |
|---|---|---|---|
| ML0 | 游戏体验一致 | 正常游玩时，玩家的体验是否一致？ | 五个都是，前四个是推定的 |
| ML1 | 语义等价 | 在约定的输入和状态下，各函数的行为和相关数据是否一致？ | 五个都是，限约定的范围 |
| ML2 | 实质匹配 | 机器码的差异是否仅限于事先允许的寄存器分配和地址差异？ | ML3、ML4、ML7 和 ML9 版 |
| ML3 | 机器码匹配 | 核对地址所指的对象并规范化地址后，各函数的机器码是否逐字节相同？ | ML3、ML4、ML7 和 ML9 版 |
| ML4 | PE 内容匹配 | Windows 可执行文件（PE）中与位置无关的内容是否也一致，包括数据、导入项、资源和 [Rich 头](docs/README.zh-CN.md#用语)里的计数？ | ML4、ML7 和 ML9 版 |
| ML5 | 地址匹配 | 函数、变量和引用的地址是否都与原版相同？ | ML7 和 ML9 版 |
| ML6 | 区段布局匹配 | 区段顺序、起始地址、虚拟大小、文件内大小和文件偏移是否也相同？ | ML7 和 ML9 版 |
| ML7 | 规范化二进制匹配 | 除指定的构建和签名相关位置外，整个文件是否逐字节相同，包括填充？ | ML7 和 ML9 版 |
| ML8 | 未签名二进制匹配 | 只排除指定的签名相关位置后，文件是否逐字节相同？ | ML9 版 |
| ML9 | 逐位完全一致 | 两个文件是否等长，每个字节都相同？ | ML9 版 |

前四个文件都能启动并显示主菜单。试玩记录截至第 422 轮，没有找到这几个文件的试玩记录。ML9 文件和原版逐字节相同。ML1 的前提包括有效的时区数据。ML3 按项目规则验收，另一项独立的静态核对仍有 2,376 处引用未定。

## 相邻两级差在哪里？

- **ML0 → ML1**　读档后看到的画面相同，能说明这次试玩的表现。再看读档函数返回什么、把哪些数据写回内存，才能判断它在约定范围内的行为是否一致。
- **ML1 → ML2**　把一个 32 位无符号数加到自身，或把它左移一位，取低 32 位的结果相同。假如只用这个结果，两种写法的行为可以相同。但若编译后一个用加法指令，一个用移位指令，就过不了 ML2。
- **ML2 → ML3**　若只把临时值换到另一个获准使用的寄存器，行为不变，ML2 可以接受。只要这让指令字节发生变化，就过不了 ML3。
- **ML3 → ML4**　即使函数都匹配了，只要程序图标有一个字节不同，资源检查就会发现，ML4 仍过不了。
- **ML4 → ML5**　同一个函数可以放在不同地址。一般成品的入口相对虚拟地址（RVA）是 `0x21EAB3`，原版是 `0x21EBF2`。这一处差异就足以判定未达到 ML5。
- **ML5 → ML6**　即使函数、变量和引用的地址都对上，区段的末尾也可能不同。例如，两份文件中的 `.rdata` 在磁盘上占用的空间相同，但一般成品的虚拟大小比原版少 16 字节。
- **ML6 → ML7**　区段可以从同一位置开始、在同一位置结束，里面的填充字节却不同。两个函数之间只要有一个填充字节不同，就过不了 ML7。
- **ML7 → ML8**　每次构建都会写入新的时间戳（共两处）、新的调试 GUID，以及与文件相符的校验和。若只有这些字段不同，ML7 可以通过，ML8 就不行。ML8 要求两处时间戳和 GUID 都与原版相同。
- **ML8 → ML9**　若只差文件末尾的证书内容，以及随之改变的校验和，ML8 可以通过。ML9 连这部分也要逐字节相同。

ML7 只排除原版固定文件偏移上的 24 个构建相关字节和 5,439 个签名相关字节。ML8 只排除后者，其中包括证书、证书目录和校验和的指定字节。这里比较的是文件内容，不检验数字签名是否有效。

## 文件夹里有什么

构建某一个版本，只用到那个版本自己的文件夹。其余的内容，都是为了和原版比较以及研究。

| 路径 | 内容 |
|---|---|
| `ML1/`、`ML3/`、`ML4/`、`ML7/`、`ML9/` | 各放一个版本：`build.cmd`、源码、编译器、一份小型 Python、构建用的工具、做好的程序和运行所需的文件，以及两张地址表 |
| `ML4/src/` | 一般成品的[源码](docs/source.zh-CN.md)，共 851 个文件。所有版本都要有的改动写在这里，另外四个文件夹的源码由[一个工具](tools/README.zh-CN.md#通用)用它做成。 |
| `original/` | 原版游戏，英文版 1.0.0.1051 |
| `sources/` | 第 464 轮的源码，注释里有项目的工作笔记。五个级别文件夹的构建不需要它，只有核对源码，或者用这一份来构建时才需要。 |
| [`patches/`](patches/README.zh-CN.md) | 本项目对上游项目的修改，每个文件一份补丁 |
| `toolchain/` | 完整的编译器和 SDK、反汇编工具、运行库，以及五个文件夹所用的小型 Python |
| [`tools/`](tools/README.zh-CN.md) | 用于构建、验证和 ML5 研究的程序 |
| `data/` | 工具使用的测量数据，例如函数配对和名称的编号，以及链接器的输出 |
| [`expected/`](expected/README.zh-CN.md) | 预期结果 |
| `research/` | 主要测量的简短记录，[ML1 版](research/r464-ml1/README.zh-CN.md)、[ML3 版](research/r464-ml3/README.zh-CN.md)和 [ML7 版](research/r464-ml7/README.zh-CN.md)的改动，以及和[一个公开的游戏移植版](research/port/README.zh-CN.md)的对照 |
| [`docs/`](docs/README.zh-CN.md) | 说明文件，以及原版的[地址表](docs/README.zh-CN.md#地址表) |
| `licenses/` | 许可证文本 |
| `work/` | 由工具建立，可以删除 |

| 文件 | 内容 |
|---|---|
| [ML-Progress.zh-CN.md](ML-Progress.zh-CN.md) | 匹配等级进度表，数据截至 2026 年 12 月 28 日 |
| [SOURCES.zh-CN.md](SOURCES.zh-CN.md) | 研究的起点、署名、授权情况 |
| [AGENTS.md](AGENTS.md) | 给 AI 智能体的简短说明（英文） |
| [MANIFEST.tsv](MANIFEST.tsv) | 每个文件的大小、SHA-256、类别，以及 Git 是否收录 |

所有说明都有英文和简体中文两个版本，只有 `AGENTS.md` 是英文。

## 这些检查能证明什么

工具比较的是文件，所以 ML3 到 ML9 的结果你都可以自己重做。ML0 需要试玩，ML1 以列明的假设为前提。ML3 的部分结果用到了我们记录的人工判断，另有 2,376 处引用未定。[验证说明](docs/verification.zh-CN.md)写明了哪些由工具确认，哪些需要你自己判断。

## Git 不收录的部分

- 存放工具输出的文件夹，主要是各个 `work/`
- Windows、编辑器和 Python 自己写的文件

规则写在 [.gitignore](.gitignore) 里。`MANIFEST.tsv` 列出的文件，克隆里全部都有，也包括其他作者的部分，例如游戏、编译器、Python 和第三方库。各部分的来源和条款见 [SOURCES.zh-CN.md](SOURCES.zh-CN.md)，转发其中任何一部分之前，请先自行确认。本项目自己的内容还没有选定许可证。
