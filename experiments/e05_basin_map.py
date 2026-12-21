"""E05 basin sampling for two coexisting period-4 responses."""
from pathlib import Path
import csv
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"results"; OUT.mkdir(exist_ok=True)
MU=1.2; A=1.0; OMEGA=0.5; STEPS=400; TRANSIENT=600


def step(z):
    z=np.asarray(z,dtype=float).copy()
    h=2*np.pi/(OMEGA*STEPS)
    def rhs(theta,state):
        x,y=state
        return np.array([y/OMEGA,
            (MU*(1-x*x)*y-x+A*np.cos(theta))/OMEGA])
    theta=0.0
    for _ in range(STEPS):
        k1=rhs(theta,z); k2=rhs(theta+h/2,z+h*k1/2)
        k3=rhs(theta+h/2,z+h*k2/2); k4=rhs(theta+h,z+h*k3)
        z+=h*(k1+2*k2+2*k3+k4)/6; theta+=h
    return z


def cycle(initial):
    z=np.asarray(initial,dtype=float)
    for _ in range(TRANSIENT): z=step(z)
    points=[z.copy()]
    for _ in range(3): z=step(z); points.append(z.copy())
    residual=float(np.linalg.norm(step(z)-points[0]))
    return np.asarray(points),residual


def main():
    cycle_a,res_a=cycle((-3,-2))
    cycle_b,res_b=cycle((-2,0))
    grid=np.linspace(-3,3,21)
    initial=np.array([(x,y) for x in grid for y in grid])
    z=initial.copy(); h=2*np.pi/(OMEGA*STEPS)
    def rhs(theta,Z):
        x,y=Z[:,0],Z[:,1]
        return np.column_stack([y/OMEGA,
            (MU*(1-x*x)*y-x+A*np.cos(theta))/OMEGA])
    for _ in range(TRANSIENT):
        theta=0.0
        for _ in range(STEPS):
            k1=rhs(theta,z);k2=rhs(theta+h/2,z+h*k1/2)
            k3=rhs(theta+h/2,z+h*k2/2);k4=rhs(theta+h,z+h*k3)
            z=z+h*(k1+2*k2+2*k3+k4)/6;theta+=h
    d_a=np.min(np.linalg.norm(z[:,None,:]-cycle_a[None,:,:],axis=2),axis=1)
    d_b=np.min(np.linalg.norm(z[:,None,:]-cycle_b[None,:,:],axis=2),axis=1)
    labels=np.where(d_a<d_b,1,2)
    with (OUT/"e05_v03_basin_grid.csv").open("w",newline="") as f:
        writer=csv.writer(f);writer.writerow(["x0","y0","x_final","y_final","attractor_id","distance_to_cycle"])
        for (x0,y0),final,lab,da,db in zip(initial,z,labels,d_a,d_b):
            writer.writerow([x0,y0,final[0],final[1],lab,da if lab==1 else db])
    print("initial conditions",len(initial),
          "cycle A",int(np.sum(labels==1)),"cycle B",int(np.sum(labels==2)),
          "cycle residuals",res_a,res_b)


if __name__=="__main__": main()
