# 缺少文件时

[English](prerequisites.md) | 简体中文

**Git 克隆里的文件是齐全的，** 所以可以直接开始。我们在本机提交后，把克隆和 ZIP 压缩包都和完整的文件夹比较过，所有文件都相同。本页写给缺了文件的文件夹，例如有人转发时去掉了游戏或编译器。如果只想补齐 `ML1`、`ML3`、`ML4`、`ML7`、`ML9` 中的一个，请改看那个文件夹的 README：用的是同样的命令，需要的文件较少。

## 看看缺什么

```powershell
python -I -B -X utf8 tools/manifest.py
```

这个工具会把文件夹和 [MANIFEST.tsv](../MANIFEST.tsv) 对照。清单列出每个文件的大小、SHA-256 和类别。`git` 一栏全部是 `yes`，因为它们都随仓库提供。所以缺少文件时，请先从取得这个文件夹的地方再拿一次。如果拿不到，再照下面几节用你自己的文件补上。

## 文件从哪里来

表里的文件数属于一个例子：一个缺少表中全部 5,080 个文件的文件夹。有些类别在清单里的文件更多，例如 `source`。

| 清单里的类别 | 文件数 | 位置 | 来源 |
|---|---:|---|---|
| original game | 32 | `original/`、每个级别文件夹的 `product/`，以及 `ML9/original/` 里的一份副本 | 你自己的英文版 1.0.0.1051。程序 `popcapgame1.exe` 的大小是 3,007,800 字节，见 [samples.tsv](../expected/samples.tsv)。 |
| compiler | 3,973 | `toolchain/vc8sp1/`，其中 218 个文件在每个级别文件夹里也各有一份 | Visual Studio 2005 Professional 英文版，加 Service Pack 1（`VS80sp1-KB926601-X86-ENU.exe`） |
| compiler runtime | 10 | `toolchain/redist/`，以及每个级别文件夹里的安装程序 | 同一套安装。系统里已经装好的运行库也可以用。 |
| disassembler | 5 | `toolchain/llvm15/` | 安装好的 [AsmVsZombies](https://github.com/vector-wlc/AsmVsZombies) 2 的 `MinGW/bin` 文件夹。里面是 i686 版的 LLVM-MinGW，LLVM 版本为 15.0.0。[LLVM-MinGW 20220906](https://github.com/mstorsjo/llvm-mingw/releases/tag/20220906) 的 LLVM 版本相同，但我们没有比较过其中的文件。 |
| DirectX 8 SDK | 830 | 每个级别文件夹的 `src/dx8sdk/` | [上游项目](../SOURCES.zh-CN.md)，去掉 `src/` 后路径相同 |
| J2K-Codec | 85 | 每个级别文件夹的 `src/ImageLib/j2k-codec/` | 上游项目，去掉 `src/` 后路径相同 |
| BASS、FMOD | 20 | 每个级别文件夹的 `src/` 和 `src/SexyAppFramework/` | 上游项目，去掉 `src/` 后路径相同 |
| source | 25 | 每个级别文件夹的 `src/` | 从你自己的游戏中提取，见下文 |
| Python | 60 | 每个级别文件夹的 `python/`，以及 `toolchain/python/` | 如果你安装了 Python 3.10 或更高版本，构建就不需要它，因为 `build.cmd` 会改用你安装的那一个。十个文件里有两个是我们自己做的。 |
| regular build、linker output | 4 | `ML4/product/`、`data/r464/` | 无法重新制作出相同的文件。请用自己的[构建](build.zh-CN.md)代替，见下文。 |
| ML9 file | 1 | `ML9/product/` | 它和 `popcapgame1.exe` 完全相同，所以下面的命令会直接复制。也可以用自己的 ML7 构建[重新制作一份](builds.zh-CN.md#取自原版的字节)。 |
| plain build、trial build | 3 | `ML1/product/`、`ML3/product/`、`ML7/product/` | 不需要。可以[重新做一份](builds.zh-CN.md#自己制作)。 |
| archived source | 2 | `sources/` | 级别文件夹的构建不需要它们，因为一般成品是用 [`ML4/src/`](source.zh-CN.md) 做成的。只有 `compare_sources.py`，以及用这份源码来构建时才需要。请从这个仓库的另一份副本里取得。 |
| address tables | 30 | `docs/address-tables/`，以及每个级别文件夹的 `docs/` | 构建和检查构建都不需要它们。请从这个仓库的另一份副本里取得，这里的工具只能重新做出 ML7 和 ML9 里的副本。 |

## 补上文件

先获取上游项目。请保持换行符不变，并切换到本项目的起点版本：

```powershell
git clone -c core.autocrlf=input https://github.com/ruslan831/PlantsVsZombies-decompilation D:\upstream
git -C D:\upstream checkout --detach 325b2229a7225d73870bb69322eefcda3a45bf8d
```

接着指定存放这些文件的文件夹。工具按大小和 SHA-256 寻找缺少的文件，所以名称和子文件夹都不重要。它只复制内容和记录完全一致的文件，不会替换已有文件，也不会改动其他文件夹。指定的文件夹都必须存在。手边还没有的可以先不写，之后再运行一次。如果只能使用内容不同的文件，例如另一份反汇编工具，请手动复制，`manifest.py` 会把它列为改过的文件。上游项目里也有游戏的文件，例如 `main.pak`，工具会在那里找到它们。没有找到允许转发它们的条款。

```powershell
python -I -B -X utf8 tools/manifest.py --fill "D:\Games\Plants vs. Zombies" "C:\Program Files (x86)\Microsoft Visual Studio 8" "D:\AsmVsZombies\MinGW\bin" "D:\upstream"
```

只要还缺任何文件，这条命令的退出码就是 1。如果原来缺了表里的全部内容，现在还缺这些：只有这个仓库才有的地址表、小型 Python 和另外九个文件，以及五个资源文件里的四个。第五个资源文件 `Cursor13.cur` 在上游项目里就有。所以退出码 1 不表示复制失败。最后从游戏中提取资源文件，第二条命令把它们复制到另外四份源码里：

```powershell
python -I -B -X utf8 tools/build/extract_resources.py original\popcapgame1.exe ML4/src
python -I -B -X utf8 tools/manifest.py --fill ML4\src
```

如果上面的来源都齐全，现在只缺地址表、小型 Python 和另外九个文件，也就是 `sources/` 的两个文件、ML9 以下的四份成品，以及链接器输出的三个文件。所以 `manifest.py` 的退出码仍然是 1。我们用一个缺了表里全部内容的文件夹测试过这个过程。做完之后，每个级别文件夹里的 `build.cmd` 都能用。

## 没有归档构建时

新的构建有不同的时间戳和调试 GUID，所以 SHA-256 一般和记录不同。不过 [products.tsv](../tools/build/products.tsv) 还记录了每份成品不计这些字段的 SHA-256。没有我们的程序时，`build.cmd` 和 `build.py` 会改用这份记录比较，所以仍能知道你的程序和我们的是否相同。想进一步核对，请构建一般成品，再检查自己的文件。[trial_copy.py](../tools/ml5/trial_copy.py) 也能用，所以 ML1、ML3 和 ML7 版同样可以自己构建：

```powershell
python -I -B -X utf8 tools/build/build.py
python -I -B -X utf8 tools/check_build.py work/build
```

构建会以 `PASS` 结束。`check_build.py` 完成 ML3 和 ML4 的全部静态检查，并把你的构建里的全部函数和原版配对。另一条命令比较它们的地址与次序。文件夹请换成工具打印的名称：

```powershell
python -I -B -X utf8 tools/ml5/measure.py --build work/build --pairs work/pair-build
```

这些命令只需要你的构建、原版和环境。ML5 研究的七个工具连构建也不需要：`load_order.py`、`link_log.py`、`name_numbers.py`、`name_order.py`、`name_gaps.py`、`name_forms.py` 和 `fold_replay.py`。下面这些需要现在仍然缺少的文件，没有时会停止：

- `static_refs.py`，以及不带 `--build` 的 `verify.py`、`pair_all.py` 和 `measure.py`。它们用来重现归档的测量。
- `compare_sources.py`。它要读取 `sources/` 里的压缩包。
- `check_tables.py`。它要读取地址表。
- 不带 `--against` 的 `compare_builds.py`。加上这个选项，就由你自己的一般构建代替归档的那一个：请指定 `check_build.py` 为它建立的文件夹，例如 `work/pair-build`。做试验版之前，请先构建并检查这个一般成品，`trial_copy.py` 就会打印完整的命令。
- 没有指定文件或文件夹的 `check_levels.py`、`release_bytes.py`、`check_link.py`、`map_order.py`、`import_order.py`、`string_order.py`、`type_order.py`、`string_users.py`、`table_places.py`、`inline_owner.py` 和 `constant_data.py`。它们会去看归档的文件，请改为指定你自己的构建。`check_link.py`、`map_order.py`、`string_users.py` 和 `table_places.py` 需要用 `--link-log` 完成的构建，`map_order.py` 要指定它的映射文件和日志。`constant_data.py` 和 `inline_owner.py` 需要 `pair_all.py --build` 的结果。`check_levels.py` 对你的文件只做报告，退出码 0 不代表达到某个等级。

所以在例子里的那个文件夹中，`check_all.py` 的十八步只有五步能通过：`toolchain`、`commands`、`numbers`、`names` 和 `merging`。补上文件之前，能通过的是 `commands`、`names` 和 `merging`。`level folders` 这一步会因为没有小型 Python 而停止，`level_folders.py --write` 也一样。所以如果要[把源码的改动带进其他版本](build.zh-CN.md#把改动带进其他版本)，请从这个仓库的另一份副本里取得 `toolchain/python/`。

## 哪些文件不进 Git

规则写在 [.gitignore](../.gitignore) 里。如果你自己的这份仓库不要转发某一部分，例如某个程序库，请写一条适用于它所有副本的规则，例如 `**/src/ImageLib/j2k-codec/`，再运行 `tools/manifest.py --write`，让 `git` 一栏写明克隆里缺什么。如果 Git 已经收录了它，见[不让 Git 收录某个文件](build.zh-CN.md#不让-git-收录某个文件)。每次提交前请检查文件列表。各组件的条款见 [SOURCES.zh-CN.md](../SOURCES.zh-CN.md)。
