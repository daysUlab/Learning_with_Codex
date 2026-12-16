"""速読版の章構成、閲覧版の同期、代表値の検算。標準ライブラリのみ。"""
from pathlib import Path
import re
from math import isclose
root = Path(__file__).resolve().parents[1]
cfg = (root / "_quarto.yml").read_text(encoding="utf-8")
chapters = re.findall(r"chapters/\d{2}_\w+\.qmd", cfg)
assert len(chapters) == 24 and len(set(chapters)) == 24
assert len(re.findall(r'^    - part:', cfg, re.M)) == 6
assert chapters == sorted(p.relative_to(root).as_posix() for p in (root / "chapters").glob("*.qmd"))
quick = (root / "quick_read.qmd").read_text(encoding="utf-8")
summaries = (root / "QUICK_READ.md").read_text(encoding="utf-8")
assert re.findall(r'\]\((chapters/\d{2}_\w+\.qmd)\)', quick) == chapters
assert len(re.findall(r'^\*\*\d+\. ', summaries, re.M)) == 24
for i, rel in enumerate(chapters, 1):
    body = (root / rel).read_text(encoding="utf-8")
    assert int(Path(rel).name[:2]) == i
    assert re.findall(r'^## ([SAB])：', body, re.M) == ["S","A","B"], rel
    assert body.startswith("# ") and "## 要点" in body, rel
    k = (i - 1) // 6
    start = k * 6 + 1
    snapshot = (root / f"READ_{start:02d}-{start+5:02d}.md").read_text(encoding="utf-8")
    assert body.strip().replace("# ", f"# 第{i}章　", 1) in snapshot, rel
    assert f"]({rel})" in quick
assert 75*2 == 150 and 100*1*3 == 300
assert 4_000_000/(10_000-6_000) == 1000
assert 100*2-40-20 == 140 and 100*2-30-20 == 150
assert 10*8 == 80 and min(80,60,90) == 60 and 10*5+20 == 70
assert isclose(432/480 * 400/432 * 380/400, 380/480)
assert 96/100 == .96 and 99/100 == .99
print("全24章・6部・S/A/B・速読リンク・閲覧版同期・代表値検算: OK")
