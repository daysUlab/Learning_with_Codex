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
