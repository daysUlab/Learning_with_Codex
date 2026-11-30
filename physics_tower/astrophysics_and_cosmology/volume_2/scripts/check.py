"""後編第27章の数値例と図・章登録を検算する。標準ライブラリのみ。"""
from math import pi, sqrt, log10, isclose, cos, sin
from pathlib import Path
import re
import xml.etree.ElementTree as ET

root=Path(__file__).resolve().parents[1]
c=299792458
au=149597870700
yr=365.25*86400
ly=c*yr
pc=648000/pi*au
assert isclose(au/c,499.0048,rel_tol=1e-6)
assert isclose(384400e3/c,1.2822,rel_tol=1e-4)
assert isclose(pc/ly,3.26156,rel_tol=1e-5)
assert isclose((2.5e6*ly)/(384400e3),6.15e13,rel_tol=0.002)
assert isclose(log10(4.24*ly),16.60,abs_tol=0.005)
assert isclose(sqrt(1e27/(4*pi*1e-10))/pc,28.9,rel_tol=0.001)
assert isclose(1.3271244e20/c**2/1000,1.477,rel_tol=0.001)
assert isclose(1/(70/(pc*1e6/1000))/yr/1e9,13.97,rel_tol=0.001)
assert isclose(1/(68/(pc*1e6/1000))/yr/1e9,14.38,rel_tol=0.001)
assert isclose(10*10**((12-2)/5),1000)
chapter=root/"chapters/27_functions_scales.qmd"
body=chapter.read_text(encoding="utf-8")
assert body.startswith("# 第27章")
assert "chapters/27_functions_scales.qmd" in (root/"_quarto.yml").read_text(encoding="utf-8")
figs=re.findall(r"\]\(\.\./figures/([^)]+\.svg)\)",body)
assert len(figs)==7 and len(set(figs))==7
for fig in figs:
    ET.parse(root/"figures"/fig)
assert len(re.findall(r"(?m)^## 27\.",body))==8
print("第27章：数値例・章登録・自作図7点・8節の検算成功")

# 第28章のモデル計算
R=au
T=yr
w=2*pi/T
assert isclose(R*w/1000,29.7853,rel_tol=1e-5)
assert isclose(R*w*w,0.0059303,rel_tol=1e-5)
assert isclose(w*86400*180/pi,0.985626,rel_tol=1e-5)
assert isclose(R*w*86400/1000,2.57345e6,rel_tol=1e-5)
moon_R=384400e3
moon_w=2*pi/(27.3217*86400)
assert isclose(moon_R*moon_w/1000,1.02316,rel_tol=1e-5)
assert isclose(moon_R*moon_w**2,0.00272333,rel_tol=1e-5)
h=86400
assert isclose(R*(1-cos(w*h))/1000,22135,rel_tol=0.002)
assert isclose(0.5*R*w*w*h*h/1000,22135,rel_tol=0.002)
assert isclose(30*cos(pi/3),15)
assert isclose(30*sin(pi/3),25.98076,rel_tol=1e-5)
assert isclose(5*3-3**2/2,10.5)
assert isclose(2*pi*au/1000,9.40e8,rel_tol=0.001)
chapter=root/"chapters/28_vectors_calculus.qmd"
body=chapter.read_text(encoding="utf-8")
assert body.startswith("# 第28章")
assert "chapters/28_vectors_calculus.qmd" in (root/"_quarto.yml").read_text(encoding="utf-8")
figs=re.findall(r"\]\(\.\./figures/([^)]+\.svg)\)",body)
assert len(figs)==7 and len(set(figs))==7
for fig in figs:
    ET.parse(root/"figures"/fig)
assert len(re.findall(r"(?m)^## 28\.",body))==9
print("第28章：数値例・章登録・自作図7点・9節の検算成功")

# 第29〜31章：実際の積分・保存則と数値例
from orbit_models import integrate, endpoint_error, invariants
from math import hypot
x,y,vx,vy=integrate("verlet",False,0.1,1)[-1]
assert isclose(x,0.995) and isclose(y,0.1)
assert isclose(vx,-0.09975) and isclose(vy,0.995)
for kind,lo,hi in (("euler",1.9,2.2),("verlet",3.9,4.1)):
    ratio=endpoint_error(kind,320)/endpoint_error(kind,640)
    assert lo < ratio < hi,(kind,ratio)
