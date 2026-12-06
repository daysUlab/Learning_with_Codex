"""PDFの文字座標による用紙境界の診断。目視検査を代替しない。"""
import json
import subprocess
from pathlib import Path
from xml.etree import ElementTree as ET
import re
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "quality"
OUT.mkdir(exist_ok=True)
PDF = ROOT / "_book/conversation-and-small-talk.pdf"
raw = subprocess.check_output(["pdftotext", "-bbox-layout", str(PDF), "-"]).decode("utf-8", errors="strict")
# Poppler's XHTML can contain extracted glyphs invalid in XML 1.0.
clean, removed = re.subn(r"[^\x09\x0a\x0d\x20-\ud7ff\ue000-\ufffd\U00010000-\U0010ffff]", "\ufffd", raw)
parser_mode = "xml"
try:
    xml = ET.fromstring(clean)
    pages = xml.findall(".//{*}page")
except ET.ParseError as exc:
    # Tolerant HTML parsing preserves numeric page/word coordinates even when
    # extracted text contains malformed XML entities. Validate counts below.
    print(f"Poppler XHTML parse fallback: {exc}")
    parser_mode = "html-fallback"
    class BBox(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.pages = []
            self.page = None
            self.word = None
        def handle_starttag(self, tag, attrs):
            a = dict(attrs)
            if tag == "page":
                assert self.page is None
                self.page = ET.Element("page", a)
                self.pages.append(self.page)
            elif tag == "word":
                assert self.page is not None and self.word is None
                keys = {"xmin":"xMin", "ymin":"yMin", "xmax":"xMax", "ymax":"yMax"}
                self.word = ET.SubElement(self.page, "word", {keys.get(k,k):v for k,v in a.items()})
                self.word.text = ""
        def handle_data(self, data):
            if self.word is not None:
                self.word.text += data
        def handle_endtag(self, tag):
            if tag == "word":
                self.word = None
            elif tag == "page":
                assert self.word is None
                self.page = None
    parser = BBox()
    parser.feed(clean)
    parser.close()
    assert parser.page is None and parser.word is None
    pages = parser.pages
info = subprocess.check_output(["pdfinfo", str(PDF)], text=True)
expected = int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))
assert len(pages) == expected and expected > 0, (len(pages), expected)
expected_words = len(re.findall(r"<word\b", clean))
assert sum(len(p.findall(".//{*}word")) for p in pages) == expected_words
print(f"PDF coordinate parsing: {parser_mode}; replaced invalid XML characters: {removed}; words: {expected_words}")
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
report = {"pages":len(pages), "parser_mode":parser_mode, "replaced_xml_characters":removed, "outside_candidates":issues, "sparse_text_candidates":sparse,
          "note":"PDF文字抽出で検出した候補。抽出不能な文字・図の欠けは目視で別途確認する。"}
(OUT / "pdf_layout.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
print(f"PDF boundary review: {len(pages)} pages, {len(issues)} outside-word candidates, {len(sparse)} sparse-text candidates")

# ログから候補のページと文字座標も確認できるようにする。
print('PDF outside-word detail:', json.dumps(issues,ensure_ascii=False))
