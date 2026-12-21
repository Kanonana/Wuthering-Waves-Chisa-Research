"""E02 v0.1: equal-value partition benchmark on synthetic irregular domains.

Methods: equal-area vertical strips, equal-value vertical strips, and a
discrete weighted power-diagram partition with additive site weights.
All geometry and value fields are synthetic; this is not a physical test.
"""
from pathlib import Path
import csv, time
import numpy as np
from shapely.geometry import Polygon
from shapely import contains_xy

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"results"
OUT.mkdir(exist_ok=True)
GRID, K, SEEDS = 72, 4, 40

def make_domain(seed):
    rng=np.random.default_rng(seed)
    n=24
    angles=np.linspace(0,2*np.pi,n,endpoint=False)
    radii=rng.uniform(.72,1.0,n)
    polygon=Polygon([(1+.82*radii[i]*np.cos(a),
                      1+.78*radii[i]*np.sin(a))
                     for i,a in enumerate(angles)])
    if not polygon.is_valid:
        polygon=polygon.buffer(0)
    return polygon

def make_samples(polygon, seed):
    rng=np.random.default_rng(seed+10000)
    xs=np.linspace(0,2,GRID)
    ys=np.linspace(0,2,GRID)
    xx,yy=np.meshgrid(xs,ys)
    points=np.column_stack([xx.ravel(),yy.ravel()])
    inside=contains_xy(polygon,points[:,0],points[:,1])
    points=points[inside]
    centers=np.array([[.55,.65],[1.45,.55],[.85,1.45],[1.5,1.45]])+rng.normal(0,.10,(4,2))
    density=np.full(len(points),.18)
    for center,amp,sigma in zip(centers,[1.4,1.0,1.7,1.2],[.28,.35,.30,.25]):
        density += amp*np.exp(-np.sum((points-center)**2,axis=1)/(2*sigma**2))
    return points,density

def strip_partition(points,density,k,mode):
    order=np.argsort(points[:,0])
    weights=np.ones(len(points)) if mode=="area" else density
    cumulative=np.cumsum(weights[order])
    cuts=np.searchsorted(cumulative,np.arange(1,k)*cumulative[-1]/k)
    labels=np.zeros(len(points),dtype=int)
    start=0
    for j,end in enumerate(list(cuts)+[len(points)]):
        labels[order[start:end]]=j
        start=end
    return labels

def power_partition(points,density,k,seed):
    rng=np.random.default_rng(seed+20000)
    sites=points[rng.choice(len(points),k,replace=False)].copy()
    for _ in range(18):
        distances=((points[:,None,:]-sites[None,:,:])**2).sum(axis=2)
        labels=np.argmin(distances,axis=1)
        for j in range(k):
            mask=labels==j
            if mask.any():
                sites[j]=np.average(points[mask],axis=0,weights=density[mask])
    distances=((points[:,None,:]-sites[None,:,:])**2).sum(axis=2)
    target=density.sum()/k
    bias=np.zeros(k)
    # Annealed soft assignment adjusts additive power weights toward equal mass.
    for temperature in (.08,.04,.02,.01):
        for _ in range(350):
            logits=-(distances-bias[None,:])/temperature
            logits-=logits.max(axis=1,keepdims=True)
            probabilities=np.exp(logits)
            probabilities/=probabilities.sum(axis=1,keepdims=True)
            masses=(density[:,None]*probabilities).sum(axis=0)
            bias += temperature*.22*(target-masses)/max(target,1e-12)
            bias-=bias.mean()
    labels=np.argmin(distances-bias[None,:],axis=1)
    for j in range(k):
        if not np.any(labels==j):
            masses=np.bincount(labels,weights=density,minlength=k)
            donor=int(np.argmax(masses))
            candidates=np.where(labels==donor)[0]
            labels[candidates[np.argmax(distances[candidates,donor])]]=j
    return labels

def metrics(points,density,labels,k):
    total=density.sum()
    masses=np.array([density[labels==j].sum() for j in range(k)])
    counts=np.array([(labels==j).sum() for j in range(k)])
    grid_indices=np.rint(points*(GRID-1)/2).astype(int)
    gridmap={tuple(q):i for i,q in enumerate(grid_indices)}
    components=[]
    for j in range(k):
        remaining=set(np.where(labels==j)[0].tolist())
        count=0
        while remaining:
            count+=1
            stack=[remaining.pop()]
            while stack:
                a=stack.pop()
                q=grid_indices[a]
                for neighbor in ((q[0]+1,q[1]),(q[0]-1,q[1]),
                                 (q[0],q[1]+1),(q[0],q[1]-1)):
                    b=gridmap.get(neighbor)
                    if b is not None and b in remaining and labels[b]==j:
                        remaining.remove(b)
                        stack.append(b)
        components.append(count)
    interface=0
    for i,q in enumerate(grid_indices):
        for neighbor in ((q[0]+1,q[1]),(q[0],q[1]+1)):
            b=gridmap.get(neighbor)
            if b is not None and labels[b]!=labels[i]:
                interface+=1
    return {
        "value_imbalance_cv":float(masses.std()/masses.mean()),
        "max_value_deviation_pct":float(np.max(np.abs(masses-total/k))/(total/k)*100),
        "area_imbalance_cv":float(counts.std()/counts.mean()),
        "max_components":int(max(components)),
        "total_components":int(sum(components)),
        "interface_grid_edges":int(interface),
    }

def main():
    rows=[]
    for seed in range(SEEDS):
        polygon=make_domain(seed)
        points,density=make_samples(polygon,seed)
        methods={
            "equal_area_strips":lambda:strip_partition(points,density,K,"area"),
            "equal_value_strips":lambda:strip_partition(points,density,K,"value"),
            "power_diagram":lambda:power_partition(points,density,K,seed),
        }
        for method,algorithm in methods.items():
            start=time.perf_counter()
            labels=algorithm()
            elapsed=time.perf_counter()-start
            rows.append(dict(seed=seed,method=method,n_samples=len(points),k=K,
                density_cv=float(density.std()/density.mean()),
                runtime_seconds=elapsed,**metrics(points,density,labels,K)))
    with (OUT/"e02_v0.1.csv").open("w",newline="") as handle:
        writer=csv.DictWriter(handle,fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    summary=[]
    rng=np.random.default_rng(20261221)
    for method in sorted({row["method"] for row in rows}):
        group=[row for row in rows if row["method"]==method]
        item={"method":method,"n":len(group)}
        metrics_to_report=("value_imbalance_cv","max_value_deviation_pct",
          "area_imbalance_cv","total_components","interface_grid_edges","runtime_seconds")
        for metric in metrics_to_report:
            values=np.array([row[metric] for row in group],dtype=float)
            item["mean_"+metric]=float(values.mean())
            if metric=="value_imbalance_cv":
                item["sd_"+metric]=float(values.std(ddof=1))
            bootstrap=np.array([rng.choice(values,size=len(values),replace=True).mean()
                                for _ in range(3000)])
            item[metric+"_ci95_low"]=float(np.quantile(bootstrap,.025))
            item[metric+"_ci95_high"]=float(np.quantile(bootstrap,.975))
        summary.append(item)
    with (OUT/"e02_v0.1_summary.csv").open("w",newline="") as handle:
        writer=csv.DictWriter(handle,fieldnames=summary[0].keys())
        writer.writeheader()
        writer.writerows(summary)
    print("Evaluations:",len(rows))
    for item in summary:
        print(item)

if __name__=="__main__":
    main()
