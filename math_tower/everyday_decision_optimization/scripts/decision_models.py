"""第7〜9章の有限モデル。外部依存なし。"""
from pathlib import Path
import json

STATES=('L','H')
P={'L':.2,'H':.65}
A={'L':100,'H':150}
OTHER={'L':'H','H':'L'}

def dp(n, move=25):
    v=[{s:300 for s in STATES}]
    actions=[{s:'fallback' for s in STATES}]
    for _ in range(n):
        q={s:{'fallback':300,'search':30+P[s]*A[s]+(1-P[s])*v[-1][s],
              'move':move+v[-1][OTHER[s]]} for s in STATES}
        a={s:min(q[s],key=q[s].get) for s in STATES}
        actions.append(a)
        v.append({s:q[s][a[s]] for s in STATES})
    return v,actions

def information(b, sensitivity=.8, false_positive=.2, fee=0):
    def value(q): return min(300,480-370*q)
    p=sensitivity*b+false_positive*(1-b)
    # 分母が0の観測は発生しないので期待値の項を0にする。
    after=(p*value(sensitivity*b/p) if p else 0)
    after+=((1-p)*value((1-sensitivity)*b/(1-p)) if p<1 else 0)
    return value(b),after+fee

def robust():
    path=Path(__file__).resolve().parents[1]/'research/parking/simulation_v2.json'
    d=json.loads(path.read_text())
    scenarios=["通常","混雑","非常に混雑","非常に混雑・回転速い","非常に混雑・競争強い"]
    policies=["空車低階・即","空車高階・即","2Fから各1周","2Fから各2周","2Fから各半周","空車低階・70m","表示適応"]
    best=[min(d[s+'|'+p]['mean'] for p in policies) for s in scenarios]
    out=[]
    for p in policies:
        a=[d[s+'|'+p] for s in scenarios]
        costs=[x['mean'] for x in a]
        out.append(dict(policy=p,mean=sum(costs)/len(costs),worst=max(costs),
                        regret=max(c-b for c,b in zip(costs,best)),failure=max(100-x['success'] for x in a)))
    return out

if __name__=='__main__':
    v,a=dp(3)
    print(json.dumps(dict(values=v,actions=a,information=information(.3),robust=robust()),ensure_ascii=False,indent=2))
