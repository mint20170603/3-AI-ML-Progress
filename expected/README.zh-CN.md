# 预期结果

[English](README.md) | 简体中文

先看[核对说明](../docs/verification.zh-CN.md)。要将[各个版本](../docs/builds.zh-CN.md)与原版比对并核对公布值，在仓库根目录运行以下命令。

```powershell
python -I -B -X utf8 tools/verify/check_levels.py
```

下表的每个构建应核对 13 个直接测量值，问题数为零。ML9 以下的版本在没有达到的等级和原版有差异，见[各达到哪些等级](../docs/builds.zh-CN.md#各达到哪些等级)。命令核对的是能否重现这些差异。显式传入文件名时只报告测量结果。

## 确认输入

[samples.tsv](samples.tsv) 列出字节数、完整 SHA-256 和路径（`file`）。核对时使用完整摘要，忽略字母大小写。以下路径从仓库根目录算起，路径设置见 [config.json](../tools/config.json)。

| `sample_id` | 文件 | 用途 |
|---|---|---|
| `1051-en` | `original/popcapgame1.exe` | 英文 1.0.0.1051 原版 |
| `r464-regular` | `ML4/product/PlantsVsZombies.exe` | 第 464 轮的[一般成品](../docs/build.zh-CN.md)，由 `ML4/src/` 生成 |
| `r464-ltcg` | `data/r464/PlantsVsZombies.exe` | 同批目标文件链接的基准映像，保留重定位表以分析函数和数据 |
| `r464-ml1` | `ML1/product/PlantsVsZombies.exe` | 用拿掉大部分自编内容的源码副本生成的 [ML1 版](../research/r464-ml1/README.zh-CN.md) |
| `r464-ml3` | `ML3/product/PlantsVsZombies.exe` | 用自编内容稍少的源码副本生成的 [ML3 版](../research/r464-ml3/README.zh-CN.md) |
| `r464-ml7` | `ML7/product/PlantsVsZombies.exe` | 用加了更多自编内容的源码副本生成的 [ML7 版](../research/r464-ml7/README.zh-CN.md) |
| `r464-ml9` | `ML9/product/PlantsVsZombies.exe` | 补入[原版发行字节](../docs/builds.zh-CN.md#取自原版的字节)的 ML7 版 |

原版和 ML9 文件的摘要相同，报告时仍要区分来源。新构建的时间戳、调试 GUID 和校验和可能改变，因此摘要也可能不同。

## 读取结果

TSV 文件使用 UTF-8 编码和制表符，首行为列名。空单元格表示该字段不适用。零是实际测得的值。跳过或测量失败应另行注明。

| 文件 | 内容 |
|---|---|
| [verification.tsv](verification.tsv) | [verify.py](../tools/verify/verify.py) 对一般构建得到的 37 个数值。先选出 `baseline` 和设置相同的行，也就是 `r464`，再按 `check` 和 `figure` 与输出目录中的 `figures.tsv` 核对。 |
| [archive.tsv](archive.tsv) | 同样这份构建的十二个文件的 SHA-256：原版、构建和它的链接器输出，以及由它量出的主要数据表。有几个工具在使用文件之前会先用它核对。另有四项由工具算出的结果。`key` 是设置里的名称，或者是设置里 `ml5_data` 文件夹下的文件。结果没有文件，所以 `path` 是 `-`。 |
| [metrics.tsv](metrics.tsv) | 上面每个 `sample_id` 各 13 行，原版和基准映像除外。直接核对用的就是这 13 个相异键。 |
| [exclusions.tsv](exclusions.tsv) | 原版中七段固定范围。从零开始计算文件偏移，自 `file_offset` 起跳过 `length` 字节。ML8 排除 `signature`，ML7 再排除 `build`，ML9 不排除任何位置。 |
| [build-commands.txt](build-commands.txt) | 共 473 行，与 `python -I -B -X utf8 tools/build/build.py --print-commands` 核对，比较用的命令见[构建说明](../docs/build.zh-CN.md#构建)。第 299 行的资源编译器附加头文件路径来自当时的构建脚本，单看命令日志会漏掉这项设置。 |

在 `metrics.tsv` 中先选 `sample_id` 和 `reference_id`，再用 `rule_id` 与 `metric` 确定一项测量。`value` 是以 `unit` 为单位的十进制整数。请结合 `scope` 解读 `denominator`。`source` 指向英文说明的对应章节，路径相对于仓库根目录。

- `rva_lower_by` 或 `virtual_size_smaller_by` 为正数，表示构建值较小。[ML5 测量](../research/ml5-baseline-r464.tsv)中，入口差值的方向为构建值减原版值。
- `differing_bytes` 只统计共有范围中排除指定位置后仍不同的字节。缺少的尾部另计。此项不判断签名有效性。
