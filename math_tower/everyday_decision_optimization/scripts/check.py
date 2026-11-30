from pathlib import Path
from math import isclose
import re
from generate_figure import render, render_bayes, render_stopping, render_part2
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
from itertools import product
chap3=(root/'chapters/03_optimal_stopping.qmd').read_text()
for item in ['この章で学ぶ理由','演習と解答','到達目標と次章','適用限界','fig-stopping-threshold']:
    assert item in chap3,item
assert chap3.count('::: {.callout-note}')==5
# 各探索結果列を列挙し、成功時に停止する固定上限戦略の費用を別計算
def enumerate_cost(n,p,c,a,F):
    total=0
    for seq in product((0,1),repeat=n):
        prob=p**sum(seq)*(1-p)**(n-sum(seq))
        cost=c*(seq.index(1)+1)+a if 1 in seq else c*n+F
        total+=prob*cost
    return total
def values(n,p,c,a,F):
    v=[F]
    for _ in range(n):
        v.append(min(F,c+p*min(a,v[-1])+(1-p)*v[-1]))
    return v
v=values(10,.2,40,50,300)
for n in range(11):
    assert isclose(v[n],250+50*.8**n)
    assert isclose(v[n],min(enumerate_cost(j,.2,40,50,300) for j in range(n+1)))
assert all(isclose(x,y) for x,y in zip(v[:4],[300,290,282,275.6]))
assert values(10,.2,60,50,300)==[300]*11
assert values(3,0,40,50,300)==[300]*4
assert values(3,1,40,50,300)==[300,90,90,90]
assert 280<=v[2] and 280>v[3]
assert isclose(.1*(300-50),25)
# 各本文節に節固有の橋渡しを要求。章末演習・到達目標は対象外。
for path in sorted((root/'chapters').glob('*.qmd')):
    sections=re.split(r'^## ',path.read_text(),flags=re.M)[1:]
    for section in sections:
        title,_,body=section.partition('\n')
        if title in ('演習と解答','到達目標と次章'): continue
        assert body.lstrip().startswith('::: {.callout-note}'),(path,title)
        bridge=body.split(':::',2)[1]
        assert all(x in bridge for x in ('既習との違い','具体','初読')),(path,title)
render_stopping()
ElementTree.parse(root/'figures/stopping_threshold.svg')
from math import exp,sqrt
assert isclose(1-exp(-30/120),.22119921692859512)
assert isclose(7200/60,120)
assert isclose(7200*.05/.95,378.94736842105266)
assert isclose(.05+.95*exp(-30/360),.9240421938978571)
assert isclose(.05/(.05+3*.95),1/58)
assert isclose(1-.99**60,.4528433576092388)
assert isclose(1-.95**60,.953930201013048)
assert isclose(1-(1-.05*(1-exp(-30/360)))**60,.21364544855534695)
assert isclose(410-250*.2,360)
assert isclose(410-250*.4,310)
assert isclose(250*sqrt(.24/12000),1.118033988749895)
assert isclose((5.074-3.915)*60,69.54)
for name,figs in [('04_stochastic_process',['04_departure','04_transition']),('05_multilevel_search',['05_floor','05_queue']),('06_monte_carlo',['06_mcse','06_compare'])]:
    ch=(root/'chapters'/f'{name}.qmd').read_text()
    for marker in ('この章で学ぶ理由','演習と解答','到達目標と次章','適用限界'):
        assert marker in ch,(name,marker)
    for fig in figs:
        assert f'../figures/{fig}.svg' in ch,(name,fig)
render_part2()
for fig in ('04_departure','04_transition','05_floor','05_queue','06_mcse','06_compare'):
    ElementTree.parse(root/'figures'/f'{fig}.svg')
print('第1〜6章の構造・数値・図形式検査成功')
