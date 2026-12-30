# 核对源码补丁

[English](README.md) | 简体中文

`ML4/src/` 里的[源码树](../docs/source.zh-CN.md)展示修改后的结果。每个补丁列出一个文件相对[上游基线](../SOURCES.zh-CN.md)的改动。例如，`Lawn/Board.cpp.patch` 对应 `Lawn/Board.cpp`。各补丁修改的路径互不相同，套用顺序不限。

## 补丁范围

[files.tsv](files.tsv) 列出 186 个补丁。每行记录文件名、操作、增删行数和修改前后的 SHA-256。短横线（`-`）表示该文件在相应版本中不存在。

| 操作 | 文件数 | 预期结果 |
|---|---|---|
| `changed` | 161 | 文件与新的 SHA-256 相符。 |
| `added` | 23 | 新增的文件与所列 SHA-256 相符。 |
| `removed` | 2 | `main.cpp` 和 `Lawn/Widget/ImitaterDialog.cpp` 已删除。 |

补丁未涉及的文件仍可能存在于上游。只有标为 `removed` 的两行要求删除文件。补丁可能包含上游的上下文或新增文件的全部内容。相关组件见[来源与声明](../SOURCES.zh-CN.md)。

## 检查并套用补丁

如果要从上游独立复核补丁，需要联网克隆上游仓库。除此之外都不需要联网，只有[缺少文件时](../docs/prerequisites.zh-CN.md)例外。请在本仓库的根目录使用 Bash 4 或更高版本运行示例，需要 Git、awk 和 sha256sum。在 Windows 上可以使用 Git Bash。请使用刚取得的仓库副本，先确认同级目录 `../upstream` 不存在。命令会创建该目录，只在这份上游副本中套用补丁。完成比对前，请保留 `ML4/src/` 的原有内容。

克隆时在首次检出前设置 `core.autocrlf=input`，以保留 LF 换行。在 Windows 上，受上游文件属性的影响，只设 `core.autocrlf=false` 仍可能得到 CRLF。即使结果的换行不同，Git 也可能成功套用补丁。

先检查套用前已存在的 163 个文件，再由 Git 检查全部补丁，通过后才套用。最后核对套用后应存在的 184 个文件和两项删除操作。数字 5 和 6 对应 `files.tsv` 中修改前后的两列摘要。

```bash
(
  set -e -o pipefail
  tree=../upstream
  git clone --no-checkout -c core.autocrlf=input https://github.com/ruslan831/PlantsVsZombies-decompilation "$tree"
  git -C "$tree" checkout --detach 325b2229a7225d73870bb69322eefcda3a45bf8d

  parts=()
  while IFS=$'\t' read -r file action rest; do
    if [[ $action == action ]]; then continue; fi
    parts+=("patches/$file.patch")
  done < patches/files.tsv
  test "${#parts[@]}" -eq 186

  check_hashes() {
    awk -F '\t' -v col="$1" 'NR > 1 && $col != "-" {print $col "  " $1}' patches/files.tsv |
      (cd "$tree" && sha256sum --check --quiet)
  }
  check_hashes 5
  cat -- "${parts[@]}" | git -C "$tree" apply --check --whitespace=nowarn
  cat -- "${parts[@]}" | git -C "$tree" apply --whitespace=nowarn
  check_hashes 6
  test ! -e "$tree/main.cpp"
  test ! -e "$tree/Lawn/Widget/ImitaterDialog.cpp"
  echo '186 patches checked and applied.'
)
```

看到 `186 patches checked and applied.` 后再继续。如果命令提前停止，请保留错误信息，检查上游版本、文件清单和换行。重试时请另用一份刚检出的上游副本。

## 核对源码树中的补丁结果

在仓库根目录运行以下命令，按 [files.tsv](files.tsv) 的第 6 列分别核对 `ML4/src/` 和套用补丁后的 `../upstream/`。两边都应有 184 个文件的内容与记录一致，另有 2 个文件已删除。检查只覆盖表内路径，其他文件（包括 187 个第三方文件和 5 个资源文件）不影响结果。

```bash
(
  set -e -o pipefail
  table=patches/files.tsv
  test "$(awk -F '\t' 'NR > 1 && !seen[$1]++ {n++} END {print n}' "$table")" -eq 186
  test "$(awk -F '\t' 'NR > 1 && $6 != "-" {n++} END {print n}' "$table")" -eq 184
  for tree in ML4/src ../upstream; do
    awk -F '\t' 'NR > 1 && $6 != "-" {print $6 "  " $1}' "$table" |
      (cd "$tree" && sha256sum --check --quiet)
    test ! -e "$tree/main.cpp"
    test ! -e "$tree/Lawn/Widget/ImitaterDialog.cpp"
  done
  echo '186 patch results match.'
)
```

看到 `186 patch results match.` 表示两份源码中的补丁结果均符合记录，包括换行和字节顺序标记。完整文件清单见 [MANIFEST.tsv](../MANIFEST.tsv)。[可执行文件的核对](../docs/verification.zh-CN.md)需要另行进行。

如果亲手改过补丁，请重新运行上面的两段命令。`tools/manifest.py --write` 只照文件现在的样子记录，不会检查补丁是否套得上。
