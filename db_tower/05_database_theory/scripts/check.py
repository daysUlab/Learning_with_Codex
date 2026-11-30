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

# 第4章：関係計算、バッグと三値論理の本文実験
chapter = root/'chapters/04_relational_calculus_sql.qmd'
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
assert ns['calc'] == {('P01',),('P02',)}
assert ns['no_a01'] == {('P03',)}
assert ns['bag'] == {('P01',):2,('P02',):1}
assert ns['distinct'] == {('P01',),('P02',)}
assert ns['equal'] == [('P01',)]
assert ns['unequal'] == [('P02',)]
assert ns['unknown'] == [('P03',)]
assert ns['not_in'] == []
assert ns['not_exists'] == {('P02',),('P03',)}
assert ns['counts'] == [(3,2)]
db = ns['db']
# SQLと独立に定めた三値論理の全9組×2演算＋NOT3組
values = (1,0,None)
AND = ((1,0,None),(0,0,0),(None,0,None))
OR = ((1,1,1),(1,0,None),(1,None,None))
for i,x in enumerate(values):
    assert db.execute('SELECT NOT ?', (x,)).fetchone()[0] == (0,1,None)[i]
    for j,y in enumerate(values):
        assert db.execute('SELECT ? AND ?', (x,y)).fetchone()[0] == AND[i][j]
        assert db.execute('SELECT ? OR ?', (x,y)).fetchone()[0] == OR[i][j]
assert db.execute("SELECT count(*) FROM (SELECT 1 UNION ALL SELECT 1)").fetchone() == (2,)
assert db.execute("SELECT count(*) FROM (SELECT 1 UNION SELECT 1)").fetchone() == (1,)
assert db.execute("SELECT DISTINCT NULL UNION SELECT NULL").fetchall() == [(None,)]
assert db.execute("SELECT NULL = NULL").fetchone() == (None,)
assert db.execute("""SELECT p FROM assignment a WHERE a.factory IS NOT NULL
 AND NOT EXISTS (SELECT 1 FROM excluded e WHERE a.factory=e.factory)""").fetchall() == [('P02',)]
# 重複度2×3の結合
assert db.execute("""WITH r(x) AS (SELECT 1 UNION ALL SELECT 1),
 s(x) AS (SELECT 1 UNION ALL SELECT 1 UNION ALL SELECT 1)
 SELECT COUNT(*) FROM r JOIN s ON r.x=s.x""").fetchone() == (6,)
# ドメインを広げてもPで制限した結果は不変
P = {'P01','P02','P03'}
U = {('P01','A01'),('P01','A02'),('P02','A01')}
for D in (P, P | {'X01','X02'}):
    assert {p for p in D if p in P and (p,'A01') not in U} == {'P03'}
print('第4章：本文SQL、バッグ、三値論理21条件、候補範囲検査: 合格')

# 第5章：キー・参照制約・索引前後の結果を検証
chapter = root/'chapters/05_keys.qmd'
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
assert ns['violations'] == [True]*4
assert sorted(ns['before']) == sorted(ns['after']) == [('P01',2),('P02',3)]
db = ns['db']
assert db.execute('PRAGMA foreign_key_check').fetchall() == []
assert any(r[1]=='usage_by_c' for r in db.execute('PRAGMA index_list(usage)'))
assert ns['plan_before'] and ns['plan_after']
# 属性集合の包含極小性と最小性を区別する
A = ('i','s','n')
subsets = [frozenset(c) for k in range(4) for c in itertools.combinations(A,k)]
superkeys = [k for k in subsets if 'i' in k or {'s','n'} <= k]
candidate = {k for k in superkeys if not any(j < k for j in superkeys)}
assert candidate == {frozenset({'i'}),frozenset({'s','n'})}
assert len(superkeys) == 5
print('第5章：候補キー列挙・制約違反4例・索引前後の結果照合: 合格')

# 第6章：FDの定義・反例・SQL違反検出の照合
chapter = root/'chapters/06_functional_dependencies.qmd'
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
assert ns['clean'] == []
assert ns['qty_conflict'] == [('A01',)]
assert ns['accidental'] == []
assert ns['later'] == [(2,)]
assert ns['bad'] == [('A01',)]
def fd(rows, X, Y):
    return all(not all(t[i]==u[i] for i in X)
               or all(t[i]==u[i] for i in Y)
               for t in rows for u in rows)
# 3属性2値の全8タプル、全256関係、左右各8属性集合
universe = list(itertools.product(range(2), repeat=3))
subsets = [tuple(c) for k in range(4)
           for c in itertools.combinations(range(3),k)]
db = ns['db']
db.execute('CREATE TABLE model(a INTEGER NOT NULL,b INTEGER NOT NULL,c INTEGER NOT NULL)')
cols = ('a','b','c')
checks = 0
for mask in range(256):
    rows = [t for i,t in enumerate(universe) if mask & (1<<i)]
    db.execute('DELETE FROM model')
    db.executemany('INSERT INTO model VALUES (?,?,?)', rows)
    for X in subsets:
        for Y in subsets:
            lhs = ' AND '.join(f'l.{cols[i]}=r.{cols[i]}' for i in X) or '1'
            rhs = ' OR '.join(f'l.{cols[i]}<>r.{cols[i]}' for i in Y) or '0'
            sql = f'SELECT EXISTS(SELECT 1 FROM model l CROSS JOIN model r WHERE ({lhs}) AND ({rhs}))'
            assert fd(rows,X,Y) == (db.execute(sql).fetchone()[0]==0)
            if set(Y)<=set(X):
                assert fd(rows,X,Y)
            checks += 1
assert checks == 16384
print('第6章：本文SQL・FDの有限モデル16384条件照合: 合格')

# 第7章：Armstrong推論・閉包・有限モデルによる含意の独立照合
chapter = root/'chapters/07_armstrong.qmd'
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
closure = ns['closure']
assert closure('p', ns['fds']) == set('pfa')
assert closure('pc', ns['fds']) == set('pcfaq')
assert closure('c', ns['fds']) == {'c'}
# 独立な意味論：3属性2値の全256関係で各FDの成立ビット集合を作る
attrs = 'abc'
subsets = [''.join(s) for k in range(4) for s in itertools.combinations(attrs,k)]
tuples = [dict(zip(attrs,v)) for v in itertools.product((0,1),repeat=3)]
models = [[t for i,t in enumerate(tuples) if m&(1<<i)] for m in range(256)]
truth = {}
for X in subsets:
    for Y in subsets:
        truth[X,Y] = sum(1<<i for i,r in enumerate(models)
                         if ns['satisfies'](r,X,Y))
pool = [('','a'),('a','b'),('b','c'),('c','a'),
        ('ab','c'),('bc','a'),('ac','b'),('a','bc')]
n = 0
for mask in range(256):
    F = [f for i,f in enumerate(pool) if mask&(1<<i)]
    legal = (1<<256)-1
    for f in F:
        legal &= truth[f]
    for X in subsets:
        C = closure(X,F)
        for Y in subsets:
            semantic = (legal & ~truth[X,Y]) == 0
            assert semantic == (set(Y)<=C), (F,X,Y)
            n += 1
assert n == 16384
print('第7章：本文導出・有限モデル16384含意条件照合: 合格')
