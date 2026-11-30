from pathlib import Path
from math import isclose
import re
from generate_figure import render, render_bayes, render_stopping, render_part2, render_part3, render_part4, render_part5, render_part6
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
from decision_models import dp,information,robust,P,A,OTHER,STATES
v,act=dp(3)
expected=[(300,300),(290,232.5),(257.5,208.875),(233.875,200.60625)]
for row,pair in zip(v,expected):
    assert all(isclose(row[s],x) for s,x in zip(STATES,pair)),row
assert act[1]['L']=='search' and act[2]['L']=='move'
assert dp(2,60)[1][2]['L']=='search'
# 独立列挙：残り3回、2状態の全決定論的Markov政策を列挙する（3^6）。
def policy_cost(s,n,policy):
    if not n: return 300
    a=policy[(n-1)*2+STATES.index(s)]
    if a=='fallback': return 300
    if a=='move': return 25+policy_cost(OTHER[s],n-1,policy)
    return 30+P[s]*A[s]+(1-P[s])*policy_cost(s,n-1,policy)
for s in STATES:
    assert isclose(v[3][s],min(policy_cost(s,3,p) for p in product(('fallback','search','move'),repeat=6)))
assert all(isclose(a,b) for a,b in zip(information(.3),(300,279.6)))
assert isclose(information(.3,fee=15)[1],294.6)
assert isclose(information(.3,1,0)[1],243)
assert isclose(information(.3,.5,.5)[1],300)
for i in range(101):
    before,after=information(i/100)
    assert after<=before+1e-9
assert isclose(1.159/1.434,.808228730822873,rel_tol=.00001)
rr=robust()
assert min(rr,key=lambda x:x['mean'])['policy']=="表示適応"
assert min(rr,key=lambda x:x['worst'])['policy']=="空車高階・即"
assert min(rr,key=lambda x:x['regret'])['policy']=="表示適応"
assert not any(x['failure']<=10 for x in rr)
assert [x['policy'] for x in rr if x['failure']<=25]==["空車高階・即"]
for name,figs in [('07_dynamic_programming',['07_states','07_values']),('08_partial_observation',['08_belief','08_information']),('09_robust_optimization',['09_pareto','09_robust'])]:
    ch=(root/'chapters'/f'{name}.qmd').read_text()
    for marker in ('この章で学ぶ理由','演習と解答','到達目標と次章','適用限界'):
        assert marker in ch,(name,marker)
    for fig in figs:
        assert f'../figures/{fig}.svg' in ch,(name,fig)
render_part3()
for fig in ('07_states','07_values','08_belief','08_information','09_pareto','09_robust'):
    ElementTree.parse(root/'figures'/f'{fig}.svg')
from everyday_models import queue,orders,km,recovery,errors
assert isclose(queue(18,24)['W'],10)
assert isclose(queue(18,24)['Wq'],7.5)
assert isclose(queue(22,24)['W'],30)
try:
    queue(24,24)
except ValueError:
    pass
else:
    raise AssertionError('unstable queue')
assert isclose((5**2+15**2)/2/(2*10),6.25)
oo=orders()
assert len(oo)==6 and min(o['total'] for o in oo)==52
assert [o['order'] for o in oo if o['feasible']]==['BAC']
assert [o['total'] for o in oo if o['feasible']]==[60]
assert not any(o['feasible'] for o in orders(25))
assert {o['order']:o['b'] for o in oo}=={"ABC":38,"ACB":49,"BAC":28,"BCA":28,"CAB":52,"CBA":34}
assert isclose(3/23,1/(23/3))
assert all(isclose(a[1],b) for a,b in zip(km([(2,1),(4,1),(5,1),(6,0),(6,0)]),[1,.8,.6,.4,.4]))
assert isclose(recovery(7)[0],.6) and isclose(recovery(7)[1],.6) and isclose(recovery(30)[1],.4)
assert isclose(recovery(30)[2],.4)
assert all(isclose(a,b) for a,b in zip(errors(),[9.30254812855608,16.939071758502173,8.730266460678795]))
for name,figs in [('10_queues_and_routes',['10_queue','10_routes']),('11_scheduling',['11_network','11_orders']),('12_model_validation',['12_survival','12_validation'])]:
    ch=(root/'chapters'/f'{name}.qmd').read_text()
    for marker in ('この章で学ぶ理由','演習と解答','到達目標と次章','適用限界'):
        assert marker in ch,(name,marker)
    for fig in figs:
        assert f'../figures/{fig}.svg' in ch,(name,fig)
render_part4()
for fig in ('10_queue','10_routes','11_network','11_orders','12_survival','12_validation'):
    ElementTree.parse(root/'figures'/f'{fig}.svg')
