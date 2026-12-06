"""図35〜37の座標データからSVGを再生成（標準ライブラリのみ）。"""
import json
from math import atan2, cos, sin
from pathlib import Path
from html import escape
root=Path(__file__).resolve().parents[1]
def num(v):
    return str(int(v)) if isinstance(v,float) and v.is_integer() else str(v)
def render(o):
    t=o["type"]
    d={k:num(v) if isinstance(v,(int,float)) else v for k,v in o.items()}
    if t=="text":
        return '<text x="{x}" y="{y}" font-size="{z}" text-anchor="{a}" fill="{fill}">'.format(**d)+escape(o["s"],quote=False)+"</text>"
    if t=="line":
        return '<line x1="{x}" y1="{y}" x2="{X}" y2="{Y}" stroke="{stroke}" stroke-width="{w}"/>'.format(**d)
    if t=="circle":
        return '<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'.format(**d)
    if t=="rect":
        return '<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="#7891a7" stroke-width="2"/>'.format(**d)
    if t=="polyline":
        pts=" ".join(f"{x:.2f},{y:.2f}" for x,y in o["pts"])
        return f'<polyline points="{pts}" fill="{d["stroke"]}" stroke="{d["stroke"]}" stroke-width="{d["w"]}" stroke-linejoin="round"/>'.replace(f'fill="{d["stroke"]}"','fill="none"')
    if t=="arrow":
        x,y,X,Y=(o[v] for v in ("x","y","X","Y"))
        a=atan2(Y-y,X-x)
        line=render(dict(type="line",x=x,y=y,X=X,Y=Y,stroke=o["stroke"],w=3))
        return line+f'<polygon points="{num(X)},{num(Y)} {X-12*cos(a-.45):.2f},{Y-12*sin(a-.45):.2f} {X-12*cos(a+.45):.2f},{Y-12*sin(a+.45):.2f}" fill="{o["stroke"]}"/>'
    raise ValueError(t)
def make(f):
    h=f["h"]
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="{h}" viewBox="0 0 760 {h}"><rect width="760" height="{h}" fill="white"/><g font-family="Noto Sans CJK JP,sans-serif">'+''.join(map(render,f["items"]))+"</g></svg>\n"
if __name__=="__main__":
    for name,f in json.loads((root/"scripts/figures_35_37.json").read_text()).items():
        (root/"figures"/name).write_text(make(f),encoding="utf-8")
