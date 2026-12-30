# Expected results

English | [简体中文](README.zh-CN.md)

Start with the [verification guide](../docs/verification.md). To compare the [builds](../docs/builds.md) with the original and check the published figures, run this command at the repository root.

```powershell
python -I -B -X utf8 tools/verify/check_levels.py
```

Expect 13 direct measurements for every build in the table below and zero problems. The builds below ML9 differ from the original at the levels that they do not meet, see [which levels they meet](../docs/builds.md#which-levels-do-they-meet). The command checks whether it reproduces those differences. With explicit file names the same command reports observations only.

## Identify the inputs

[samples.tsv](samples.tsv) lists byte lengths, complete SHA-256 digests and the path of each `file`. Use the full digest, ignoring letter case. Paths below are relative to the repository root. See [config.json](../tools/config.json) for overrides.

| `sample_id` | File | Use |
|---|---|---|
| `1051-en` | `original/popcapgame1.exe` | Original English 1.0.0.1051 release |
| `r464-regular` | `ML4/product/PlantsVsZombies.exe` | [Regular product](../docs/build.md) of round 464, made from `ML4/src/` |
| `r464-ltcg` | `data/r464/PlantsVsZombies.exe` | Companion link with relocations for function and data analysis |
| `r464-ml1` | `ML1/product/PlantsVsZombies.exe` | [ML1 build](../research/r464-ml1/README.md) from a copy of the sources without most of the invented content |
| `r464-ml3` | `ML3/product/PlantsVsZombies.exe` | [ML3 build](../research/r464-ml3/README.md) from a copy of the sources with a little less invented content |
| `r464-ml7` | `ML7/product/PlantsVsZombies.exe` | [ML7 build](../research/r464-ml7/README.md) from a copy of the sources with more invented content |
| `r464-ml9` | `ML9/product/PlantsVsZombies.exe` | The ML7 build with the [release bytes of the original](../docs/builds.md#the-bytes-of-the-original) |

The original and the ML9 file share a digest. Keep their roles distinct when reporting results. A fresh build can have a different digest because its timestamps, debug GUID and checksum can change.

## Read the results

The TSV files use UTF-8, tabs and a header row. An empty cell indicates a field that does not apply. Zero is a measured value. Keep a skipped or failed measurement separate.

| File | Contents |
|---|---|
| [verification.tsv](verification.tsv) | 37 figures from [verify.py](../tools/verify/verify.py) for the regular build. Take the rows with the `baseline` of your settings, `r464`, and compare `check` and `figure` with `figures.tsv` in the output folder. |
| [archive.tsv](archive.tsv) | For the same build, the SHA-256 of twelve files: the original, the build with its linker output, and the main tables measured from it. Several tools compare a file with this list before they use it. The list also has four results that the tools compute. `key` is a name in the settings, or a file below the folder `ml5_data` of the settings. A result has no file, so its `path` is `-`. |
| [metrics.tsv](metrics.tsv) | 13 rows for each `sample_id` above, except the original and the companion link. The direct check uses these 13 distinct keys. |
| [exclusions.tsv](exclusions.tsv) | Seven fixed ranges in the original. Start at `file_offset`, counting from zero, and skip `length` bytes. ML8 skips `signature` and ML7 also skips `build`. ML9 skips nothing. |
| [build-commands.txt](build-commands.txt) | 473 lines to compare with `python -I -B -X utf8 tools/build/build.py --print-commands`. The [build guide](../docs/build.md#build) has a command for this. The resource compiler's extra include path on line 299 comes from the original build script. The command logs alone omit that setting. |

In `metrics.tsv`, select `sample_id` and `reference_id` first. Within that comparison, `rule_id` and `metric` identify a measurement. `value` is a decimal integer in the stated `unit`. Read `denominator` with `scope`. `source` names a section of the English guide relative to the repository root.

- A positive `rva_lower_by` or `virtual_size_smaller_by` means the build value is smaller. The [ML5 measurements](../research/ml5-baseline-r464.tsv) instead use build minus original for the entry delta.
- `differing_bytes` covers the common range after exclusions. Count a missing tail separately. These comparisons do not assess signature validity.
