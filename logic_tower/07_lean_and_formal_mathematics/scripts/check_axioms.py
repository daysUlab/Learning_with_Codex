"""固定版Leanの監査ログを宣言単位の期待集合と厳密照合する。"""
import re
import sys
from pathlib import Path

source = Path(__file__).resolve().parents[1] / "lean/Examples.lean"
names = re.findall(r"^#print axioms (\w+)", source.read_text(), re.M)
# 既存例の実測ログ（2026-12-10、job 149082361980）および
# 新規の明示公理例。宣言の追加時は理由と依存集合を確認する。
classical = {"propext", "Classical.choice", "Quot.sound"}
expected = {
    "classicalExcludedExample": classical,
    "classicalDoubleNeg": classical,
    "chooseHalf": {"Classical.choice"},
    "chooseHalfSpec": {"Classical.choice"},
    "vecAddFirst": {"propext"},
    "matrixProductExample": {"propext"},
    "zeroVecAtOne": {"propext"},
    "sizedHeadExample": {"propext"},
    "pointwiseEqualNat": {"Quot.sound"},
    "parityQuotExample": {"Quot.sound"},
    "propositionExtExample": {"propext"},
    "useClassicalDemo": classical,
    # job 149086812605 の実測：簡約・帰納法のライブラリ証明に由来。
    "simpDemo": {"propext"},
    "doubleSumFormula": {"propext"},
}
assert set(expected) <= set(names)
seen = {}
for line in Path(sys.argv[1]).read_text().splitlines():
    m = re.fullmatch(r"'(\w+)' does not depend on any axioms", line.strip())
    if m:
        assert m[1] not in seen
        seen[m[1]] = set()
        continue
    m = re.fullmatch(r"'(\w+)' depends on axioms: \[(.*)\]", line.strip())
    if m:
        assert m[1] not in seen
        seen[m[1]] = {x.strip() for x in m[2].split(",") if x.strip()}
assert set(seen) == set(names), (set(names)-set(seen),set(seen)-set(names))
for name,deps in seen.items():
    assert deps == expected.get(name,set()), (name,deps,expected.get(name,set()))
print(f"公理監査: {len(seen)}宣言、公理なし {sum(not x for x in seen.values())}、標準公理を明示した宣言 {len(expected)}")
