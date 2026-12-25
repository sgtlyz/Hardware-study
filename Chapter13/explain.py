"""Post-reveal generator and numerical audit. Synthetic dry plus viscous resistance."""
import math
from transfer import geometry, physical, T, G

DRAG = {"A":90000., "R":9000.}   # viscous coefficient divided by coin mass, mm^2/s


def simulate(station,radius,drag,steps=256,seconds=T):
    d,j = geometry(station,radius)
    if not (math.isfinite(drag) and 0<=drag<=120000 and 0<seconds<=T and
            isinstance(steps,int) and steps>=1):
        raise ValueError("Check drag, time and integration count")
    dt = seconds/steps
    def acc(s,v):
        return (G*(d*math.cos(s)-2)-drag*v)/j
    s = v = 0.
    for _ in range(steps):
        a1 = acc(s,v)
        v2 = v+dt*a1/2
        a2 = acc(s+dt*v/2,v2)
        v3 = v+dt*a2/2
        a3 = acc(s+dt*v2/2,v3)
        v4 = v+dt*a3
        a4 = acc(s+dt*v3,v4)
        s += dt*(v+2*v2+2*v3+v4)/6
        v += dt*(a1+2*a2+2*a3+a4)/6
    return 100*math.sin(s)


def factor(z):
    """Ratio of damped to dry travel in the constant-gravity small-angle model."""
    if not math.isfinite(z) or z<0:
        raise ValueError("Use nonnegative drag")
    if z<1e-4:
        return 1-z/3+z*z/12-z**3/60
    return 2*(z+math.expm1(-z))/(z*z)


if __name__ == "__main__":
    print("Post-reveal check, mm at 80 ms. No sensor or hardware records.")
    for station,r in [("B",30),("H",55)]:
        d,j = geometry(station,r)
        for drag in (0.,*DRAG.values()):
            y = simulate(station,r,drag)
            print(station,r,"drag",drag,"RK4",round(y,8),
                  "small-angle",round(physical(station,r)*factor(drag*T/j),8))
    for n in (1,2,4,8,16,256):
        print(n,"steps at B30 on A",f"{simulate('B',30,DRAG['A'],n):.10f}")
