"""構造・図・有限集合・本文SQL・演習検算。"""
from pathlib import Path
import itertools
import re
import contextlib, io
import xml.etree.ElementTree as ET
root = Path(__file__).resolve().parents[1]
chapter = root/'chapters/01_relations.qmd'
text = chapter.read_text(encoding='utf-8')
for heading in ['この章で学ぶ理由','演習と解答','解答','初読の到達目標','次章へ']:
    assert re.search(r'^#{2,3} '+heading+r'\b', text, re.M), heading
for section in re.split(r'^## ', text, flags=re.M)[1:]:
    heading, _, body = section.partition('\n')
    if '{.unnumbered}' not in heading:
        assert body.strip().startswith('::: {.callout-tip}'), heading
assert text.count('$$') % 2 == 0
for path in re.findall(r'!\[[^\]]*\]\(([^)]+)\)', text):
    ET.parse(chapter.parent/path)
for rel in re.findall(r'- (\S+\.qmd)', (root/'_quarto.yml').read_text(encoding='utf-8')):
    assert (root/rel).is_file(), rel
p, c = {'P01','P02'}, {'A01','A02','A03'}
u = {('P01','A01'), ('P01','A02'), ('P02','A01')}
assert len(set(itertools.product(p,c))) == 6
assert u <= set(itertools.product(p,c)) and len(u) == 3
assert len(u | {('P02','A03')}) == 4
assert len(set(itertools.product(range(4),range(5)))) == 20
assert {b for _,b in u} == {'A01','A02'}
code = re.search(r'```python\n(.*?)\n```', text, re.S).group(1)
out = io.StringIO()
ns = {}
with contextlib.redirect_stdout(out):
    exec(code, ns)
assert out.getvalue().splitlines() == ['(4,)','(3,)'], out.getvalue()
db = ns['db']
assert db.execute('SELECT component, COUNT(*) FROM usage GROUP BY component ORDER BY component').fetchall() == [('A01',3),('A02',1)]
assert db.execute('SELECT DISTINCT component FROM usage ORDER BY component').fetchall() == [('A01',),('A02',)]
print('第1章の構造・図XML・集合・本文SQL・演習の代表検算: 合格')
