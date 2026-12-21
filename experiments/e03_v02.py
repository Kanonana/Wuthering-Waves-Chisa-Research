"""E03 v0.2 basin and finite-rate sweep experiments."""
from pathlib import Path
import csv
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/"results";OUT.mkdir(exist_ok=True)
def rhs(t,y,u):
    r,d=y;r=max(0.,r);d=min(1.,max(0.,d))
    return [u-.5*r-.3*r**3+5*d*r,max(0.,r-1.)**2*(1-d)-d]
def residual(r,u):
    z=max(0.,r-1.)**2;d=z/(1+z)
    return .5*r+.3*r**3-5*d*r-u
def roots(u):
    grid=np.linspace(0,12,24001);v=[residual(x,u) for x in grid];out=[]
    for x0,x1,f0,f1 in zip(grid[:-1],grid[1:],v[:-1],v[1:]):
        if f0*f1<0:out.append(brentq(residual,x0,x1,args=(u,)))
    return out
def main():
    basin=[]
    for r0 in np.linspace(.05,5.,26):
      for d0 in (0.,.5,.95):
        s=solve_ivp(rhs,(0,300),[r0,d0],args=(.5,),rtol=1e-9,atol=1e-11,max_step=.2)
        basin.append(dict(u=.5,r0=r0,d0=d0,r_final=s.y[0,-1],d_final=s.y[1,-1],success=int(s.success)))
    with (OUT/"e03_v0.2_basins.csv").open("w",newline="") as f:
      w=csv.DictWriter(f,fieldnames=basin[0]);w.writeheader();w.writerows(basin)
    sweeps=[]
    for direction,drives in (("up",np.linspace(.1,2.,96)),("down",np.linspace(2.,.1,96))):
      y=[.1,0.] if direction=="up" else [4.,.9]
      for u in drives:
        s=solve_ivp(rhs,(0,80),y,args=(float(u),),rtol=1e-8,atol=1e-10,max_step=.25);y=s.y[:,-1].tolist()
        sweeps.append(dict(direction=direction,u=float(u),r=y[0],d=y[1],success=int(s.success),equilibrium_roots_detected=len(roots(float(u)))))
    with (OUT/"e03_v0.2_sweeps.csv").open("w",newline="") as f:
      w=csv.DictWriter(f,fieldnames=sweeps[0]);w.writeheader();w.writerows(sweeps)
    print("basin initial conditions",len(basin),"roots at u=.5",roots(.5))
if __name__=="__main__":main()
