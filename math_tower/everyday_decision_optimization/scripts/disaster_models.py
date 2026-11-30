"""第13〜15章の架空例。安全判定や避難推奨を行うプログラムではない。"""
from math import exp
import json

def communication(q,p1,p2):
    return (1-q)*p1,(1-q)*(1-(1-p1)*(1-p2))

def pickup(g,r,c,d):
    return max(g,r,c)+d

def union_length(intervals):
    end=0; total=0
    for a,b in sorted((a,b) for a,b in intervals if a<b):
        total+=max(0,b-max(a,end)); end=max(end,b)
    return total

def home(stocks,k,g,restores=(10,6,8),h=14):
    assert 0<=k<=min(stocks)
    candidates=[max(g,b-k,0) for b,r in zip(stocks,restores) if max(g,b-k,0)<min(r,h)]
    d=min([h]+candidates)
    loss=union_length((b,min(r,d,h)) for b,r in zip(stocks,restores))
    return dict(depart=d,loss=loss,stay=h-d)

def home_grid():
    result=[]
    for b in (3,7,14):
        for k in (1,2):
            z=[(p,home((b,)*3,k,g)) for g,p in ((2,.25),(5,.5),(9,.25))]
            result.append(dict(b=b,k=k,r=sum(p*(x['loss']>0) for p,x in z),l=sum(p*x['loss'] for p,x in z),stay=sum(p*x['stay'] for p,x in z)))
    return result

def deficit(b,g,h,mean=10):
    u=min(g,h)
    return mean*(exp(-b/mean)-exp(-u/mean)) if u>b else 0

if __name__=='__main__':
    print(json.dumps(dict(communication=communication(.2,.6,.5),pickup=[pickup(72,0,0,6),pickup(36,0,0,2),pickup(72,0,0,2)],home=home_grid(),deficit=[deficit(7,14,30),deficit(7,float('inf'),30)]),indent=2))
