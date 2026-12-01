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

# 第8〜10章：章構造、本文実験、正規形の検算
def load_chapter(name):
    chapter = root/'chapters'/name
    text = chapter.read_text(encoding='utf-8')
    for heading in ['この章で学ぶ理由','演習と解答','解答','初読の到達目標',
                    'おわりに' if name.startswith('24_') else '次章へ']:
        assert re.search(r'^#{2,3} '+heading+r'\b', text, re.M), heading
    for section in re.split(r'^## ', text, flags=re.M)[1:]:
        heading, _, body = section.partition('\n')
        if '{.unnumbered}' not in heading:
            assert body.strip().startswith('::: {.callout-tip}'), heading
    assert text.count('$$') % 2 == 0
    for path in re.findall(r'!\[[^\]]*\]\(([^)]+)\)', text):
        ET.parse(chapter.parent/path)
    ns = {}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(re.search(r'```python\n(.*?)\n```',text,re.S).group(1), ns)
    return ns

n8 = load_chapter('08_closure_cover.qmd')
closure, subsets, keys, cover = (n8[k] for k in
    ('closure','subsets','candidate_keys','minimal_cover'))
assert set(keys('isn',[('i','sn'),('sn','i')])) == {frozenset('i'),frozenset('sn')}
pool = [('','a'),('a','b'),('b','c'),('c','a'),
        ('ab','c'),('bc','a'),('ac','b'),('a','bc')]
for mask in range(256):
    F = [f for i,f in enumerate(pool) if mask&(1<<i)]
    G = cover(F)
    assert all(closure(x,F)==closure(x,G) for x in subsets('abc'))
    for l,a in G:
        assert all(a not in closure(l-{b},G) for b in l)
        assert a not in closure(l,[f for f in G if f!=(l,a)])
    brute = {x for x in subsets('abc') if closure(x,F)==set('abc')
             and not any(closure(x-{b},F)==set('abc') for b in x)}
    assert set(keys('abc',F)) == brute
print('第8章：256 FD集合の最小被覆・候補キー検査: 合格')

def normal_forms(A,F):
    A=set(A)
    K=keys(A,F)
    prime=set().union(*K)
    second=all(not ((closure(x,F)-prime)&A)
               for k in K for x in subsets(k) if x<k)
    third=bcnf=True
    for x in subsets(A):
        C=closure(x,F)
        if C!=A:
            bcnf &= not bool(C-x)
            third &= not bool((C-x)-prime)
    return second,third,bcnf

def projected(A,F):
    return [(x,b) for x in subsets(A)
            for b in (closure(x,F)&set(A))-x]

n9=load_chapter('09_normalization.qmd')
F9=[('pc','q'),('c','n'),('p','f'),('f','a')]
assert normal_forms('pcqnfa',F9)==(False,False,False)
assert normal_forms('pfa',projected('pfa',F9))==(True,False,False)
for A9 in ('cn','pcq','pf','fa'):
    assert normal_forms(A9,projected(A9,F9))==(True,True,True)
assert n9['raw_updates']==2 and n9['master_updates']==1
print('第9章：2NF・3NF・SQL分解と更新件数検査: 合格')

n10=load_chapter('10_bcnf.qmd')
F10=[('pc','s'),('s','c')]
assert set(keys('pcs',F10))=={frozenset('pc'),frozenset('ps')}
assert normal_forms('pcs',F10)==(True,True,False)
assert normal_forms('sc',projected('sc',F10))==(True,True,True)
assert normal_forms('ps',projected('ps',F10))==(True,True,True)
assert 's' not in closure('pc',projected('sc',F10)+projected('ps',F10))
# 3属性2値の全256関係で合法なrの無損失性を確認
tuples=list(itertools.product((0,1),repeat=3))
legal=0
for mask in range(256):
    r={t for i,t in enumerate(tuples) if mask&(1<<i)}
    if not all((t[:2]!=u[:2] or t[2]==u[2]) and
               (t[2]!=u[2] or t[1]==u[1]) for t in r for u in r):
        continue
    legal+=1
    S={(s,c) for p,c,s in r}
    T={(p,s) for p,c,s in r}
    assert {(p,c,s) for p,s in T for v,c in S if s==v}==r
