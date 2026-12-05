"""HTML内部参照とPDFヘッダーの検査。目視は別工程。"""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
root = Path(__file__).resolve().parents[1]/'_book'
assert (root/'index.html').is_file()
assert (root/'cultural-literacy.pdf').read_bytes().startswith(b'%PDF-')
class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]; self.ids=set()
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.add(a['id'])
        if tag in ('a','img','script','link'):
            key='href' if tag in ('a','link') else 'src'
            if a.get(key): self.links.append(a[key])
pages={}
for page in root.rglob('*.html'):
    parser=Links(); parser.feed(page.read_text(encoding='utf-8')); pages[page.resolve()]=parser
import re
from PIL import Image
cfg=(root.parent/'_quarto.yml').read_text()
expected=re.findall(r'(?:chapters/\d{2}_\w+|appendices/[a-h]_\w+|references)\.qmd',cfg)
assert len(expected)==41, expected
for rel in expected:
    assert (root/Path(rel).with_suffix('.html')).is_file(), rel
import json
assets=json.loads((root.parent/'research/figures.json').read_text())
for a in assets:
    path=root/a['image_path']
    assert path.is_file(),path
    with Image.open(path) as im:
        im.verify()
assert assets, 'No registered figures'
for page, parsed in pages.items():
    for link in parsed.links:
        url=urlsplit(link)
        if url.scheme or url.netloc or url.path.startswith('/'): continue
        target=(page.parent/unquote(url.path)).resolve() if url.path else page
        if target.is_dir(): target=target/'index.html'
        assert target.is_file(), (page,link)
        if url.fragment and target in pages:
            assert unquote(url.fragment) in pages[target].ids, (page,link)
print(f'HTML内部参照検査: {len(pages)}ページ、PDFヘッダー合格')
