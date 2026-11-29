"""後編第27章の数値例と図・章登録を検算する。標準ライブラリのみ。"""
from math import pi, sqrt, log10, isclose, cos, sin
from pathlib import Path
import re
import xml.etree.ElementTree as ET

root=Path(__file__).resolve().parents[1]
c=299792458
au=149597870700
yr=365.25*86400
ly=c*yr
pc=648000/pi*au
assert isclose(au/c,499.0048,rel_tol=1e-6)
assert isclose(384400e3/c,1.2822,rel_tol=1e-4)
assert isclose(pc/ly,3.26156,rel_tol=1e-5)
assert isclose((2.5e6*ly)/(384400e3),6.15e13,rel_tol=0.002)
assert isclose(log10(4.24*ly),16.60,abs_tol=0.005)
assert isclose(sqrt(1e27/(4*pi*1e-10))/pc,28.9,rel_tol=0.001)
assert isclose(1.3271244e20/c**2/1000,1.477,rel_tol=0.001)
assert isclose(1/(70/(pc*1e6/1000))/yr/1e9,13.97,rel_tol=0.001)
assert isclose(1/(68/(pc*1e6/1000))/yr/1e9,14.38,rel_tol=0.001)
assert isclose(10*10**((12-2)/5),1000)
chapter=root/"chapters/27_functions_scales.qmd"
body=chapter.read_text(encoding="utf-8")
assert body.startswith("# 第27章")
assert "chapters/27_functions_scales.qmd" in (root/"_quarto.yml").read_text(encoding="utf-8")
figs=re.findall(r"\]\(\.\./figures/([^)]+\.svg)\)",body)
assert len(figs)==7 and len(set(figs))==7
for fig in figs:
    ET.parse(root/"figures"/fig)
assert len(re.findall(r"(?m)^## 27\.",body))==8
print("第27章：数値例・章登録・自作図7点・8節の検算成功")

# 第28章のモデル計算
R=au
T=yr
w=2*pi/T
assert isclose(R*w/1000,29.7853,rel_tol=1e-5)
assert isclose(R*w*w,0.0059303,rel_tol=1e-5)
assert isclose(w*86400*180/pi,0.985626,rel_tol=1e-5)
assert isclose(R*w*86400/1000,2.57345e6,rel_tol=1e-5)
moon_R=384400e3
moon_w=2*pi/(27.3217*86400)
assert isclose(moon_R*moon_w/1000,1.02316,rel_tol=1e-5)
assert isclose(moon_R*moon_w**2,0.00272333,rel_tol=1e-5)
h=86400
assert isclose(R*(1-cos(w*h))/1000,22135,rel_tol=0.002)
assert isclose(0.5*R*w*w*h*h/1000,22135,rel_tol=0.002)
assert isclose(30*cos(pi/3),15)
assert isclose(30*sin(pi/3),25.98076,rel_tol=1e-5)
assert isclose(5*3-3**2/2,10.5)
assert isclose(2*pi*au/1000,9.40e8,rel_tol=0.001)
chapter=root/"chapters/28_vectors_calculus.qmd"
body=chapter.read_text(encoding="utf-8")
assert body.startswith("# 第28章")
assert "chapters/28_vectors_calculus.qmd" in (root/"_quarto.yml").read_text(encoding="utf-8")
figs=re.findall(r"\]\(\.\./figures/([^)]+\.svg)\)",body)
assert len(figs)==7 and len(set(figs))==7
for fig in figs:
    ET.parse(root/"figures"/fig)
assert len(re.findall(r"(?m)^## 28\.",body))==9
print("第28章：数値例・章登録・自作図7点・9節の検算成功")
