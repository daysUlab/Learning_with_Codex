from pathlib import Path
from math import pi, sin, isclose
import re

root = Path(__file__).resolve().parents[1]
config = (root / "_quarto.yml").read_text()
chapters = re.findall(r"^\s*- (\S+\.qmd)\s*$", config, re.M)
assert chapters and chapters[0] == "index.qmd"
assert len(chapters) == len(set(chapters))
for path in chapters:
    source = (root / path).read_text()
    assert source.startswith("# "), path
    assert source.count("$$") % 2 == 0, path
assert set(root.glob("chapters/*.qmd")) == {root / p for p in chapters if p.startswith("chapters/")}
L = pi / (2 * 1.267 * 0.0025)
assert 495 < L < 497
assert 991 < 2 * L < 993
assert isclose(sin(1.267 * 0.0025 * L)**2, 1.0)
assert isclose(sin(0)**2, 0.0)
print("原稿登録・数式区切り・振動の代表検算: OK")

from math import sqrt
import xml.etree.ElementTree as ET
from fractions import Fraction
for path in chapters:
    source = (root / path).read_text()
    for link in re.findall(r"!\[[^\]]*\]\(([^)]+\.svg)\)", source):
        target = (root / path).parent / link
        assert target.is_file(), target
        ET.parse(target)
assert Fraction(2,3)*2-Fraction(1,3) == 1
assert Fraction(2,3)-2*Fraction(1,3) == 0
assert Fraction(-1,3) == Fraction(2,3)-1
v = 246
ye = sqrt(2)*0.000511/v
ynu = sqrt(2)*5e-11/v
assert isclose(ye, 2.94e-6, rel_tol=0.003)
assert isclose(ynu, 2.87e-13, rel_tol=0.003)
assert isclose(2*ynu, 5.75e-13, rel_tol=0.003)
assert isclose(ye/ynu, 1.022e7)
print("第2章：図参照・SVG構文・電荷・湯川結合の代表検算: OK")

from math import cos
from cmath import exp
for theta in [0, pi/6, pi/4]:
    for phase in [0, pi/2, pi, 2*pi, .37]:
        c, s = cos(theta), sin(theta)
        a = c*s*(exp(-1j*phase)-1)
        survival = c*c+s*s*exp(-1j*phase)
        assert isclose(abs(a)**2, sin(2*theta)**2*sin(phase/2)**2, abs_tol=1e-12)
        assert isclose(abs(a)**2+abs(survival)**2, 1, abs_tol=1e-12)
assert isclose(1000/(4*1e9*1.97327e-7), 1.267, rel_tol=.001)
emax = 2*1.267*.0025*295/pi
assert .594 < emax < .596
assert isclose(1-sin(1.267*.0025*295/.6)**2, .00018, rel_tol=.1)
assert isclose(.0059-.0034,.0025)
print("第3章：複素振幅、確率保存、単位換算、T2K代表値: OK")

# 旧式TeXフォント命令はKOMA-Scriptでエラーになるため禁止。
for path in chapters:
    source = (root / path).read_text()
    assert not re.search(r"\\(?:rm|bf|it|sf|tt|sc|sl)\b", source), path
from math import log, hypot
n_atoms = 1e6/136*6.022e23
assert isclose(n_atoms*log(2)/3.8e26, 8.08, rel_tol=.005)
assert isclose(abs(10+10j), sqrt(200))
assert isclose((3+hypot(3,4))/2,4)
assert isclose((hypot(3,4)-3)/2,1)
# 安定な小固有値の式で桁落ちを回避する。
for md, heavy in [(100.,2e14),(1.,2e10),(10.,2e12)]:
    light = 2*md*md/(hypot(heavy,2*md)+heavy)
    assert isclose(light*1e9,.05,rel_tol=1e-12)
    assert isclose(light*(hypot(heavy,2*md)+heavy)/2,md**2)
assert isclose(100**2/(5e-11),2e14)
print("第4章：旧式TeX検査・半減期・複素位相・質量固有値: OK")

# 第5章：単位・符号・宇宙論の概算。
from math import exp as real_exp
gstar = 106.75
Mpl = 1.22e19
M = 1e10
hubble = 1.66*sqrt(gstar)*M**2/Mpl
width = 1e-6*M/(8*pi)
assert isclose(hubble, 141, rel_tol=.01)
assert isclose(width, 398, rel_tol=.01)
assert isclose(width/hubble, 2.83, rel_tol=.01)
assert isclose(real_exp(-10), 4.54e-5, rel_tol=.002)
assert isclose(real_exp(-2), .1353, rel_tol=.002)
assert (6-(-3)) == (0-(-9))
assert (499998-500002)/1e6 == -4e-6
eta = 6.1e-10
yb = eta/7.04
yn = 135*1.2020569/(4*pi**4*gstar)
epsilon = -yb/((28/79)*.1*yn)
assert isclose(yb, 8.66e-11, rel_tol=.002)
assert isclose(yn, .00390, rel_tol=.002)
assert isclose(epsilon, -6.3e-7, rel_tol=.02)
assert isclose(7.04*(28/79)*(-epsilon)*.1*yn, eta)
print("第5章：膨張率、崩壊幅、符号、洗い流し、観測量の逆算: OK")

