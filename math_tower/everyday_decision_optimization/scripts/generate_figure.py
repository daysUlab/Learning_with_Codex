from pathlib import Path

def render():
    # SVG, all quantities in seconds; legend explained in Japanese caption.
    x=lambda t: 65+ t*1.3
    y=lambda t: 280-t*0.62
    ticks=''.join(f'<text x="{x(t)}" y="298" text-anchor="middle">{t}</text><line x1="{x(t)}" y1="280" x2="{x(t)}" y2="284" stroke="#334155"/>' for t in (0,100,200,300))
    yt=''.join(f'<text x="55" y="{y(t)+4}" text-anchor="end">{t}</text>' for t in (0,100,200,300,400))
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="520" height="330" viewBox="0 0 520 330">
<rect width="520" height="330" fill="white"/>
<g font-family="sans-serif" font-size="13" fill="#263548">
<path d="M65 20 V280 H470" fill="none" stroke="#334155"/>
{ticks}{yt}
<line x1="{x(0)}" y1="{y(300)}" x2="{x(300)}" y2="{y(300)}" stroke="#a64a22" stroke-width="3"/>
<line x1="{x(0)}" y1="{y(50)}" x2="{x(300)}" y2="{y(350)}" stroke="#246b94" stroke-width="3"/>
<circle cx="{x(250)}" cy="{y(300)}" r="5" fill="#172c3b"/>
<text x="{x(250)-8}" y="{y(300)-10}" text-anchor="end">250 s</text>
<text x="275" y="321" text-anchor="middle">Extra search (s)</text>
<text x="15" y="150" transform="rotate(-90 15 150)" text-anchor="middle">Total time (s)</text>
<text x="80" y="83" fill="#a64a22">Park now: 300 s</text>
<text x="85" y="225" fill="#246b94">Near slot: 50 s + search</text>
</g></svg>'''
    p=Path(__file__).resolve().parents[1]/'figures'/'parking_tradeoff.svg'
    p.parent.mkdir(exist_ok=True)
    p.write_text(svg, encoding='utf-8')

def render_bayes():
    x=lambda p: 65+400*p
    y=lambda p: 280-250*p
    ticks=''.join(f'<text x="{x(p)}" y="298" text-anchor="middle">{p:g}</text><text x="55" y="{y(p)+4}" text-anchor="end">{p:g}</text>' for p in (0,.25,.5,.75,1))
    curve=' '.join(('M' if i==0 else 'L')+f'{x(i/100):.2f} {y(.8*(i/100)/(.8*(i/100)+.2*(1-i/100))):.2f}' for i in range(101))
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="520" height="330" viewBox="0 0 520 330"><rect width="520" height="330" fill="white"/><g font-family="sans-serif" font-size="13" fill="#263548"><path d="M65 20 V280 H470" fill="none" stroke="#334155"/>{ticks}<path d="M65 280 L465 30" stroke="#64748b" fill="none" stroke-dasharray="5 4"/><path d="{curve}" fill="none" stroke="#246b94" stroke-width="3"/><circle cx="{x(.3)}" cy="{y(12/19)}" r="5" fill="#a64a22"/><text x="{x(.3)+10}" y="{y(12/19)-8}">0.30 to 0.632</text><text x="265" y="321" text-anchor="middle">Prior probability</text><text x="15" y="150" transform="rotate(-90 15 150)" text-anchor="middle">Posterior probability</text></g></svg>'''
    p=Path(__file__).resolve().parents[1]/'figures'/'bayes_update.svg'
    p.parent.mkdir(exist_ok=True)
    p.write_text(svg,encoding='utf-8')

