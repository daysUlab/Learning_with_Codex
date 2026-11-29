"""Chapter 11: decay/inverse-decay-only, N1-dominated educational model.
Run: python scripts/leptogenesis.py --output figures
No observational fit; Maxwell-Boltzmann convention throughout.
"""
from pathlib import Path
import argparse, csv, json
from math import pi, sqrt, log1p, sin, asin
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import kv, kve

GSTAR = 106.75
MPL = 1.22e19
YREL = 45/(pi**4*GSTAR)
CONVERT = 7.04*(28/79)*YREL
OBS = 6.1e-10

def parameters(m1=1e10, ratio=10., y1=1e-3, y2=1e-2, phi=pi/4):
    if min(m1,y1,y2)<=0 or ratio<2:
        raise ValueError("positive masses/couplings; use hierarchical ratio >= 2")
    x=ratio**2
    f=ratio*(1-(1+x)*log1p(1/x)+1/(1-x))
    gamma=y1*y1*m1/(8*pi)
    hubble=1.66*sqrt(GSTAR)*m1*m1/MPL
    epsilon=y2*y2*sin(2*phi)*f/(8*pi)
    light=abs(246**2/2*(y1*y1/m1+y2*y2*np.exp(2j*phi)/(m1*ratio)))*1e9
    return dict(K=gamma/hubble, epsilon=epsilon, light_eV=light, gamma_GeV=gamma)

def equilibrium(z):
    return .5*z*z*kv(2,z)

def rates(z,K):
    return K*z*kve(1,z)/kve(2,z), .25*K*z**3*kv(1,z)

def solve(K, initial="thermal", z0=.01, zmax=30., tol=1e-9, wash=True):
    if K<=0 or initial not in ("thermal","zero") or not 0<z0<zmax:
        raise ValueError("invalid initial condition")
    def rhs(z,y):
        d,w=rates(z,K)
        source=d*(y[0]-equilibrium(z))
        return [-source,source-(w if wash else 0)*y[1]]
    sol=solve_ivp(rhs,(z0,zmax),[equilibrium(z0) if initial=="thermal" else 0.,0.],
                  method="Radau",rtol=tol,atol=tol*.01,dense_output=True)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol

def eta(epsilon,kappa):
    return -epsilon*CONVERT*kappa

