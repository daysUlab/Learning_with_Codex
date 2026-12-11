"""原稿構造・コード同期・独立数値検算。Python標準ライブラリのみ。"""
from pathlib import Path
import re
import itertools
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
chapters = sorted((root / "chapters").glob("*.qmd"))
assert len(chapters) == 48
counts = [6, 7, 7, 6, 7, 7, 8, 7, 7, 8, 6, 7, 8, 8, 7, 7, 7, 7, 7, 7, 7, 8, 7, 8, 7, 8, 8, 8, 7, 7, 8, 7, 7, 7, 7, 7, 7, 8, 9, 9, 7, 7, 8, 8, 8, 7, 8, 8]
success, math_success, failure = [], [], []
for n, (path, count) in enumerate(zip(chapters, counts), 1):
    src = path.read_text(encoding="utf-8")
    headings = re.findall(r"^## (\d+\.\d+) ", src, re.M)
    assert headings == [f"{n}.{j}" for j in range(1, count+1)], path
    assert src.count('title="高校数学からの橋渡し"') == count, path
    for s in re.split(r"^## \d+\.\d+ .*\n", src, flags=re.M)[1:]:
        assert all(x in s for x in ("既習との違い", "具体的なイメージ", "初読の理解範囲")), path
    assert "この章で学ぶ理由" in src and "## 演習問題" in src and "## 解答・解説" in src and "## まとめと次章" in src
    assert src.count("**問題") == 6
    assert src.count("コラム：") >= 1
    (success if n <= 30 else math_success).extend(x.strip() for x in re.findall(r"```lean\n(.*?)```", src, re.S))
    failure.extend(x.strip() for x in re.findall(r"```lean-fail\n(.*?)```", src, re.S))
    ET.parse(root / "figures" / f"fig{n}.svg")
    assert f"chapters/{path.name}" in (root / "_quarto.yml").read_text()
lean_source = (root / "lean/Examples.lean").read_text()
actual = lean_source.split("\n#print axioms")[0].strip()
names = re.findall(r"^(?:theorem|noncomputable def) (\w+)", actual, re.M)
assert re.findall(r"^#print axioms (\w+)", lean_source, re.M) == names
assert len(names) == len(set(names))
assert actual == "\n\n".join(success)
math_source = (root / "lean/MathlibExamples.lean").read_text()
math_actual = math_source.split("\n#print axioms")[0].strip()
math_names = re.findall(r"^theorem (\w+)", math_actual, re.M)
assert re.findall(r"^#print axioms (\w+)", math_source, re.M) == math_names
assert len(math_names) == len(set(math_names))
assert math_actual == "\n\n".join(math_success)
assert math_actual.startswith("import Mathlib\n")
assert not re.search(r"\b(sorry|admit|axiom|unsafe|native_decide)\b", math_actual)
import json
manifest = json.loads((root / "lake-manifest.json").read_text())
assert len(manifest["packages"]) == 9
assert manifest["packages"][0]["rev"] == "db584cd6d46c92f209a44c0f1c829460d327499d"
assert all(re.fullmatch(r"[0-9a-f]{40}", p["rev"]) for p in manifest["packages"])
failure_files = ["ExpectedFailure.lean", "ExpectedTypeFailure.lean", "ExpectedExistsFailure.lean", "ExpectedAddCommFailure.lean"]
assert len(failure_files) == len(failure)
for name, block in zip(failure_files, failure):
    assert (root / "lean" / name).read_text().strip() == block
assert not re.search(r"\b(sorry|admit|axiom|unsafe|native_decide)\b", actual)
for a, b in itertools.product(range(-10,11), repeat=2):
    assert (a+b)**2 == a*a+2*a*b+b*b
    assert (2*a+1)+(2*b+1) == 2*(a+b+1)
    assert (2*a+1)**2 == 2*(2*a*a+2*a)+1