from disaster_models import communication,pickup,home,home_grid,deficit,union_length
assert all(isclose(a,b) for a,b in zip(communication(.2,.6,.5),(.48,.64)))
assert communication(1,1,1)==(0,0)
assert [pickup(72,0,0,6),pickup(36,0,0,2),pickup(72,0,0,2)]==[78,38,74]
assert union_length([(4,7),(6,9)])==5
assert isclose(deficit(7,14,30),10*(exp(-.7)-exp(-1.4)))
assert deficit(7,5,30)==0
assert [tuple(z[k] for k in ('b','k','r','l','stay')) for z in home_grid()]==[tuple(z) for z in [[3,1,0.75,2.5,8.75],[3,2,0.75,2.5,8.75],[7,1,0.25,0.5,7.25],[7,2,0.25,0.5,8],[14,1,0,0,0],[14,2,0,0,0]]]
# 全列挙で閾値によらない不足区間の恒等式を独立検査。
for stocks in product((1,3,7),repeat=3):
    for restores in product((2,5,10),repeat=3):
        for g in (0,2,5,9,15):
            for k in range(min(stocks)+1):
                expected=union_length((b,min(r,g,14)) for b,r in zip(stocks,restores))
                assert home(stocks,k,g,restores)['loss']==expected
for name,figs in [('13_safety_constraints',['13_constraint','13_facilities']),('14_family_and_travel',['14_communication','14_gates']),('15_home_resources',['15_deficit','15_sensitivity'])]:
    ch=(root/'chapters'/f'{name}.qmd').read_text()
    for marker in ('この章で学ぶ理由','演習と解答','到達目標と次章','適用限界'):
        assert marker in ch,(name,marker)
    for fig in figs:
        assert f'../figures/{fig}.svg' in ch,(name,fig)
render_part5()
for fig in ('13_constraint','13_facilities','14_communication','14_gates','15_deficit','15_sensitivity'):
    ElementTree.parse(root/'figures'/f'{fig}.svg')
from final_models import flood,capacity
assert [flood(t,m) for t,m in product((4,6),(0,2))]==[[2,6,0],[2,6,0],[2,5,1],[6,2,0]]
assert [flood(4,0,s) for s in (0,-2,-4)]==[[2,6,0],[2,5,1],[6,2,0]]
assert [flood(6,0,s) for s in (0,-2,-4)]==[[2,5,1],[6,2,0],[6,1,1]]
assert [flood(4,2,s) for s in (0,-2,-4)]==[[2,6,0],[6,2,0],[6,2,0]]
for t,m,s in product(range(15),range(5),range(-4,5)):
    assert sum(flood(t,m,s))==8
for a,c in product((False,True),repeat=2):
    z=capacity(a,c)
    assert len(z)==3 and all(sum(row)==6 for row in z)
assert [sum(row[2] for row in capacity(a,c)) for c,a in product((False,True),repeat=2)]==[12,6,16,10]
for name,figs in [('16_flood_deadlines',['16_deadline','16_outcomes']),('17_compound_disasters',['17_states','17_capacity']),('18_synthesis',['18_workflow','18_sensitivity'])]:
    ch=(root/'chapters'/f'{name}.qmd').read_text()
    for marker in ('この章で学ぶ理由','演習と解答','到達目標と次章','適用限界'):
        assert marker in ch,(name,marker)
    for fig in figs:
        assert f'../figures/{fig}.svg' in ch,(name,fig)
render_part6()
for fig in ('16_deadline','16_outcomes','17_states','17_capacity','18_workflow','18_sensitivity'):
    ElementTree.parse(root/'figures'/f'{fig}.svg')
print('全18章の構造・数値・全列挙・図形式検査成功')

# 巻末資料・全章の章順とcalloutを検査。
import runpy
from generate_overview import render_overview
render_overview()
runpy.run_path(str(root/'scripts'/'check_index.py'))

# 既存の在宅資源実験を別実装で再現（Node.jsを使用）。
import subprocess
subprocess.run(['node',str(root/'research/disaster/verify_phase2.js')],check=True)
# 同一の学習点を用いた指数モデルの比較。
from math import log
hfit=-(7*log(.6)+30*log(.4))/(7**2+30**2)
assert isclose(hfit,0.03273393184677196)
assert isclose(100*(abs(exp(-60*hfit)-.15)+abs(exp(-90*hfit)-.05))/2,0.6127789467884934)

# 家族分散・外出先モデルの独立再現。
import sys
subprocess.run([sys.executable,str(root/'research/disaster/verify_phase1.py')],check=True)
subprocess.run(['node',str(root/'research/disaster/verify_phase3.js')],check=True)

# 水害・複合災害の固定条件での独立再現。
subprocess.run(['node',str(root/'research/disaster/verify_phase4.js')],check=True)
subprocess.run(['node',str(root/'research/disaster/verify_phase5.js')],check=True)

# 公的復旧集計の探索モデルの計算照合（実測外部検証ではない）。
subprocess.run(['node',str(root/'research/disaster/verify_phase6.js')],check=True)