assert isclose(1/0.055,18.18,rel_tol=0.001)
assert isclose(1/0.045,22.22,rel_tol=0.001)
assert isclose(sqrt(0.10**2+0.06**2)/2,0.0583,rel_tol=0.001)
G=6.67430e-11
mu_sun=1.3271244e20
assert isclose(sqrt(mu_sun/au)/1000,29.8,rel_tol=0.001)
assert isclose(1000**3/16**2,3.90625e6)
assert isclose(5*au*0.001/1.001/1000,7.47e5,rel_tol=0.002)
assert isclose(10e3*pc*(200e3)**2/G,1.85e41,rel_tol=0.005)
assert isclose(sqrt(2*3.9860044e14/6371e3)/1000,11.2,rel_tol=0.005)
assert isclose(sqrt(3.9860044e14/6371e3)/1000,7.91,rel_tol=0.005)
v=1.2
eps=v*v/2-1
a=-1/(2*eps)
e=sqrt(1+2*eps*v*v)
assert isclose(a,1.7857,rel_tol=0.0001)
assert isclose(e,0.44,rel_tol=0.0001)
assert isclose(a*(1+e),2.5714,rel_tol=0.0001)
errs=[]
for h in (0.02,0.01):
    points=integrate("verlet",True,h,round(8/h),0.8)
    e0,l0=invariants(points[0])
    errs.append(max(abs(invariants(p)[0]-e0) for p in points))
    assert max(abs(invariants(p)[1]-l0) for p in points)<1e-10
assert errs[1]<errs[0]/3
for n,stem,count,sections in [(29,"differential_equations",6,8),(30,"newton_gravity",6,8),(31,"energy_angular_momentum",7,9)]:
    name=f"{n}_{stem}.qmd"
    body=(root/"chapters"/name).read_text(encoding="utf-8")
    assert body.startswith(f"# 第{n}章")
    assert f"chapters/{name}" in (root/"_quarto.yml").read_text(encoding="utf-8")
    figs=re.findall(r"\]\(\.\./figures/([^)]+\.svg)\)",body)
    assert len(figs)==count and len(set(figs))==count,(n,len(figs))
    for fig in figs:
        ET.parse(root/"figures"/fig)
    assert len(re.findall(rf"(?m)^## {n}\.",body))==sections
    assert "この章で学ぶ理由" in body
for chapter in (root/"chapters").glob("*.qmd"):
    body=chapter.read_text(encoding="utf-8")
    assert not re.search(r"\\(?:rm|bf|it|tt|sf|sl|sc)\b",body),chapter
print("第29〜31章：数値積分・保存則・数値例・全19図・章構成の検査成功")

# 第32〜34章：分光、黒体、恒星内部
from math import exp, expm1
h_planck=6.62607015e-34
kb=1.380649e-23
mp=1.67262192369e-27
ev=1.602176634e-19
assert isclose(c/500e-9,6e14,rel_tol=0.001)
assert isclose(1.22*500e-9/2.4*648000/pi,0.0524,rel_tol=0.002)
assert isclose(c*.22/656.28/1000,100.5,rel_tol=0.002)
assert isclose(h_planck*c/(13.6*(1/4-1/9)*ev)*1e9,656.4,rel_tol=0.002)
assert isclose(h_planck*c/(13.6*(1/4-1/16)*ev)*1e9,486.2,rel_tol=0.002)
assert isclose(sqrt(3*kb*1.5e7/mp)/1000,609,rel_tol=0.002)
lo,hi=4.0,5.0
for _ in range(60):
    x=(lo+hi)/2
    if 5*(1-exp(-x))-x>0:
        lo=x
    else:
        hi=x
x=(lo+hi)/2
b=h_planck*c/(kb*x)
sigma=2*pi**5*kb**4/(15*h_planck**3*c**2)
assert isclose(x,4.965114,rel_tol=1e-6)
assert isclose(b,2.898e-3,rel_tol=0.001)
assert isclose(b/5772*1e9,502,rel_tol=0.002)
assert isclose(b/3000*1e9,966,rel_tol=0.002)
assert isclose(b/10000*1e9,290,rel_tol=0.002)
assert isclose(sigma,5.6703744e-8,rel_tol=1e-7)
# Simpson法によるPlanck積分の確認
def integrand(x):
    return x**3/expm1(x) if x else 0.0
N=10000
dx=50/N
integral=dx/3*(integrand(0)+integrand(50)+sum((4 if i%2 else 2)*integrand(i*dx) for i in range(1,N)))
assert isclose(integral,pi**4/15,rel_tol=1e-8)
R_sun=6.957e8
L_sun=3.828e26
M_sun=mu_sun/G
rho=3*M_sun/(4*pi*R_sun**3)
P_c=3*G*M_sun**2/(8*pi*R_sun**4)
T_c=.6*mp*mu_sun/(2*kb*R_sun)
t_kh=mu_sun*M_sun/(R_sun*L_sun)/yr
assert isclose(sqrt(L_sun/(4*pi*sigma*5772**4)),R_sun,rel_tol=0.001)
assert isclose(rho,1.41e3,rel_tol=0.005)
assert isclose(P_c,1.3447e14,rel_tol=0.001)
assert isclose(T_c,6.93e6,rel_tol=0.001)
assert isclose(t_kh,3.14e7,rel_tol=0.005)
assert isclose(P_c/rho,mu_sun/(2*R_sun),rel_tol=1e-12)
for n,stem,count,sections in [(32,"waves_optics_spectroscopy",6,7),(33,"thermodynamics_blackbody",6,7),(34,"fluid_hydrostatic_equilibrium",6,8)]:
    name=f"{n}_{stem}.qmd"
    body=(root/"chapters"/name).read_text(encoding="utf-8")
    assert body.startswith(f"# 第{n}章")
    assert f"chapters/{name}" in (root/"_quarto.yml").read_text(encoding="utf-8")
    figs=re.findall(r"\]\(\.\./figures/([^)]+\.svg)\)",body)
    assert len(figs)==count and len(set(figs))==count,(n,len(figs))
    for fig in figs:
        ET.parse(root/"figures"/fig)
    assert len(re.findall(rf"(?m)^## {n}\.",body))==sections
    assert "この章で学ぶ理由" in body
    assert not re.search(r"\\(?:rm|bf|it|tt|sf|sl|sc)\b",body),name
