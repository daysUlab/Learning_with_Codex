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
        lines+=f'<polyline points="{pts}" stroke="{color}" stroke-width="3" fill="none"/><text x="76" y="{15+i*14}" fill="{color}">{label}</text>'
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

if __name__=='__main__':
    render()
    render_bayes()
    render_stopping()
    render_part2()
