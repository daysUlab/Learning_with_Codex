"""第10〜12章の架空例を再計算する。外部依存なし。"""
from itertools import permutations
from math import exp,log
import json

def queue(lam,mu):
    if not 0<=lam<mu: raise ValueError('stationarity requires 0 <= arrival < service')
    rho=lam/mu
    return dict(rho=rho,W=60/(mu-lam),Wq=60*rho/(mu-lam))

DIST={'S':{'A':4,'B':8,'C':6},'A':{'S':4,'B':4,'C':7},'B':{'S':8,'A':4,'C':3},'C':{'S':6,'A':7,'B':3}}
DURATION={'A':10,'B':20,'C':5}

def orders(deadline=30):
    out=[]
    for seq in permutations('ABC'):
        t=0; prev='S'; finish={}
        for node in seq:
            t+=DIST[prev][node]+DURATION[node]; finish[node]=t; prev=node
        out.append(dict(order=''.join(seq),total=t+DIST[prev]['S'],b=finish['B'],feasible=finish['B']<=deadline and seq[-1]=='C'))
    return out

def km(data):
    s=1; rows=[(0,1)]
    for t in sorted(set(t for t,event in data)):
        risk=sum(u>=t for u,event in data)
        events=sum(u==t and event for u,event in data)
        s*=1-events/risk
        rows.append((t,s))
    return rows

OBS=[(0,1),(7,.6),(30,.4),(60,.15),(90,.05)]
def recovery(t):
    h=-log(.6)/7
    k=log(log(.4)/log(.6))/log(30/7)
    eta=7/(-log(.6))**(1/k)
    return (exp(-h*t),exp(-(t/eta)**k),exp(-h*min(t,7)+log(.4/.6)*max(0,t-7)/23))

def errors():
    return [sum(abs(recovery(t)[j]-y) for t,y in OBS[3:])/2*100 for j in range(3)]

if __name__=='__main__':
    print(json.dumps(dict(queues=[queue(x,24) for x in (12,18,22,23)],orders=orders(),km=km([(2,1),(4,1),(5,1),(6,0),(6,0)]),validation=[(t,y,recovery(t)) for t,y in OBS],mae_pp=errors()),indent=2))
