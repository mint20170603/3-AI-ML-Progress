# Checking the source patches

English | [简体中文](README.zh-CN.md)

The [source tree](../docs/source.md) in `ML4/src/` shows the result. Each patch shows the changes to one file relative to the [upstream baseline](../SOURCES.md). For example, `Lawn/Board.cpp.patch` covers `Lawn/Board.cpp`. The patches affect different paths, so you can apply them in any order.

## What the patches cover

[files.tsv](files.tsv) lists 186 patches. Each row gives the file name, action, line counts and SHA-256 before and after the change. A dash (`-`) means the file is absent on that side.

| Action | Files | Expected result |
|---|---|---|
| `changed` | 161 | The file matches the new SHA-256. |
| `added` | 23 | A new file appears with the listed SHA-256. |
| `removed` | 2 | `main.cpp` and `Lawn/Widget/ImitaterDialog.cpp` are gone. |

A file outside the patch list can still exist upstream. Only the two rows marked `removed` call for deletion. A patch may include context from upstream or the full text of an added file. See [Sources and notices](../SOURCES.md) for the components involved.

## Check and apply the patches

This optional check needs network access to clone the upstream repository. Nothing else here needs a network, unless [files are missing](../docs/prerequisites.md). Run the examples from the root of this repository in Bash 4 or later with Git, awk and sha256sum. On Windows, use Git Bash. Start with a fresh copy of this repository and make sure the sibling directory `../upstream` does not exist. The commands create it and modify only that copy of the upstream files. Leave `ML4/src/` as supplied until the comparison is complete.

The clone uses `core.autocrlf=input` before the first checkout to keep LF line endings. On Windows, setting `core.autocrlf=false` alone can still give CRLF because of the upstream attributes. Git can accept a patch even when the resulting line endings differ.

The first check covers the 163 files that exist before patching. Git then checks the entire set before applying it. The final checks cover the 184 files that should exist afterward and the two deletions. The numbers 5 and 6 select the two hash columns in `files.tsv`.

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

Wait for `186 patches checked and applied.` before proceeding. If the block stops early, keep the error message and check the revision, file list and line endings. Use a fresh upstream checkout for a retry.

## Check the patch results in the source tree

From the repository root, check both `ML4/src/` and the patched `../upstream/` against column 6 of [files.tsv](files.tsv). In each tree, 184 files must match and 2 must be absent. The check covers only the listed paths. Other files, including 187 third-party files and 5 resource files, do not affect it.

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

The message `186 patch results match.` confirms the patch results in both trees, including line endings and byte order marks. See [MANIFEST.tsv](../MANIFEST.tsv) for the full inventory. [Executable checks](../docs/verification.md) are separate.

If you have changed a patch by hand, run both blocks of commands again. `tools/manifest.py --write` only records the files as they are. It does not try whether a patch fits.