print("第32〜34章：分光・黒体積分・恒星模型・自作18図の検査成功")

# 第35〜37章：核融合、縮退圧、惑星熱収支
from math import log10
hbar=h_planck/(2*pi)
me=9.10938e-31
amu=1.66054e-27
dm=4*1.00782503223-4.00260325413
Q=dm*931.494
eta=dm/(4*1.00782503223)
assert isclose(Q,26.73,rel_tol=0.001)
assert isclose(eta,0.00712,rel_tol=0.002)
assert isclose(.1*eta*M_sun*c*c/L_sun/yr,1.05e10,rel_tol=0.005)
assert isclose(L_sun/(Q*1e6*ev),8.94e37,rel_tol=0.005)
kt=kb*1.5e7/ev/1000
EG=938272*(pi/137.035999)**2
E0=(EG*kt**2/4)**(1/3)
assert isclose(kt,1.29,rel_tol=0.005)
assert isclose(EG,493,rel_tol=0.005)
assert isclose(E0,5.9,rel_tol=0.01)
assert isclose(1/kt-sqrt(EG)/(2*E0**1.5),0,abs_tol=1e-12)
rho_rel=2*amu*(me*c/hbar)**3/(3*pi**2)
assert isclose(rho_rel,1.95e9,rel_tol=0.005)
assert isclose((1e9/rho_rel)**(1/3),0.8,rel_tol=0.01)
assert isclose(3*1.4*M_sun/(4*pi*12000**3),3.85e17,rel_tol=0.005)
assert isclose(G*1.4*M_sun/(12000*c*c),0.172,rel_tol=0.005)
assert isclose(5.83/4,1.46,rel_tol=0.005)
def semimajor(M,T):
    return (G*M*T*T/(4*pi*pi))**(1/3)
def equilibrium(L,a,A):
    return ((1-A)*L/(16*pi*sigma*a*a))**0.25
assert isclose((6371e3/R_sun)**2,8.39e-5,rel_tol=0.005)
assert isclose(semimajor(M_sun,8*86400)/au,0.078,rel_tol=0.01)
M_earth=5.9722e24
K_earth=(2*pi*G/yr)**(1/3)*M_earth/(M_sun+M_earth)**(2/3)
assert isclose(K_earth,0.089,rel_tol=0.01)
assert isclose(equilibrium(L_sun,au,.3),255,rel_tol=0.005)
T=46.2*86400
a=semimajor(.5*M_sun,T)
Mp=(.5*M_sun)**(2/3)*(T/(2*pi*G))**(1/3)
Rp=.01*R_sun
assert isclose(a/au,.2,rel_tol=0.005)
assert isclose(equilibrium(.04*L_sun,a,.3),255,rel_tol=0.005)

assert isclose(Mp,2.111092770381445e+25,rel_tol=1e-12)
assert isclose(3*Mp/(4*pi*Rp**3),14967.61829028954,rel_tol=1e-12)

for n,stem,count,sections in [(35,"nuclear_fusion",5,7),(36,"quantum_statistics",6,7),(37,"planetary_energy_balance",6,8)]:
    name=f"{n}_{stem}.qmd"
    body=(root/"chapters"/name).read_text(encoding="utf-8")
    assert body.startswith(f"# 第{n}章")
    assert f"chapters/{name}" in (root/"_quarto.yml").read_text(encoding="utf-8")
    figs=re.findall(r"\]\(\.\./figures/([^)]+\.svg)\)",body)
    assert len(figs)==count and len(set(figs))==count,(n,len(figs))
    for fig in figs:
        ET.parse(root/"figures"/fig)
    assert len(re.findall(rf"(?m)^## {n}\.",body))==sections
    assert "この章で学ぶ理由" in body
    assert not re.search(r"\\(?:rm|bf|it|tt|sf|sl|sc)\b",body),name
print("第35〜37章：核融合・縮退・惑星熱収支・自作17図の検査成功")

# 第38〜40章：Lorentz変換、不変量、座標変換
from math import sqrt, cos, sin
def lorentz_factor(beta):
    return 1/sqrt(1-beta*beta)
