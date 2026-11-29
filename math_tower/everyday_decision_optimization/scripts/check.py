from pathlib import Path
from math import isclose
import re
from generate_figure import render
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
print('第1章の構造・代表例・図形式の検査成功')
