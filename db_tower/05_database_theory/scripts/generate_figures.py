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

# 第2章：配置・対応を固定した自作模式図
(ROOT/'figures/02_functions.svg').write_text("<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 600 285\" role=\"img\" aria-label=\"関数と関係の比較\">\n<rect width=\"600\" height=\"285\" fill=\"white\"/>\n<g font-family=\"Noto Sans CJK JP,sans-serif\" font-size=\"19\" fill=\"#18334b\" text-anchor=\"middle\">\n<text x=\"150\" y=\"28\" font-weight=\"bold\">担当工場：関数</text>\n<text x=\"450\" y=\"28\" font-weight=\"bold\">使用部品：関係</text>\n<path d=\"M300 40V250\" stroke=\"#bbc5cf\" stroke-dasharray=\"5 5\"/>\n<rect x=\"23\" y=\"64\" width=\"74\" height=\"42\" rx=\"8\" fill=\"#edf4f8\" stroke=\"#7293a9\"/><text x=\"60\" y=\"92\">P01</text>\n<rect x=\"23\" y=\"164\" width=\"74\" height=\"42\" rx=\"8\" fill=\"#edf4f8\" stroke=\"#7293a9\"/><text x=\"60\" y=\"192\">P02</text>\n<rect x=\"203\" y=\"64\" width=\"74\" height=\"42\" rx=\"8\" fill=\"#edf4f8\" stroke=\"#7293a9\"/><text x=\"240\" y=\"92\">F01</text>\n<rect x=\"203\" y=\"164\" width=\"74\" height=\"42\" rx=\"8\" fill=\"#edf4f8\" stroke=\"#7293a9\"/><text x=\"240\" y=\"192\">F02</text>\n<rect x=\"323\" y=\"64\" width=\"74\" height=\"42\" rx=\"8\" fill=\"#edf4f8\" stroke=\"#7293a9\"/><text x=\"360\" y=\"92\">P01</text>\n<rect x=\"323\" y=\"164\" width=\"74\" height=\"42\" rx=\"8\" fill=\"#edf4f8\" stroke=\"#7293a9\"/><text x=\"360\" y=\"192\">P02</text>\n<rect x=\"503\" y=\"44\" width=\"74\" height=\"42\" rx=\"8\" fill=\"#edf4f8\" stroke=\"#7293a9\"/><text x=\"540\" y=\"72\">A01</text>\n<rect x=\"503\" y=\"119\" width=\"74\" height=\"42\" rx=\"8\" fill=\"#edf4f8\" stroke=\"#7293a9\"/><text x=\"540\" y=\"147\">A02</text>\n<rect x=\"503\" y=\"194\" width=\"74\" height=\"42\" rx=\"8\" fill=\"#edf4f8\" stroke=\"#7293a9\"/><text x=\"540\" y=\"222\">A03</text>\n<g stroke=\"#237b69\" stroke-width=\"3\" fill=\"none\" marker-end=\"url(#arrow)\">\n<path d=\"M97 85H201\"/><path d=\"M97 185L201 90\"/>\n<path d=\"M397 85L501 65\"/><path d=\"M397 85L501 140\"/><path d=\"M397 185L501 70\"/>\n</g>\n<defs><marker id=\"arrow\" viewBox=\"0 0 10 10\" refX=\"9\" refY=\"5\" markerWidth=\"5\" markerHeight=\"5\" orient=\"auto\"><path d=\"M0 0L10 5L0 10Z\" fill=\"#237b69\"/></marker></defs>\n<text x=\"150\" y=\"260\" font-size=\"16\">入力ごとに出力が一つ</text>\n<text x=\"450\" y=\"260\" font-size=\"16\">入力に複数の出力も可</text>\n</g></svg>\n", encoding='utf-8')

(ROOT/'figures/03_select_project.svg').write_text("<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 480 260\" role=\"img\" aria-label=\"選択と射影\"><rect width=\"480\" height=\"260\" fill=\"white\"/><g font-family=\"Noto Sans CJK JP,sans-serif\" font-size=\"18\" fill=\"#18334b\" text-anchor=\"middle\"><text x=\"240\" y=\"24\">U（製品、部品）</text><text x=\"240\" y=\"54\">P01,A01</text><text x=\"240\" y=\"80\">P01,A02</text><text x=\"240\" y=\"106\">P02,A01</text><path d=\"M215 118L120 155 M265 118L360 155\" stroke=\"#237b69\" stroke-width=\"3\"/><rect x=\"35\" y=\"160\" width=\"170\" height=\"85\" rx=\"5\" fill=\"#d4eae3\"/><rect x=\"275\" y=\"160\" width=\"170\" height=\"85\" rx=\"5\" fill=\"#d4eae3\"/><text x=\"120\" y=\"184\">選択：P01</text><text x=\"120\" y=\"209\">P01,A01</text><text x=\"120\" y=\"233\">P01,A02</text><text x=\"360\" y=\"184\">射影：部品</text><text x=\"360\" y=\"209\">A01</text><text x=\"360\" y=\"233\">A02</text></g></svg>\n", encoding='utf-8')
