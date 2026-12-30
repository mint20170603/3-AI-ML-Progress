# 环境

[English](environment.md) | 简体中文

这个文件夹自带编译器、SDK 和反汇编工具。你只需要 Windows、Python 和一个微软运行库。**用 `build.cmd` 做出某一个版本时，连 Python 也不需要：** `ML1`、`ML3`、`ML4`、`ML7`、`ML9` 这五个文件夹里各有一份小型的。这一页说明整个仓库的工具需要什么。如果缺少文件，请先[补上](prerequisites.zh-CN.md)。

## 需要什么

| 项目 | 版本 | 说明 |
|---|---|---|
| Windows | 64 位 | 在 Windows 11 上测试过。编译器和反汇编工具都是 Windows 程序，构建还有一步要用 Windows 的资源函数。 |
| Python | 3.10 或更高 | 用 3.12.2 测试过。所有工具只用标准库。 |
| Visual C++ 2005 运行库 | 8.0.50727.762 或更高 | 编译器自己需要 `MSVCR80.dll` 和 `MSVCP80.dll`。如果没有，请安装 `toolchain/redist/vcredist_x86.exe`。 |
| 磁盘空间 | 约 3 GB | 文件夹本身约 810 MB，其中五个版本各约 100 MB。构建、验证和配对一轮约 550 MB，跑完一遍全部检查约 320 MB。`work/original-db/` 里的原版数据库另需 70 MB，只生成一次。结果会一直留在 `work/`，直到你删除为止。每一份试验用的副本也要另外占用空间。 |
| Git | 任何较新的版本 | 只用于记录改动、[应用补丁](../patches/README.zh-CN.md)，以及改动之后运行 `tools/level_folders.py --write` 和 `tools/manifest.py --write`。 |

