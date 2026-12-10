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
# 全ての本文定理を公理監査の対象にする。
while read -r name; do
  grep -F "'$name' does not depend on any axioms" "$out"
done < <(sed -n 's/^#print axioms //p' lean/Examples.lean)
# 第1〜18章では全定理について追加公理なしを要求。
if grep -E 'depends on axioms:' "$out"; then exit 1; fi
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
