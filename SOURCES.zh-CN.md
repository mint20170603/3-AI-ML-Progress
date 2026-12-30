# 来源与声明

[English](SOURCES.md) | 简体中文

## 研究的起点

- 上游项目：[ruslan831/PlantsVsZombies-decompilation](https://github.com/ruslan831/PlantsVsZombies-decompilation)。
- 本研究以上游 `master` 分支的提交 [`325b2229a7225d73870bb69322eefcda3a45bf8d`](https://github.com/ruslan831/PlantsVsZombies-decompilation/commit/325b2229a7225d73870bb69322eefcda3a45bf8d)（UTC 2026 年 9 月 19 日）为基线。我们核对过自己手中的这份副本：全部 7,330 个文件的路径、字节数和 Git blob ID 均与该提交的记录相符。这份副本不在本文件夹里。上游项目里也有游戏的文件，例如 `main.pak`，没有找到允许转发它们的条款。
- 据上游 [README](https://github.com/ruslan831/PlantsVsZombies-decompilation/blob/325b2229a7225d73870bb69322eefcda3a45bf8d/README.md)，这最初是 kopie（[rspforhp](https://github.com/rspforhp)）的项目。
- 截至基线，上游共有 26 次提交。GitHub 把作者名 `ruslan831` 和 `RusMus` 都关联到账号 `ruslan831`。其余 15 次提交来自 [PR #4](https://github.com/ruslan831/PlantsVsZombies-decompilation/pull/4)，作者名是 `Kilo`，没有关联任何 GitHub 账号。
- 上游 [`LICENSE.txt`](https://github.com/ruslan831/PlantsVsZombies-decompilation/blob/325b2229a7225d73870bb69322eefcda3a45bf8d/LICENSE.txt) 采用 MIT 许可证文本。版权行中的年份和权利人仍为占位符。副本见 [ML4/src/LICENSE.txt](ML4/src/LICENSE.txt)。

本项目独立进行，不代表上游项目。[ML4/src/](docs/source.zh-CN.md) 以上游源码为基础。与基线提交相比，本项目修改了 161 个文件，新增 23 个，删除 2 个，都列在 [patches/](patches/README.zh-CN.md) 里。`ML4/src/` 中另有取自游戏程序的四个资源文件，见[怎样重新做出它们](docs/prerequisites.zh-CN.md#补上文件)。第五个是光标，上游项目里也有。`ML1`、`ML3`、`ML7` 和 `ML9` 文件夹里是这份源码的副本，各有[或多或少的改动](docs/builds.zh-CN.md)。

## `src/` 中的第三方组件

以下部分由其他作者编写，各自适用原有的条款。`ML1`、`ML3`、`ML4`、`ML7`、`ML9` 五个文件夹里的源码都包含这些部分，链接指向 `ML4` 里的文件。

| 组件 | 在 `src/` 中的位置 | 条款 |
|---|---|---|
| PopCap Games Framework | `SexyAppFramework/` 的大部分，`ImageLib/` 和 `PakLib/` 的一部分 | [PopCap Games Framework License](licenses/PopCap-Games-Framework-License.txt)。上游项目和本项目修改过其中一些文件。 |
| Independent JPEG Group 程序库 | `ImageLib/jpeg/` | [readme](ML4/src/ImageLib/jpeg/readme)。[ansi2knr.c](ML4/src/ImageLib/jpeg/ansi2knr.c) 内另有自己的条款。 |
| JasPer | `ImageLib/jpeg2000/` | [LICENSE](ML4/src/ImageLib/jpeg2000/LICENSE) 和 [COPYRIGHT](ML4/src/ImageLib/jpeg2000/COPYRIGHT) |
| libpng | `ImageLib/png/` | [license](ML4/src/ImageLib/png/license) |
| zlib | `ImageLib/zlib/` | [readme](ML4/src/ImageLib/zlib/readme) |
| Ogg 和 Vorbis | `SexyAppFramework/ogg/` | [COPYING](ML4/src/SexyAppFramework/ogg/COPYING)。本项目修改过 `mdct.c`。 |
| Mersenne Twister | `SexyAppFramework/MTRand.cpp` | [该文件](ML4/src/SexyAppFramework/MTRand.cpp)开头的声明 |
| Anders Norlander 的屏幕保护程序库 | `SexyAppFramework/scrnsave.c` | [该文件](ML4/src/SexyAppFramework/scrnsave.c)开头声明属于公有领域。没有一个构建会编译它。 |

框架的许可证要求附上以下声明：

> This product includes portions of the PopCap Games Framework, © 2005-2009 PopCap Games, Inc.  All rights reserved. (http://popcapframework.sourceforge.net/).

许可证文本取自公开发布的框架。上游项目没有附上，所以我们补了一份，只改了换行和字符编码。

## 游戏、编译器和其他部分

构建、检查和研究会用到这些文件。它们全部在 Git 里，所以克隆里也都有。如果缺少文件，见[到哪里找](docs/prerequisites.zh-CN.md)。

| 部分 | 位置 | 文件数 | 来源和条款 |
|---|---|---:|---|
| 游戏 | `original/`、`ML9/original/`、每个 `product/` 里的数据文件、`ML9/product/` 里的程序、每份 `src/` 里的五个资源文件 | 58 | 英文版 1.0.0.1051。资源文件取自游戏程序。ML9 文件和游戏程序完全相同。 |
| DirectX 8 SDK | `src/dx8sdk/` | 830 | 取自上游项目。没有找到再分发条款。 |
| J2K-Codec | `src/ImageLib/j2k-codec/` | 85 | 取自上游项目。许可证禁止未购买授权者公开分发。 |
| BASS | `src/bass.dll`、`src/SexyAppFramework/bass.dll`、`src/SexyAppFramework/bass.h` | 15 | 取自上游项目。没有找到再分发条款。 |
| FMOD | `src/SexyAppFramework/fmod.h` | 5 | 取自上游项目。没有找到再分发条款。 |
| Visual Studio 2005 SP1 | `toolchain/vc8sp1/`、`toolchain/redist/`，以及每个级别文件夹的 `toolchain/` 里取自这两处的一部分 | 3,983 | 微软产品，适用产品自己的许可条款。 |
| Python 3.12.2 | 每个级别文件夹的 `python/`，以及 `toolchain/python/` | 60 | [Python 软件基金会](https://www.python.org/)。旁边的 `LICENSE.txt` 有 Python 和随附程序库的条款。我们去掉了工具用不到的部分，把标准库放进一个 ZIP 文件，并写了指定它的文件。 |
| LLVM 15.0.0 | `toolchain/llvm15/` | 5 | [Apache License 2.0 with LLVM Exceptions](licenses/LLVM-LICENSE.txt) |
| 一般成品和链接器输出 | `ML4/product/` 里的 `PlantsVsZombies.exe`，以及 `data/r464/` 里的程序、映射文件和汇编清单 | 4 | 本项目用第 464 轮的源码构建，包含上述组件的代码。这些程序里还有游戏的图标和光标。 |
| ML1、ML3 和 ML7 版 | `ML1/product/`、`ML3/product/` 和 `ML7/product/` 里的 `PlantsVsZombies.exe` | 3 | 本项目用改动过的源码副本构建，见[各个版本](docs/builds.zh-CN.md)。包含的组件和一般成品相同。 |
| 归档的源码 | `sources/` | 2 | 本项目的文件。`r464-exact.zip` 的注释里有内部笔记，另附一张清单。 |
| 地址表 | `docs/address-tables/`，以及每个级别文件夹的 `docs/` | 30 | 本项目的文件，以社区的两份表为底本，见[下文](#地址表的来源)。 |

以 `src/` 开头的路径，指五个级别文件夹里各自的这个文件夹。公开其中任何一部分之前，请先自行确认相关条款。

## 只作参考的来源

这些来源只当作证据，我们没有为此从中复制代码。前两个用于[界面控件的更长清单](docs/ml5-attempts.zh-CN.md#界面控件的更长清单)。

- 框架 1.2 版的[一个公开副本](https://github.com/sandboxmo-de/SexyAppFramework-v1.2/tree/3f57764c939444ad3a9bae6d81bc4e0b42732d81)。其中的 `WidgetBuild.cpp` 列出了源文件的名称，但这个副本没有附上其中几个。它的项目文件是 [ImageLib 的字符集](docs/ml5-attempts.zh-CN.md#imagelib-和字符集)的证据。
- 框架较新版本的一个[公开 C# 移植版](https://github.com/bombzj/pam-viewer-cs/tree/6e64b9441082332af3b083b679ccdc81903d3f71/SexyFramework/WidgetsLib)，在一个动画查看器的仓库里。它没有许可证，所以请不要复制它的代码。
- 一个[公开的 C# 版游戏](https://gitee.com/qutezsy001/plants-vs-zombies-dot-net)。它的说明文件写着，代码来自一个旧的手机版。[单独的一页](research/port/README.zh-CN.md)列出了我们从中得到的线索。那个项目有 MIT 许可证，但游戏内容的权利归原权利人所有。

## 地址表的来源

[地址表](docs/README.zh-CN.md#地址表)列出函数、变量、类型和枚举，更正并补全了别人为同一个游戏版本做的两份表：

- `原版函数 v3.733.xlsx`，一份函数表，有地址、参数和中文说明。SHA-256 是 `aac6fd524ecb39f83400304f5de22be326ccf85b044516bdec5c845a44d14c52`。
- `内存基址.txt`，一份内存地址和偏移的清单，有中文说明。SHA-256 是 `1b1387ce401cf8ad2d28d84ccdd5894a91beb153a7d1eecabd4964e5eee58a4f`。

许多中文名称和说明来自这两个文件。我们没有在里面找到许可证，这两个文件也不在这个文件夹里。我们补上的地址、名称和类型，来自本项目的源码、原版程序和测试版的调试信息。哪一部分来自哪里，见[数据的说明](docs/address-tables/data/README.zh-CN.md)的最后一节。

## 权利声明

- 游戏及其中的程序、图像、音频等内容，权利归原权利人所有。源码由游戏程序还原而来。`data/` 中的表记录从游戏程序测得的地址、长度等事实。`data/r464/` 里还有一般成品的基准映像、链接映射表和汇编清单。这些都不改变上述权利。
- 上游的 MIT 许可证不能决定游戏权利人和上述组件作者的权利。
- 本项目自己的内容尚未选定许可证，包括对源码的修改、工具、数据和说明文字。上文的 MIT 许可证指上游项目的许可证。
