"""PDFの文字座標による用紙境界の診断。目視検査を代替しない。"""
import json
import re
import subprocess
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "_figure_review"
OUT.mkdir(exist_ok=True)
PDF = ROOT / "_book/cosmic-physics.pdf"
raw = subprocess.check_output(["pdftotext", "-bbox-layout", str(PDF), "-"])
# PDF抽出器がXML 1.0で禁止される制御文字を返すことがある。
# 失われた字形を正常とみなさず、診断対象として位置と件数を保存する。
illegal = re.compile(rb"[\x00-\x08\x0b\x0c\x0e-\x1f]")
control_count = len(illegal.findall(raw))
xml = ET.fromstring(illegal.sub("\ufffd".encode("utf-8"), raw))
pages = xml.findall(".//{*}page")
issues = []
sparse = []
extraction_issues = []
for n, page in enumerate(pages, 1):
    width, height = float(page.attrib["width"]), float(page.attrib["height"])
    words = page.findall(".//{*}word")
    body_chars = 0
    for word in words:
        x0, y0, x1, y1 = (float(word.attrib[k]) for k in ("xMin", "yMin", "xMax", "yMax"))
        t = "".join(word.itertext())
        if "\ufffd" in t:
            extraction_issues.append({"page": n, "text": t, "bbox": [x0,y0,x1,y1]})
        footer = t.strip().isdigit() and abs((x0+x1)/2-width/2)<25 and y0>height-35
        if not footer:
            body_chars += len(t.strip())
        if x0 < -1 or y0 < -1 or x1 > width + 1 or y1 > height + 1:
            issues.append({"page":n, "text":t, "bbox":[x0,y0,x1,y1], "kind":"footer" if footer else "body"})
    if n>12 and body_chars<100:
        sparse.append({"page":n,"text_chars":body_chars})
report = {"pages":len(pages), "outside_candidates":issues, "sparse_text_candidates":sparse,
          "invalid_xml_controls":control_count, "extraction_candidates":extraction_issues,
          "note":"PDF文字抽出で検出した候補。抽出不能な文字・図の欠けは目視で別途確認する。"}
(OUT / "pdf_layout.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
print(f"PDF boundary review: {len(pages)} pages, {len(issues)} outside-word candidates, {len(sparse)} sparse-text candidates, {control_count} invalid extraction controls")