def boost(ct,x,beta):
    g=lorentz_factor(beta)
    return g*(ct-beta*x),g*(x-beta*ct)
def interval(ct,x,y=0,z=0):
    return -ct*ct+x*x+y*y+z*z
for beta in (-.9,-.6,0,.6,.8,.95):
    for ct,x in ((5,4),(1,1),(0,2),(-2,1)):
        t1,x1=boost(ct,x,beta)
        assert isclose(interval(t1,x1),interval(ct,x),abs_tol=1e-10)
        t2,x2=boost(t1,x1,-beta)
        assert isclose(t2,ct,abs_tol=1e-10) and isclose(x2,x,abs_tol=1e-10)
assert isclose(lorentz_factor(.8)*3,5)
assert isclose(10/lorentz_factor(.8),6)
assert isclose(boost(0,1,.6)[0],-.75)
assert isclose((.6+.6)/(1+.36),.8823529411764706)
assert isclose((.6+.8)/(1+.48),.9459459459459459)
assert isclose(sqrt((1+.6)/(1-.6)),2)
assert isclose((sqrt(2)-1)*511,212,rel_tol=.005)
for beta in (.1,.6,.8,.99):
    g=lorentz_factor(beta)
    assert isclose(g*g*(-1+beta*beta),-1,abs_tol=1e-12)
    assert isclose(g*g-(g*beta)**2,1,abs_tol=1e-12)
for r,theta in ((2,0),(3,.6),(1.2,1.7)):
    dr,dtheta=.7,-.4
    dx=cos(theta)*dr-r*sin(theta)*dtheta
    dy=sin(theta)*dr+r*cos(theta)*dtheta
    assert isclose(dx*dx+dy*dy,dr*dr+r*r*dtheta*dtheta)
    wr=cos(theta)+2*sin(theta)
    wt=-r*sin(theta)+2*r*cos(theta)
    assert isclose(wr*dr+wt*dtheta,dx+2*dy)
    assert isclose(r*(cos(theta)**2+sin(theta)**2),r)
assert isclose(sqrt(2**2+3**2*.5**2),2.5)
from render_figures_35_37 import make
import json
source=json.loads((root/"scripts/figures_38_40.json").read_text(encoding="utf-8"))
for n,stem,count,sections in [(38,"special_relativity",6,7),(39,"minkowski_spacetime",4,7),(40,"multivariable_tensors",6,8)]:
    name=f"{n}_{stem}.qmd"
    body=(root/"chapters"/name).read_text(encoding="utf-8")
    assert body.startswith(f"# 第{n}章")
    assert f"chapters/{name}" in (root/"_quarto.yml").read_text(encoding="utf-8")
    figs=re.findall(r"\]\(\.\./figures/([^)]+\.svg)\)",body)
    assert len(figs)==count and len(set(figs))==count,(n,len(figs))
    for fig in figs:
        ET.parse(root/"figures"/fig)
        ET.fromstring(make(source[fig]))
    assert len(re.findall(rf"(?m)^## {n}\.",body))==sections
    assert "この章で学ぶ理由" in body
    assert not re.search(r"\\(?:rm|bf|it|tt|sf|sl|sc)\b",body),name
assert len(source)==16
print("第38〜40章：Lorentz変換・時空不変量・Jacobian・自作16図の検査成功")

# 第41〜43章：測地線・曲率・Newton極限
for t in (-4,-1,0,1,4):
    r=sqrt(4+t*t)
    rd=t/r
    thd=2/r**2
    assert isclose(4/r**3-r*thd**2,0,abs_tol=1e-12)
    assert isclose(-4*t/r**4+2*rd*thd/r,0,abs_tol=1e-12)
for r in (.5,1,3,10):
    assert isclose(-1-(-r)*(1/r),0,abs_tol=1e-12)
    for theta in (.2,1,1.57,2.5):
        R_component=sin(theta)**2-cos(theta)**2+sin(theta)*cos(theta)*(cos(theta)/sin(theta))
        assert isclose(R_component,sin(theta)**2,abs_tol=1e-12)
        assert isclose(r*r*R_component/(r**4*sin(theta)**2),1/r**2,rel_tol=1e-12)
        assert isclose(1/r**2+sin(theta)**2/(r*r*sin(theta)**2),2/r**2)
assert isclose(86400*9.81*100/c**2*1e9,.943,rel_tol=.005)
assert isclose(86400*9.81*10/c**2*1e9,.0943,rel_tol=.005)
for u in (.1,.5,.9):
    hstep=1e-5
    phi=lambda x: -(3-x*x)/2
    assert isclose((phi(u+hstep)-phi(u-hstep))/(2*hstep),u,rel_tol=1e-8)
