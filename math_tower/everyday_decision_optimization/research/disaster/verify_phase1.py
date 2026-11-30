"""家族分散の架空モデル。現実の避難判断に使用しない。
元ZIPの保存集計を参照し、時間走査を最初の確認成立時刻の直接計算へ置換。
乱数生成規約は共通。Python 3.10+ 標準ライブラリ。
"""
import json, math, random, statistics
from pathlib import Path

ref=json.loads(Path(__file__).with_name('phase1_reference.json').read_text())
N,H,seed=ref['n'],ref['horizon'],ref['seed']

def worlds(cfg):
    fg,ng,means,comm,blackout,proxy=cfg
    r=random.Random(seed)
    for _ in range(N):
        common=r.expovariate(1/8)
        ready=[]
        for i,m in enumerate(means):
            ready.append(math.ceil(max((fg,ng)[i//2],common+r.expovariate(1/m))+r.expovariate(1/3)))
        dead=r.random()<blackout
        cs=[math.inf]*3 if dead else [math.ceil(r.expovariate(1/m)) for m in (comm,comm*.65,comm*.8)]
        travel=[d/3*r.uniform(1.25,2) for d in (12,15,2,3)]
        yield ready,cs,travel,r.random()<proxy

def solve(w,id):
    ready,cs,travel,proxy=w
    indices=range(4) if id in 'CD' and proxy else range(2) if id!='A' else range(1)
    contact=min(cs) if id=='D' else cs[0]
    t=max(contact,min(ready[i] for i in indices))
    if t>H:return None,None
    i=min((i for i in indices if ready[i]<=t),key=lambda i:(travel[i],i))
    return (t+travel[i] if t+travel[i]<=H else None),i

def stats(ws,id):
    z=[solve(w,id) for w in ws]
    ok=sorted(v for v,i in z if v is not None)
    return dict(n=N,success_48h=sum(t<=48 for t in ok)/N,success_96h=sum(t<=96 for t in ok)/N,success_120h=len(ok)/N,restricted_mean_h=statistics.mean(v if v is not None else H for v,i in z),median_success_h=statistics.median(ok) if ok else None,p95_success_h=ok[math.ceil(.95*len(ok))-1] if ok else None,local_success_share_all=sum(v is not None and i>=2 for v,i in z)/N)

def main():
    rows=values=0;max_diff=0
    def compare(x,ks,ys):
        nonlocal rows,values,max_diff
        rows+=1
        for k,y in zip(ks,ys):
            values+=1
            if y is None:assert x[k] is None
            else:
                diff=abs(x[k]-y);max_diff=max(max_diff,diff)
                assert diff<1e-9,(k,x[k],y)
    for name,cfg,expected in ref['basic']:
        ws=list(worlds(cfg))
        for id,ys in zip('ABCD',expected):compare(stats(ws,id),ref['keys'],ys)
    for gate,proxy,a,d in ref['sensitivity']:
        cfg=next(z[1] for z in ref['basic'] if z[0]=='広域地震').copy()
        cfg[1]=gate;cfg[5]=proxy;ws=list(worlds(cfg))
        for id,ys in zip('AD',(a,d)):compare(stats(ws,id),ref['sensitivity_keys'],ys)
    assert rows==60 and values==280
    print(json.dumps(dict(rows=rows,values=values,max_diff=max_diff,trials=rows*N)))
if __name__=='__main__':main()
