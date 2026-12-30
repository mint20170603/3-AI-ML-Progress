# 工具

[English](README.md) | 简体中文

所有工具都是 Python 程序，只导入标准库和彼此的模块，用 `python -I -B -X utf8 <工具>` 运行。最好在仓库根目录运行，因为传给它们的路径（例如 `work/build`）从当前文件夹算起。它们从 [config.json](config.json) 读取其他路径，并把结果写到 `work/`。只有 `manifest.py --fill`、`manifest.py --write`、`level_folders.py --write`、`check_tables.py --write`、`compare_sources.py --write` 和 `extract_resources.py` 会改动别处的文件。`trial_copy.py` 会写出一份供试验用的仓库副本，`fold_fill.py` 会改动这种副本里的源码。没有任何工具会启动游戏，原版和各个成品都只当作数据读取。许多工具会启动 `toolchain/` 里的程序，例如反汇编工具和链接器。另外，`manifest.py --write` 和 `level_folders.py --write` 会启动 Git，`fold_search.py` 会编译并运行自己的程序 `fold_search.cpp`。完整的例子见[说明文件](../docs/README.zh-CN.md)。

设置里还指定了一份归档构建（`baseline`），工具都和它比较。要使用别的文件，请[用 `REPO_CONFIG` 指向另一份设置](../docs/environment.zh-CN.md#设置)。有几个工具会先用 [archive.tsv](../expected/archive.tsv) 核对归档文件的 SHA-256，不符就停止。

## 通用

| 工具 | 用途 |
|---|---|
| [check_all.py](check_all.py) | 运行所有不需要编译的检查，共十八步，约三分钟 |
| [check_build.py](check_build.py) | 对你自己的构建做 ML3 和 ML4 的全部静态检查：`verify.py`、`pair_all.py` 和 `constant_data.py`。退出码 3 表示只通过了 ML3 |
| [manifest.py](manifest.py) | 对照 [MANIFEST.tsv](../MANIFEST.tsv) 核对全部文件。`--fill` 可以用你自己的文件补上缺少的。级别文件夹里的那一份，读的是那里的 `package.tsv`。 |
| [level_folders.py](level_folders.py) | 检查 `ML1`、`ML3`、`ML4`、`ML7`、`ML9` 文件夹的内容是否都对。改动之后加上 `--write`，会重新制作它们，并更新 `ML4/src/` 的改动所涉及的补丁。只属于一个版本的改动，用 `--take` 收进补丁。[levels/](levels/files.tsv) 里有它要复制的文件的清单，以及这些文件夹的 README、`build.cmd` 和 `make.py`。 |
| [check_tables.py](check_tables.py) | 用原版和各个版本核对[地址表](../docs/README.zh-CN.md#地址表)，并检查表里写到的各行源码，内容是否没有变 |
| [renew_patches.py](renew_patches.py) | 由 `level_folders.py` 使用：把源码的改动带进 `research/` 和 `patches/` 里的补丁 |
| [repo.py](repo.py) | 其他工具共用的功能：路径、新的输出文件夹、SHA-256 |

## build/

| 工具 | 用途 |
|---|---|
| [build.py](build/build.py) | 构建一般成品，见[构建说明](../docs/build.zh-CN.md) |
| [final_image.py](build/final_image.py) | 构建的最后几步：图标、校验和、检查。单独运行时比较两份成品，并把构建字段和其他字节分开统计。 |
| [release_bytes.py](build/release_bytes.py) | 把达到 ML7 的构建补上[原版的发行字节](../docs/builds.zh-CN.md#取自原版的字节)，得到 ML9 |
| [compare_sources.py](build/compare_sources.py) | 证明 `ML4/src/` 和 `sources/` 里同一轮的项目工作副本只有注释不同，也能解压那份副本。还会检查 `sources/` 和 `patches/` 里的表是否符合 `ML4/src/` 的文件，以及这一轮的试验是否从这些文件开始 |
| [extract_resources.py](build/extract_resources.py) | 从原版程序中取出源码需要的五个资源文件 |
| [products.tsv](build/products.tsv) | ML9 以下每份成品的大小、SHA-256、构建字段的位置，以及不计这些字段的 SHA-256。没有归档的成品时，构建会和它比较。 |
| [units.tsv](build/units.tsv) | 按链接顺序列出 176 个源文件 |

## verify/

请从这些开始。结果的含义见[验证说明](../docs/verification.zh-CN.md)。

| 工具 | 用途 |
|---|---|
| [verify.py](verify/verify.py) | ML3 和 ML4 的主要比较，会运行下面的大部分工具。单靠它，没有地址注释的函数指向哪里并不会检查。 |
| [check_levels.py](verify/check_levels.py) | 从 ML4 到 ML9 的直接检查，只需要两个文件。它们不逐个比较函数和全部数据，所以不能代替 `check_build.py`。 |
| [pair_all.py](verify/pair_all.py) | 配对归档构建的全部 11,496 个函数，重现它的配对表。加上 `--build` 会配对你自己构建里的函数，而且所有调用、跳转和代码地址都必须指向配对的函数。如果规则不适用于那次构建，就只给出初步统计，并说明原因。 |
| [compare_builds.py](verify/compare_builds.py) | 把你的构建里的全部函数和数据与归档的一般成品比较，也可以和你自己的一般成品比较（`--against`）。适用于有函数不同、`pair_all.py` 只完成初步配对的情况，例如 [ML1 版](../research/r464-ml1/README.zh-CN.md)。 |
| [static_refs.py](verify/static_refs.py) | 核对代码指向数据的 18,253 处引用 |
| [original_db.py](verify/original_db.py) | 准备原版的数据库 |

`verify.py` 会用到下面第一组工具。第二组用于进一步查看差异。每个文件开头都说明了方法和参数。

| 工具 | 用途 |
|---|---|
| [fcmp.py](verify/fcmp.py) | 比较带地址注释的函数。`list` 按结果查找函数，`show` 显示单个函数，`show --raw` 还会打印存放地址的字节。`showpair` 显示任意一对函数，没有地址注释的也可以。 |
| [fpair.py](verify/fpair.py) | 不靠地址注释来配对函数 |
| [litcmp.py](verify/litcmp.py) | 比较已配对函数使用的字符串、常量和表 |
| [dyninit_cmp.py](verify/dyninit_cmp.py) | 比较静态初始化函数 |
| [datashift.py](verify/datashift.py)、[datacmp.py](verify/datacmp.py) | 找出数据区段从哪里开始错开，并比较已初始化的数据 |
| [ehcmp.py](verify/ehcmp.py)、[ehtotal.py](verify/ehtotal.py)、[ehorder.py](verify/ehorder.py) | 比较异常处理表：已配对函数的、整个映像的，以及它们的顺序 |

| 工具 | 用途 |
|---|---|
| [ehseg.py](verify/ehseg.py)、[ehgaps.py](verify/ehgaps.py)、[ehalign.py](verify/ehalign.py)、[ehtext.py](verify/ehtext.py) | 在异常处理表和相关代码的区域里定位差异 |

以下模块供其他工具使用：[pe.py](verify/pe.py) 读取可执行文件；[bindb.py](verify/bindb.py)、[funcs.py](verify/funcs.py)、[srcdb.py](verify/srcdb.py) 和 [funcmap.py](verify/funcmap.py) 制作数据库；[syms.py](verify/syms.py) 处理符号名称；[fpair_starts.py](verify/fpair_starts.py) 寻找函数起点。[fcmp_implicit.tsv](verify/fcmp_implicit.tsv) 列出由编译器生成的函数。

## ml5/

用法见 [ML5 研究](../docs/ml5.zh-CN.md)。最后八行另见[重播相同 COMDAT 折叠](../docs/folding.zh-CN.md)。

| 工具 | 用途 |
|---|---|
| [measure.py](ml5/measure.py) | 测量地址和次序。加上 `--build` 可测量你自己的构建。 |
| [check_link.py](ml5/check_link.py) | 先检查一次链接的各个文件是否相符，再用 19 个数字比较它和原版、归档构建的差别 |
| [map_order.py](ml5/map_order.py) | 其中一项检查：映射文件和日志是否相符 |
| [link_log.py](ml5/link_log.py) | 读取链接的详细日志：加载的库成员、丢弃的函数、合并的函数。也能比较两次链接。 |
| [load_order.py](ml5/load_order.py) | 比较库成员的加载次序和原版。`--owners` 找出在原版里一定由别的目标文件带进来的成员。`--scan` 用 64 次短链接测试一项改动，`--show` 重新统计以前的扫描。 |
| [inline_owner.py](ml5/inline_owner.py) | 比较每个内联函数放在哪个目标文件里，借此找出原版里没有留下机器码的引用 |
| [type_order.py](ml5/type_order.py) | 比较各个类的类型数据的次序。这能显示原版里没有留下代码的类 |
| [name_numbers.py](ml5/name_numbers.py) | 算出链接器给每个名字的编号，再算出框架库成员的加载次序。列出编号移动多少才会和原版同序，也能试算对原版的假设会改变什么。 |
| [name_order.py](ml5/name_order.py) | 根据名字的拼写算出它在目标文件符号表里的位置，并用所有不用预编译头的目标文件检验这条规则 |
| [name_gaps.py](ml5/name_gaps.py) | 算出一个目标文件内部的编号至少要差多少个才会和原版同序，以及差在哪些位置。搜索由 [name_cases.py](ml5/name_cases.py) 完成 |
| [name_forms.py](ml5/name_forms.py) | 根据名字的编号，预测哪些函数会被编译器写成另一种写法。链接之前就能用。规则在 `data/r464/ml5/forms.tsv` |
| [name_table.py](ml5/name_table.py) | 读取用 `/GL` 编译的目标文件里的符号表，也能读取它们的归档，也就是设置里 `ml5_data` 文件夹下的 `names/tables.zip` |
| [import_order.py](ml5/import_order.py)、[string_order.py](ml5/string_order.py) | 比较导入项和字符串的次序 |
| [string_users.py](ml5/string_users.py) | 列出用到某个字符串的函数和变量，包括被链接器丢弃的，并检验决定字符串位置的规则 |
| [constant_data.py](ml5/constant_data.py) | 找出构建的全部数据在原版里的位置，再用它们拼出原版的数据，包括字符串、常量、函数表、异常处理表和变量。也会检查代码里的地址指向哪里。会列出需要移动的部分。 |
| [table_places.py](ml5/table_places.py) | 根据加载次序算出常量表的位置，再和构建、原版比较 |
| [fold_capture.py](ml5/fold_capture.py) | 用已完成的构建里目标文件的副本再链接一次，记录链接器合并相同函数时的列表 |
| [fold_check.py](ml5/fold_check.py) | 重新计算这种记录里的合并，再和记录下来的每份列表、链接日志比较 |
| [fold_export.py](ml5/fold_export.py) | 把这样的记录转成两张不含代码和路径的表 |
| [fold_replay.py](ml5/fold_replay.py) | 用这两张表算出链接器保留哪些函数，也能试算列表改变后的结果 |
| [trial_copy.py](ml5/trial_copy.py) | 把仓库复制到仓库之外的新文件夹，并在那里套用试验的补丁。[bases.tsv](../research/bases.tsv) 列出每个试验的底本，以及工具最后提示的检查步骤。加上 `--source r464` 会制作普通副本，供你自己修改。试验也可以从较早的一般构建开始，只要文件夹里有它的源码和设置。目前没有这样的构建。 |
| [fold_fill.py](ml5/fold_fill.py) | 在这种副本的源码里写入没有用到的小函数，或者把它们去掉 |
| [fold_plan.py](ml5/fold_plan.py) | 根据一次先导构建，准备搜索位置所需的数据：可以放的位置、排序键和想保留的成员 |
| [fold_search.py](ml5/fold_search.py)、[fold_search.cpp](ml5/fold_search.cpp) | 搜索这些位置，直到链接器在每一组都会保留想要的成员。脚本会用 `toolchain/` 里的编译器编译这个 C++ 程序。 |

[sequence.py](ml5/sequence.py) 是这些工具共用的功能，[pe32.py](ml5/pe32.py) 供它们读取可执行文件。