# 部構成と第6章の代表計算。
assert config.count("    - part:") == 2 or config.count("    - part:") == 3
assert chapters.index("chapters/05_leptogenesis.qmd") < chapters.index("chapters/06_decay_width.qmd")
for m in (20.,1e10):
    p = m/2
    y2 = 1e-6
    one = p/(8*pi*m*m) * y2*m*m/2
    assert isclose(one, y2*m/(32*pi))
    assert isclose(4*one, y2*m/(8*pi))
assert isclose(6.582e-25/width, 1.65e-27, rel_tol=.01)
assert isclose(4e-6*1e10/(8*pi),1592,rel_tol=.001)
print("第6章：二体位相空間・成分計数・崩壊幅・寿命: OK")

# 第7章：CP差、閾値、非縮退ループ関数、符号の検算。
from math import log1p
for aa, bb, ii in [(1+2j,.1+.3j,.7-.4j),(1,.01j,1j),(1,.02j,1j),(1,.02j,1.)]:
    lhs=abs(aa+bb*ii)**2-abs(complex(aa).conjugate()+complex(bb).conjugate()*ii)**2
    rhs=-4*(complex(aa).conjugate()*bb).imag*complex(ii).imag
    assert isclose(lhs,rhs,abs_tol=1e-12)
assert isclose(sqrt(1-4/16),sqrt(3)/2)
def loop_function(x):
    return sqrt(x)*(1-(1+x)*log1p(1/x)+1/(1-x))
assert isclose(loop_function(100),-.15084,rel_tol=.001)
assert isclose(loop_function(10000),-3/(2*100),rel_tol=.001)
y1=1e-3
y2=1e-2*exp(1j*pi/4)
h12=y1*y2
eps1=(h12**2).imag*loop_function(100)/(8*pi*y1*y1)
assert isclose(eps1,-6.00e-7,rel_tol=.002)
assert isclose(((h12.conjugate())**2).imag*loop_function(100)/(8*pi*y1*y1),-eps1)
assert isclose(246**2/2*1e-6/1e10*1e9,.0030258)
assert isclose(246**2/2*1e-4/1e11*1e9,.030258)
print("第7章：CP干渉・吸収閾値・ループ関数・符号・質量尺度: OK")

# 第8章：有限個の低い振動子準位で交換関係を確認。
# 有限行列では最高準位に境界項があるので、そこを除く。
for n in range(8):
    aa_dag = n + 1
    adag_a = n
    assert aa_dag - adag_a == 1
    assert isclose(sqrt(n+1)**2-sqrt(n)**2,1)
