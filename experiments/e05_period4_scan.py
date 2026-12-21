"""E05 v0.2: parameter scan and coexisting period-4 Poincare attractors.

Dimensionless forced Van der Pol toy model; not calibrated to Chisa.
Run: python experiments/e05_period4_scan.py
"""
from pathlib import Path
import csv
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)
MU = 1.2


def step(z, amplitude, omega, n_steps=200):
    z = np.asarray(z, dtype=float).copy()
    h = 2*np.pi/(omega*n_steps)

    def rhs(theta, state):
        x, y = state
        return np.array([y/omega,
            (MU*(1-x*x)*y-x+amplitude*np.cos(theta))/omega])

    theta = 0.0
    for _ in range(n_steps):
        k1 = rhs(theta, z)
        k2 = rhs(theta+h/2, z+h*k1/2)
        k3 = rhs(theta+h/2, z+h*k2/2)
        k4 = rhs(theta+h, z+h*k3)
        z += h*(k1+2*k2+2*k3+k4)/6
        theta += h
    return z


def scan_grid(amplitudes, omegas, n_steps=100, transient=300, keep=32):
    params = np.array([(a,w) for a in amplitudes for w in omegas])
    A, W = params[:,0], params[:,1]
    z = np.tile([2.0,0.0], (len(params),1))
    h = 2*np.pi/n_steps

    def rhs(theta, Z):
        x, y = Z[:,0], Z[:,1]
        return np.column_stack([y/W,
            (MU*(1-x*x)*y-x+A*np.cos(theta))/W])

    def batch_step(Z):
        theta = 0.0
        for _ in range(n_steps):
            k1=rhs(theta,Z); k2=rhs(theta+h/2,Z+h*k1/2)
            k3=rhs(theta+h/2,Z+h*k2/2); k4=rhs(theta+h,Z+h*k3)
            Z=Z+h*(k1+2*k2+2*k3+k4)/6
            theta += h
        return Z

    for _ in range(transient):
        z=batch_step(z)
    seq=[]
    for _ in range(keep):
        z=batch_step(z); seq.append(z.copy())
    seq=np.stack(seq,axis=1)
    rows=[]
    for j,(a,w) in enumerate(params):
        errors=[float(np.mean(np.linalg.norm(
            seq[j,-16:]-seq[j,-16-p:-p],axis=1))) for p in range(1,9)]
        period=next((p+1 for p,e in enumerate(errors) if e < 1e-3),0)
        recurrence=errors[period-1] if period else min(errors)
        rows.append({"amplitude":a,"omega":w,
                     "detected_period":period,
                     "recurrence_error":recurrence,
                     "minimum_recurrence_error":min(errors),
                     "classification":"period-"+str(period) if period else "unresolved"})
    return rows


def period4_orbit(z0, amplitude=1.0, omega=0.5, n_steps=200, transient=600):
    z=np.asarray(z0,dtype=float)
    for _ in range(transient):
        z=step(z,amplitude,omega,n_steps)
    points=[z.copy()]
    for _ in range(3):
        z=step(z,amplitude,omega,n_steps); points.append(z.copy())
    residual=float(np.linalg.norm(step(z,amplitude,omega,n_steps)-points[0]))
    return np.asarray(points), residual


def main():
    scan=scan_grid([0.1,0.2,0.3,0.4,0.6,0.8,1.0],
                   [0.5,0.7,0.9,1.1,1.3,1.5,1.8])
    with (OUT/"e05_v02_parameter_scan.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=scan[0].keys());w.writeheader();w.writerows(scan)

    initial_conditions=[(-3,-2),(-2,0),(-1,1),(0,0),(1,-1),(2,0),(3,2)]
    attractors=[]
    for idx,ic in enumerate(initial_conditions):
        points,residual=period4_orbit(ic)
        eps=1e-5; eye=np.eye(2)
        def p4(z):
            for _ in range(4): z=step(z,1.0,0.5,200)
            return z
        J=np.column_stack([(p4(points[0]+eps*eye[j])-p4(points[0]-eps*eye[j]))/(2*eps) for j in range(2)])
        multipliers=np.linalg.eigvals(J)
        for phase,point in enumerate(points):
            attractors.append({"initial_condition_id":idx,
                "initial_x":ic[0],"initial_y":ic[1],"phase":phase,
                "x":point[0],"y":point[1],"period4_residual":residual,
                "floquet_radius":float(np.max(np.abs(multipliers)))})
    with (OUT/"e05_v02_period4_attractors.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=attractors[0].keys());w.writeheader();w.writerows(attractors)
    print("scan cases",len(scan),"period-4 cases",
          sum(x["detected_period"]==4 for x in scan))
    print("initial conditions",len(initial_conditions),
          "period-4 orbit records",len(attractors))


if __name__=="__main__":
    main()
