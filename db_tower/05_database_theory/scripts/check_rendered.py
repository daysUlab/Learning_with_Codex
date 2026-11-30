"""HTML内部参照とPDFヘッダーの検査。目視は別工程。"""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
root = Path(__file__).resolve().parents[1]/'_book'
assert (root/'index.html').is_file()
assert (root/'database-theory.pdf').read_bytes().startswith(b'%PDF-')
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
for chapter_id in ('sec-relations', 'sec-functions-predicates', 'sec-relational-algebra', 'sec-relational-calculus', 'sec-keys', 'sec-functional-dependencies', 'sec-armstrong', 'sec-closure-cover', 'sec-normalization', 'sec-bcnf', 'sec-lossless', 'sec-synthesis', 'sec-higher-normal-forms', 'sec-model-limits', 'sec-query-plans', 'sec-indexes', 'sec-join-optimization', 'sec-transactions', 'sec-recovery-mvcc', 'sec-manufacturing', 'sec-manufacturing-schema', 'sec-dimensional', 'sec-lakehouse', 'sec-capstone', 'sec-study-guide'):
    assert any(chapter_id in p.ids for p in pages.values()), chapter_id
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
