# ML7 版

[English](README.md) | 简体中文

这个版本的全部函数、数据和导入表都在原版的地址上。它达到 **ML7**：和原版不同的只有构建字段和签名。[ML7](../../ML7/README.zh-CN.md) 文件夹里有它的源码、做好的程序，以及重新做出它的 `build.cmd`。[各个版本](../../docs/builds.zh-CN.md)把它和其他版本放在一起比较。

**它不能说明原版的源码是什么样子。** 它在一般版的源码里加了许多我们自己写的内容。程序的函数没有因此改变，链接器也会把这些内容几乎全部丢掉。但它们会影响链接器加载哪些库文件、怎样给名称编号，以及在几个相同的函数里保留哪一个，其他一切的次序也就跟着改变。[哪些是我们写的](#哪些是我们写的)列出了这些内容。

| 文件 | 内容 |
|---|---|
| [changes.patch](changes.patch) | 对 157 个文件的改动，另有 11 个新文件，和 `ML4/src/` 完全吻合。只用它构建，成品是 ML4；不计 273 组[相同的函数](../../docs/folding.zh-CN.md)时，能比较的内容都已经是原版的次序。 |
| [files.tsv](files.tsv) | 这 168 个文件改动前后的 SHA-256，以及增加和删除的行数。新文件的 `before` 一栏是 `-`。其中一个文件是编译单元的清单 `tools/build/units.tsv`。 |
| [functions.tsv](functions.tsv) | 928 个[小函数](#小函数)，每行一个。它位于 ML7 源码中 `file` 第 `line` 行的右大括号后面，行号从 1 开始。`behind` 是在那里结束的函数，`place` 是这个位置在文件里的序号，从 0 开始。几个函数可以在同一个位置。`kind` 是 A、B 或 C。加上它们，把那些组也算进去，6,231 个配对的函数入口就都在原版的地址上。如果 `behind` 里的某个函数不见了，或者函数头变了，这张表会多出一栏 `home`，记下小函数最初所在的函数，见[修改源码](../../docs/build.zh-CN.md#修改源码)。 |
| [kept.tsv](kept.tsv) | 273 组相同的函数里，每一组可以保留的成员。保留的是其中之一，函数就位于 `original`。`not_with` 是另一组的成员，不能和这一个同时保留。这份清单属于这份源码：在一般版里，有两个成员来自别的目标文件。 |

## 检查自己的构建

如果只想得到程序，请用 [ML7](../../ML7/README.zh-CN.md) 里的 `build.cmd`。这里的步骤还会拿它和原版比较，并测量次序。请在副本里做。新文件夹必须在本仓库之外，例如放在仓库旁边，而且事先不能存在。它的路径必须少于 115 个字符，全是 ASCII 字符，而且没有 `%` 和 `;`。

```powershell
python -I -B -X utf8 tools/ml5/trial_copy.py research/r464-ml7 ../r464-ml7
cd ../r464-ml7
python -I -B -X utf8 tools/ml5/fold_fill.py list research/r464-ml7/functions.tsv
python -I -B -X utf8 tools/build/build.py --name ml7 --link-log
python -I -B -X utf8 tools/check_build.py work/ml7
python -I -B -X utf8 tools/ml5/measure.py --build work/ml7
python -I -B -X utf8 tools/ml5/check_link.py work/ml7
python -I -B -X utf8 tools/verify/check_levels.py work/ml7/final/PlantsVsZombies.exe
python -I -B -X utf8 tools/build/final_image.py work/ml7/final/PlantsVsZombies.exe ML7/product/PlantsVsZombies.exe
```

全部命令需要约五分钟，电脑忙时会更久。**`build.py` 会以 `FAIL` 结束，这是正常的，** 因为各个函数的位置和参照成品不同。在它前面必须有 `The build itself is complete.` 这一句。

- **`check_build.py`** 必须打印 `All static checks of ML3 and ML4 passed`。
- **`measure.py`** 打印[最后一张表](#它和原版差多少)的前四项，**`check_link.py`** 打印接着的两项，都必须和表的最后一栏相符。这两个工具打印的数字，凡是名称带 `moves` 的，都必须是 0。
- **`check_levels.py`** 打印那张表的最后两项。在 ML7 那一行，它必须打印 `0 of 3002337 bytes differ`。
- **`final_image.py`** 逐字节比较你的文件和归档的文件。它打印的那一行，末尾必须是 `0 elsewhere`。

我们又构建过一次，那个文件夹里的游戏、编译器和程序库是从别处补上的。两份成品有 23 个字节不同，全部在构建字段和校验和里。

如果[没有我们做好的成品](../../docs/prerequisites.zh-CN.md#没有归档构建时)，请运行 `trial_copy.py` 打印的命令。这时 `build.py` 和一般成品的[记录](../../tools/build/products.tsv)比较。最后一条命令需要归档的文件，所以不在其中；`ML7` 里的 `build.cmd` 可以代替它，会和这个版本的记录比较。

**有些数字看起来像错误，其实是正常的：**

| 你会看到 | 它的意思 |
|---|---|
| `measure.py`：`same_bytes` 是 2,772,124 个里的 2,772,105 个，`.rdata` 是 289,808 个里的 289,789 个 | 少掉的 19 个字节是构建字段：有一个时间戳和 GUID 位于 `.rdata`。有些字节可能碰巧相同，所以这两个数字会相差几个。 |
| `check_levels.py`：ML8 有 23 个字节不同，ML9 有 30 个 | 这些是构建字段，ML9 还包括文件头里和签名有关的字段。这两个数字同样会相差几个。 |
| `check_link.py`：`19 figures, 13 differ from r464` | 工具是和一般版比较，而这个版本本来就应该不同。 |
| `check_link.py`：`kept_as_archive` 是 269 组里的 106 组 | 有 106 组相同的函数，链接器保留的成员和一般版一样。其余各组保留了别的成员，函数因此位于原版的地址。小函数的排列不同时，这个数字也会不同。 |
| `check_link.py`：`discarded` 是 8,573，一般版是 6,554 | 加入的内容，大部分也被链接器丢掉了。 |
| `work/ml7/link.log` 和 `work/ml7/final/link.log`：各有编译器的 698 个警告 | 其中 684 个的编号是 C4717，每个 B 类小函数一个，因为它调用自己。另外 14 个的编号是 C4715，一般版有 13 个这样的警告。 |

如果重复运行某个命令，大部分工具会写到新的文件夹，例如 `work/pair-build-2`。请始终使用它们打印出的名称。`trial_copy.py` 需要一个还不存在的文件夹。`fold_fill.py` 会再次改动副本的 `src/`：它会先去掉那里已有的小函数。

## 被丢掉的内容怎么会移动其余部分？

链接器看到的内容，比留在程序里的多得多。在我们测量过的全部构建里，有三条规则把两者连在一起：

| 什么的次序 | 由什么决定 | 详细说明 |
|---|---|---|
| 库成员，也就是大部分框架代码 | 目标文件里的新名字依次占用编号，没人调用的代码里的名字也一样。链接器寻找库成员的先后，和这些编号除以 64 的余数有关。 | [关于编号已知的事](../../docs/ml5-attempts.zh-CN.md#关于编号已知的事) |
| 字符串、常量、异常表、导入 | 第一次使用。目标文件或函数即使后来被丢掉，也算在内。 | [没有留下指令的代码](../../docs/ml5-attempts.zh-CN.md#没有留下指令的代码) |
| 一组相同函数的成员：只保留其中一个，程序里的函数就在它的位置 | 一种不保证相同键维持原次序的排序。会被丢掉的函数也参加。 | [相同的函数](../../docs/folding.zh-CN.md) |

## 补丁改了什么

这份源码的前身是[第 461 轮试验版](../../docs/README.zh-CN.md#用语)。第 464 轮拿掉了这个版本不需要的内容，留下的也有一部分换了写法。

- **名称、类型和次序。** 测试版 0.1.1.1014 和 0.9.9.1029 的调试信息记录了名称、类型、每个目标文件用到的源文件和行号。只要原版的机器码允许，补丁就照这些记录写：类型、成员、常量和参数的名称，函数的次序，以及文件引入哪些头文件。`CursorPreview.h`、`DataReader.h` 和 `DataWriter.h` 是新文件，但里面的类原来就在别的头文件里。两个测试版不在本仓库里。
- **常量。** 测试版 0.9.9.1029 记录了 179 个普通常量的名称。这份源码把其中 171 个声明为常量，一般版的源码是 143 个。
- **编译单元清单。** 新增 `StackWalk.cpp`，位于 `SeedPacket.cpp` 和 `StoreScreen.cpp` 之间。`TodList.cpp` 不再列入清单，但文件仍在 `src/` 里。
- **界面控件的文件清单。** `WidgetBuildBase.cpp` 多引入四个 `.cpp` 文件。四个文件名都见于公开框架 1.2 版的 `WidgetBuild.cpp`。它另外还引入 `HiddenPlace.h`，见[下文](#哪些是我们写的)。`CursorWidget.cpp` 的内容是公开的，另外三个由我们写成替代品，内容比真正的文件少得多。
- **ImageLib 的字符集。** `ImageLib.cpp` 在 `<tchar.h>` 前面定义 `_MBCS`。[这能解释它的成员次序](../../docs/ml5-attempts.zh-CN.md#imagelib-和字符集)。
- **少了一个函数。** `SexyAppBase.cpp` 去掉了 `UpdateScreenSaverInfo`。在一般版里没有任何代码调用它，公开框架和测试版 0.9.9.1029 则都有它。为第 461 轮的试验，我们试过七种保留它的办法，按计算每一种都会让次序变差。

[一般版的十项自编内容](../../docs/builds.zh-CN.md#一般版自编了什么)在这里变成这样：

| 一般版的项目 | 在这份源码里 |
|---|---|
| `FindStarFruitTarget` 的两个查询、宽字符的 `GetPathFrom`、`ProjectileInitialize` 的变量、`CreditScreen::Draw` 里的一段，以及图标 | 相同 |
| 停顿追踪在 `return;` 之后的代码 | 语句不同，用的是我们较早的写法 |
| `UnusedIntMapOwner` 类 | 没有了。`PopAnim.cpp` 的成员 `mLabels` 是同一种类型。框架的[公开 C# 移植版](../../docs/ml5-attempts.zh-CN.md#界面控件的更长清单)也有这个成员 |
| `UnusedImageDrawer` 结构 | 没有了。公开的 `CursorWidget.cpp` 有同样的效果 |
| `mdct.c` 的三行 | 没有了。宽字符的 `MkDir` 和 `Deltree`，加上一次 `_unlink` 调用，有同样的效果 |
| 九个名称 | 包括在上面说的 171 个常量和各个枚举名称里 |

源码里仍有一些注释说的是一般版，尤其是关于测试版 0.9.9.1029 行号的注释。补丁增加、删除和移动了一些行，所以这些注释在这里并不符合。

## 哪些是我们写的

下面两张表列出为这个版本写的主要内容。除了 `Projectile.cpp` 那一行，一般版都没有。局部变量的名字、作用相同的其他写法和移动过的行，没有逐一列出。线索只能支持某个用法、某个次序，或者内容属于哪个目标文件；准确的位置、函数的数量和语句都没有依据。有些线索来自另一份源码：我们用测试版 0.9.9.1029 的设置构建它，得到的 13,971 个公开名称和测试版完全相同，次序也一样。那份源码不在本仓库里。

要找到第一张表前 14 行和第二张表的内容，可以在副本的源码里搜索 `research/r464-ml7/README.md`。写着这个路径的注释标出了它们，有的逐个标，有的整个文件标一次。只用来占编号的变量，标在 `HiddenPlace.h` 里；要找到用它的地方，请搜索 `HIDDEN_PLACE`。

| 文件 | 内容 | 线索 |
|---|---|---|
| `PopAnim.cpp` | `PACommand`、`PAFrame`、`PASpriteDef`、`PASpriteInst`、`PAImage`、`PopAnim`、`PopAnimModParser` 七个类，以及函数 `StripName` | 文件名在 1.2 版框架的清单里。在原版里，五条解析用的消息和格式字符串，以及两个分隔符，紧接在其他控件的字符串后面；两个测试版都把这七条归给同一个目标文件。类名、大部分成员名和指令名取自[框架的 C# 移植版](../../docs/ml5-attempts.zh-CN.md#界面控件的更长清单) |
| `PopAnimListener.{h,cpp}` | 一个接口，有构造函数和三个空函数 | 文件名在同一份清单里。三个函数是从 C# 移植版里选的，那里的接口不止三个 |
| `UpdateCheckDialog.{h,cpp}` | 整个类，其中两个函数各显示一条消息 | 文件名在同一份清单里。在原版里，八条这种对话框用的字符串紧接在其他控件的字符串前面；两个测试版都把它们归给同一个目标文件。这不能说明这个类是什么样子 |
| `ScrollbarWidget.cpp` | 八个函数的本体 | 两个测试版的类型记录里都有它们的声明，[公开的 C# 版游戏](../port/README.zh-CN.md)有同样的内容 |
| `LawnApp.cpp` | `DoRegisterError` 和 `DoNeedRegisterDialog` 里的调用 | 两个函数都有记录，C# 版游戏里有这些调用。在两个测试版里，只有这个目标文件的调试记录列有名称 `DIALOG_REGISTER_ERROR` |
| `Definition.cpp` | `HiddenDefinition852`，它调用 `SMemW` | 在测试版 0.9.9.1029 的公开名称里，`SMemW` 紧接在 `DefinitionGetArraySize` 前面，而这个函数前面有 37 行没有记录。如果那里另有一个函数，两件事都说得通。但改动某个已知的 `SMemW` 调用者，也可以解释它的位置。在 0.1.1.1014 里，用已知的函数就能解释 |
| `TodDebug.cpp` | 停顿追踪处理缓冲区的两个函数里，永远走不到的代码 | 从原版的加载次序看，`TodDebug` 到 `TodStringFile` 之间，应该有目标文件用到 `fprintf`，也有目标文件用到 `_unlink`。两个测试版都有这两个函数，但它们在那里是空的。在测试版的游戏代码里，没有找到对 `fprintf` 的直接调用，对 `_unlink` 的只有一处，在 `LawnApp::BetaSubmit` 里，而原版没有这个函数的内容 |
| `TodDebug.cpp` | 正式版构建里 `TodCrashScreenshot` 的本体。一般版的源码在这种构建里是空的；调试版或测试版构建里，两份源码都是测试版的写法 | 照测试版的这个函数写，但直接使用传入的文件名，写出的文件种类不同，也省去写进日志的消息。测试版在这里用到 `DDImage` 和 `ImageLib::Image` 的七个函数。按我们的计算，如果其他内容都不变，原版的加载次序要求全部七个都比 `SexyAppBase` 更早用到，那里却容不下测试版也会调用的 `WriteJPEGImage`。在原版里没有找到这个函数的机器码 |
| `LawnCommon.cpp` | `HiddenLawnCommon92` 和 `HiddenLawnCommon183` | 在两个测试版的公开名称里，这个目标文件的名称之间夹着四个相邻的名称，我们的源码在这里都用不到：`Color(int)`、`GetFont`、`Intersection` 和 `MemoryImage` 的一个构造函数。行号也空出 83 行。原来有几个函数、各做什么，都没有定论 |
| `DataSync.cpp` | 不带参数的构造函数、`SyncPointers`、`SyncPointer` 和 `RegisterPointer` 的本体 | 两个测试版的类型记录里都有它们的声明。加上这些本体，再用测试版的设置编译，这个目标文件里能比较的 24 个函数，次序就和两个测试版都相同。本体做什么是我们猜的 |
| `DataReader.cpp` | `Rewind` 会退到开头之前时抛出异常。一般版的做法是能退多少就退多少 | 这样写，再用测试版的设置编译，这个目标文件里能比较的 12 个函数，次序就和两个测试版都相同。两个程序里都没有 `Rewind` 的机器码 |
| `TodList.h` | `GetSize` 和 `GetHeadIter` 的本体 | 类型记录里有它们的声明 |
| `Common.cpp` | 宽字符的 `MkDir` 和 `Deltree` | 两个测试版都加载了含有 `_wmkdir` 的库成员。在它们的调试记录里，链接器从 KERNEL32 读入的内容都有 146 条，但没有写名称。我们自己构建测试版 0.9.9.1029 时，没有这两个函数是 142 条，加上 `MkDir` 是 143 条，两个都加才是 146 条。换成别的函数也可能得到同样的条数。有了它们和 `_unlink`，这个版本从工具链的程序库加载的 379 个成员，就和两个测试版完全相同，Rich 头的计数也和原版相同 |
| `Projectile.cpp` | `ProjectileInitialize` 的变量，和一般版的源码一样 | 见[公开的 C# 版游戏](../port/README.zh-CN.md#我们用了哪些) |
| `CreditScreen.cpp` | 小函数 `PreloadReanim`，`PreLoadCredits` 调用它 34 次 | 测试版的行号容得下这样一个函数，原版各张异常处理表的次序也符合。没有任何记录提到它的名称 |
| `PoolEffect.cpp`、`WinInetHTTPTransfer.cpp` | `BilinearLookup(float, float)`、`SetOutputFile` 的两个形式和 `GetAbsURL` 的本体 | 测试版的类型记录里有它们的声明。`BilinearLookup` 还有一条线索：在原版里，内联函数 `floorf` 位于 `PoolEffect` 和 `ProfileMgr` 的代码之间，所以 `PoolEffect` 里很可能有过一个用到它的函数 |

**名称有来源，写法没有依据的内容。** 下面这些名称不是我们取的。但源码怎样写它们，会决定排在后面的名称得到哪些编号，所以我们选了吻合的写法：

- 上游源码有 24 个常量，测试版没有记录。一般版的源码在头文件里声明它们。这里有九个放在唯一用到它们的文件里，也就是 `StoreScreen.cpp` 或 `Zombie.cpp`，另外 15 个写成宏。
- 测试版记录过的常量有四个写成宏。其中 `CAUSTIC_IMAGE_SIZE`、`ATLAS_PADDING` 和 `MAX_HESITATION_MESSAGE_SIZE` 在一般版的源码里也是宏，`LAWN_IMAGE_AVE_MS_TO_LOAD` 只有这份源码才有。
- `DoRegisterError` 传给 `DoDialog` 的是数字 9，也就是 `DIALOG_REGISTER_ERROR` 的值。这是一个枚举名称，副本仍在 `LawnApp.h` 里声明它。

**没有直接来源的内容。** 没有任何记录表明原版用了这些名字或这种安排。我们逐一试过，留下能得到原版次序的写法：

| 文件 | 内容 |
|---|---|
| `HiddenPlace.h`，以及在 `WidgetBuildBase.cpp`、`MiscBuildBase.cpp` 和 `CryptBuild.cpp` 里对它的六次使用 | 50 个只用来占编号的变量：48 个由这个宏产生，另有两个直接写在其中两次使用的后面。按 [name_numbers.py](../../tools/ml5/name_numbers.py) 的规则，它们共占 98 个编号。放在哪些文件、排在名称次序里的哪六个位置、每个位置放几个，都是我们选的 |
| `SexyAppBase.cpp` | 变量 `gFPSImage` 改名为 `gFPSOverlay` |
| `UpdateCheckDialog.h` | 这个类放在全局，不在命名空间 `Sexy` 里 |
| `Zombie.cpp` | `HiddenPerf`。按我们的计算，原版的加载次序要求 `_localtime64`，以及 `SexyAutoPerf` 背后的两个函数，比我们源码的其他部分更早用到。在两个测试版的游戏代码里，没有找到对这两个函数的直接调用；加上这个函数，至少要移动六个名称，才是 0.9.9.1029 的次序。`isupper` 只是用来多占一个编号 |
| `Definition.cpp` | `HiddenDefinition852` 里对 `WriteTGAImage` 的引用，它会带进 ImageLib。从原版的加载次序看，`Board` 到 `Definition` 之间可能有一个目标文件这样做，但看不出是哪一个。在测试版里，这个文件没有引入 `imagelib.h` |

## 小函数

在几个相同的函数里，链接器只保留一个。保留哪一个，取决于全部候选函数的清单，[规则已经查明](../../docs/folding.zh-CN.md)。在这 273 组里，有许多组只有一个成员在原版的位置上；换成保留别的成员，这个函数和周围的内容就会移动。小函数让这份清单变长，从而可以改变选择的结果。链接器又会把它们全部丢掉。

一共 928 个，放在 63 个文件里：A 类 190 个、B 类 684 个、C 类 54 个。[另一页](../../docs/folding.zh-CN.md#决定保留哪个成员)解释了三种函数，也说明怎样重做这次搜索。搜索时用的是想保留的成员清单 [kept.tsv](kept.tsv)，12 个进程用了 44 分钟。在那之前，用 192 和 736 个函数搜索，在限定的时间里都没有找到，所以更少的函数也许仍然够用。

它们的数目和位置都是计算出来的。**它们不能说明原版的源码是什么样子，** 也不能说明原版的链接器在几个相同的函数里保留了哪一个。

## 比较早的试验少了什么

[第 457 轮](../../docs/README.zh-CN.md#用语)的源码有 2,193 个只用来占编号的变量，[第 461 轮](../../docs/README.zh-CN.md#用语)的有 43 个。这里又是 50 个，但其中 48 个出自一个短短的宏和对它的六次使用，只有两个是直接写的。相应地，第 461 轮试验的这些内容都没有了：

- `DescParser.cpp`、`SexyCache.cpp` 和 `PerfTimer.cpp` 里一些函数的本体，`StackWalk.cpp` 的 `StackWalkCaptureMiniStack`，`Zombie.cpp` 的 `CountExpectedMowers`，`WinInetHTTPTransfer.cpp` 的四个传输函数，以及 `TodList.h` 和 `TodParticle.cpp` 里的三个小函数
- 加在 `BigInt.{h,cpp}` 和 `RegKey.cpp` 里的内容
- 64 个绘图函数、函数 `HiddenString`，以及只为那些变量而写的九个函数
- `ProjectileInitialize` 里处理冰瓜的一个分支、`LoadingThreadProc` 里的两次调用、`LawnApp.h` 里的一个声明、`TitleScreen.cpp` 里写日志的一行，以及 23 处 `TodTraceMemory` 调用
- `Definition.cpp` 里从较大的函数拆出的四个小函数，以及 `Common.h` 里另一种比较的写法

**我们没有证明不可能更少。** 我们用这份源码较早的一个版本，另外看过六种改动：拿掉 `PopAnimListener`；改回公开的名称 `gFPSImage`；把 `UpdateCheckDialog` 类放进命名空间 `Sexy`；拿掉 `HiddenPerf`；拿掉 `UpdateCheckDialog` 和 `CursorWidget`；拿掉 `PopAnimListener` 和 `ScrollbarWidget.cpp` 里的那些本体。每一种都用 960 种变量的安排计算过，没有一种符合原版的次序。这些都只是计算，没有实际构建。换成别处的别的内容，仍然可能做到。

## 它和原版差多少？

下面是归档文件的数字，以及只用补丁构建时的数字。

| 数字 | 一般版 | 只用补丁 | 加上小函数 |
|---|---:|---:|---:|
| `outside_groups_moves`：不计 273 组，要移动多少个函数才是原版的次序，共 5,958 个 | 373 | 0 | 0 |
| `extended_moves`：把这些组也算进去，共 6,231 个 | 522 | 127 | 0 |
| `extended_same`：已配对的函数里，在原版地址上的，共 6,231 个 | 428 | 1,783 | 6,231 |
| `same_reference`：代码里位置和值都相同的地址，共 20,979 处 | 514 | 6,443 | 20,979 |
| `import_slots_same`：在原版地址上的导入项，共 276 个 | 101 | 276 | 276 |
| `text_same`：在原版地址上的字符串，共 3,548 个 | 2 | 3,548 | 3,548 |
| ML6：区段表相同的字段，共 40 个 | 39 | 40 | 40 |
| ML7：不计构建字段和签名，不同的字节，共 3,002,337 个 | 2,392,809 | 1,797,681 | 0 |

按 ML3 的规则比较，一般版的函数也和原版相同，只是次序不同。所以这个版本的代码并没有更接近原版，它只说明这样的输入足以得到原版的次序。用普通的链接就能做到，不需要次序文件，也不需要移动函数的工具。

**没有找到任何人玩过这个文件的记录。** 它的 ML0 是推定的，见[各个版本](../../docs/builds.zh-CN.md#各达到哪些等级)。
