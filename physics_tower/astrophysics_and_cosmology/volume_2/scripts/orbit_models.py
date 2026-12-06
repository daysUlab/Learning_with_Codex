"""第29〜31章の無次元軌道計算。標準ライブラリのみ。"""
from math import hypot, pi, sqrt

def integrate(kind, gravity, h, n, v0=1.0):
    x, y, vx, vy = 1.0, 0.0, 0.0, v0
    def acceleration(x, y):
        f = hypot(x,y)**-3 if gravity else 1.0
        return -f*x, -f*y
    points = [(x,y,vx,vy)]
    for _ in range(n):
        ax,ay = acceleration(x,y)
        xn,yn=x+h*vx,y+h*vy
        if kind=="verlet":
            xn+=h*h*ax/2
            yn+=h*h*ay/2
            bx,by=acceleration(xn,yn)
            vx+=h*(ax+bx)/2
            vy+=h*(ay+by)/2
        elif kind=="euler":
            vx+=h*ax
            vy+=h*ay
        else:
            raise ValueError(kind)
        x,y=xn,yn
        points.append((x,y,vx,vy))
    return points

def endpoint_error(kind,n):
    x,y,_,_=integrate(kind,False,2*pi/n,n)[-1]
    return hypot(x-1,y)

def invariants(state):
    x,y,vx,vy=state
    return (vx*vx+vy*vy)/2-1/hypot(x,y), x*vy-y*vx

if __name__=="__main__":
    for n in (40,80,160,320,640):
        print(n,endpoint_error("euler",n),endpoint_error("verlet",n))
    for h in (0.02,0.01):
        points=integrate("verlet",True,h,round(8/h),0.8)
        e0,l0=invariants(points[0])
        print(h,max(abs(invariants(p)[0]-e0) for p in points),
              max(abs(invariants(p)[1]-l0) for p in points))
