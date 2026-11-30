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


# 生成物確認は原稿検査とは別。HTMLのアンカーと図ID、PDFページ数を記録する。
import json,re
source=root.parent
cfg=(source/'_quarto.yml').read_text()
expected=[root/Path(p).with_suffix('.html') for p in re.findall(r'^    - (.+\.qmd)$',cfg,re.M)]
assert all(p.is_file() for p in expected),[str(p) for p in expected if not p.is_file()]
class Anchors(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=set()
        self.hrefs=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if a.get('id'):self.ids.add(a['id'])
        if tag=='a' and a.get('href'):self.hrefs.append(a['href'])
parsed={}
for page in root.rglob('*.html'):
    p=Anchors()
    p.feed(page.read_text(encoding='utf-8'))
    parsed[page.resolve()]=p
figids=set()
for chapter in (source/'chapters').glob('*.qmd'):
    figids.update(re.findall(r'\{#(fig-[^}]+)\}',chapter.read_text()))
actual=set().union(*(p.ids for p in parsed.values()))
assert figids<=actual,sorted(figids-actual)
# 同一サイト内の通常のfragment参照を診断。JS用の疑似アンカー等は目視で別判定。
unresolved=[]
for page,p in parsed.items():
    for link in p.hrefs:
        u=urlsplit(link)
        if u.scheme or u.netloc or not u.fragment or u.path.startswith('/'):continue
        dest=(page.parent/unquote(u.path)).resolve() if u.path else page
        if dest in parsed and unquote(u.fragment) not in parsed[dest].ids:
            unresolved.append([str(page.relative_to(root)),link])
info=subprocess.check_output(['pdfinfo',str(pdf)],text=True)
pages=int(re.search(r'^Pages:\s+(\d+)',info,re.M).group(1))
assert pages>0
text=subprocess.check_output(['pdftotext','-layout',str(pdf),'-'],text=True)
parts=text.split('\f')
if parts and not parts[-1].strip():parts.pop()
report=dict(html_pages=len(parsed),registered_pages=len(expected),figures=len(figids),pdf_pages=pages,unresolved_fragment_candidates=unresolved,sparse_pdf_pages=[i+1 for i,p in enumerate(parts) if len(p.strip())<40])
print(json.dumps(report,ensure_ascii=False,indent=2))
# この診断は全ページの目視やブラウザの表示試験の代替ではない。


# Popplerの文字座標でノンブルを含む用紙外候補を検査する。
from xml.etree import ElementTree as ET
bbox=ET.fromstring(subprocess.check_output(['pdftotext','-bbox',str(pdf),'-']))
bad=[]
for i,p in enumerate(bbox.iter('{http://www.w3.org/1999/xhtml}page'),1):
    w,h=float(p.get('width')),float(p.get('height'))
    for t in p.iter('{http://www.w3.org/1999/xhtml}word'):
        x0,y0,x1,y1=(float(t.get(k)) for k in ('xMin','yMin','xMax','yMax'))
        if x0<-.5 or y0<-.5 or x1>w+.5 or y1>h+.5:
            bad.append((i,t.text,(x0,y0,x1,y1)))
assert len(list(bbox.iter('{http://www.w3.org/1999/xhtml}page')))==pages
print('用紙外文字座標候補:',len(bad),bad[:20])
assert not bad, 'PDFの用紙外文字座標候補'
assert not unresolved, 'HTMLの未解決アンカー'
captions=re.findall(r'(?m)^\s*図\s*(\d+\.\d+)\s*[:：]',text)
assert len(captions)==len(set(captions))==len(figids),(len(captions),len(figids))

# 番号なし巻頭比較図もHTMLに埋め込まれていることを確認。
index_html=(root/'index.html').read_text(encoding='utf-8')
overview_names=re.findall(r'\]\((figures/overview_[a-z_]+\.svg)\)',(source/'index.qmd').read_text())
assert len(overview_names)==7
assert all(name in index_html for name in overview_names),overview_names