不需要安装 Visual Studio、SDK 或 LLVM。即使装了，工具也不会启动它们。编译器会自己启动辅助程序 `mspdbsrv.exe`，它同样来自 `toolchain/`，详见[构建说明](build.zh-CN.md#脚本做了什么)。

## 检查环境

这些说明里的命令都按 PowerShell 的写法写。在仓库根目录运行下面两条命令，它们都不会编译任何东西。

```powershell
python -I -B -X utf8 tools/manifest.py
python -I -B -X utf8 tools/build/build.py --check
```

第一条按大小和 SHA-256 核对 [MANIFEST.tsv](../MANIFEST.tsv) 里的每一个文件，清单里没有的文件只会提示一句。第二条启动编译器、链接器和资源编译器读取版本信息，再检查要编译的源文件和另外几个文件在不在。它会输出十行以 `ok` 开头的结果，最后三行是：

```text
ok      toolchain/vc8sp1/VC/bin/cl.exe: Microsoft (R) 32-bit C/C++ Optimizing Compiler Version 14.00.50727.762 for 80x86
ok      toolchain/vc8sp1/VC/bin/link.exe: Microsoft (R) Incremental Linker Version 8.00.50727.762
ok      toolchain/vc8sp1/VC/bin/rc.exe: Microsoft (R) Windows (R) Resource Compiler Version 5.2.3690.0
```

| 如果看到 | 怎么办 |
|---|---|
| `cannot start: ...`，后面以你的 Windows 语言提到并行配置（side-by-side） | 安装 `toolchain/redist/vcredist_x86.exe`，再检查一次。 |
| `PROBLEM the path of this folder must be short and have only ASCII characters, but no % and no ;` | 把文件夹移到较短、没有这类字符的路径，例如 `D:\pvz`。这个路径和它里面 `work` 文件夹的路径，都要少于 120 个字符；在级别文件夹里，算的是它自己的路径和它自己的 `work`。编译器写汇编清单时不会原样保留 `%` 和 ASCII 以外的字符，而检查构建时要在清单里找这个路径。`;` 则在编译器读取的变量里用来分隔文件夹。 |
| `missing: ...` | 对照清单检查，再看[缺少的文件从哪里来](prerequisites.zh-CN.md)。 |

## toolchain/ 里有什么

| 文件夹 | 内容 | 来源 |
|---|---|---|
| `vc8sp1/` | 编译器 `cl` 14.00.50727.762、链接器 8.00.50727.762、资源编译器、C 和 C++ 运行库及其源码，以及随附的 Platform SDK | Visual Studio 2005 Professional 英文版，加 Service Pack 1（KB926601） |
| `redist/` | 同一版本的运行库安装程序，以及供参考的单独运行库文件 | 同一套安装 |
| `llvm15/` | `llvm-objdump` 和 `llvm-readobj` 15.0.0 及其库文件 | i686 版的 LLVM-MinGW，取自安装好的 [AsmVsZombies](https://github.com/vector-wlc/AsmVsZombies) 2 的 `MinGW/bin` 文件夹 |
| `python/` | 放进五个级别文件夹的那份小型 Python。这里的工具不使用它。 | 64 位 Windows 版的 [Python](https://www.python.org/) 3.12.2。我们去掉了工具用不到的部分，把标准库放进 `python312.zip`，并写了指定这个文件的 `python312._pth` |

每个级别文件夹都有自己的 `toolchain/`，里面是构建时会读取的 218 个 `vc8sp1/` 文件和运行库安装程序，都是这里的文件的副本。

**版本很重要。**

- 没有 Service Pack 1 的 Visual Studio 2005 会生成不同的机器码。
- 比较工具读取 `llvm-objdump` 输出的文字。其他版本可能用不同的写法表示操作数。要重现已公布的数字，请使用 15.0.0。

## 设置

所有路径都在 [tools/config.json](../tools/config.json) 里，以仓库根目录为起点。五个级别文件夹各有自己的设置，`build.cmd` 总是使用那一份。仓库可以放在任何文件夹，只要路径少于 115 个字符，全是 ASCII 字符，而且没有 `%` 和 `;`。路径里可以有空格。放在其他文件夹里（例如名字带汉字的），可以核对随附的文件，但不能构建，`check_all.py` 的 `toolchain` 一步也会因为路径而失败。如果要使用别的文件，请复制 `config.json`，修改副本，再用环境变量 `REPO_CONFIG` 指向它：

```powershell
$env:REPO_CONFIG = "D:\pvz\work\my-config.json"
```

里面的文件夹请用 `/` 书写，例如 `D:/pvz/ML4/src`。只要设置了这个变量，`build.py` 和检查工具一开始就会提示用的是哪份设置和源码。把这个变量设为空就会恢复正常设置。[试验副本](../tools/ml5/trial_copy.py)有自己的设置，在那里工作之前请先清除这个变量。验证一次构建时，请使用构建当时的设置。依赖固定输入的结果仍然只对那些输入有效。有几个工具发现输入的 SHA-256 不对时会停止。

构建脚本只把少数系统变量以及 `toolchain/` 和源码的文件夹传给编译器。你自己终端里的 `INCLUDE`、`LIB` 和 `PATH` 不会有影响。

## work 文件夹

工具把结果写在 `work/` 里，`build.cmd` 则写在所属级别文件夹的 `work/` 里。Git 会忽略这些文件夹，你可以随时删除。如果把 `work` 设成仓库里的另一个文件夹，请确认 Git 也会忽略那个文件夹。在这些说明的步骤里，只有八条命令会改动别处的文件：`manifest.py --fill` 补上缺少的文件，`manifest.py --write` 更新 `MANIFEST.tsv` 和每个级别文件夹里的清单 `package.tsv`，`level_folders.py --write` 更新级别文件夹里的副本、你的改动涉及的 `research/` 和 `patches/` 里的补丁和表，以及这些文件在 `MANIFEST.tsv` 里的记录，`check_tables.py --write` 更新 `docs/address-tables/data/` 里的一张表，`compare_sources.py --write` 更新 `sources/` 里的表，`extract_resources.py` 写入你指定的文件夹，`trial_copy.py` 在仓库之外建立新文件夹，`fold_fill.py` 改动这种副本里的 `src/`。命令里的 `-B` 让 Python 不把自己的缓存写进 `tools/`。工具不会写进已有的结果文件夹：同一个工具跑第二次会建立 `verify-2`，第三次是 `verify-3`。唯一的例外是 `work/original-db/`，它是原版的一组数据库，只制作一次，之后重复使用。工具在使用前会检查它。如果某个输入、工具或其中的文件变了，就会重新制作。

下一步：[运行检查](verification.zh-CN.md)或[构建一般成品](build.zh-CN.md)。
