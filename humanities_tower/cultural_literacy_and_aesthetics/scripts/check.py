"""原稿・章順・図版出典の軽量検査。画像取得・目視の代替ではない。"""
import json
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
chapters = sorted((ROOT/"chapters").glob("*.qmd"))
cfg = (ROOT/"_quarto.yml").read_text()
assert 0 < len(chapters) <= 32 and len(chapters) % 4 == 0
assert re.findall(r"chapters/\d{2}_[\w]+\.qmd", cfg) == [f"chapters/{c.name}" for c in chapters]
assets = json.loads((ROOT/"research/figures.json").read_text())
assert len({a["id"] for a in assets}) == len(assets)
assert len({a["image_path"] for a in assets}) == len(assets)
legacy_allowed = {"chikuto","tea-bowl","koetsu","soejima","ryokan-rain","ryokan-flowers"}
assert {a["slug"] for a in assets if a["source"]=="met_legacy"} <= legacy_allowed
assert all(a["source"] in {"commons","met_legacy"} for a in assets)
used = set()
for number, chapter in enumerate(chapters,1):
    assert chapter.name.startswith(f"{number:02d}_")
    assert f"chapters/{chapter.name}" in cfg
    text = chapter.read_text()
    assert text.startswith("# ")
    assert "鑑賞演習と解説" in text
    for ref in re.findall(r"\]\(\.\./(figures/external/[^)]+)\)",text):
        a = next(x for x in assets if x["image_path"] == ref)
        assert a["page"] in text
        if a["source"] == "commons":
            assert a["license"] == "PD_OR_CC0" and a["commons_page"] in text
            assert a["commons_file"].startswith("File:") and a["commons_page"].startswith("https://commons.wikimedia.org/wiki/File:")
        else:
            assert a["source"] == "met_legacy" and a["license"] == "CC0" and a.get("migration")
        used.add(ref)
assert used == {a["image_path"] for a in assets}
print(f"{len(chapters)} chapters and {len(used)} figure references passed")
