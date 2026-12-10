"""固定版Leanの監査ログを宣言単位で検査する。"""
import re
import sys
from pathlib import Path

source = Path(__file__).resolve().parents[1] / "lean/Examples.lean"
names = re.findall(r"^#print axioms (\w+)", source.read_text(), re.M)
allowed = {"propext", "Classical.choice", "Quot.sound"}
classical = {"classicalExcludedExample", "classicalDoubleNeg", "chooseHalf", "chooseHalfSpec"}
# decidableな具体的数の証明を含む例は、現在も標準公理なしを要求。
assert classical <= set(names)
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
    if name in classical:
        assert "Classical.choice" in deps and deps <= allowed, (name,deps)
    else:
        assert not deps, (name,deps)
print(f"公理監査: {len(seen)}宣言、構成的・公理なし {len(seen)-len(classical)}、古典原理を明示した宣言 {len(classical)}")
