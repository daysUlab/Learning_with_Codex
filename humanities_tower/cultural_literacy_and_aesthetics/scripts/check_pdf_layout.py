"""PDFの文字座標による用紙境界の診断。目視検査を代替しない。"""
import json
import subprocess
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "quality"
OUT.mkdir(exist_ok=True)
PDF = ROOT / "_book/cultural-literacy.pdf"
xml = ET.fromstring(subprocess.check_output(["pdftotext", "-bbox-layout", str(PDF), "-"]))
pages = xml.findall(".//{*}page")
issues = []
sparse = []
for n, page in enumerate(pages, 1):
    width, height = float(page.attrib["width"]), float(page.attrib["height"])
    words = page.findall(".//{*}word")
    body_chars = 0
    for word in words:
        x0, y0, x1, y1 = (float(word.attrib[k]) for k in ("xMin", "yMin", "xMax", "yMax"))
        t = "".join(word.itertext())
        footer = t.strip().isdigit() and abs((x0+x1)/2-width/2)<25 and y0>height-35
        if not footer:
            body_chars += len(t.strip())
        if x0 < -1 or y0 < -1 or x1 > width + 1 or y1 > height + 1:
            issues.append({"page":n, "text":t, "bbox":[x0,y0,x1,y1], "kind":"footer" if footer else "body"})
    if n>12 and body_chars<100:
        sparse.append({"page":n,"text_chars":body_chars})
report = {"pages":len(pages), "outside_candidates":issues, "sparse_text_candidates":sparse,
          "note":"PDF文字抽出で検出した候補。抽出不能な文字・図の欠けは目視で別途確認する。"}
(OUT / "pdf_layout.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
print(f"PDF boundary review: {len(pages)} pages, {len(issues)} outside-word candidates, {len(sparse)} sparse-text candidates")

# ログから候補のページと文字座標も確認できるようにする。
print('PDF outside-word detail:', json.dumps(issues,ensure_ascii=False))
