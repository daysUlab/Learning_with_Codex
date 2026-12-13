"""原稿・図参照・SVG構文を検査。Python標準ライブラリのみ。"""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
config=(root/'_quarto.yml').read_text(encoding='utf8')
chapters=sorted((root/'chapters').glob('*.qmd'))
assert len(chapters)==5
refs=[]
for p in chapters:
    t=p.read_text(encoding='utf8')
    assert str(p.relative_to(root)) in config and '実践演習' in t and '解答' in t, p
    assert t.count('$$')%2==0, p
    images=re.findall(r'!\[[^\]]*\]\(([^)]+)\)',t)
    assert images,p
    for name in images:
        f=(p.parent/name).resolve()
        assert f.is_file() and f.parent==root/'figures', f
        ET.parse(f)
        refs.append(f)
assert len(refs)==7 and len(set(refs))==7
print('5 chapters, 7 SVG references, exercises and math delimiters OK')
