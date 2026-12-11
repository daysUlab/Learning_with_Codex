"""Mathlibの監査。標準公理以外を拒否し、宣言別の依存集合を出力する。
初回実測後に期待集合を固定する。従来の標準Lean監査は変更しない。
"""
import re, sys, json
from pathlib import Path
root = Path(__file__).resolve().parents[1]
names = re.findall(r"^#print axioms (\w+)", (root/"lean/MathlibExamples.lean").read_text(), re.M)
allowed = {"propext", "Quot.sound", "Classical.choice"}
seen = {}
for line in Path(sys.argv[1]).read_text().splitlines():
    m = re.fullmatch(r"'(\w+)' does not depend on any axioms", line.strip())
    if m:
        assert m[1] not in seen
        seen[m[1]] = []
        continue
    m = re.fullmatch(r"'(\w+)' depends on axioms: \[(.*)\]", line.strip())
    if m:
        assert m[1] not in seen
        seen[m[1]] = sorted({x.strip() for x in m[2].split(",") if x.strip()})
assert set(seen)==set(names), (set(names)-set(seen),set(seen)-set(names))
for name,deps in seen.items():
    assert set(deps)<=allowed, (name,deps)
print("Mathlib公理依存（宣言別）:",json.dumps(seen,sort_keys=True))
expected = root/"lean/mathlib_axioms_expected.json"
if expected.exists():
    baseline = json.loads(expected.read_text())
    assert set(baseline)==set(seen), "公理監査対象が固定集合と不一致"
    for name,deps in baseline.items():
        assert seen[name]==deps, (name,seen[name],deps)
    print("固定済み:",len(baseline),"実測待ち:",len(seen)-len(baseline))
else:
    raise AssertionError("公理依存固定ファイルが必要")
print(f"Mathlib公理監査: {len(seen)}宣言、公理なし {sum(not v for v in seen.values())}")