assert isclose(-(3-1)/2,-1)
assert isclose(mu_sun/(R_sun*c*c),2.12e-6,rel_tol=.005)
rho_test=1400
T00=rho_test*c*c
trace=-T00
R00=8*pi*G/c**4*(T00-.5*trace*(-1))
assert isclose(R00*c*c,4*pi*G*rho_test,rel_tol=1e-12)
source=json.loads((root/"scripts/figures_41_43.json").read_text(encoding="utf-8"))
for n,stem,count,sections in [(41,"metric_geodesics",5,7),(42,"riemann_curvature",5,8),(43,"einstein_equations",5,8)]:
    name=f"{n}_{stem}.qmd"
    body=(root/"chapters"/name).read_text(encoding="utf-8")
    assert body.startswith(f"# 第{n}章")
    assert f"chapters/{name}" in (root/"_quarto.yml").read_text(encoding="utf-8")
    figs=re.findall(r"\]\(\.\./figures/([^)]+\.svg)\)",body)
    assert len(figs)==count and len(set(figs))==count,(n,len(figs))
    for fig in figs:
        ET.parse(root/"figures"/fig)
        ET.fromstring(make(source[fig]))
    assert len(re.findall(rf"(?m)^## {n}\.",body))==sections
    assert "この章で学ぶ理由" in body
    assert not re.search(r"\\(?:rm|bf|it|tt|sf|sl|sc)\b",body),name
assert len(source)==15
print("第41〜43章：測地線・曲率・Newton極限・自作15図の検査成功")

# 第44〜46章：Schwarzschild・円軌道・Kerr
m_sun=mu_sun/c**2
assert isclose(2*m_sun/1000,2.953,rel_tol=.001)
assert isclose(2/3/sqrt(2)*(4**1.5-2**1.5)*10*m_sun/c*1e6,120,rel_tol=.005)
for x in (2.1,3,6,10,100):
    f=1-2/x
    fp=2/x**2
    fpp=-4/x**3
    assert isclose(1-f-x*fp,0,abs_tol=1e-12)
    assert isclose(fpp/2+fp/x,0,abs_tol=1e-12)
    assert isclose((1/f-1)*f,2/x,abs_tol=1e-12)
assert isclose(48/2**6,.75)
assert isclose(1/3**2-2/3**3,1/27)
assert isclose(-2/3**3+6/3**4,0,abs_tol=1e-12)
for x in (3.1,4,6,8,20):
    l2=x*x/(x-3)
    vp=2/x**2-2*l2/x**3+6*l2/x**4
    vpp=-4/x**3+6*l2/x**4-24*l2/x**5
    assert isclose(vp,0,abs_tol=1e-12)
    assert isclose(vpp,2*(x-6)/(x**3*(x-3)),abs_tol=1e-12)
    assert isclose((1-2/x)*(1+l2/x**2),(1-2/x)**2/(1-3/x))
assert isclose(1-sqrt(8/9),.0572,rel_tol=.001)
assert isclose(2*pi*6**1.5*10*m_sun/c*1000,4.55,rel_tol=.005)
assert isclose(4*m_sun/R_sun*180/pi*3600,1.75,rel_tol=.005)
shadow=6*sqrt(3)*m_sun*6.5e9/(16.8e6*3.085677581491367e16)*180/pi*3600*1e6
assert isclose(shadow,39.7,rel_tol=.005)
def outer_horizon(s):
    return 1+sqrt(1-s*s)
def kerr_isco(s):
    lo,hi=outer_horizon(s),10.
    def polynomial(x):
        return x*x-6*x+8*s*sqrt(x)-3*s*s
    assert polynomial(lo)<0<polynomial(hi)
    for _ in range(75):
        mid=(lo+hi)/2
        if polynomial(mid)>0:
            hi=mid
        else:
            lo=mid
    x=(lo+hi)/2
    assert isclose(polynomial(x),0,abs_tol=1e-10)
    return x
for s,expected in ((0,6),(.5,4.23),(-.5,7.55),(.8,2.91),(-.8,8.43),(.9,2.32),(-.9,8.72)):
    x=kerr_isco(s)
    assert isclose(x,expected,abs_tol=.006)
    r=outer_horizon(s)
    assert x>r
    assert isclose(r*r-2*r+s*s,0,abs_tol=1e-12)
    assert isclose(s/(r*r+s*s),s/(2*r),abs_tol=1e-12)
