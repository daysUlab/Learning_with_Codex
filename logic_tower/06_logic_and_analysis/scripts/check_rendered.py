"""公開する論理学書籍のローカルリンク・画像・生成PDFを検査する。"""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import re
from html import unescape
root=Path(__file__).resolve().parents[1]
book=root/"_book"
chapters=re.findall(r"^\s*- (chapters/\S+\.qmd)\s*$",(root/"_quarto.yml").read_text(),re.M)
pages=[book/"index.html",*(book/Path(p).with_suffix(".html") for p in chapters),book/"supplements/01_physics_unprovability.html",book/"supplements/02_ai_and_new_universes.html",book/"glossary.html",book/"references.html"]
class Doc(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="img" and a.get("src"):
            self.urls.append(("image",a["src"]))
        if tag=="a" and a.get("href"):
            self.urls.append(("link",a["href"]))
parts=re.findall(r'^\s*- part: "([^"]+)"\s*$',(root/"_quarto.yml").read_text(),re.M)
assert len(parts)==6
errors=[]
for page in pages:
    assert page.is_file() and page.stat().st_size>0, page
    source=page.read_text(encoding="utf-8")
    # Verify part labels are in the actual left navigation, not just the body.
    sidebar=re.search(r'<nav\b[^>]*\bid=["\x27]quarto-sidebar["\x27][^>]*>(.*?)</nav>',source,re.S)
    assert sidebar, f"Missing left sidebar: {page}"
    sidebar_text=" ".join(unescape(re.sub(r"<[^>]+>"," ",sidebar.group(1))).split())
    for part in parts:
        assert " ".join(part.split()) in sidebar_text,(page,part)
    if page not in (book/"index.html",book/"references.html",book/"glossary.html"):
        original=root/page.relative_to(book).with_suffix(".qmd")
        expected=original.read_text().count('::: {.callout-tip title="高校数学からの橋渡し"}')
        assert expected>0,original
        assert source.count("高校数学からの橋渡し")>=expected,(page,expected)
    d=Doc()
    d.feed(source)
    for kind,url in d.urls:
        u=urlsplit(url)
        if u.scheme or u.netloc or not u.path or u.path.startswith("/"):
            continue
        target=page.parent/unquote(u.path)
        if kind=="image" or target.suffix in (".html",".pdf",".qmd"):
            if not target.is_file():
                errors.append(f"{page.name}: {url}")
pdf=book/"logic.pdf"
assert pdf.is_file() and pdf.stat().st_size>0
with pdf.open("rb") as f:
    assert f.read(5)==b"%PDF-"
assert not errors, errors
print(f"logic: {len(pages)} HTML pages, local links/images and PDF signature OK")
