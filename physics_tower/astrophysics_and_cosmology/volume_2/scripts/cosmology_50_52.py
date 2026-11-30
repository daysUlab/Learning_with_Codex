"""第50〜52章の数値計算。標準ライブラリのみ。"""
from math import sqrt, pi, log, exp
c=299792458.
G=6.67430e-11
k=1.380649e-23
h=6.62607015e-34
hbar=h/(2*pi)
me=9.1093837139e-31
ev=1.602176634e-19
pc=3.085677581491367e16
yr=31557600.
H0=70000/(1e6*pc)
Om,Or=.30,.00009
Ol=1-Om-Or
T0=2.7255
eta=6.1e-10
def E(a):
    return sqrt(Or/a**4+Om/a**3+Ol)
def simpson(f,l,r,n=4000):
    assert n>0 and n%2==0
    dx=(r-l)/n
    return dx/3*(f(l)+f(r)+sum((4 if i%2 else 2)*f(l+i*dx) for i in range(1,n)))
def age(a,n=4000):
    return simpson(lambda x: 0 if x==0 else 1/(x*E(x)),0,a,n)/H0/yr/1e9
def distance(z,n=4000):
    return c/H0/(1e6*pc)*simpson(lambda x: 1/E(1/(1+x)),0,z,n)
def n_gamma(T):
    return 2*1.202056903159594/pi**2*(k*T/(hbar*c))**3
def saha(T):
    s=exp(1.5*log(2*pi*me*k*T/h**2)-13.6*ev/(k*T)-log(eta*n_gamma(T)))
    return 2/(1+sqrt(1+4/s))
def half_ionization():
    lo,hi=2000.,6000.
    for _ in range(60):
        mid=(lo+hi)/2
        if saha(mid)>.5:
            hi=mid
        else:
            lo=mid
    return (lo+hi)/2
def radiation_time(E_MeV,gstar=10.75):
    return sqrt(45*hbar**3*c**5/(16*pi**3*G*gstar))/(E_MeV*1e6*ev)**2
def growth(om=.3,steps=1200):
    N=log(.01)
    dN=-N/steps
    D=V=.01
    def rhs(n,d,v):
        a=exp(n)
        om_a=om/(om+(1-om)*a**3)
        return v,-(2-1.5*om_a)*v+1.5*om_a*d
    for _ in range(steps):
        a,b=rhs(N,D,V)
        p,q=rhs(N+dN/2,D+dN*a/2,V+dN*b/2)
        r,s=rhs(N+dN/2,D+dN*p/2,V+dN*q/2)
        x,y=rhs(N+dN,D+dN*r,V+dN*s)
        D+=dN*(a+2*p+2*r+x)/6
        V+=dN*(b+2*q+2*s+y)/6
        N+=dN
    return D,V
if __name__=="__main__":
    print("年齢（Gyr）",age(1),"z=2",age(1/3))
    print("z=1 共動距離（Mpc）",distance(1))
    print("Saha半電離温度（K）",half_ionization())
    print("1 MeVの放射時刻（秒）",radiation_time(1))
    print("線形成長 D(1), D'(1)",growth())
