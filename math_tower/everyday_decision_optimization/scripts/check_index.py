"""全18章・巻末索引の構造と相対qmd参照を検査。"""
from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]
chapters=sorted((root/'chapters').glob('*.qmd'))
assert len(chapters)==18
assert [int(p.name[:2]) for p in chapters]==list(range(1,19))
config=(root/'_quarto.yml').read_text()
assert re.findall(r'^    - (chapters/[^\n]+\.qmd)$',config,re.M)==[str(p.relative_to(root)) for p in chapters]
for p in chapters:
    s=p.read_text()
    heads=re.findall(r'^## (.+)$',s,re.M)
    substantive=[h for h in heads if h not in ('演習と解答','到達目標と次章')]
    for title in substantive:
        section=s.split('## '+title+'\n',1)[1].split('\n## ',1)[0]
        assert section.lstrip().startswith('::: {.callout-note}'),(p.name,title)
    assert s.count('$$')%2==0,p.name
    assert '演習と解答' in s and '到達目標と次章' in s
for name in ('roadmap.qmd','glossary.qmd','formula_index.qmd'):
    p=root/name
    assert ('    - '+name) in config
    s=p.read_text()
    assert s.count('$$')%2==0,name
    refs=re.findall(r'\]\(([^)]+\.qmd)\)',s)
    assert refs and all((root/ref).is_file() for ref in refs),name
    assert set(ref for ref in refs if ref.startswith('chapters/'))==set(str(p.relative_to(root)) for p in chapters),name
print('全18章の構造・索引リンク検査成功')


# 最終原稿検査：数式区切り、演習と解答、図参照、生成SVG、索引リンク。
from xml.etree import ElementTree as ET
from urllib.parse import unquote
all_qmd=[root/name for name in re.findall(r'^    - (.+\.qmd)$',config,re.M)]
ids=set(); figures=set(); exercises=sections=0
for p in all_qmd:
    s=p.read_text(encoding='utf-8')
    assert not re.search(r'^\$\s*$',s,re.M),(p,'single-dollar delimiter')
    assert not re.search(r'\\(?:rm|bf|it|sf|tt|sc)\b',s),p
    assert s.count('$$')%2==0,p
    # 個人情報は原稿レビューで点検する。個人の属性・生活圏を検査コードにも保存しない。
    for link in re.findall(r'\]\(([^)]+\.qmd)\)',s):
        assert (p.parent/unquote(link)).is_file(),(p,link)
    if p.parent!=root/'chapters': continue
    ex=s.split('## 演習と解答',1)[1].split('## 到達目標と次章',1)[0]
    question,answer=ex.split('**解答**',1)
    qn=re.findall(r'^(\d+)\. ',question,re.M)
    an=re.findall(r'^(\d+)\. ',answer,re.M)
    assert qn==an==[str(i+1) for i in range(len(qn))] and qn,p
    exercises+=len(qn)
    sections+=len([x for x in re.findall(r'^## (.+)$',s,re.M) if x not in ('演習と解答','到達目標と次章')])
    for caption,path,id in re.findall(r'!\[([^\]]+)\]\((\.\./figures/[^)]+)\)\{#([^}]+)\}',s):
        assert caption and id.startswith('fig-') and id not in ids,(p,id)
        ids.add(id)
        f=(p.parent/path).resolve()
        assert f not in figures and f.is_file(),(p,f)
        figures.add(f)
        el=ET.parse(f).getroot()
        assert el.tag.endswith('}svg') and len(el.attrib.get('viewBox','').split())==4,f
assert len(ids)==len(figures)==33
assert exercises==95 and sections==76,(exercises,sections)
assert len(all_qmd)==23
print(f'最終原稿検査：{len(chapters)}章、{sections}節、{exercises}演習、{len(figures)}図、巻末資料の相対参照')

# 巻頭は番号付き本文33図と独立した比較図7枚。
overview=re.findall(r'\]\((figures/overview_[a-z_]+\.svg)\)',(root/'index.qmd').read_text())
assert len(overview)==len(set(overview))==7
for f in overview:
    assert ET.parse(root/f).getroot().tag.endswith('}svg')
for p in chapters:
    intro=p.read_text().split('\n## ',1)[0]
    for marker in ('**この章で答えたい問い**','**先に結論**','**この章で学ぶ理由**'):
        assert marker in intro,(p,marker)
print('巻頭7図・全18章の具体的な学習動機を検査')


# 節の具体的な動機と章末の判断への接続を検査する。
motives=[]
for p in all_qmd:
    s=p.read_text(encoding='utf-8')
    assert '既習' not in s and '初読の範囲' not in s and '初読の理解範囲' not in s,p
    if p.parent != root/'chapters': continue
    notes=re.findall(r'(?m)^::: \{\.callout-note\}\n([^\n]+)\n:::',s)
    expected=[x for x in re.findall(r'^## (.+)$',s,re.M) if x not in ('演習と解答','到達目標と次章')]
    assert len(notes)==len(expected) and all(len(x)>=35 for x in notes),p
    assert s.count('**判断に戻る**：')==1,p
    assert s.split('## 到達目標と次章',1)[1].lstrip().startswith('**判断に戻る**：'),p
    motives.extend(notes)
assert len(motives)==len(set(motives))==76
print('全76節の課題導入・18章末の判断への接続・他教材前提の旧ラベル除去を検査')


# 図の直後に具体的な読み取り方を置く。全33図を確認。
reading_guides=[]
for p in chapters:
    s=p.read_text(encoding='utf-8')
    matches=re.findall(r'(?m)^!\[[^\n]+\]\(\.\./figures/[^\n]+\)\{#fig-[^}]+\}\n\n([^\n]+)',s)
    assert len(matches)==len(re.findall(r'\{#fig-[^}]+\}',s)),p
    assert all(len(x)>=20 and not x.startswith(('#','!',':::','$$')) for x in matches),p
    reading_guides.extend(matches)
assert len(reading_guides)==len(set(reading_guides))==33
print('全33本文図の具体的な読み取り説明を確認')
