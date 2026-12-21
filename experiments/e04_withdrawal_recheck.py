import numpy as np
from scipy.integrate import solve_ivp
import csv
from pathlib import Path
rows=[]
for u in [0,.25,.5,.75,.9,1,2]:
 for T in [0,.5,1,1.5,2,4,8]:
  def rhs(c): return lambda t,y:[u-(.5+c)*y[0]-.3*y[0]**3+5*y[0]*y[1],max(0,y[0]-1)**2*(1-y[1])-y[1]]
  a=solve_ivp(rhs(5),(0,T),[4,.9],method='DOP853',rtol=1e-11,atol=1e-13)
  b=solve_ivp(rhs(0),(0,200),a.y[:,-1],method='DOP853',rtol=1e-11,atol=1e-13)
  assert a.success and b.success
  rows.append([u,T,*a.y[:,-1],*b.y[:,-1],int(b.y[0,-1]<1.2),np.linalg.norm(rhs(0)(200,b.y[:,-1]))])
p=Path(__file__).resolve().parents[1]/'results'/'e04_recheck.csv'
with p.open('w') as f:
 w=csv.writer(f);w.writerow(['u','T','r_release','d_release','r_final','d_final','low_endpoint','residual']);w.writerows(rows)
