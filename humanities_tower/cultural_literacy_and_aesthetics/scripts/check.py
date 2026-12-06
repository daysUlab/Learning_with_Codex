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
assert all(a["source"] == "commons" for a in assets)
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
        assert a["source"] == "commons" and a["license"] == "PD_OR_CC0"
        assert a["commons_page"] in text and a["commons_file"].startswith("File:")
        assert a["commons_page"].startswith("https://commons.wikimedia.org/wiki/File:")
        used.add(ref)
assert used == {a["image_path"] for a in assets}
print(f"{len(chapters)} chapters and {len(used)} figure references passed")

# 付録の件数・ID・参照先の構造を検査する。
if "  appendices:" in cfg:
    apps = sorted((ROOT/"appendices").glob("*.qmd"))
    assert len(apps)==8
    assert re.findall(r"appendices/[a-h]_[\w]+\.qmd",cfg)==[f"appendices/{p.name}" for p in apps]
    art=json.loads((ROOT/"research/art_catalog.json").read_text())
    poems=json.loads((ROOT/"research/poetry_catalog.json").read_text())
    assert [a["id"] for a in art]==[f"A{i:03d}" for i in range(1,101)]
    assert [p["id"] for p in poems]==[f"B{i:03d}" for i in range(1,101)]
    assert len({(a["title"],a["artist"]) for a in art})==100
    assert len({(p["genre"],p["author"],p["title"]) for p in poems})==100
    assert [sum(p["genre"]==g for p in poems) for g in ("和歌","発句・俳句","漢詩")]==[50,25,25]
    assert {s for a in art for s in a["slugs"]}=={a["slug"] for a in assets}
    assert all(a["source"].startswith("https://commons.wikimedia.org/") for a in art)
    for a in art:
        assert a["id"] in apps[0].read_text()
    for p in poems:
        assert p["id"] in apps[1].read_text()
    for p in apps:
        assert p.read_text().startswith("# ")
        for target in re.findall(r"\]\(\.\./(chapters/[^)]+\.qmd)\)",p.read_text()):
            assert (ROOT/target).is_file(),target
    print("8 appendices, 100 art catalog entries and 100 poetry catalog entries passed")
