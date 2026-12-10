"""HTML内部リンク・章ページ・図・PDF実体。生成後に実行する。"""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import re
from xml.etree import ElementTree as ET

root=Path(__file__).resolve().parents[1]
book=root/"_book"
assert (book/"index.html").is_file()
assert (book/"lean-formal-mathematics.pdf").read_bytes().startswith(b"%PDF-")
class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]
        self.ids=set()
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag in ("a","img","script","link"):
            v=a.get("href" if tag in ("a","link") else "src")
            if v: self.links.append(v)
pages={}
for f in book.rglob("*.html"):
    parser=Links()
    parser.feed(f.read_text(encoding="utf-8"))
    pages[f.resolve()]=parser
cfg=(root/"_quarto.yml").read_text(encoding="utf-8")
expected=re.findall(r"(?:chapters/\d{2}_\w+|index|glossary|appendix|formula_index|references)\.qmd",cfg)
assert len(expected)==53,expected
for rel in expected:
    assert (book/Path(rel).with_suffix(".html")).is_file(),rel
for f in (root/"figures").glob("*.svg"):
    generated=book/"figures"/f.name
    assert generated.is_file(),generated
    ET.parse(generated)
for page,parsed in pages.items():
    for link in parsed.links:
        url=urlsplit(link)
        if url.scheme or url.netloc or url.path.startswith("/"): continue
        target=(page.parent/unquote(url.path)).resolve() if url.path else page
        if target.is_dir(): target=target/"index.html"
        assert target.is_file(),(page,link)
        if url.fragment and target in pages:
            assert unquote(url.fragment) in pages[target].ids,(page,link)
print(f"HTML内部参照・{len(expected)}原稿ページ・SVG・PDFヘッダー確認")
