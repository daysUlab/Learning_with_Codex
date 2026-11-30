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

# 第2章：構造と有限モデルの全列挙・本文実験
chapter = root/'chapters/02_functions_predicates.qmd'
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
P, F = ('P01','P02'), ('F01','F02')
pairs = list(itertools.product(P,F))
functions = []
for mask in range(1 << len(pairs)):
    A = {pair for i,pair in enumerate(pairs) if mask & (1 << i)}
    total = all(any((p,f) in A for f in F) for p in P)
    unique = all(sum((p,f) in A for f in F) <= 1 for p in P)
    graph = all(sum((p,f) in A for f in F) == 1 for p in P)
    assert graph == (total and unique)
    if graph:
        functions.append(A)
assert len(functions) == 4
A = {('P01','F01'),('P02','F02')}
assert all(any((p,f) in A for f in F) for p in P)
assert not any(all((p,f) in A for p in P) for f in F)
code = re.search(r'```python\n(.*?)\n```', text, re.S).group(1)
out = io.StringIO()
ns = {}
with contextlib.redirect_stdout(out):
    exec(code, ns)
assert ns['missing'] == [('P03',)]
assert ns['multiple'] == [('P01',)]
db = ns['db']
db.execute("INSERT INTO assignment VALUES ('P02','F01')")
assert db.execute("SELECT COUNT(*) FROM assignment WHERE product='P02'").fetchone() == (2,)
assert db.execute("SELECT COUNT(DISTINCT factory) FROM assignment WHERE product='P02'").fetchone() == (1,)
db.execute("INSERT INTO assignment VALUES ('P02','F99')")
assert db.execute("SELECT a.factory FROM assignment a WHERE NOT EXISTS (SELECT 1 FROM factory f WHERE f.id=a.factory)").fetchall() == [('F99',)]
print('第2章の構造・有限関係全16件・本文SQL・演習の代表検算: 合格')

# 第3章：本文SQLと集合演算、有限関係除算の全列挙
chapter = root/'chapters/03_relational_algebra.qmd'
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
code = re.search(r'```python\n(.*?)\n```', text, re.S).group(1)
ns = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(code, ns)
r = ns['results']
assert r['selection'] == {('P01','A01'),('P01','A02')}
assert r['projection'] == {('A01',),('A02',)}
assert r['union'] == {('P01','A01'),('P01','A02'),('P02','A01'),('P02','A02')}
assert r['difference'] == {('P01','A02'),('P02','A01')}
assert r['intersection'] == {('P01','A01')}
assert len(r['product']) == 9
assert r['join'] == {('P01','A01','ボルト'),('P01','A02','ナット'),('P02','A01','ボルト')}
assert r['division'] == {('P01',)}
db = ns['db']
db.execute("INSERT INTO m VALUES ('A01','別名称')")
assert len(db.execute(ns['queries']['join']).fetchall()) == 5
P, C = ('P01','P02'), ('A01','A02','A03')
pairs = list(itertools.product(P,C))
for mask in range(64):
    U = {v for i,v in enumerate(pairs) if mask & (1<<i)}
    X = {p for p,c in U}
    db.execute('DELETE FROM u')
    db.executemany('INSERT INTO u VALUES (?,?)', U)
    for bmask in range(8):
        B = {v for i,v in enumerate(C) if bmask & (1<<i)}
        quantified = {p for p in X if all((p,c) in U for c in B)}
        missing = {p for p,c in set(itertools.product(X,B))-U}
        assert quantified == X-missing
        db.execute('DELETE FROM b')
        db.executemany('INSERT INTO b VALUES (?)', [(c,) for c in B])
        assert {p for p, in db.execute(ns['queries']['division'])} == quantified
print('第3章：8演算の具体例と関係除算512通りの集合・SQL照合: 合格')