def main(output):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    output=Path(output); output.mkdir(parents=True,exist_ok=True)
    data=output/"chapter11_data"; data.mkdir(exist_ok=True)
    plt.rcParams.update({"svg.fonttype":"path","svg.hashsalt":"neutrino-ch11",
                         "font.size":12,"axes.spines.top":False,"axes.spines.right":False})
    p=parameters(); K=p["K"]; epsilon=p["epsilon"]
    names=["thermal","zero"]; colors=["#356fa5","#c37337"]
    sols={n:solve(K,n) for n in names}
    efficiency={n:float(sols[n].y[1,-1]) for n in names}
    z=np.geomspace(.01,30,600)
    N={n:sols[n].sol(z)[0] for n in names}
    A={n:sols[n].sol(z)[1] for n in names}
    d,w=rates(z,K)
    def figure(name,xlabel,ylabel,series,logx=False,logy=False,zero=False):
        fig,ax=plt.subplots(figsize=(7.1,3.8),layout="constrained")
        for x,y,label,color,style in series:
            ax.plot(x,y,label=label,color=color,linestyle=style,linewidth=2)
        if logx: ax.set_xscale("log")
        if logy: ax.set_yscale("log")
        if zero: ax.axhline(0,color="gray",linewidth=.8)
        ax.set(xlabel=xlabel,ylabel=ylabel)
        ax.grid(alpha=.19); ax.legend(loc="best",fontsize=9)
        fig.savefig(output/f"11_{name}.svg",metadata={"Date":None})
        plt.close(fig)
    figure("abundance","z = M1 / T","N / N_eq(0)",
           [(z,N[n],n,colors[i],"-") for i,n in enumerate(names)]+[(z,equilibrium(z),"equilibrium","#647789","--")],True)
    figure("asymmetry","z = M1 / T","q = Y(B-L) / (-epsilon Yrel)",
           [(z,A[n],n,colors[i],"-") for i,n in enumerate(names)],True,zero=True)
    figure("rates","z = M1 / T","dimensionless rate",
           [(z,d,"D","#356fa5","-"),(z,w,"W_ID","#c37337","-")],True,True)
    figure("source","z = M1 / T","dq/dz terms (zero initial)",
           [(z,d*(N["zero"]-equilibrium(z)),"source","#356fa5","-"),(z,-w*A["zero"],"-W q","#c37337","-")],True,zero=True)
    no_wash={n:solve(K,n,wash=False) for n in names}
    figure("no_wash","z = M1 / T","q without washout",
           [(z,no_wash[n].sol(z)[1],n,colors[i],"-") for i,n in enumerate(names)],True,zero=True)
    ks=np.geomspace(.03,100,65)
    scan={n:np.array([solve(k,n,zmax=50,tol=1e-7).y[1,-1] for k in ks]) for n in names}
    figure("efficiency","K = Gamma / H(T=M1)","final efficiency",
           [(ks,scan[n],n,colors[i],"-") for i,n in enumerate(names)],True,True)
    phis=np.linspace(-180,180,361)
    figure("phase","relative phase [degree]","eta_B / 1e-10",
           [(phis,eta(epsilon*np.sin(2*np.deg2rad(phis)),efficiency[n])/1e-10,n,colors[i],"-") for i,n in enumerate(names)]+[(phis,np.full_like(phis,OBS/1e-10),"observed scale","#647789","--")],zero=True)
    # Vary M1 with M2/M1 and both Yukawa magnitudes fixed: K scales as 1/M1.
    masses=np.geomspace(1e9,1e12,45)
    mass_eta={n:np.array([eta(parameters(m1=m)["epsilon"],solve(parameters(m1=m)["K"],n,zmax=50,tol=1e-7).y[1,-1]) for m in masses]) for n in names}
    figure("mass_scan","M1 [GeV], fixed Yukawa and M2/M1","eta_B / 1e-10",
           [(masses,mass_eta[n]/1e-10,n,colors[i],"-") for i,n in enumerate(names)]+[(masses,np.full_like(masses,OBS/1e-10),"observed scale","#647789","--")],True)
    # data for independently plotting results
    def write_csv(name,header,rows):
        with (data/name).open("w",newline="") as f:
            writer=csv.writer(f); writer.writerow(header); writer.writerows(rows)
    write_csv("trajectory.csv",["z","N_eq","N_thermal","N_zero","q_thermal","q_zero","D","W"],zip(z,equilibrium(z),N["thermal"],N["zero"],A["thermal"],A["zero"],d,w))
    write_csv("efficiency.csv",["K","kappa_thermal","kappa_zero"],zip(ks,scan["thermal"],scan["zero"]))
    write_csv("mass_scan.csv",["M1_GeV","eta_thermal","eta_zero"],zip(masses,mass_eta["thermal"],mass_eta["zero"]))
    convergence={n:[float(solve(K,n,zmax=zmax,tol=tol).y[1,-1]) for zmax,tol in [(20,1e-7),(30,1e-7),(40,1e-10)]] for n in names}
    for n in names:
        assert abs(convergence[n][-1]-efficiency[n])<1e-6
    assert abs(efficiency["thermal"]-.188505119)<1e-6
    assert abs(efficiency["zero"]-.134710804)<1e-6
    assert abs(no_wash["thermal"].y[1,-1]-equilibrium(.01))<1e-7
    assert abs(no_wash["zero"].y[1,-1])<1e-7
    summary={"parameters":p,"Yrel_MB":YREL,"efficiency":efficiency,
             "eta_B":{n:eta(epsilon,efficiency[n]) for n in names},
             "convergence":convergence,
             "phase_match_deg":{n:float(np.rad2deg(asin(OBS/eta(epsilon,efficiency[n]))/2)) for n in names},
             "initial_z_scan":{n:{str(z0):float(solve(K,n,z0=z0).y[1,-1]) for z0 in [.01,.1,1.]} for n in names}}
    (data/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(json.dumps(summary,indent=2))

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",default="figures")
    main(parser.parse_args().output)
