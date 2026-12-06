"""軽量な構造検査。研究・本文・表示品質を保証しない。"""
import re
from pathlib import Path
root = Path(__file__).resolve().parents[1]
cfg = (root / "_quarto.yml").read_text(encoding="utf-8")
chapters = sorted((root / "chapters").glob("*.qmd"))
assert chapters
assert re.findall(r"chapters/\d{2}_\w+\.qmd", cfg) == [f"chapters/{p.name}" for p in chapters]
for i, p in enumerate(chapters, 1):
    assert p.name.startswith(f"{i:02d}_")
    t = p.read_text(encoding="utf-8")
    assert t.startswith("# ") and "演習と解説" in t
for file in ("index.qmd", "references.qmd", "DESIGN.md", "PROGRESS.md", "REVIEW.md", "research/evidence.md"):
    assert (root / file).is_file(), file
print(f"{len(chapters)}章の原稿構造確認")

# 第I部の時間差と図の一致
import runpy
runpy.run_path(str(root / "scripts/check_timing.py"))
assert (root / "research/cases.md").is_file()

# 図・実例台帳の構造（原著・権利の検査ではない）
import xml.etree.ElementTree as ET
for p in chapters:
    for rel in re.findall(r"\]\(\.\./(figures/[^)]+\.svg)\)", p.read_text(encoding="utf-8")):
        target = root / rel
        assert target.is_file(), target
        ET.parse(target)
cases = (root / "research/cases.md").read_text(encoding="utf-8")
ids = re.findall(r"^\| (V\d{2}|N\d{2}|W\d{2}|F\d{2}|D\d{2}|X\d{2}) \|", cases, re.M)
assert len(ids) == len(set(ids)), ids
print(f"{len(ids)}件の実例台帳ID・図の参照確認")

assert len(chapters) == 32
assert (root / "research/practice_log.md").is_file()
assert (root / "research/final_review_plan.md").is_file()

# 読者向け資料ガイド・用語索引、全章の参照整合
catalog = (root / "case_catalog.qmd").read_text(encoding="utf-8")
catalog_ids = re.findall(r"^- \*\*([VNWFDX]\d{2})\*\*", catalog, re.M)
assert set(catalog_ids) == set(ids) and len(catalog_ids) == len(ids), (catalog_ids, ids)
for rel in ("glossary.qmd", "case_catalog.qmd"):
    assert (root / rel).is_file() and rel in cfg
for p in chapters:
    t = p.read_text(encoding="utf-8")
    assert len(re.findall(r"\*\*問\d+", t)) >= 2, p
    for id_ in re.findall(r"\b[VNWFDX]\d{2}\b", t):
        assert id_ in ids, (p.name, id_)
print("全32章の演習・実例参照・資料ガイドの整合確認")