assert legal>0 and n10['violations']==[('P01','A01')]
print(f'第10章：3NF/BCNF判定・合法{legal}関係の無損失性・制約非保存検査: 合格')

# 第11〜13章：chase・合成・高次従属性の検算
n11=load_chapter('11_lossless_chase.qmd')
n12=load_chapter('12_synthesis_decomposition.qmd')
n13=load_chapter('13_mvd_jd.qmd')
chase=n11['chase']
preserves=n11['preserves']
synthesize=n12['synthesize']
bcnf=n12['bcnf']
join_projections=n13['join_projections']
# 第7〜8章と同じ256 FD集合に対して全二分解の理論式とchaseを照合
A=set('abc')
proper=[x for x in subsets(A) if x and x!=A]
n=0
for mask in range(256):
    F=[f for i,f in enumerate(pool) if mask&(1<<i)]
    for L,R in itertools.combinations(proper,2):
        if L|R!=A:
            continue
        C=closure(L&R,F)
        expected=L<=C or R<=C
        assert chase(A,[L,R],F)[0]==expected
        n+=1
    G=cover(F)
    S=synthesize(A,G)
    B=bcnf(A,F)
    assert chase(A,S,F)[0] and preserves(S,F)
    assert chase(A,B,F)[0]
    assert all(normal_forms(p,projected(p,F))[1] for p in S)
    assert all(normal_forms(p,projected(p,F))[2] for p in B)
assert n==1536
print(f'第11〜12章：二分解{n}条件・合成/分解各256集合検査: 合格')
# 3属性2値の全関係でMVD交換条件と二表JOINを照合
universe=list(itertools.product((0,1),repeat=3))
mvd_count=jd_count=0
for mask in range(256):
    r={t for i,t in enumerate(universe) if mask&(1<<i)}
    swap=all(t[0]!=u[0] or ((t[0],t[1],u[2]) in r
                             and (t[0],u[1],t[2]) in r)
             for t in r for u in r)
    assert swap==(join_projections(r,[(0,1),(0,2)])==r)
    mvd_count+=swap
    P=[(0,1),(0,2),(1,2)]
    j=join_projections(r,P)
    assert r<=j and join_projections(j,P)==j
    jd_count+=j==r
assert mvd_count==100 and jd_count==166
print(f'第13章：全256関係のMVD/JD検査（MVD成立{mvd_count}、JD成立{jd_count}）: 合格')

# 第14〜16章：期間重複・SQL計測・索引のページモデル
n14=load_chapter('14_model_limits.qmd')
n15=load_chapter('15_query_plans.qmd')
n16=load_chapter('16_indexes.qmd')
intervals=list(itertools.combinations(range(8),2))
for (a,b),(c,d) in itertools.product(intervals,repeat=2):
    assert (a<d and c<b)==bool(set(range(a,b))&set(range(c,d)))
assert len(intervals)**2==784
assert set(n14['overlap']())=={('P01',0,5),('P01',5,10)}
assert n15['before'][0]==n15['after'][0]==[(1000,8991)]
assert len(n16['base'][0])==20
assert all(n16[k][0]==n16['base'][0] for k in ('reverse','forward','cover'))
assert (4096-96)//100==40 and 1_000_000//40==25000
height=n16['height']
for N in (1,100,101,20000,20001,1_000_000,4_000_000,4_000_001):
    h=height(N,100,200)
    assert N<=100*200**(h-1)
    if h>1:
        assert N>100*200**(h-2)
for k,expected in ((1000,1012),(10000,10102),(50000,50502)):
    assert 3+(k+99)//100-1+k==expected
print('第14〜16章：期間784条件・SQLite検索結果・ページモデル検査: 合格')

# 第17〜19章：結合・直列化・WAL/スナップショット
n17=load_chapter('17_join_optimization.qmd')
n18=load_chapter('18_transactions.qmd')
n19=load_chapter('19_recovery_mvcc.qmd')
from collections import Counter
bags=[tuple((k,'v') for k in ks)
      for size in range(3)
      for ks in itertools.product((0,1,None),repeat=size)]
