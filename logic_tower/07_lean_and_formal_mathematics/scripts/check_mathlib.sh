#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
out=$(mktemp)
trap 'rm -f "$out"' EXIT
lake exe cache get
if ! lake env lean lean/MathlibExamples.lean >"$out" 2>&1; then
  cat "$out"
  exit 1
fi
cat "$out"
if grep -E 'sorryAx|warning:|error[:(]' "$out"; then exit 1; fi
python3 scripts/check_mathlib_axioms.py "$out"
# Lakeによるロックファイルの意図しない変更を拒否する。
git diff --exit-code -- lake-manifest.json lean-toolchain lakefile.toml
