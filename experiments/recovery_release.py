import numpy as np,pandas as pd
from scipy.integrate import solve_ivp
from pathlib import Path
rows=[]
for u in [0,.25,.5,.75,1,2]:
 for T in [0,.5,1,2,4,8,16]:
  def rhs(c): return lambda t,y:[u-(.5+c)*y[0]-.3*y[0]**3+5*y[0]*y[1],max(0,y[0]-1)**2*(1-y[1])-y[1]]
  a=solve_ivp(rhs(5),(0,T),[4,.9],rtol=1e-9,atol=1e-11)
  b=solve_ivp(rhs(0),(0,100),a.y[:,-1],rtol=1e-9,atol=1e-11)
  rows.append(dict(u=u,T=T,r_release=a.y[0,-1],d_release=a.y[1,-1],r_final=b.y[0,-1],d_final=b.y[1,-1],success=a.success and b.success))
d=pd.DataFrame(rows);d.to_csv(Path(__file__).with_name('release.csv'),index=False);print(d.pivot(index='u',columns='T',values='r_final').round(4));print(d.success.all())
