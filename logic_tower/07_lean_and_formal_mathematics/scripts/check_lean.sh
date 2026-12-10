#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
out=$(mktemp)
bad=$(mktemp)
trap 'rm -f "$out" "$bad"' EXIT
lean --version
lean lean/Examples.lean >"$out" 2>&1
cat "$out"
if grep -E 'sorryAx|warning:|error:' "$out"; then exit 1; fi
grep -F 'firstSum' "$out"
grep -F 'swapAnd' "$out"
# 初期章の2定理は追加公理なしのはず。出力書式も版固定の下で検査する。
if grep -E 'depends on axioms:' "$out"; then exit 1; fi
if lean lean/ExpectedFailure.lean >"$bad" 2>&1; then
  echo '誤った等式が受理された'; exit 1
fi
cat "$bad"
grep -Ei 'rfl|reflexivity' "$bad"
grep -Ei 'error:' "$bad"
