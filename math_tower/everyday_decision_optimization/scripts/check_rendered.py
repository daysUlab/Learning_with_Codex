from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import subprocess

root=Path(__file__).resolve().parents[1]/'_book'
assert (root/'index.html').stat().st_size>0
pdf=root/'everyday-decision.pdf'
assert pdf.read_bytes().startswith(b'%PDF-')
subprocess.run(['pdfinfo',str(pdf)],check=True)
class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        for key in ('href','src'):
            if key in a: self.links.append(a[key])
for page in root.rglob('*.html'):
    parser=Links()
    parser.feed(page.read_text(encoding='utf-8'))
    for link in parser.links:
        p=urlsplit(link)
        if p.scheme or p.netloc or not p.path or p.path.startswith('/'): continue
        target=page.parent/unquote(p.path)
        assert target.exists(),(page,link)
print('HTMLの相対ファイル参照・PDF形式の検査成功。アンカー・表示・外部リンクは別途確認。')
