"""生成物の最低限の整合性。目視・実機確認の代替ではない。"""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import subprocess
root=Path(__file__).resolve().parents[1]/'_book'
pdf=root/'interior-design.pdf'
assert pdf.is_file() and pdf.read_bytes()[:5]==b'%PDF-'
assert (root/'index.html').is_file()
class Links(HTMLParser):
    def __init__(self): super().__init__(); self.links=[]; self.ids=set()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if a.get('id'): self.ids.add(a['id'])
        if tag in ('a','img'):
            u=a.get('href' if tag=='a' else 'src')
            if u:self.links.append((tag,u))
pages={}
for p in root.rglob('*.html'):
    parser=Links();parser.feed(p.read_text(encoding='utf8'));pages[p.resolve()]=parser
for p,parser in pages.items():
    for tag,u in parser.links:
        v=urlsplit(u)
        if v.scheme or v.netloc or u.startswith('/'):continue
        target=(p.parent/unquote(v.path)).resolve() if v.path else p
        if target.is_dir():target=target/'index.html'
        assert target.exists(),(p,u)
        if v.fragment and target in pages and not v.fragment.startswith(('cb','ref-')):
            assert unquote(v.fragment) in pages[target].ids,(p,u)
assert len(list((root/'chapters').glob('*.html')))==5
subprocess.run(['pdfinfo',str(pdf)],check=True)
print('HTML relative links and PDF header checked')