for R,S in itertools.product(bags,repeat=2):
    ref=Counter(n17['nested'](R,S))
    assert Counter(n17['hashed'](R,S))==Counter(n17['merged'](R,S))==ref
    r=Counter(x[0] for x in R if x[0] is not None)
    s=Counter(x[0] for x in S if x[0] is not None)
    assert sum(ref.values())==sum(v*s[k] for k,v in r.items())
assert len(bags)**2==169
# 3トランザクション、各read/write一回の全90合法な交差
ops=[(i,a,'x') for i in range(3) for a in ('r','w')]
count=serial=0
for p in itertools.permutations(ops):
    if any(p.index((i,'r','x'))>p.index((i,'w','x')) for i in range(3)):
        continue
    edges=n18['conflict_edges'](p)
    brute=any(all(o.index(i)<o.index(j) for i,j in edges)
              for o in itertools.permutations(range(3)))
    order=n18['serial_order'](p)
    assert (order is not None)==brute
    if order is not None:
        assert all(order.index(i)<order.index(j) for i,j in edges)
    serial+=brute
    count+=1
assert (count,serial)==(90,6)
assert n18['balances']=={'A':7,'B':3}
assert n19['observed']==(10,10,7,'SQLITE_BUSY_SNAPSHOT')
assert [n19['recover'](n19['base'],n19['log'][:i])
        for i in range(5)]==[{'A':10,'B':0}]*3+[{'A':7,'B':3}]*2
print('第17〜19章：結合169条件・直列化90スケジュール・復旧5接頭辞・WAL実験: 合格')

# 第20〜22章：製造業ケース・DDL・スター型
n20=load_chapter('20_manufacturing.qmd')
n21=load_chapter('21_schema_sql.qmd')
n22=load_chapter('22_dimensional.qmd')
for q in range(1,101):
    assert n20['explode']('P01',q,n20['bom'])=={
        'S01':2*q,'A01':7*q,'A02':4*q}
assert n20['required']==n21['required']=={'A01':70,'A02':40,'S01':20}
assert n21['completed']==13
assert n22['final']==(13,2) and n22['regional']=={'東':19,'中央':9}
assert n22['wrong']==(6,47)
assert n22['db'].execute('SELECT COUNT(*),SUM(good) FROM fact').fetchone()==(4,28)
# 期間の重複・欠落を検出する独立ケース
dim=n22['db']
match_sql="""SELECT s.event_id FROM staging s
 LEFT JOIN factory_dim d ON s.code=d.code AND d.s<=s.day AND s.day<d.e
 GROUP BY s.event_id HAVING COUNT(d.factory_key)<>1"""
dim.execute("INSERT INTO factory_dim VALUES (4,'F01','西',1,3)")
assert {x[0] for x in dim.execute(match_sql)}=={'E1','E2'}
dim.execute("DELETE FROM factory_dim WHERE factory_key=4")
dim.execute("INSERT INTO staging VALUES ('EX',99,'F01',20,1,0)")
assert dim.execute(match_sql).fetchall()==[('EX',)]
print('第20〜22章：BOM100条件・CSV復元・制約5件・SCD2集計/期間品質: 合格')

# 第23〜24章：データ配置と総合比較
n23=load_chapter('23_lakehouse.qmd')
n24=load_chapter('24_capstone.qmd')
counts=[0]; sums=[0]
for day in range(100):
    qty=[q for d,q in n23['rows'] if d==day]
    counts.append(counts[-1]+len(qty))
    sums.append(sums[-1]+sum(qty))
for a,b in itertools.combinations(range(101),2):
    baseline=(counts[b]-counts[a], sums[b]-sums[a])
    assert n23['query'](n23['unclustered'],a,b)[1:]==n23['query'](n23['clustered'],a,b)[1:]==baseline
assert len(list(itertools.combinations(range(101),2)))==5050
assert n23['before']==(100,300,2682)
assert n23['after']==(3,300,2682)
assert len(n24['reports'])==4
assert all(len(r)==12 for r in n24['reports'].values())
assert 35*(10-2)==100*(3-1)+80
assert 36*(10-2)>100*(3-1)+80
print('第23〜24章：5050範囲のスキップ同値・12設計ケース・損益分岐検査: 合格')

