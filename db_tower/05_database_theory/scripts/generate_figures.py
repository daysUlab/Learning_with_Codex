"""第1章の静的SVGを標準ライブラリだけで再生成する。"""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
products = ['P01', 'P02']
components = ['A01', 'A02', 'A03']
used = {('P01', 'A01'), ('P01', 'A02'), ('P02', 'A01')}
parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 300" role="img" aria-label="製品と部品の直積と使用関係">', '<rect width="520" height="300" fill="white"/>', '<g font-family="Noto Sans CJK JP, sans-serif" fill="#18334b" font-size="19" text-anchor="middle">', '<text x="260" y="32" font-size="23" font-weight="bold">P × C：6候補、U：3組</text>']
for j, c in enumerate(components):
    parts.append(f'<text x="{197+j*116}" y="73">{c}</text>')
for i, p in enumerate(products):
    y = 85 + 76*i
    parts.append(f'<text x="65" y="{y+38}">{p}</text>')
    for j, c in enumerate(components):
        x = 144 + 116*j
        active = (p, c) in used
        fill, stroke, mark = ('#d4eae3', '#237b69', '●') if active else ('#f2f5f7', '#a5b3be', '—')
        parts += [f'<rect x="{x}" y="{y}" width="106" height="64" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="2"/>', f'<text x="{x+53}" y="{y+40}" fill="{stroke}" font-size="25">{mark}</text>']
parts += ['<text x="260" y="270" font-size="17">● 使用関係に含む　— 含まない</text>', '</g></svg>']
(ROOT/'figures').mkdir(exist_ok=True)
(ROOT/'figures/01_cartesian.svg').write_text('\n'.join(parts), encoding='utf-8')