assert isclose(c/(10*m_sun)*.8/(2*outer_horizon(.8)),5076,rel_tol=.001)
assert isclose(1-sqrt(1-2/(3*kerr_isco(.8))),.122,rel_tol=.005)
assert isclose(1-sqrt(1-2/(3*kerr_isco(-.8))),.040,rel_tol=.02)
source=json.loads((root/"scripts/figures_44_46.json").read_text(encoding="utf-8"))
for n,stem,count,sections in [(44,"schwarzschild",5,7),(45,"black_hole_orbits",5,7),(46,"kerr_spacetime",5,7)]:
    name=f"{n}_{stem}.qmd"
    body=(root/"chapters"/name).read_text(encoding="utf-8")
    assert body.startswith(f"# 第{n}章")
    assert f"chapters/{name}" in (root/"_quarto.yml").read_text(encoding="utf-8")
    figs=re.findall(r"\]\(\.\./figures/([^)]+\.svg)\)",body)
    assert len(figs)==count and len(set(figs))==count,(n,len(figs))
    for fig in figs:
        ET.parse(root/"figures"/fig)
        ET.fromstring(make(source[fig]))
    assert len(re.findall(rf"(?m)^## {n}\.",body))==sections
    assert "この章で学ぶ理由" in body
    assert not re.search(r"\\(?:rm|bf|it|tt|sf|sl|sc)\b",body),name
assert len(source)==15
print("第44〜46章：真空解・円軌道・Kerr限界軌道・自作15図の検査成功")

# 第47〜49章：TOV、重力波、FLRW
from math import sinh, cosh, log
def tov_pressure(x,C):
    A=sqrt(1-2*C)
    B=sqrt(1-2*C*x*x)
    return (B-A)/(3*A-B)
def tov_rhs(x,p,C):
    return -C*x*(1+p)*(1+3*p)/(1-2*C*x*x)
# 解析解を微分して方程式と比較。表面からのRK4積分でも独立に照合。
for C in (.00001,.1,.1723,.35):
    assert isclose(tov_pressure(1,C),0,abs_tol=1e-12)
    for x in (.1,.5,.9):
        dx=1e-5
        p=tov_pressure(x,C)
        assert isclose((tov_pressure(x+dx,C)-tov_pressure(x-dx,C))/(2*dx),tov_rhs(x,p,C),rel_tol=2e-5,abs_tol=1e-10)
    p=0.
    nstep=2000
    dt=-1/nstep
    for i in range(nstep):
        x=1+i*dt
        k1=tov_rhs(x,p,C)
        k2=tov_rhs(x+dt/2,p+dt*k1/2,C)
        k3=tov_rhs(x+dt/2,p+dt*k2/2,C)
        k4=tov_rhs(x+dt,p+dt*k3,C)
        p+=dt*(k1+2*k2+2*k3+k4)/6
    assert isclose(p,tov_pressure(0,C),rel_tol=1e-7,abs_tol=1e-12)
assert isclose(tov_pressure(0,1e-5),.5e-5,rel_tol=1e-4)
C=1.4*mu_sun/(12000*c*c)
rho=3*1.4*M_sun/(4*pi*12000**3)
assert isclose(C,.1723,rel_tol=.001)
assert isclose(rho,3.85e17,rel_tol=.005)

assert isclose(C/2*rho*c*c,2.9773509309235655e+33,rel_tol=.001)
assert isclose(tov_pressure(0,C)*rho*c*c,4.606112782125045e+33,rel_tol=.001)

# 波動方程式・差動干渉計・チャープの例
assert isclose(4000*1e-21,4e-18)
assert isclose(4*pi*4e-18/(1064e-9),4.7e-11,rel_tol=.01)
mc=1.4*2**(-1/5)
assert isclose(mc,1.219,rel_tol=.001)
def chirp_time(f):
    return 5/256*(mu_sun*mc/c**3)**(-5/3)*(pi*f)**(-8/3)
def fdot(f):
    return 96/5*pi**(8/3)*(mu_sun*mc/c**3)**(5/3)*f**(11/3)
assert isclose(chirp_time(100)*fdot(100)/100,3/8)
assert isclose(chirp_time(200)/chirp_time(100),2**(-8/3))

assert isclose(chirp_time(100),2.159622161981034,rel_tol=.001)

# FLRW空間の座標変換・赤方偏移・距離
for x in (.2,.5,1):
    assert isclose(cos(x)**2,1-sin(x)**2)
    assert isclose(cosh(x)**2,1+sinh(x)**2)
assert isclose(1/(1+2),1/3)
assert isclose(3.085677581491367e22/70000/yr/1e9,14,rel_tol=.005)
assert isclose(log(3),1.0986122886681098)
source=json.loads((root/"scripts/figures_47_49.json").read_text(encoding="utf-8"))
for n,stem,count,sections in [(47,"relativistic_stellar_structure",5,7),(48,"gravitational_waves",5,7),(49,"flrw_geometry",5,7)]:
    name=f"{n}_{stem}.qmd"
    body=(root/"chapters"/name).read_text(encoding="utf-8")
    assert body.startswith(f"# 第{n}章")
    assert f"chapters/{name}" in (root/"_quarto.yml").read_text(encoding="utf-8")
    figs=re.findall(r"\]\(\.\./figures/([^)]+\.svg)\)",body)
    assert len(figs)==count and len(set(figs))==count,(n,len(figs))
    for fig in figs:
        ET.parse(root/"figures"/fig)
        ET.fromstring(make(source[fig]))
    assert len(re.findall(rf"(?m)^## {n}\.",body))==sections
    assert "この章で学ぶ理由" in body
    assert not re.search(r"\\(?:rm|bf|it|tt|sf|sl|sc)\b",body),name
