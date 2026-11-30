"""第16〜18章の架空の全列挙。現実の避難判断には使用しない。"""
from itertools import product
import json

def flood(t,m,shift=0):
    out=[0,0,0]
    for d,e,l in product((8+shift,12+shift),(-2,2),(2,4)):
        dep=t<d and t+3+m<=d+e
        out[0 if not dep else 1 if t+l<=d else 2]+=1
    return out

def capacity(alternate,close):
    pos=['R']*6
    out=[]
    for t in range(3):
        caps={'A':0 if close and t>=1 else 2,'B':2}
        for i in range(6):
            if pos[i]=='A' and not caps['A']: pos[i]='R'
        for i in range(6):
            if pos[i]!='R': continue
            for p in ('A','B') if alternate else ('A',):
                if pos.count(p)<caps[p]:
                    pos[i]=p
                    break
        row=[pos.count(p) for p in ('A','B','R')]
        assert sum(row)==6 and row[0]<=caps['A'] and row[1]<=caps['B']
        out.append(row)
    return out

if __name__=='__main__':
    print(json.dumps(dict(flood=[(t,m,flood(t,m)) for t,m in product((4,6),(0,2))],capacity=[(a,c,capacity(a,c)) for a,c in product((False,True),repeat=2)],sensitivity=[(s,flood(4,0,s),flood(6,0,s),flood(4,2,s)) for s in (0,-2,-4)]),indent=2))
