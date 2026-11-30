"""Schwarzschild黒体近似・量子情報の説明用計算。標準ライブラリのみ。"""
from math import pi, sqrt, log
G=6.67430e-11
c=299792458
hbar=6.62607015e-34/(2*pi)
kb=1.380649e-23
M_sun=1.9885e30
year=365.25*86400
lp=sqrt(hbar*G/c**3)
tp=lp/c
mp=sqrt(hbar*c/G)
def temperature(M):
    return hbar*c**3/(8*pi*G*M*kb)
def entropy(M):
    return 4*pi*G*M**2/(hbar*c)
def power(M):
    return hbar*c**6/(15360*pi*G**2*M**2)
def lifetime(M):
    return 5120*pi*G**2*M**3/(hbar*c**4)
def mass_fraction(t):
    return (1-t)**(1/3)
def binary_entropy(p):
    if not 0<=p<=1:
        raise ValueError(p)
    return -sum(x*log(x) for x in (p,1-p) if x)
def page_bound(n,N):
    if not 0<=n<=N:
        raise ValueError((n,N))
    return min(n,N-n)*log(2)
if __name__=="__main__":
    for M in (M_sun,10*M_sun,1e12):
        print(M,temperature(M),power(M),lifetime(M)/year,entropy(M))
    print(lp,tp,mp,temperature(1)/2.725)
