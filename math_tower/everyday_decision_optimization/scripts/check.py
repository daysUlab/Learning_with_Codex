from pathlib import Path
from math import isclose
import re
from generate_figure import render, render_bayes
from xml.etree import ElementTree

root=Path(__file__).resolve().parents[1]
q=(root/'_quarto.yml').read_text()
for name in re.findall(r'^\s*-\s+(\S+\.qmd)\s*$',q,re.M):
    assert (root/name).is_file(),name
chap=(root/'chapters/01_parking.qmd').read_text()
for item in ['この章で学ぶ理由','演習と解答','到達目標と次章','適用限界','fig-parking-tradeoff']:
    assert item in chap,item
assert chap.count('::: {.callout-note}')==4
assert isclose(2*120/0.8,300)
assert isclose(2*20/0.8,50)
assert isclose((60+300-300)/(300-50),.24)
assert isclose((60+420-300)/(420-50),180/370)
assert isclose(60+50*.4+420*.6,332)
assert isclose(20+50+200/1.25,230)
assert isclose(90/250,.36)
render()
ElementTree.parse(root/'figures/parking_tradeoff.svg')
chap2=(root/'chapters/02_probability.qmd').read_text()
for item in ['この章で学ぶ理由','演習と解答','到達目標と次章','適用限界','fig-bayes-update']:
    assert item in chap2,item
assert chap2.count('::: {.callout-note}')==3
for path in (root/'chapters').glob('*.qmd'):
    assert not re.search(r'\\(?:rm|bf|it|sf|tt|sc)\b',path.read_text()),path
assert isclose(.8*.3+.2*.7,.38)
assert isclose(.8*.3/.38,12/19)
assert isclose(.2*.3/.62,3/31)
assert isclose(.8*.05/(.8*.05+.2*.95),4/23)
assert isclose(.8*.1/(.8*.1+.2*.9),4/13)
assert isclose(360-250*6/19,281.0526315789474)
assert isclose(60+50*6/19+420*(1-6/19),363.1578947368421)
render_bayes()
ElementTree.parse(root/'figures/bayes_update.svg')
print('第1〜2章の構造・代表例・図形式の検査成功')