assert len(source)==15
print("第47〜49章：TOV解析・RK4照合・チャープ・FLRW・自作15図の検査成功")

# 第50〜52章：膨張史・熱史・構造形成
import cosmology_50_52 as cosmo
assert isclose(cosmo.E(1),1)
assert isclose(cosmo.Or/cosmo.Om,.0003)
assert isclose(3*cosmo.H0**2/(8*pi*cosmo.G),9.20e-27,rel_tol=.005,abs_tol=0)
for a in (.1,1/3,1):
    assert isclose(cosmo.age(a,4000),cosmo.age(a,8000),rel_tol=2e-6)
for z in (.1,1,3):
    assert isclose(cosmo.distance(z,2000),cosmo.distance(z,4000),rel_tol=1e-8)

assert isclose(cosmo.age(1),13.461411125879868,rel_tol=1e-6)
assert isclose(cosmo.age(1/3),3.2224663837893353,rel_tol=1e-6)
assert isclose(cosmo.distance(1),3303.509589056552,rel_tol=1e-8)
assert isclose(cosmo.half_ionization(),3760.090043680115,rel_tol=1e-8)
assert isclose(cosmo.growth()[0],0.7789817438062729,rel_tol=1e-8)

assert isclose(cosmo.n_gamma(cosmo.T0)/1e6,411,rel_tol=.003)
assert isclose(cosmo.radiation_time(1),.74,rel_tol=.01)
assert isclose(cosmo.saha(cosmo.half_ionization()),.5,abs_tol=1e-12)
assert cosmo.saha(3000)<cosmo.saha(4000)
assert isclose(2*(1/7)/(1+1/7),.25)
assert isclose(cosmo.growth(1)[0],1,rel_tol=1e-8)
assert isclose(cosmo.growth(.3,1200)[0],cosmo.growth(.3,2400)[0],rel_tol=1e-8)
source=json.loads((root/"scripts/figures_50_52.json").read_text(encoding="utf-8"))
for n,stem,count,sections in [(50,"friedmann_equations",5,8),(51,"thermal_history",5,7),(52,"structure_formation",5,8)]:
    name=f"{n}_{stem}.qmd"
    body=(root/"chapters"/name).read_text(encoding="utf-8")
    assert body.startswith(f"# 第{n}章")
    assert f"chapters/{name}" in (root/"_quarto.yml").read_text(encoding="utf-8")
    figs=re.findall(r"\]\(\.\./figures/([^)]+\.svg)\)",body)
    assert len(figs)==count and len(set(figs))==count,(n,len(figs))
    for fig in figs:
        ET.parse(root/"figures"/fig)
        ET.fromstring(make(source[fig]))
    assert len(re.findall(rf"(?m)^## {n}\.",body))==sections
    assert "この章で学ぶ理由" in body
    assert not re.search(r"\\(?:rm|bf|it|tt|sf|sl|sc)\b",body),name
assert len(source)==15
print("第50〜52章：膨張史・Saha平衡・RK4成長・自作15図の検査成功")

# 第53〜55章：暗黒エネルギー・未来宇宙・量子振動子
import cosmology_53_55 as future
assert isclose(.3/2-.7,-.55)
atr=(.3/1.4)**(1/3)
assert isclose(1/atr-1,.671,abs_tol=.002)
for w in (-.8,-1,-1.2):
    assert isclose(future.E(1,w),1)
    assert isclose(future.elapsed(10,w,4000),future.elapsed(10,w,8000),rel_tol=1e-9)
assert future.elapsed(10,-1.2)<future.elapsed(10,-1)<future.elapsed(10,-.8)

assert isclose(future.rip(-1.2),54.858695744594975,rel_tol=1e-8)

assert isclose(future.rip(-1.2,4000),future.rip(-1.2,8000),rel_tol=1e-9)
assert future.rip(-1.2)<future.Htime/(.3*sqrt(.7))
assert future.elapsed(1e8,-1.2)<future.rip(-1.2)
for r in (.25,.5,1,2,4):
    al,be=future.bogoliubov(r)
    assert isclose(al*al-be*be,1)
    assert isclose(be*be,(r+1/r-2)/4,abs_tol=1e-12)
