#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
out=$(mktemp)
bad=$(mktemp)
trap 'rm -f "$out" "$bad"' EXIT
lean --version
if ! lean lean/Examples.lean >"$out" 2>&1; then
  cat "$out"
  exit 1
fi
cat "$out"
if grep -E 'sorryAx|warning:|error:' "$out"; then exit 1; fi
# 公理依存を宣言単位で検査する。標準公理は宣言ごとに期待集合と照合。
python3 scripts/check_axioms.py "$out"
if lean lean/ExpectedFailure.lean >"$bad" 2>&1; then
  echo '誤った等式が受理された'; exit 1
fi
cat "$bad"
grep -Ei 'rfl|reflexivity' "$bad"
grep -Ei 'error:' "$bad"

if lean lean/ExpectedTypeFailure.lean >"$bad" 2>&1; then
  echo '誤った型の定義が受理された'; exit 1
fi
cat "$bad"
grep -Ei 'error:' "$bad"
grep -Ei 'type mismatch' "$bad"
grep -F 'Bool' "$bad"
grep -F 'Nat' "$bad"

if lean lean/ExpectedExistsFailure.lean >"$bad" 2>&1; then
  echo 'Existsからの直接のデータ抽出が受理された'; exit 1
fi
cat "$bad"
grep -Ei 'error:' "$bad"
grep -Ei 'eliminat.*Prop|recursor.*Exists|Exists.*recursor' "$bad"

if lean lean/ExpectedAddCommFailure.lean >"$bad" 2>&1; then
  echo '一般の加法交換律がrflだけで受理された'; exit 1
fi
cat "$bad"
grep -Ei 'error[:(]' "$bad"
grep -Ei 'rfl|reflexivity' "$bad"