assert 41**2+41+41 == 41*43 == 1763
assert 4**2+4+1 == 21
for n in range(1,101):
    assert 2*sum(range(1,n+1)) == n*(n+1)
    assert sum(range(1,2*n,2)) == n*n
for p,q in itertools.product([False,True], repeat=2):
    imp=lambda a,b: (not a) or b
    assert imp(p,q) == imp(not q,not p)
    assert (not (p and q)) == ((not p) or (not q))
    assert imp(p and q,p)
D=range(3)
assert all(any(x+y==2 for y in D) for x in D)
assert not any(all(x+y==2 for x in D) for y in D)
assert all(any(x==y for y in D) for x in D)
assert not any(all(x==y for x in D) for y in D)
assert not all(any(y>x for y in D) for x in D)
from math import gcd
for a,b in itertools.product(range(41), repeat=2):
    original=gcd(a,b)
    while b:
        r=a%b
        assert 0<=r<b
        a,b=b,r
        assert gcd(a,b)==original
    assert a==original
assert gcd(48,18)==6 and gcd(30,12)==6
assert (lambda f,x:f(f(x)))(lambda x:x+1,3)==5
assert (lambda f,x:f(f(x)))(lambda x:x+2,10)==14
# チャーチ数の反復を独立のPython実装で検算する。
def church(n):
    def numeral(f):
        def apply(x):
            for _ in range(n):
                x = f(x)
            return x
        return apply
    return numeral
def decode(c):
    return c(lambda x: x+1)(0)
def succ(n):
    return lambda f: lambda x: f(n(f)(x))
def add(m,n):
    return lambda f: lambda x: m(f)(n(f)(x))
def mul(m,n):
    return lambda f: lambda x: m(n(f))(x)
for m,n in itertools.product(range(8), repeat=2):
    assert decode(succ(church(m))) == m+1
    assert decode(add(church(m),church(n))) == m+n
    assert decode(mul(church(m),church(n))) == m*n
T=lambda a: lambda b:a
F=lambda a: lambda b:b
for p,q in itertools.product([T,F], repeat=2):
    assert p(7)(9) == (7 if p is T else 9)
    assert p(F)(T) is (F if p is T else T)
    assert p(q)(F) is (q if p is T else F)
from math import factorial
assert factorial(3)==6
# 有限添字・ベクトル・行列の例の独立検算
assert list(range(3)) == [0,1,2]
assert [x+y for x,y in zip([4,7],[4,7])] == [8,14]
assert sum(x*y for x,y in zip([2,3],[4,5])) == 23
assert 4+4==8
# 独自の帰納自然数を0=None、後者=(n,)として検算
def nat_encode(n):
    return None if n==0 else (nat_encode(n-1),)
def nat_decode(n):
    return 0 if n is None else 1+nat_decode(n[0])
def nat_add(a,b):
    return a if b is None else (nat_add(a,b[0]),)
for a,b in itertools.product(range(10),repeat=2):
    assert nat_decode(nat_add(nat_encode(a),nat_encode(b))) == a+b
# 代数の恒等式・数列・リストの独立検算
for a,b,c in itertools.product(range(9), repeat=3):
    assert a*(b+c)==a*c+a*b
    assert (a+b)+c==a+(b+c)
for n in range(101):
    assert 2*sum(range(1,n+1))==n*(n+1)
for a,b in itertools.product(range(10), repeat=2):
    assert len(list(range(a))+list(range(b)))==a+b
# 第31〜36章の具体計算の独立検算（有限例であり一般証明ではない）
from fractions import Fraction
assert Fraction(2,3)+Fraction(1,6)==Fraction(5,6)
assert 2*3*5*7*11*13+1==59*509
for a,b in itertools.product(range(-10,11),repeat=2):
    assert (2*a+1)+(2*b+1)==2*(a+b+1)
    assert (a+b)**2==a*a+2*a*b+b*b
