"""巻頭の比較図。既存本文の照合済み表から再生成する。"""
from pathlib import Path
from xml.sax.saxutils import escape
from xml.etree import ElementTree
ROOT=Path(__file__).resolve().parents[1]
def table(chapter,header):
    lines=(ROOT/'chapters'/f'{chapter}.qmd').read_text(encoding='utf-8').splitlines()
    start=lines.index(header)+2
    rows=[]
    for line in lines[start:]:
        if not line.startswith('|'): break
        rows.append([x.strip() for x in line.strip('|').split('|')])
    assert rows,header
    return rows
def draw(name, groups, labels, unit, maximum, decimals=2):
    # Horizontal bars, with zero baseline, direct labels and a repeated group heading.
    colors=['#246b94','#64748b','#a64a22']
    assert 1<=len(labels)<=3 and all(len(v)==len(labels) for _,v in groups)
    w=480; x=42; span=343; y=19; parts=[]
    for i,label in enumerate(labels):
        yy=15+i*25
        parts.append(f'<rect x="10" y="{yy}" width="14" height="14" fill="{colors[i]}"/><text x="31" y="{yy+13}">{chr(97+i)}：{escape(label)}</text>')
    y=15+25*len(labels)+18
    for group,values in groups:
        parts.append(f'<text x="10" y="{y}" font-weight="bold">{escape(group)}</text>')
        y+=9
        for i,value in enumerate(values):
            assert 0<=value<=maximum
            length=span*value/maximum
            parts.append(f'<text x="12" y="{y+15}">{chr(97+i)}</text><rect x="{x}" y="{y}" width="{length:.2f}" height="19" fill="{colors[i]}"/><text x="{x+length+6:.2f}" y="{y+15}">{value:.{decimals}f}</text>')
            y+=24
        y+=15
    parts.append(f'<path d="M{x} {y} H{x+span}" stroke="#526479"/>')
    for j in range(5):
        v=maximum*j/4; xx=x+span*j/4
        parts.append(f'<path d="M{xx} {y} v5" stroke="#526479"/><text x="{xx}" y="{y+20}" text-anchor="middle">{v:g}</text>')
    parts.append(f'<text x="{x+span/2}" y="{y+39}" text-anchor="middle">{escape(unit)}</text>')
    h=y+50
    p=ROOT/'figures'/f'overview_{name}.svg'
    p.parent.mkdir(exist_ok=True)
    p.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="white"/><g font-family="Noto Sans CJK JP, sans-serif" font-size="17" fill="#263548">{"".join(parts)}</g></svg>',encoding='utf-8')
    ElementTree.parse(p)
def render_overview():
    p=table('06_monte_carlo','| 条件 | 政策 | 平均分 | P95分 | 成功率% | 片道m |')
    v={(r[0],r[1]):float(r[2]) for r in p}
    keys=['空車低階・即','空車高階・即','空車低階・70m']
    assert v['通常',keys[2]]==3.915 and v['非常に混雑・競争強い',keys[1]]==9.625
    draw('parking',[(name,[v[name,k] for k in keys]) for name in ('通常','混雑','非常に混雑','非常に混雑・競争強い')],['低階優先・即駐車','高階優先・即駐車','低階優先・70m規則'],'平均評価時間（分）',12,3)
    p=table('06_monte_carlo','| 条件 | 試行数/政策 | 3F優先即 | 2F各1周 | 2F各2周 |')
    assert float(p[-1][4])==4.795
    draw('full_floor',[(r[0],[float(r[2]),float(r[4])]) for r in p],['3F優先・即駐車','2Fから各階最大2周'],'平均評価時間（分）',10,3)
    p=table('14_family_and_travel','| 架空条件 | A | B | C | D |')
    draw('family',[(r[0],[float(r[i]) for i in (1,3,4)]) for r in p if r[0] in ('広域地震','通信障害大','近隣協力困難')],['A：遠方・単一経路／連絡','C：複数経路・近隣代理','D：C＋複数連絡'],'制限平均（時間）',120)
    p=table('14_family_and_travel','| 携行資源（h） | 外部移動支援 | 不足発生率% | 平均不足h | 120h帰宅率% |')
    outside={(r[0],r[1]):float(r[3]) for r in p}
    assert len(outside)==4
    draw('outside',[(f'携行資源{h}時間分',[outside[h,'なし'],outside[h,'あり']]) for h in ('6','24')],['支援なし','支援あり'],'平均資源不足時間（時間）',100)
    p=table('15_home_resources','| 架空条件 | 全資源3日・残24h | 全資源7日・残24h | 水食料7日・トイレ3日 |')
    draw('home',[(r[0],[float(x) for x in r[1:]]) for r in p if r[0] in ('広域','長期トイレ停止','支援遅延')],['全資源3日','全資源7日','水食料7日・トイレ3日'],'在宅資源不足発生率（%）',100)
    p=table('16_flood_deadlines','| 架空条件 | A | B | C | D | E |')
    draw('flood',[(r[0],[float(r[i]) for i in (1,2,5)]) for r in p if r[0] in ('基準','早期交通停止','予報誤差大')],['A：必要行動情報から準備','B：早期情報から準備','E：予防計画・複数経路・受入調整'],'対象計画の期限内完了率（%）',100)
    p=table('17_compound_disasters','| 架空条件 | A | B | C | D | E |')
    draw('compound',[(r[0],[float(r[i]) for i in (1,3,4)]) for r in p if r[0] in ('基準','長期断水・停電','複合')],['A：指定一施設・3日備蓄','C：複数施設・追加支援','D：C＋7日備蓄'],'必須資源不足発生率（%）',100)
    # 同一移動閾値での備蓄比較。丸め前の保存値の一致を検査する。
    import json
    d=json.loads((ROOT/'research/disaster/phase2_reference.json').read_text())
    for c,v in d['results'].items():
        for field in ('shortage_rate','mean_home_shortage_h'):
            assert v['A_早期移動3日'][field]==v['B_在宅3日_残24h'][field],(c,field)
    for key in ('B_在宅3日_残24h','C_在宅7日_残24h','F_在宅7日_トイレ3日'):
        assert d['assumptions']['policies'][key]['reserve']==24
    # 参照と図の完全性をチェック。章内の番号付き33図とは別集計。
    index=(ROOT/'index.qmd').read_text(encoding='utf-8')
    names=('parking','full_floor','family','outside','home','flood','compound')
    for n in names:
        assert f'figures/overview_{n}.svg' in index
        assert (ROOT/'figures'/f'overview_{n}.svg').is_file()
    print('巻頭比較7図：本文の表から生成・参照照合成功')
if __name__=='__main__':
    render_overview()
