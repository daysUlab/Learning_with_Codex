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
