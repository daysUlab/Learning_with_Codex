"""原稿構造・コード同期・独立数値検算。Python標準ライブラリのみ。"""
from pathlib import Path
import re
import itertools
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
chapters = sorted((root / "chapters").glob("*.qmd"))
assert len(chapters) == 6
counts = [6, 7, 7, 6, 7, 7]
success, failure = [], []
for n, (path, count) in enumerate(zip(chapters, counts), 1):
    src = path.read_text(encoding="utf-8")
    headings = re.findall(r"^## (\d+\.\d+) ", src, re.M)
    assert headings == [f"{n}.{j}" for j in range(1, count+1)], path
    assert src.count('title="高校数学からの橋渡し"') == count, path
    for s in re.split(r"^## \d+\.\d+ .*\n", src, flags=re.M)[1:]:
        assert all(x in s for x in ("既習との違い", "具体的なイメージ", "初読の理解範囲")), path
    assert "この章で学ぶ理由" in src and "## 演習問題" in src and "## 解答・解説" in src and "## まとめと次章" in src
    assert src.count("**問題") == 6
    assert src.count("コラム：") >= 1
    success.extend(x.strip() for x in re.findall(r"```lean\n(.*?)```", src, re.S))
    failure.extend(x.strip() for x in re.findall(r"```lean-fail\n(.*?)```", src, re.S))
    ET.parse(root / "figures" / f"fig{n}.svg")
    assert f"chapters/{path.name}" in (root / "_quarto.yml").read_text()
actual = (root / "lean/Examples.lean").read_text().split("\n#print axioms")[0].strip()
assert actual == "\n\n".join(success)
assert (root / "lean/ExpectedFailure.lean").read_text().strip() == "\n\n".join(failure)
assert not re.search(r"\b(sorry|admit|axiom|unsafe|native_decide)\b", actual)
for a, b in itertools.product(range(-10,11), repeat=2):
    assert (a+b)**2 == a*a+2*a*b+b*b
    assert (2*a+1)+(2*b+1) == 2*(a+b+1)
    assert (2*a+1)**2 == 2*(2*a*a+2*a)+1
assert 41**2+41+41 == 41*43 == 1763
assert 4**2+4+1 == 21
for n in range(1,101):
    assert 2*sum(range(1,n+1)) == n*(n+1)
    assert sum(range(1,2*n,2)) == n*n
for p,q in itertools.product([False,True], repeat=2):
    imp=lambda a,b: (not a) or b
    assert imp(p,q) == imp(not q,not p)
    assert (not (p and q)) == ((not p) or (not q))
    assert imp(p and q,p)
print(f"構造・コード同期・数値検算: {len(chapters)}章、{sum(counts)}節、{len(success)}成功コードブロック、{len(failure)}失敗コードブロック")
