import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root
import csv
from pathlib import Path

def map4(z,tol):
 def f(t,v):
  x,y=v[:2]; J=np.array([[0,2], [2*(-2.4*x*y-1),2*1.2*(1-x*x)]])
  return np.r_[2*y,2*(1.2*(1-x*x)*y-x+np.cos(t)),(J@v[2:].reshape(2,2)).ravel()]
 s=solve_ivp(f,[0,8*np.pi],np.r_[z,np.eye(2).ravel()],method='DOP853',rtol=tol,atol=tol/100)
 assert s.success
 return s.y[:2,-1],s.y[2:,-1].reshape(2,2)
ics=[(-3,-2),(-2,0),(-1,1),(0,0),(1,-1),(2,0),(3,2)]
def f(t,v):
 x,y=v.reshape(-1,2).T
 return np.column_stack([2*y,2*(1.2*(1-x*x)*y-x+np.cos(t))]).ravel()
s=solve_ivp(f,[0,400*2*np.pi],np.array(ics,dtype=float).ravel(),method='DOP853',rtol=1e-9,atol=1e-11)
assert s.success
rows=[]
for i,z in enumerate(s.y[:,-1].reshape(-1,2)):
 for tol in [1e-9,1e-11]:
  sol=root(lambda v:map4(v,tol)[0]-v,z,tol=1e-10)
  p,J=map4(sol.x,tol); res=np.linalg.norm(p-sol.x); assert res<1e-8
  ev=np.linalg.eigvals(J)
  rows.append([i,*ics[i],tol,*sol.x,res,*np.abs(ev),max(abs(ev))])
with Path(__file__).with_name('stability.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['id','initial_x','initial_y','rtol','x','y','residual','abs_eig1','abs_eig2','rho']);w.writerows(rows)
def orbit(z):
 def rhs(t,v):
  x,y=v; return [2*y,2*(1.2*(1-x*x)*y-x+np.cos(t))]
 s=solve_ivp(rhs,[0,8*np.pi],z,t_eval=np.arange(5)*2*np.pi,method='DOP853',rtol=1e-11,atol=1e-13)
 assert s.success
 return s.y.T
for i in [0,1]:
 o=orbit(np.array(rows[2*i+1][4:6])); print('orbit',i,o,'lower period residuals',np.linalg.norm(o[1:4]-o[0],axis=1))
