"""E01 v0.2 fair-information benchmark. See docs/chisalab-v0.2-report.md."""
import csv
from pathlib import Path
import networkx as nx
import numpy as np

ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/"results"; OUT.mkdir(exist_ok=True)
N,SEEDS=24,50
NOISES=(0.0,0.1,0.3); FAMILIES=("sbm","modular_ws","modular_er")
METHODS=("random","lowest_observed_cost","edge_betweenness","weighted_mincut")
BUDGET_FRACTION=0.12

def make_graph(family,seed):
    rng=np.random.default_rng(seed)
    if family=="sbm":
        g=nx.stochastic_block_model([12,12],[[.42,.08],[.08,.42]],seed=seed)
    elif family=="modular_ws":
        g=nx.disjoint_union(nx.watts_strogatz_graph(12,4,.25,seed=seed),
                            nx.watts_strogatz_graph(12,4,.25,seed=seed+10000))
        for i in range(12):
            if rng.random()<.30:g.add_edge(i,12+int(rng.integers(0,12)))
    else:
        g=nx.Graph();g.add_nodes_from(range(N))
        for base in (0,12):
            for i in range(base,base+12):
                for j in range(i+1,base+12):
                    if rng.random()<.25:g.add_edge(i,j)
        for i in range(12):
            for j in range(12,24):
                if rng.random()<.08:g.add_edge(i,j)
    for base in (0,12):
        for i in range(base,base+11):g.add_edge(i,i+1)
    if not any((u<12)!=(v<12) for u,v in g.edges):g.add_edge(5,17)
    return g

def order_edges(g,costs,method,seed):
    es=list(g.edges())
    if method=="random":return [es[i] for i in np.random.default_rng(seed).permutation(len(es))]
    if method=="lowest_observed_cost":return sorted(es,key=costs.get)
    if method=="edge_betweenness":
        c=nx.edge_betweenness_centrality(g);return sorted(es,key=c.get,reverse=True)
    _,parts=nx.minimum_cut(g,0,12,capacity="observed_cost");left,_=parts
    cut=[e for e in es if (e[0] in left)!=(e[1] in left)];cs=set(cut)
    return sorted(cut,key=costs.get)+sorted([e for e in es if e not in cs],key=costs.get)

def evaluate(g,true_cost,obs_cost,method,seed,budget):
    h=g.copy();nx.set_edge_attributes(h,obs_cost,"observed_cost")
    spent=0.;removed=[]
    for e in order_edges(h,obs_cost,method,seed):
        if not nx.has_path(h,0,12):break
        if spent+obs_cost[e]<=budget+1e-12:
            h.remove_edge(*e);spent+=obs_cost[e];removed.append(e)
    cross=sum((u<12)!=(v<12) for u,v in removed)
    collateral=sum(max(0,nx.number_connected_components(h.subgraph(nodes))-1)
                   for nodes in (range(12),range(12,24)))
    true_spend=sum(true_cost[e] for e in removed)
    return dict(isolated=int(not nx.has_path(h,0,12)),removed_edges=len(removed),
        planted_cross_edges_removed=cross,protected_internal_edges_removed=len(removed)-cross,
        collateral_components=collateral,observed_spend=spent,true_spend=true_spend,
        observable_budget=budget,true_budget_overrun=int(true_spend>budget+1e-9))

def main():
    rows=[]
    for family in FAMILIES:
      for seed in range(SEEDS):
        g=make_graph(family,seed);edges=list(g.edges())
        rng=np.random.default_rng(100000*(FAMILIES.index(family)+1)+seed)
        tc={e:float(rng.uniform(1,5)) for e in edges}
        for noise in NOISES:
          nrng=np.random.default_rng(900000+10000*seed+int(noise*1000)+FAMILIES.index(family))
          oc={e:max(.05,tc[e]*(1+nrng.normal(0,noise))) for e in edges}
          budget=BUDGET_FRACTION*sum(oc.values())
          for method in METHODS:
            rows.append(dict(family=family,seed=seed,noise=noise,method=method,nodes=N,edges=len(edges),
                             **evaluate(g,tc,oc,method,seed,budget)))
    with (OUT/"e01_v0.2.csv").open("w",newline="") as f:
      w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    summary=[]
    for family in FAMILIES:
      for noise in NOISES:
       for method in METHODS:
        z=[r for r in rows if r["family"]==family and r["noise"]==noise and r["method"]==method]
        summary.append(dict(family=family,noise=noise,method=method,
          isolation_rate=np.mean([r["isolated"] for r in z]),
          mean_protected_internal_edges_removed=np.mean([r["protected_internal_edges_removed"] for r in z]),
          mean_collateral_components=np.mean([r["collateral_components"] for r in z]),
          true_budget_overrun_rate=np.mean([r["true_budget_overrun"] for r in z]),
          mean_true_spend=np.mean([r["true_spend"] for r in z])))
    with (OUT/"e01_v0.2_summary.csv").open("w",newline="") as f:
      w=csv.DictWriter(f,fieldnames=summary[0]);w.writeheader();w.writerows(summary)
    print("evaluations",len(rows))
if __name__=="__main__":main()
