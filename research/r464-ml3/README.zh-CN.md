# ML3 版

[English](README.md) | 简体中文

这是一般版的源码拿掉十项[自编内容](../../docs/builds.zh-CN.md#一般版自编了什么)里的两项。这两项只和 ML4 有关：`CreditScreen.cpp` 里永远不执行的一段，和 `mdct.c` 末尾的三行。构建的结果达到 **ML3**，所以也达到 ML2。[ML3](../../ML3/README.zh-CN.md) 文件夹里有这份源码、做好的程序，以及重新做出它的 `build.cmd`。[各个版本](../../docs/builds.zh-CN.md)把它和其他版本放在一起比较。

| 文件 | 内容 |
|---|---|
| [changes.patch](changes.patch) | 对 4 个源码文件的改动，和 `ML4/src/` 完全吻合。三个文件的总行数不变，`mdct.c` 的末尾少了 20 行。 |
| [files.tsv](files.tsv) | 这些文件改动前后的 SHA-256，以及增加和删除的行数 |
| [functions.tsv](functions.tsv) | 工具摘要里的 2 项，两个函数的代码都相同。`result` 的用词见 [compare_builds.py](../../tools/verify/compare_builds.py)，`original` 是一般成品的那个函数在原版里的位置，`cause` 对应下面的表。 |
| [data.tsv](data.tsv) | 工具在数据里找到差异的 6 处，全部属于同一张异常处理表。 |

## 检查自己的构建

如果只想得到程序，请用 [ML3](../../ML3/README.zh-CN.md) 里的 `build.cmd`。这里的步骤还会拿它和原版、一般版比较。请在副本里做。新文件夹必须在本仓库之外，例如放在仓库旁边，而且事先不能存在。它的路径必须少于 115 个字符，全是 ASCII 字符，而且没有 `%` 和 `;`。

```powershell
python -I -B -X utf8 tools/ml5/trial_copy.py research/r464-ml3 ../ml3
cd ../ml3
python -I -B -X utf8 tools/build/build.py --name ml3
python -I -B -X utf8 tools/check_build.py work/ml3
python -I -B -X utf8 tools/verify/compare_builds.py work/pair-build --expect research/r464-ml3
python -I -B -X utf8 tools/build/final_image.py work/ml3/final/PlantsVsZombies.exe ML3/product/PlantsVsZombies.exe
```

全部命令需要三到五分钟，电脑忙时会更久。**`build.py` 会以 `FAIL` 结束，这是正常的，** 因为文件和参照成品不同。在它前面必须有 `The build itself is complete.` 这一句。

- **`check_build.py`** 必须打印 `All static checks of ML3 passed, but THOSE OF ML4 DID NOT`，它的退出码是 3。
- **`compare_builds.py`** 必须打印两次 `the same rows`。这表示你的构建和一般成品只在两张表列出的地方不同，别处都没有差异。
- **`final_image.py`** 逐字节比较你的文件和归档的文件。它打印的那一行，末尾必须是 `0 elsewhere`。

我们在两个副本里各构建过一次。两个文件有 22 个字节不同，全部属于时间戳、调试 GUID 和校验和。

如果[没有我们做好的成品](../../docs/prerequisites.zh-CN.md#没有归档构建时)，请先构建并检查自己的一般成品，再运行 `trial_copy.py` 打印的命令。这时 `compare_builds.py` 会改用你的一般构建，`build.py` 则和一般成品的[记录](../../tools/build/products.tsv)比较。最后一条命令需要归档的文件，所以不在其中；`ML3` 里的 `build.cmd` 可以代替它，会和这个版本的记录比较。

## 有哪些变化

| `cause` | 补丁做了什么 | 构建结果的变化 |
|---|---|---|
| `block` | 拿掉 `CreditScreen.cpp` 里永远不执行的一段 | `CreditScreen::Draw` 的异常处理表有 6 个状态，原来是 14 个。少掉的 8 个都没有动作，所以什么都不会发生。 |
| — | 拿掉 `mdct.c` 的三行 | 没有函数改变。Rich 头少了两个 C 目标文件和四个导入。 |
| — | 把 `StoreScreen.cpp` 里另外两个数字换成测试版有记录的名字：`PACKET_UPGRADE_8_MAX` 和 `PACKET_UPGRADE_9_MAX`。同时 `TodDebug.cpp` 的 `MAX_HESITATION_BUFFER_SIZE` 改回宏。 | 少了那两项，名字的编号会移动。这样调换之后，编译器在所有函数里的选择仍和原版相同。所以这一版有十个[名字](../../docs/builds.zh-CN.md#九个名字)，而不是九个。 |
| `order` | 与这个函数无关 | 代码相同。链接器在两个相同的函数里用了另一个的名字。 |

## 它和原版差多少？

下面是归档文件的数字。自己构建的成品，最后几行可能差几个字节。

| 等级 | 检查 | 结果 |
|---|---|---|
| ML3 | 全部函数 | 11,496 个都和原版的一个函数配对，规范化地址之后代码相同 |
| ML3 | 这些函数使用的字符串、常量和地址 | 按工具的规则没有差异。工具查了代码里 17,053 个指向数据的地址：17,049 个指向相同的数据，2 个表示一张表的末尾，2 个是一张表前面的位置。最后这两个就是[月份查表](../../ML-Progress.zh-CN.md#已验证的范围)，要求月份有效。 |
| ML4 | 异常处理表 | 有这种表的函数共 884 对，其中 883 对的表相同。`CreditScreen::Draw` 的那一张是 6 个状态，原版是 14 个。整个文件有 1,089 条记录、4,473 个状态，原版是 4,481 个状态。 |
| ML4 | PE 头之前的字节 | 248 个里 146 个相同。[Rich 头](../../docs/README.zh-CN.md#用语)记的是 218 个 C 目标文件和 298 个导入，原版是 220 和 302，它的密钥也随计数改变。 |
| ML4 | PE 头的字段 | 85 个固定字段里 84 个相同。PE 头的位置比原版靠后 8 个字节，所以它后面没有用到的空间较短。 |
| ML4 | 导入和资源 | 276 个导入和 18 个资源全部相同 |
| ML5 | 程序入口 | 低 319 字节 |
| ML5 | 地址和原版相同的函数 | 可以这样比较的 6,231 个里有 694 个 |
| ML6 | 区段表 | 40 个字段里 39 个相同。`.rdata` 短 80 字节。 |
| ML7 | 构建字段和签名以外的字节 | 3,002,337 个里 2,307,077 个不同 |
| ML8 | 签名以外的字节 | 3,002,361 个里 2,307,101 个不同 |
| ML9 | 全部字节 | 3,002,368 个里 2,307,108 个不同，原版另外长 5,432 字节 |

**这里用到两条配对规则。** 如果两张异常处理表只差在末尾几个没有动作的状态，`pair_all.py` 会继续配对。如果函数中间另有一个入口，而这个入口之后的调用到某个已配对函数的距离不同，它也会继续。这个构建里两种情况各有一次，工具把它们记在 `evidence/idle_states.tsv` 和 `evidence/ends.tsv`。这两条规则是第 464 轮加上的。照原来的规则，配对会停在那里，问题没有答案。

**没有找到这个文件的试玩记录。** 它的 ML0 是推定的，见[各个版本](../../docs/builds.zh-CN.md#各达到哪些等级)。
