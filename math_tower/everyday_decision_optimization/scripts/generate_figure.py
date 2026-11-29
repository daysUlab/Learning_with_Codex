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

if __name__=='__main__':
    render()
    render_bayes()
    render_stopping()
