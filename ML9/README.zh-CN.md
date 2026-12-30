# ML9：一个文件夹，从源码到程序

[English](README.md) | 简体中文

用这个文件夹，可以从源码做出《植物大战僵尸》1.0.0.1051 的一个版本。源码、编译器、工具和游戏文件都在里面，构建不会用到文件夹以外的东西。所以可以只复制这一个文件夹，放到别处单独使用。本项目的完整仓库 `3-AI-ML-Progress` 里还有和原版的比较，以及研究内容。ML 是匹配等级（Matching Level）的缩写，从 ML0 到 ML9，说明一个程序和原版有多接近。

**这一版是 ML9，逐位完全一致。** 完成的程序和原版逐字节相同。单靠编译器做不到这一点：先做出 ML7 版，它和原版只差构建字段和发行商的签名，再由工具从 `original/popcapgame1.exe` 复制这 5,463 个字节，其中绝大部分是签名。

## 做出程序

1. 把文件夹放在较短的路径，例如 `D:\pvz\ML9`。路径要少于 115 个字符，全是 ASCII 字符，而且没有 `%` 和 `;`。
2. 双击 `build.cmd`，需要一到三分钟。
3. 看最后几行。那里写着你的程序在哪个文件夹：第一次是 `work\product`，再次构建时是 `work\product-2`，依次类推。游戏需要的其他文件也已经复制过去。

| 最后几行写着 | 意思 |
|---|---|
| `It is the ML9 product` | 程序正确，SHA-256 和原版相同。 |
| `IT IS NOT THE ML9 PRODUCT` | 构建完成了，但做出来的程序不一样，所以没有进行最后一步，程序里没有取自原版的字节。改过 `src/` 之后这是正常的。 |
| `PROBLEM` | 缺少某样东西，或者条件不合适。那一行写了是什么。 |
| `failed` | 构建中途有一步停下了。那几行写了日志在哪里。 |

在终端里，`.\build.cmd --check` 只检查文件和编译器，不做构建，这时退出码 0 只表示可以开始构建。`.\build.cmd --jobs 2` 会减少同时运行的编译器。没有加选项时，窗口最后会等你按一个键。构建之后，程序正确时退出码是 0，不正确时是 1。选项写错时是 2，完全找不到 Python 时是 9009。每次构建都会在 `work` 里新建文件夹，约需 200 MB。不再需要时可以删除 `work`。如果 Windows 不让删除，或者不让移动这个文件夹，请等大约十分钟，因为编译器的一个辅助程序会比构建晚结束。

## 需要什么

- 64 位的 Windows。我们只在一台 Windows 11 电脑上测试过。
- Visual C++ 2005 的运行库，因为编译器自己要用它。很多电脑里已经有了。如果 Windows 提示并行配置（side-by-side）不正确，请安装 `toolchain\redist\vcredist_x86.exe`，再重新开始。这个文件取自 Visual Studio 2005，没有数字签名，所以 Windows 可能会发出警告。

不需要 Visual Studio、Python 或网络。

## 文件夹里有什么

| 名称 | 内容 |
|---|---|
| `build.cmd` | 开始构建 |
| `src/` | 这一版的完整源码 |
| `toolchain/` | 构建时会读取的编译器文件，以及它的运行库安装程序 |
| `python/` | 给工具用的一份小型 Python |
| `tools/` | 工具。`build.cmd` 启动 `make.py`，由它使用其他工具。 |
| `product/` | 我们做好的程序和游戏文件 |
| `original/`、`expected/` | 原版的程序和关于它的两张表，用于最后一步。工具只把这个程序当作数据读取，从不启动它。 |
| `docs/` | 原版的函数表和内存指针表，这一版的地址和原版相同。有几个链接指向完整仓库里的其他表，只有这一个文件夹时打不开。 |
| `licenses/` | PopCap Games Framework 的许可证 |
| `package.tsv` | 这个文件夹里的全部文件，附大小和 SHA-256；不含它自己和 `work/` 里的内容 |

## 游玩

可以启动 `product` 或 `work\product` 里的 `PlantsVsZombies.exe`。这里的工具从不启动它。它和已安装的游戏使用同一份存档和设置：文件夹 `C:\ProgramData\PopCap Games\PlantsVsZombies\userdata`，以及注册表的 `HKEY_CURRENT_USER\Software\PopCap\PlantsVsZombies`。如果你平时也玩已安装的游戏，**请先备份存档**。同一时间只能运行一份。

`product` 里的程序和原版逐字节相同，是同一个文件，所以我们没有另外启动它来测试。

## 修改源码