assert isclose(3*(2+0.5),7.5)
assert 3-1==2
# 単一フェルミオンモードの c, c† を2×2行列として検査。
def matmul(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
c=[[0,1],[0,0]]
cd=[[0,0],[1,0]]
assert matmul(cd,cd)==[[0,0],[0,0]]
assert [[matmul(c,cd)[i][j]+matmul(cd,c)[i][j] for j in range(2)] for i in range(2)]==[[1,0],[0,1]]
for p in [0,1,3,10]:
    E=hypot(p,2)
    assert isclose(E*E-p*p,4)
print("第8章：梯子代数・フェルミオン占有・相対論的分散: OK")

# 第9章：作用・Fourier直交・Dyson順序・Wick計数。
from math import factorial
from itertools import permutations
for e in [-.3,0,.3]:
    # 中点則で作用を積分し解析式と比較
    nquad=10000
    action=sum(.5*(1+e*pi*cos(pi*(j+.5)/nquad))**2/nquad for j in range(nquad))
    assert isclose(action,.5+pi*pi*e*e/4,rel_tol=1e-10)
for n1,n2 in [(1,1),(1,2),(2,5)]:
    overlap=sum(exp(2j*pi*(n1-n2)*k/128) for k in range(128))/128
    assert abs(overlap-int(n1==n2))<1e-12
assert isclose(.5*2**2,2) # t0=0,t=2の順序領域
assert len(list(permutations(range(4))))==factorial(4)
assert len({tuple(sorted((tuple(sorted(p[:2])),tuple(sorted(p[2:]))))) for p in permutations(range(4))})==3
print("第9章：作用・Fourier直交・時間順序・収縮計数: OK")

# 第10章：二体位相空間・4×4 Clifford代数・共通ベンチマーク。
assert config.count("    - part:")==3
p0=sqrt((100-25)*(100-1))/20
assert isclose(p0,4.308421984904,rel_tol=1e-8)
e1=hypot(p0,2); e2=hypot(p0,3)
assert isclose(e1+e2,10)
assert isclose(p0*p0/(e1*e2)/(p0/e1+p0/e2),p0/10)
# 標準Dirac表示の4×4行列。追加ライブラリ不要。
def mul4(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
def add4(a,b):
    return [[a[i][j]+b[i][j] for j in range(4)] for i in range(4)]
def scale4(a,s):
    return [[v*s for v in row] for row in a]
def tr4(a):
    return sum(a[i][i] for i in range(4))
I4=[[int(i==j) for j in range(4)] for i in range(4)]
g0=[[int(i==j)*(1 if i<2 else -1) for j in range(4)] for i in range(4)]
pauli=[[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]
gs=[g0]+[[[0 if (i<2)==(j<2) else s[i%2][j%2]*(1 if i<2 else -1) for j in range(4)] for i in range(4)] for s in pauli]
for mu in range(4):
    for nu in range(4):
        expected=2*(1 if mu==0 else -1)*int(mu==nu)
        assert add4(mul4(gs[mu],gs[nu]),mul4(gs[nu],gs[mu]))==scale4(I4,expected)
g5=scale4(mul4(mul4(mul4(*gs[:2]),gs[2]),gs[3]),1j)
PL=scale4(add4(I4,scale4(g5,-1)),.5)
PR=scale4(add4(I4,g5),.5)
for m in (2.,10.,100.):
    slashP=scale4(g0,m)
    slashk=scale4(add4(g0,scale4(gs[3],-1)),m/2)
    spin_avg=tr4(mul4(mul4(mul4(slashk,PR),add4(slashP,scale4(I4,m))),PL))/2
    assert abs(spin_avg-m*m/2)<1e-10
assert isclose(abs(-246**2/2*(1e-6/1e10+1j*1e-4/1e11))*1e9,.03041,rel_tol=.001)
assert isclose(1e-6*1e10/(8*pi),397.89,rel_tol=.0001)
assert isclose(1e-4*1e11/(8*pi),397887.36,rel_tol=.0001)
assert isclose(.75*sin(1.267*.0025*295/.6)**2,.750,rel_tol=.001)
print("第10章：位相空間、Clifford代数、射影トレース、共通入力: OK")

# 第11章：実際の数値計算の出力を確認。
import json
data=json.loads((root/"figures/chapter11_data/summary.json").read_text())
assert isclose(data["efficiency"]["thermal"],.188505119,rel_tol=1e-5)
assert isclose(data["efficiency"]["zero"],.134710804,rel_tol=1e-5)
assert isclose(data["eta_B"]["thermal"],1.22168945e-9,rel_tol=1e-5)
assert isclose(data["eta_B"]["zero"],8.73051987e-10,rel_tol=1e-5)
for path in chapters:
    assert not re.search(r"\\slashed\b",(root/path).read_text()),path
print("第11章：数値解、規格化、観測比較: OK")

# 第12章：Casas-Ibarra の複素直交性、質量観測、数式外TeX命令。
import numpy as np
for b in [-.5,0,.5]:
    w=pi/4+1j*b
    R=np.array([[np.cos(w),np.sin(w)],[-np.sin(w),np.cos(w)]])
    assert np.allclose(R@R.T,np.eye(2))
    dm=np.diag([.01,.05])
    h=R.conj().T@dm@R
    assert isclose((h[0,1]**2).imag,(.01**2-.05**2)/2*np.sinh(2*b),abs_tol=1e-12)
a=.3092*(1-.022)*sqrt(7.50e-5)*1000
b=.022*.05*1000
assert isclose(a+b,3.72,rel_tol=.005)
assert isclose(abs(a-b),1.52,rel_tol=.005)
for path in chapters:
    source=(root/path).read_text()
    prose=re.sub(r"\$\$[\s\S]*?\$\$","",source)
    prose=re.sub(r"\$[^$\n]+\$","",prose)
    prose=re.sub(r"~~~[\s\S]*?~~~","",prose)
    assert not re.search(r"\\(?:not|slashed)\b",prose),path
assert len([p for p in chapters if p.startswith("chapters/")])==12
print("第12章：複素直交行列、質量観測、数式表記、全12章登録: OK")

# 冒頭の改稿：図の充実・SNO中心値の比率。
for p in ["chapters/01_discoveries.qmd","chapters/02_standard_model.qmd"]:
    assert (root/p).read_text().count("![")>=6,p
assert isclose(1.76/(1.76+3.41),.34,rel_tol=.002)
assert isclose(3.41/(1.76+3.41),.66,rel_tol=.002)
print("冒頭改稿：図の追加・SNO中心値の比率: OK")

# 第I部改稿：仮想逆問題と厳密シーソー質量積。
energies=(.4,.6,1.)
counts=(49,2,36)
def toy_loss(dm):
    return sum((2+100*cos(1.267*dm*295/e)**2-n)**2 for e,n in zip(energies,counts))
assert toy_loss(.0025)<min(toy_loss(.002),toy_loss(.003))
for Mtoy in (0,3,8,100):
    mheavy=(hypot(Mtoy,4)+Mtoy)/2
    mlight=4/mheavy
    assert isclose(mheavy*mlight,4)
    assert isclose(mheavy-mlight,Mtoy)
assert isclose((hypot(3,4)+3)/2,4)
print("第I部改稿：仮想逆問題・厳密な質量積: OK")

# 第II部改稿：表示数式の囲い、追加数値例。
for p in chapters:
    assert not re.search(r"(?m)^\s*\$\s*$",(root/p).read_text()),p
assert isclose(sqrt(1-4*.4**2),.6)
assert isclose(abs(1+.01j)**2,abs(1-.01j)**2)
assert isclose(abs(1+.01j*1j)**2-abs(1-.01j*1j)**2,-.04)
assert isclose(sqrt(1-4/9),.7453559924999299)
assert isclose(hypot(3,4),5)
A=np.array([[0,1],[0,0]])
B=np.array([[0,0],[1,0]])
v=np.array([1,0])
assert np.array_equal(A@B@v,v)
assert np.array_equal(B@A@v,np.zeros(2))
print("第II部改稿：表示数式・位相空間・CP対照例・非可換操作: OK")

# 第III部改稿：位相の縮退、washoutの積分因子による定数源の解。
for name in ("thermal","zero"):
    mx=data["eta_B"][name]
    phi=np.deg2rad(data["phase_match_deg"][name])
    assert isclose(mx*sin(2*phi),6.1e-10,rel_tol=1e-6)
    assert isclose(mx*sin(2*(pi/2-phi)),6.1e-10,rel_tol=1e-6)
    assert isclose(abs(.0030258+.030258*np.exp(2j*phi)),
                   abs(.0030258+.030258*np.exp(-2j*phi)))
assert isclose(abs((.01**2-.05**2)/2*np.sinh(1)),.00141024,rel_tol=.0001)
# S=2, W=3, z0=0, zf=1: integrating factor solution.
from scipy.integrate import quad
value=quad(lambda v:2*np.exp(-3*(1-v)),0,1)[0]
assert isclose(value,2*(1-np.exp(-3))/3)
print("第III部改稿：位相の複数解・CP符号・積分因子: OK")

# 巻末資料と章横断参照。本文の式を変更せず索引へ再掲する。
all_sources={p:(root/p).read_text() for p in chapters}
labels={}
for p,source in all_sources.items():
    for ident in re.findall(r"\{#((?:sec|eq)-[a-z0-9-]+)\}",source):
        assert ident not in labels, (ident, p, labels.get(ident))
        labels[ident]=p
for p,source in all_sources.items():
    for ident in re.findall(r"@((?:sec|eq)-[a-z0-9-]+)\b",source):
        assert ident in labels,(p,ident)
assert "glossary.qmd" in chapters and "formula_index.qmd" in chapters
index=all_sources["formula_index.qmd"]
entries=re.findall(r"\*\*[^*\n]+\*\*（@eq-([a-z0-9-]+)）\n\n\$\$\n([\s\S]*?)\n\$\$",index)
original={}
for p in chapters:
    if p.startswith("chapters/"):
        for m in re.finditer(r"\$\$([\s\S]*?)\$\$(?: \{#eq-([a-z0-9-]+)\})?",all_sources[p]):
            if m.group(2):
                original[m.group(2)]=m.group(1).strip()
assert len(entries)==33 and len(original)==33
for key,math in entries:
    assert key in original and original[key]==math.strip(), key
assert {key for key,_ in entries}==set(original)
assert sum(p.startswith("chapters/") and "**読み返す・先へ進む：**" in c for p,c in all_sources.items())==12
print("巻末資料：章横断参照、数式索引と本文の一致、全章の関連節案内: OK")