def render_stopping():
    x=lambda n: 65+40*n
    y=lambda v: 280-(v-240)*4
    ticks=''.join(f'<text x="{x(n)}" y="298" text-anchor="middle">{n}</text>' for n in range(11))
    yt=''.join(f'<text x="55" y="{y(v)+4}" text-anchor="end">{v}</text>' for v in (240,250,260,270,280,290,300))
    points=' '.join(f'{x(n):.2f},{y(250+50*.8**n):.2f}' for n in range(11))
    dots=''.join(f'<circle cx="{x(n)}" cy="{y(250+50*.8**n)}" r="4" fill="#246b94"/>' for n in range(11))
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="520" height="330" viewBox="0 0 520 330">
<rect width="520" height="330" fill="white"/>
<g font-family="sans-serif" font-size="13" fill="#263548">
<path d="M65 20 V280 H470" fill="none" stroke="#334155"/>
{ticks}{yt}
<path d="M65 {y(250)} H465" stroke="#64748b" stroke-dasharray="5 4" fill="none"/>
<polyline points="{points}" fill="none" stroke="#246b94" stroke-width="3"/>
{dots}
<text x="465" y="{y(250)+18}" text-anchor="end">Limit: 250 s</text>
<text x="265" y="321" text-anchor="middle">Remaining search opportunities</text>
<text x="15" y="150" transform="rotate(-90 15 150)" text-anchor="middle">Stop threshold (s)</text>
</g></svg>'''
    p=Path(__file__).resolve().parents[1]/'figures'/'stopping_threshold.svg'
    p.parent.mkdir(exist_ok=True)
    p.write_text(svg,encoding='utf-8')

from math import exp,sqrt

def lineplot(name,xlabel,ylabel,xmax,ymax,curves,xticks,yticks):
    x=lambda v: 70+400*v/xmax
    y=lambda v: 278-238*v/ymax
    labels=''.join(f'<text x="{x(v)}" y="297" text-anchor="middle">{v:g}</text>' for v in xticks)
    labels+=''.join(f'<text x="62" y="{y(v)+4}" text-anchor="end">{v:g}</text><path d="M70 {y(v)} H470" stroke="#dce3ea"/>' for v in yticks)
    lines=''
    for i,(color,points,label) in enumerate(curves):
        pts=' '.join(f'{x(a):.2f},{y(b):.2f}' for a,b in points)
        lines+=f'<polyline points="{pts}" stroke="{color}" stroke-width="3" fill="none"/><text x="{76 if len(curves)<=2 else 76+220*(i%2)}" y="{15+i*14 if len(curves)<=2 else 15+14*(i//2)}" fill="{color}">{label}</text>'
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="520" height="330" viewBox="0 0 520 330"><rect width="520" height="330" fill="white"/><g font-family="sans-serif" font-size="13" fill="#263548">{labels}<path d="M70 40 V278 H470" stroke="#263548" fill="none"/>{lines}<text x="270" y="321" text-anchor="middle">{xlabel}</text><text x="16" y="160" transform="rotate(-90 16 160)" text-anchor="middle">{ylabel}</text></g></svg>'
    p=Path(__file__).resolve().parents[1]/'figures'/name
    p.parent.mkdir(exist_ok=True)
    p.write_text(svg,encoding='utf-8')

def render_part2():
    blue,orange,gray='#246b94','#a64a22','#64748b'
    t=range(0,601,5)
    lineplot('04_departure.svg','Time (s)','Survival probability',600,1,[(blue,[(i,exp(-i/7200)) for i in t],'1 occupied slot'),(orange,[(i,exp(-i/120)) for i in t],'60 occupied slots')],[0,120,240,360,480,600],[0,.25,.5,.75,1])
    t=range(0,1801,15)
    lineplot('04_transition.svg','Time (s)','Vacancy probability',1800,1,[(blue,[(i,.05+.95*exp(-i/360)) for i in t],'Initially vacant'),(orange,[(i,.05-.05*exp(-i/360)) for i in t],'Initially occupied')],[0,450,900,1350,1800],[0,.25,.5,.75,1])
    ps=[i/1000 for i in range(101)]
    lineplot('05_floor.svg','Slot vacancy probability','Floor vacancy probability',.1,1,[(blue,[(p,1-(1-p)**60) for p in ps],'60 independent slots')],[0,.025,.05,.075,.1],[0,.25,.5,.75,1])
    lineplot('05_queue.svg','Time (h)','Cumulative vehicles',2,80,[(blue,[(0,0),(2,80)],'Arrivals: 40/h'),(orange,[(0,0),(2,60)],'Service: 30/h')],[0,.5,1,1.5,2],[0,20,40,60,80])
    ns=range(100,12100,100)
    lineplot('06_mcse.svg','Independent trials','Standard error (s)',12000,13,[(blue,[(n,250*sqrt(.24/n)) for n in ns],'MC standard error')],[0,3000,6000,9000,12000],[0,3,6,9,12])
    import json
    d=json.loads((Path(__file__).resolve().parents[1]/'research/parking/simulation_v2.json').read_text())
    labels=['Normal','Very busy','Competition']
    keys=['通常','非常に混雑','非常に混雑・競争強い']
    policies=['空車低階・即','空車高階・即','空車低階・70m']
    bars=''
    for i,k in enumerate(keys):
        for j,(policy,color) in enumerate(zip(policies,(blue,orange,gray))):
            value=d[k+'|'+policy]['mean']
            x=78+i*145+j*33
            h=value*18
            bars+=f'<rect x="{x}" y="{265-h}" width="29" height="{h}" fill="{color}"/><text x="{x+14.5}" y="{260-h}" text-anchor="middle" font-size="10">{value:.2f}</text>'
        bars+=f'<text x="{125+i*145}" y="285" text-anchor="middle">{labels[i]}</text>'
    ticks=''.join(f'<text x="52" y="{269-v*18}" text-anchor="end">{v}</text>' for v in (0,3,6,9,12))
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="520" height="310" viewBox="0 0 520 310"><rect width="520" height="310" fill="white"/><g font-family="sans-serif" font-size="12" fill="#263548"><text x="60" y="20">Mean score (min)</text><text x="60" y="36" fill="{blue}">Low first</text><text x="180" y="36" fill="{orange}">High first</text><text x="300" y="36" fill="{gray}">70 m rule</text><path d="M60 45 V265 H510" fill="none" stroke="#263548"/>{ticks}{bars}</g></svg>'
    (Path(__file__).resolve().parents[1]/'figures'/'06_compare.svg').write_text(svg,encoding='utf-8')

def render_part3():
    from decision_models import dp,information,robust
    import json
    blue,orange,gray='#246b94','#a64a22','#64748b'
    out=Path(__file__).resolve().parents[1]/'figures'
    def save(name,body,h=220):
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="520" height="{h}" viewBox="0 0 520 {h}"><rect width="520" height="{h}" fill="white"/><g font-family="sans-serif" font-size="13" fill="#263548">{body}</g></svg>'
        (out/name).write_text(svg,encoding='utf-8')
    save('07_states.svg', '<rect x="50" y="35" width="155" height="55" rx="6" fill="#e5eff8" stroke="#246b94"/><rect x="315" y="35" width="155" height="55" rx="6" fill="#f9ede5" stroke="#a64a22"/><text x="127" y="66" text-anchor="middle">L: lower floor</text><text x="392" y="66" text-anchor="middle">H: higher floor</text><path d="M205 53 H315 l-8 -4 m8 4 -8 4 M315 75 H205 l8 -4 m-8 4 8 4" fill="none" stroke="#263548"/><text x="260" y="43" text-anchor="middle">move</text><path d="M127 90 V150 H260 M392 90 V150 H260 M260 150 V172 l-4 -8 m4 8 4 -8" fill="none" stroke="#263548"/><text x="95" y="119">search success</text><text x="330" y="119">search success</text><rect x="185" y="172" width="150" height="35" rx="5" fill="#eef1f4" stroke="#64748b"/><text x="260" y="194" text-anchor="middle">terminal state</text><text x="16" y="22" font-size="11">Search failure: stay on current floor. Fallback: terminal.</text>')
    vs,_=dp(6)
    lineplot('07_values.svg','Remaining actions','Optimal expected cost (s)',6,320,[(blue,[(i,x['L']) for i,x in enumerate(vs)],'Lower floor'),(orange,[(i,x['H']) for i,x in enumerate(vs)],'Higher floor')],list(range(7)),[0,80,160,240,320])
    save('08_belief.svg','<rect x="15" y="20" width="145" height="55" rx="6" fill="#e5eff8" stroke="#246b94"/><text x="87" y="42" text-anchor="middle">Prior belief</text><text x="87" y="60" text-anchor="middle">b(x)</text><rect x="187" y="20" width="145" height="55" rx="6" fill="#eef1f4" stroke="#64748b"/><text x="259" y="42" text-anchor="middle">Prediction</text><text x="259" y="60" text-anchor="middle">P(x next | x, a)</text><rect x="359" y="20" width="145" height="55" rx="6" fill="#f9ede5" stroke="#a64a22"/><text x="431" y="42" text-anchor="middle">Observation</text><text x="431" y="60" text-anchor="middle">O(o | x next, a)</text><path d="M160 47 H187 l-7 -4 m7 4 -7 4 M332 47 H359 l-7 -4 m7 4 -7 4 M431 75 V121 H332 l7 -4 m-7 4 7 4" fill="none" stroke="#263548"/><rect x="187" y="95" width="145" height="55" rx="6" fill="#e5eff8" stroke="#246b94"/><text x="259" y="117" text-anchor="middle">Posterior belief</text><text x="259" y="135" text-anchor="middle">Bayes update</text><path d="M187 122 H160 l7 -4 m-7 4 7 4" fill="none" stroke="#263548"/><rect x="15" y="95" width="145" height="55" rx="6" fill="#eef1f4" stroke="#64748b"/><text x="87" y="128" text-anchor="middle">Select action</text><path d="M87 150 V183 H259 V150" fill="none" stroke="#64748b" stroke-dasharray="5 4"/><text x="175" y="201" text-anchor="middle">Repeat at next decision time</text>')
    bs=[i/100 for i in range(101)]
    lineplot('08_information.svg','Prior probability','Expected cost (s)',1,320,[(blue,[(b,information(b)[0]) for b in bs],'Without observation'),(orange,[(b,information(b)[1]) for b in bs],'With free observation')],[0,.25,.5,.75,1],[0,80,160,240,320])
    d=json.loads((out.parent/'research/parking/simulation_v2.json').read_text())
    rr=robust()
    def scatter(name,xlabel,ylabel,pts,xmin,xmax,ymin,ymax,xticks,yticks):
        x=lambda v: 72+400*(v-xmin)/(xmax-xmin)
        y=lambda v: 270-230*(v-ymin)/(ymax-ymin)
        body='<path d="M72 40 V270 H472" fill="none" stroke="#263548"/>'
        for v in xticks: body+=f'<text x="{x(v)}" y="290" text-anchor="middle">{v:g}</text>'
        for v in yticks: body+=f'<path d="M72 {y(v)} H472" stroke="#dce3ea"/><text x="62" y="{y(v)+4}" text-anchor="end">{v:g}</text>'
        # Near-overlapping points use numbered labels with leader lines and collision-aware placement.
        used=[]
        for i,(a,b) in enumerate(pts,1):
            px,py=x(a),y(b)
            body+=f'<circle cx="{px}" cy="{py}" r="4" fill="{blue}"/>'
            candidates=[(dx,dy) for dy in (-12,12,-25,25,-38,38) for dx in (12,-12,24,-24)]
            lx,ly=next(((px+dx,py+dy) for dx,dy in candidates if 77<px+dx<486 and 25<py+dy<282 and all(abs(px+dx-u)>14 or abs(py+dy-v)>14 for u,v in used)),(px+8,py-8))
            used.append((lx,ly))
            body+=f'<path d="M{px} {py} L{lx} {ly-4}" stroke="#64748b" fill="none"/><text x="{lx}" y="{ly}" font-size="11" text-anchor="middle">{i}</text>'
        body+=f'<text x="270" y="318" text-anchor="middle">{xlabel}</text><text x="16" y="160" transform="rotate(-90 16 160)" text-anchor="middle">{ylabel}</text>'
        save(name,body,330)
    normal=[d['通常|'+z['policy']] for z in rr]
    scatter('09_pareto.svg','Mean score (min)','P95 score (min)',[(z['mean'],z['p95']) for z in normal],3.5,7.1,5,7.3,[4,5,6,7],[5,5.5,6,6.5,7])
    scatter('09_robust.svg','Worst mean (min)','Maximum regret (min)',[(z['worst'],z['regret']) for z in rr],9,12.2,0,3.2,[9,10,11,12],[0,1,2,3])

def render_part4():
    from everyday_models import queue,orders,km,recovery,OBS
    blue,orange,gray='#246b94','#a64a22','#64748b'
    out=Path(__file__).resolve().parents[1]/'figures'
    def save(name,body,h=250):
        (out/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="520" height="{h}" viewBox="0 0 520 {h}"><rect width="520" height="{h}" fill="white"/><g font-family="sans-serif" font-size="13" fill="#263548">{body}</g></svg>',encoding='utf-8')
    rhos=[i/100 for i in range(1,97)]
    lineplot('10_queue.svg','Utilization','Mean total time (min)',1,65,[(blue,[(p,queue(p*24,24)['W']) for p in rhos],'M/M/1: service 24/h')],[0,.25,.5,.75,1],[0,15,30,45,60])
    ts=range(0,41)
    lineplot('10_routes.svg','Trip time (min)','Cumulative probability',40,1,[(blue,[(t,max(0,min(1,(t-25)/10))) for t in ts],'Route A'),(orange,[(t,max(0,min(1,(t-20)/20))) for t in ts],'Route B')],[0,10,20,30,40],[0,.25,.5,.75,1])
    pos={'S':(70,125),'A':(230,45),'B':(450,125),'C':(230,205)}
    body=''
    for a,b,d in [('S','A',4),('S','B',8),('S','C',6),('A','B',4),('A','C',7),('B','C',3)]:
        x,y=pos[a]; u,v=pos[b]; dx,dy={('S','B'):(-65,-9),('A','C'):(16,-35)}.get((a,b),(0,-8))
        body+=f'<path d="M{x} {y} L{u} {v}" stroke="#94a3b8" fill="none"/><text x="{(x+u)/2+dx}" y="{(y+v)/2+dy}" text-anchor="middle" stroke="white" stroke-width="3" paint-order="stroke">{d} min</text>'
    for a,(x,y) in pos.items():
        body+=f'<circle cx="{x}" cy="{y}" r="21" fill="#e5eff8" stroke="{blue}"/><text x="{x}" y="{y+5}" text-anchor="middle">{a}</text>'
    save('11_network.svg',body)
    body='<text x="16" y="17">Total time (min); blue = feasible</text>'
    for i,o in enumerate(orders()):
        y=28+i*33; width=o['total']*5.6; color=blue if o['feasible'] else gray
        body+=f'<text x="20" y="{y+16}">{o["order"]}</text><rect x="80" y="{y}" width="{width}" height="21" fill="{color}"/><text x="{85+width}" y="{y+16}">{o["total"]}</text>'
    save('11_orders.svg',body,242)
    points=[(0,1),(2,1),(2,.8),(4,.8),(4,.6),(5,.6),(5,.4),(6,.4)]
    lineplot('12_survival.svg','Observed time (days)','Survival probability',6,1,[(blue,points,'Kaplan-Meier'),(orange,[(i/20,exp(-3/23*i/20)) for i in range(121)],'Exponential fit')],[0,1,2,3,4,5,6],[0,.2,.4,.6,.8,1])
    ts=range(91)
    lineplot('12_validation.svg','Time (days)','Unrestored fraction',90,1,[(blue,[(t,recovery(t)[0]) for t in ts],'A: exponential'),(orange,[(t,recovery(t)[1]) for t in ts],'B: Weibull'),(gray,[(t,recovery(t)[2]) for t in ts],'C: piecewise'),('#18212b',OBS,'Synthetic points (joined)')],[0,15,30,45,60,75,90],[0,.25,.5,.75,1])

def render_part5():
    from disaster_models import communication,home_grid
    blue,orange,gray='#246b94','#a64a22','#64748b'
    out=Path(__file__).resolve().parents[1]/'figures'
    def save(name,body,h=240):
        (out/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="520" height="{h}" viewBox="0 0 520 {h}"><rect width="520" height="{h}" fill="white"/><g font-family="sans-serif" font-size="13" fill="#263548">{body}</g></svg>',encoding='utf-8')
    def blocks(labels):
        body=''
        for i,(label,detail,color) in enumerate(labels):
            y=10+i*74
            body+=f'<rect x="60" y="{y}" width="400" height="50" rx="7" fill="white" stroke="{color}" stroke-width="2"/><text x="260" y="{y+20}" text-anchor="middle" font-weight="bold">{label}</text><text x="260" y="{y+38}" text-anchor="middle">{detail}</text>'
            if i<len(labels)-1: body+=f'<path d="M260 {y+50} v24 l-5 -8 m5 8 5 -8" fill="none" stroke="#64748b"/>'
        return body
    save('13_constraint.svg',blocks([('Public instructions and urgent needs','Protect life; stop model if assumptions fail',orange),('Allowed actions only','Safety, access, acceptance, ability',gray),('Compare conditional costs','No unsafe action in the optimization',blue)]),230)
    save('13_facilities.svg',blocks([('Emergency refuge','Immediate protection from specific hazards',orange),('Temporary stay','Support for stranded people',gray),('Evacuation shelter','Living support when return is not possible',blue)]).replace('v24 l-5 -8 m5 8 5 -8','v0'),230)
    qs=[i/100 for i in range(101)]
    lineplot('14_communication.svg','Common outage probability','Contact success probability',1,1,[(blue,[(q,communication(q,.6,.5)[0]) for q in qs],'One channel'),(orange,[(q,communication(q,.6,.5)[1]) for q in qs],'Two channels')],[0,.25,.5,.75,1],[0,.25,.5,.75,1])
    body='<text x="15" y="20">Waiting / verified conditions (gray), travel (blue)</text>'
    for i,(label,g,d) in enumerate([('Distant',72,6),('Nearby',36,2),('Nearby, same gate',72,2)]):
        y=40+i*57
        body+=f'<text x="12" y="{y+15}" font-size="11">{label}</text><rect x="135" y="{y}" width="{g*4}" height="22" fill="{gray}"/><rect x="{135+g*4}" y="{y}" width="{d*4}" height="22" fill="{blue}"/><text x="{140+(g+d)*4}" y="{y+16}">{g+d} h</text>'
    save('14_gates.svg',body,218)
    ts=range(31)
    lineplot('15_deficit.svg','Days','Unrestored probability',30,1,[(blue,[(t,exp(-t/10)) for t in ts],'Synthetic recovery survival'),(orange,[(t,exp(-t/10)) for t in range(7,15)],'Integrate from day 7 to 14')],[0,7,14,21,30],[0,.25,.5,.75,1])
    body='<text x="12" y="17">Mean days: home shortage (orange), support stay (blue)</text>'
    for i,z in enumerate(home_grid()):
        y=35+i*34
        body+=f'<text x="12" y="{y+12}" font-size="11">B={z["b"]}, k={z["k"]}</text><rect x="110" y="{y}" width="{z["l"]*32}" height="12" fill="{orange}"/><rect x="110" y="{y+13}" width="{z["stay"]*32}" height="12" fill="{blue}"/><text x="{115+z["l"]*32}" y="{y+10}" font-size="10">{z["l"]:.2f}</text><text x="{115+z["stay"]*32}" y="{y+23}" font-size="10">{z["stay"]:.2f}</text>'
    save('15_sensitivity.svg',body,250)

def render_part6():
    from final_models import flood,capacity
    blue,orange,gray='#246b94','#a64a22','#64748b'
    out=Path(__file__).resolve().parents[1]/'figures'
    def save(name,body,h=240):
        (out/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="520" height="{h}" viewBox="0 0 520 {h}"><rect width="520" height="{h}" fill="white"/><g font-family="sans-serif" font-size="13" fill="#263548">{body}</g></svg>',encoding='utf-8')
    save('16_deadline.svg','<path d="M45 120 H475" stroke="#263548" fill="none"/><rect x="135" y="80" width="150" height="25" fill="#246b94"/><text x="210" y="97" fill="white" text-anchor="middle">Estimated travel</text><path d="M135 65 V145 M285 65 V145 M350 45 V145 M430 45 V145" stroke="#64748b" stroke-dasharray="4 3"/><text x="135" y="163" text-anchor="middle">Ready</text><text x="285" y="163" text-anchor="middle">Estimated end</text><text x="350" y="35" text-anchor="middle" fill="#a64a22">Actual cutoff</text><text x="430" y="190" text-anchor="middle">Forecast cutoff</text><path d="M285 55 H430" stroke="#246b94"/><text x="357" y="69" text-anchor="middle">Estimated slack</text>',210)
    body='<text x="12" y="18">Gray: no departure / Blue: complete / Orange: incomplete</text>'
    for i,(t,m) in enumerate(((4,0),(4,2),(6,0),(6,2))):
        y=40+i*39; x=110
        body+=f'<text x="12" y="{y+17}">t={t}, m={m}</text>'
        for n,color in zip(flood(t,m),(gray,blue,orange)):
            if n:
                body+=f'<rect x="{x}" y="{y}" width="{n*46}" height="25" fill="{color}"/><text x="{x+n*23}" y="{y+17}" text-anchor="middle" fill="white">{n}</text>'
            x+=n*46
    save('16_outcomes.svg',body,210)
    save('17_states.svg','<rect x="25" y="25" width="180" height="48" rx="5" fill="#eef1f4" stroke="#64748b"/><text x="115" y="54" text-anchor="middle">Home / facility</text><rect x="310" y="25" width="185" height="48" rx="5" fill="#f9ede5" stroke="#a64a22"/><text x="402" y="54" text-anchor="middle">Emergency refuge R</text><path d="M205 49 H310 l-8 -4 m8 4 -8 4" stroke="#a64a22" fill="none"/><text x="257" y="37" text-anchor="middle" font-size="11">Unsafe</text><path d="M402 73 V120 H260 V150" stroke="#64748b" fill="none"/><text x="335" y="112" text-anchor="middle">Verified acceptance</text><rect x="135" y="150" width="250" height="50" rx="5" fill="#e5eff8" stroke="#246b94"/><text x="260" y="179" text-anchor="middle">Living support A / B</text>',220)
    ts=list(range(3))
    lineplot('17_capacity.svg','Period','Households at R',2,6,[(gray,[(t,z[2]) for t,z in enumerate(capacity(False,True))],'A only, closure'),(blue,[(t,z[2]) for t,z in enumerate(capacity(True,True))],'A and B, closure'),(orange,[(t,z[2]) for t,z in enumerate(capacity(True,False))],'A and B, no closure')],ts,[0,2,4,6])
    body=''
    labels=['Question and safety constraints','State / observations / feasible actions','Model and small-case verification','Sensitivity and independent validation','Report limits and revise']
    for i,label in enumerate(labels):
        y=10+i*50
        body+=f'<rect x="60" y="{y}" width="400" height="34" rx="5" fill="white" stroke="{blue if i else orange}"/><text x="260" y="{y+21}" text-anchor="middle">{label}</text>'
        if i<4: body+=f'<path d="M260 {y+34} v16 l-4 -6 m4 6 4 -6" fill="none" stroke="#64748b"/>'
    save('18_workflow.svg',body,260)
    lineplot('18_sensitivity.svg','Earlier cutoff (hours)','Completed plans / 8',4,8,[(blue,[(s,flood(4,0,-s)[1]) for s in (0,2,4)],'Ready 4, margin 0'),(gray,[(s,flood(6,0,-s)[1]) for s in (0,2,4)],'Ready 6, margin 0'),(orange,[(s,flood(4,2,-s)[1]) for s in (0,2,4)],'Ready 4, margin 2')],[0,2,4],[0,2,4,6,8])

if __name__=='__main__':
    render()
    render_bayes()
    render_stopping()
    render_part2()
    render_part3()
    render_part4()
    render_part5()
    render_part6()

    from generate_overview import render_overview
    render_overview()