# 横断レビュー：目次・演習番号・図参照・Python構文・巻末索引
config=(root/'_quarto.yml').read_text(encoding='utf-8')
chapter_names=re.findall(r'- (chapters/\S+\.qmd)',config)
assert len(chapter_names)==24
assert [int(Path(p).name[:2]) for p in chapter_names]==list(range(1,25))
assert set(chapter_names)=={str(p.relative_to(root)) for p in (root/'chapters').glob('*.qmd')}
ids=set()
figures=set()
exercise_count=0
python_blocks=0
for rel in chapter_names+['index.qmd','study_guide.qmd','references.qmd']:
    p=root/rel
    source=p.read_text(encoding='utf-8')
    # フェンス内のPythonコメントを見出しと誤認しない。
    prose=re.sub(r'^```[^\n]*\n[\s\S]*?^```[ \t]*$', '', source, flags=re.M)
    for marker in re.findall(r'\{#([A-Za-z0-9_-]+)',prose):
        assert marker not in ids,(rel,marker)
        ids.add(marker)
    for target in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',prose):
        f=(p.parent/target).resolve()
        assert f.is_file(),(rel,target)
        ET.parse(f)
        figures.add(f)
    for target in re.findall(r'(?<!!)\[[^\]]*\]\(([^)]+\.qmd)\)',prose):
        assert (p.parent/target).is_file(),(rel,target)
    for code in re.findall(r'^```python\n([\s\S]*?)^```$',source,re.M):
        compile(code,rel,'exec')
        python_blocks+=1
    if rel in chapter_names:
        q,sep,a=prose.partition('### 解答 {.unnumbered}')
        assert sep,rel
        q=q.split('## 演習と解答 {.unnumbered}',1)[1]
        a=a.split('## 初読の到達目標',1)[0]
        nums=lambda s:[int(x) for x in re.findall(r'^(\d+)\. ',s,re.M)]
        expected=list(range(1,len(nums(q))+1))
        assert nums(q)==nums(a)==expected and len(expected)>=5,rel
        exercise_count+=len(expected)
assert exercise_count==186
assert len(figures)==34
assert python_blocks>=24
guide=(root/'study_guide.qmd').read_text(encoding='utf-8')
for i,rel in enumerate(chapter_names,1):
    assert f'[{i}]({rel})' in guide,rel
# 最小被覆が一意でない例
G1=[('a','b'),('b','c'),('c','a')]
G2=[('a','c'),('c','b'),('b','a')]
for G in (G1,G2):
    assert all(closure(x,G)==set('abc') for x in 'abc')
    assert all(y not in closure(x,[g for g in G if g!=(x,y)]) for x,y in G)
print(f'横断検査: 24章、演習{exercise_count}問、図{len(figures)}点、Python {python_blocks}ブロック、索引リンク: 合格')

# KOMA-Scriptの現行文書クラスで未定義の旧式フォント命令を禁止。
for rel in chapter_names+['index.qmd','study_guide.qmd','references.qmd']:
    source=(root/rel).read_text(encoding='utf-8')
    prose=re.sub(r'^```[^\n]*\n[\s\S]*?^```[ \t]*$', '', source, flags=re.M)
    assert not re.search(r'\\(?:rm|bf|it|sf|tt|sl|sc|cal)\b',prose), rel
print('旧式LaTeXフォント命令検査: 合格')

# 各番号付き節に、既習事項・初読範囲に加えて具体的な到達点を置く。
motivation_count=0
for rel in chapter_names:
    source=(root/rel).read_text(encoding='utf-8')
    prose=re.sub(r'^```[^\n]*\n[\s\S]*?^```[ \t]*$', '', source, flags=re.M)
    for section in re.split(r'^## ',prose,flags=re.M)[1:]:
        heading=section.splitlines()[0]
        if '{.unnumbered}' in heading:
            continue
        assert section.split('\n',1)[1].lstrip().startswith('::: {.callout-tip}\n**なぜ学ぶのか・できるようになること**：'), (rel,heading)
        motivation_count+=1
assert motivation_count==122, motivation_count
print(f'節別の学習動機・具体的到達点: {motivation_count}節 合格')
