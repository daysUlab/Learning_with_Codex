from pathlib import Path
from math import pi, sin, isclose
import re

root = Path(__file__).resolve().parents[1]
config = (root / "_quarto.yml").read_text()
chapters = re.findall(r"^\s*- (\S+\.qmd)\s*$", config, re.M)
assert chapters and chapters[0] == "index.qmd"
assert len(chapters) == len(set(chapters))
for path in chapters:
    source = (root / path).read_text()
    assert source.startswith("# "), path
    assert source.count("$$") % 2 == 0, path
assert set(root.glob("chapters/*.qmd")) == {root / p for p in chapters if p.startswith("chapters/")}
L = pi / (2 * 1.267 * 0.0025)
assert 495 < L < 497
assert 991 < 2 * L < 993
assert isclose(sin(1.267 * 0.0025 * L)**2, 1.0)
assert isclose(sin(0)**2, 0.0)
print("原稿登録・数式区切り・振動の代表検算: OK")