assert isclose(future.bogoliubov(2)[1]**2,1/8)
assert isclose(future.bogoliubov(4)[1]**2,9/16)
assert isclose(future.unruh(9.81),3.98e-20,rel_tol=.005,abs_tol=0)
assert isclose(future.unruh(1e20),.405,rel_tol=.005)
source=json.loads((root/"scripts/figures_53_55.json").read_text(encoding="utf-8"))
for n,stem,count,sections in [(53,"dark_energy",5,7),(54,"future_cosmology",5,7),(55,"quantum_fields_curved_spacetime",5,7)]:
    name=f"{n}_{stem}.qmd"
    body=(root/"chapters"/name).read_text(encoding="utf-8")
    assert body.startswith(f"# 第{n}章")
    assert f"chapters/{name}" in (root/"_quarto.yml").read_text(encoding="utf-8")
    figs=re.findall(r"\]\(\.\./figures/([^)]+\.svg)\)",body)
    assert len(figs)==count and len(set(figs))==count,(n,len(figs))
    for fig in figs:
        ET.parse(root/"figures"/fig)
        ET.fromstring(make(source[fig]))
    assert len(re.findall(rf"(?m)^## {n}\.",body))==sections
    assert "この章で学ぶ理由" in body
    assert not re.search(r"\\(?:rm|bf|it|tt|sf|sl|sc)\b",body),name
assert len(source)==15
print("第53〜55章：未来積分・Bogoliubov変換・Unruh温度・自作15図の検査成功")

# 第56〜57章：黒体蒸発・量子情報・Planck尺度
import black_holes_56_57 as bh
assert isclose(bh.temperature(bh.M_sun),6.17e-8,rel_tol=.005,abs_tol=0)
assert isclose(bh.entropy(bh.M_sun),1.05e77,rel_tol=.005)
assert isclose(bh.power(1e12),3.56e8,rel_tol=.005)
assert isclose(bh.lifetime(1e12)/bh.year,2.67e12,rel_tol=.005)
assert isclose(bh.lifetime(bh.M_sun)/bh.year,2.10e67,rel_tol=.005)
assert isclose(bh.temperature(1)/2.725,4.50e22,rel_tol=.005)
for M in (1e12,bh.M_sun):
    rs=2*bh.G*M/bh.c**2
    A=4*pi*rs*rs
    sigma_bh=pi**2*bh.kb**4/(60*bh.hbar**3*bh.c**2)
    assert isclose(bh.power(M),A*sigma_bh*bh.temperature(M)**4,rel_tol=1e-12,abs_tol=0)
    assert isclose(bh.entropy(M),A/(4*bh.lp**2),rel_tol=1e-12)
    assert isclose(bh.lifetime(M)*bh.power(M),M*bh.c**2/3,rel_tol=1e-12)
assert isclose(bh.mass_fraction(7/8),.5)
assert isclose(bh.binary_entropy(.5),log(2))
assert bh.binary_entropy(0)==bh.binary_entropy(1)==0
assert isclose(bh.page_bound(9,12),3*log(2))
assert isclose(bh.lp,1.616e-35,rel_tol=.001,abs_tol=0)
assert isclose(bh.tp,5.39e-44,rel_tol=.001,abs_tol=0)
assert isclose(bh.mp,2.18e-8,rel_tol=.005,abs_tol=0)
m=bh.mp/sqrt(2)
assert isclose(2*bh.G*m/bh.c**2,bh.hbar/(m*bh.c),rel_tol=1e-12,abs_tol=0)
source=json.loads((root/"scripts/figures_56_57.json").read_text(encoding="utf-8"))
for n,stem in [(56,"black_hole_thermodynamics"),(57,"limits_modern_physics")]:
    name=f"{n}_{stem}.qmd"
    body=(root/"chapters"/name).read_text(encoding="utf-8")
    assert body.startswith(f"# 第{n}章")
    assert f"chapters/{name}" in (root/"_quarto.yml").read_text(encoding="utf-8")
    figs=re.findall(r"\]\(\.\./figures/([^)]+\.svg)\)",body)
    assert len(figs)==len(set(figs))==5
    for fig in figs:
        ET.parse(root/"figures"/fig)
        ET.fromstring(make(source[fig]))
    assert len(re.findall(rf"(?m)^## {n}\.",body))==7
    assert "この章で学ぶ理由" in body
    assert not re.search(r"\\(?:rm|bf|it|tt|sf|sl|sc)\b",body),name
assert len(source)==10
print("第56〜57章：黒体蒸発・量子情報・Planck尺度・自作10図の検査成功")

# 一括レビューの追加数値例
assert isclose(299792.458/20000,14.9896229,rel_tol=1e-7)
for z in (0,.5,2):
    fsrc=100.
    fobs=fsrc/(1+z)
    assert isclose(fdot(fsrc)/(1+z)**2,fdot(fobs)*(1+z)**(5/3),rel_tol=1e-12)
target=13.8e9*bh.year
m=(target*bh.hbar*bh.c**4/(5120*pi*bh.G**2))**(1/3)
assert isclose(m,1.73e11,rel_tol=.005)
assert isclose(bh.lifetime(m),target,rel_tol=1e-12)
assert isclose(bh.page_bound(9,12),3*log(2))
assert 9*log(2)>bh.page_bound(9,12)
print("後編一括レビュー：分光・赤方偏移チャープ・黒体寿命逆算・情報上限の検算成功")