for a,b in itertools.product(range(3),repeat=2):
    assert (a+b)%3==((a+b)*120%360)//120
for e in [Fraction(1,10),Fraction(1,100),Fraction(1,1000)]:
    N=1//e+1
    assert all(Fraction(1,n+1)<e for n in range(N,N+10))
    d=e/2
    assert abs(2*(d/2))<e
# 第37〜42章の有限確率・運動・探索・データ操作の独立検算
assert Fraction(1,6)/Fraction(3,6)==Fraction(1,3)
assert Fraction(sum(range(1,7)),6)==Fraction(7,2)
assert (Fraction(3,4)*Fraction(1,2))/(Fraction(3,4)*Fraction(1,2)+Fraction(1,4)*Fraction(1,2))==Fraction(3,4)
assert 2+3*4==14 and (2+3)*4==20
assert 3**5==243 and 3**10==59049
for a,b,j in itertools.product(range(-4,5),repeat=3):
    assert (a+j)+(b-j)==a+b
    x,y=(a,b) if a<=b else (b,a)
    assert x<=y and sorted([x,y])==sorted([a,b])
for k,l in itertools.product(range(-10,11),repeat=2):
    assert (2*k+1)*(2*l+1)==2*(2*k*l+k+l)+1
# 第43〜48章：候補の反例・独立の型検査器・自由研究の検算
for k,l in itertools.product(range(-10,11),repeat=2):
    assert (2*k+1)+(2*l+1)==2*(k+l+1)
    assert (2*k+1)*(2*l+1)==2*(2*k*l+k+l)+1
for n in range(-20,21):
    assert (n+1)**2-n*n==2*n+1
    for r in range(10):
        assert sum(range(n-r,n+r+1))==(2*r+1)*n
    assert (n+(n+1))%2==1
assert 9/353*100>2.5 and 44/492*100<9
# Pythonで同じ小さな型規則を独立実装。有限テストのみ。
def tiny_infer(ctx,t):
    if t[0]=="var":
        return ctx[t[1]] if 0<=t[1]<len(ctx) else None
    if t[0]=="lam":
        b=tiny_infer([t[1]]+ctx,t[2])
        return ("arr",t[1],b) if b is not None else None
    if t[0]=="app":
        f=tiny_infer(ctx,t[1]); x=tiny_infer(ctx,t[2])
        return f[2] if f and f[0]=="arr" and f[1]==x else None
    return None
p,q=("atom",0),("atom",1)
assert tiny_infer([],("lam",p,("var",0)))==("arr",p,p)
assert tiny_infer([],("lam",p,("lam",q,("var",1))))==("arr",p,("arr",q,p))
assert tiny_infer([],("lam",p,("app",("var",0),("var",0)))) is None
assert tiny_infer([],("var",0)) is None
# 付録・索引の参照と章一覧を確認する。
cfg = (root / "_quarto.yml").read_text()
for name in ["appendix.qmd", "glossary.qmd", "formula_index.qmd", "references.qmd"]:
    path = root / name
    assert path.is_file() and name in cfg
    for target in re.findall(r"\]\((chapters/[^)]+\.qmd)\)", path.read_text()):
        assert (root / target).is_file(), (path, target)
appendix = (root / "appendix.qmd").read_text()
assert re.findall(r"^## ([A-O])　", appendix, re.M) == list("ABCDEFGHIJKLMNO")
assert set(re.findall(r"\]\((chapters/[^)]+\.qmd)\)", appendix)) == {f"chapters/{p.name}" for p in chapters}
assert set(json.loads((root/"lean/mathlib_axioms_expected.json").read_text())) == set(math_names)
print(f"Mathlibコード同期: {len(math_success)}成功ブロック、{len(math_names)}監査対象")
print(f"構造・コード同期・数値検算: {len(chapters)}章、{sum(counts)}節、{len(success)+len(math_success)}成功コードブロック、{len(failure)}失敗コードブロック")
