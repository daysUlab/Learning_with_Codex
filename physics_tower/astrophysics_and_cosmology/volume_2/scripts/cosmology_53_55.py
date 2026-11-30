"""第53〜55章の未来宇宙と量子振動子の数値計算。"""
from math import sqrt, exp, log, pi
from cosmology_50_52 import H0, yr, c, hbar, k, simpson
Om,Od=.3,.7
Htime=1/H0/yr/1e9
def E(a,w):
    return sqrt(Om*a**-3+Od*a**(-3*(1+w)))
def elapsed(a,w,n=4000):
    return Htime*simpson(lambda N:1/E(exp(N),w),0,log(a),n)
def rip(w,n=4000):
    assert w < -1
    p=-1.5*(1+w)
    return Htime/p*simpson(lambda x:1/sqrt(Od+Om*x**((3+2*p)/p)),0,1,n)
def bogoliubov(r):
    assert r>0
    return (sqrt(r)+1/sqrt(r))/2,(sqrt(r)-1/sqrt(r))/2
def unruh(A):
    return hbar*A/(2*pi*c*k)
if __name__=="__main__":
    for w in (-.8,-1,-1.2):
        print(w,elapsed(2,w),elapsed(10,w))
    print("リップ残り時間（Gyr）",rip(-1.2))
    print("周波数2倍の期待粒子数",bogoliubov(2)[1]**2)
    print("Unruh温度（K）",unruh(9.81))