修改 `src/` 里的文件，再启动 `build.cmd`。修改之前请先把 `src/` 复制到别处，因为这个文件夹里没有别的地方存着原来的内容。`build.cmd` 会先列出和 `package.tsv` 不同的文件，最后说明你的程序是否仍是这一版：只改注释通常没有影响，改代码通常就会不同。新加的 `.cpp` 文件还要在 `tools/build/units.tsv` 里加一行，那里按链接次序列出要编译的全部文件。如果是游戏的文件，这一行是 `image`、`game` 和它在 `src/` 里的路径，中间用制表符隔开，而且文件要以 `#include "Precompile.h"` 开头。文件里只要有 ASCII 以外的字符，例如中文注释，就请存成带字节顺序标记（BOM）的 UTF-8。没有这个标记时，编译器可能漏掉代码。`build.cmd` 在构建前会查找这样的地方。

在完整的仓库里，这份源码由工具用 `ML4/src/` 和 `research/` 里的一个补丁做成，ML7 和 ML9 共用这个补丁。所有版本都要有的改动写在 `ML4/src/`；如果只有 ML7 和 ML9 要有，就改这份副本。两种情况的命令都在仓库的 `docs/build.zh-CN.md`。

## 如果缺少文件

只要提交的是完整的仓库，这个文件夹的文件就全部在 Git 里，克隆里也都有。如果缺了一些，请从取得这个文件夹的地方再拿一次。如果拿不到，例如有人转发时去掉了游戏或编译器，就用你自己的文件补上。请先安装 Python 3.10 或更高版本。下面的命令会列出缺少什么：

```powershell
python -I -B -X utf8 tools/manifest.py
```

你需要英文版 1.0.0.1051 的游戏、Visual Studio 2005 Professional 英文版加 Service Pack 1，以及上游项目。请把下面命令里的文件夹换成你自己的：

```powershell
git clone -c core.autocrlf=input https://github.com/ruslan831/PlantsVsZombies-decompilation D:\upstream
git -C D:\upstream checkout --detach 325b2229a7225d73870bb69322eefcda3a45bf8d
python -I -B -X utf8 tools/manifest.py --fill "D:\Games\Plants vs. Zombies" "C:\Program Files (x86)\Microsoft Visual Studio 8" "D:\upstream"
python -I -B -X utf8 tools/build/extract_resources.py "D:\Games\Plants vs. Zombies\popcapgame1.exe" src
.\build.cmd --check
```

`--fill` 按大小和 SHA-256 寻找缺少的文件，复制到这里，不会替换已有的文件。只要还缺任何文件，它的退出码就是 1。下一条命令会做出源码的资源文件，其余的没有也能构建：

- 没有 `python/` 时，`build.cmd` 使用你安装的 Python。
- 没有 `product/` 里的其他文件时，仍会做出程序并比较，但程序不能运行。
- 没有 `docs/` 时，只是少了两张供查阅的表。

## 来源和条款

每一部分都适用作者原有的条款。公开其中任何一部分之前，请先自行确认。

| 部分 | 来源和条款 |
|---|---|
| 游戏：`original/`、`product/` 和 `src/` 里的五个资源文件 | 英文版 1.0.0.1051。权利归原权利人所有。 |
| `src/` | 以[上游项目](https://github.com/ruslan831/PlantsVsZombies-decompilation)为基础，由本项目修改。上游的 MIT 许可证在 `src/LICENSE.txt`，里面没有填写姓名和年份。这些代码由游戏程序还原而来，这不改变游戏的权利。 |
| `src/` 里的 PopCap Games Framework | `licenses/PopCap-Games-Framework-License.txt` |
| `src/` 里的 Independent JPEG Group 程序库、JasPer、libpng、zlib、Ogg、Vorbis、Mersenne Twister 和一个屏幕保护程序库 | 条款在它们的文件旁边，或者在文件开头 |
| J2K-Codec，`src/ImageLib/j2k-codec/` | 取自上游项目。许可证禁止未购买授权者公开分发。 |
| `src/` 里的 DirectX 8 SDK、BASS 和 FMOD | 取自上游项目。没有找到再分发条款。 |
| `toolchain/` | 微软的 Visual Studio 2005，加 Service Pack 1，适用产品自己的许可条款。 |
| `python/` | Python 3.12.2，条款在 `python/LICENSE.txt`。我们去掉了工具用不到的部分，并把标准库放进一个 ZIP 文件。 |
| `docs/` | 本项目的表，以社区的两份表为底本，没有在里面找到许可证。出处见完整仓库的 `SOURCES.zh-CN.md`。 |

> This product includes portions of the PopCap Games Framework, © 2005-2009 PopCap Games, Inc.  All rights reserved. (http://popcapframework.sourceforge.net/).

本项目自己的内容尚未选定许可证，包括对源码的修改、工具和说明文字。
