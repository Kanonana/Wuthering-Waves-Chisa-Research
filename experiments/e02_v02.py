"""E02 v0.2: multi-domain, multi-constraint equal-value partition benchmark.

Synthetic benchmark only. Compares equal-value strips, weighted Euclidean
power cells, and connected greedy region growth. Uses paired scenario seeds.
"""
from pathlib import Path
import csv, heapq, time
import numpy as np
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from shapely import contains_xy

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)
GRID = 48
SEEDS = 20
FAMILIES = ("star", "L_shape", "dumbbell")
K_VALUES = (2, 4)
CONTRASTS = (0.5, 2.0)
METHODS = ("equal_value_strips", "weighted_power", "connected_growth")


def make_domain(family, seed):
    rng = np.random.default_rng(seed)
    if family == "star":
        n = 28
        angles = np.linspace(0, 2*np.pi, n, endpoint=False)
        radii = rng.uniform(.72, 1.0, n)
        return Polygon([(0.5 + .43*radii[i]*np.cos(a),
                         0.5 + .43*radii[i]*np.sin(a))
                        for i, a in enumerate(angles)]).buffer(0)
    if family == "L_shape":
        return Polygon([(.08,.08),(.92,.08),(.92,.36),
                        (.38,.36),(.38,.92),(.08,.92)])
    if family == "dumbbell":
        return unary_union([box(.08,.18,.40,.82),
                            box(.60,.18,.92,.82),
                            box(.36,.43,.64,.57)]).buffer(0)
    raise ValueError(f"Unknown family: {family}")


def make_samples(polygon, seed, contrast):
    xs = (np.arange(GRID) + .5) / GRID
    ys = (np.arange(GRID) + .5) / GRID
    xx, yy = np.meshgrid(xs, ys)
    points = np.column_stack([xx.ravel(), yy.ravel()])
    points = points[contains_xy(polygon, points[:,0], points[:,1])]
    rng = np.random.default_rng(seed + 30000)
    centers = points[rng.choice(len(points), size=4, replace=False)]
    density = np.full(len(points), .3)
    amps = np.array([.6, 1.0, .8, 1.2]) * contrast
    sigmas = np.array([.14, .18, .12, .16])
    for center, amp, sigma in zip(centers, amps, sigmas):
        density += amp * np.exp(-((points-center)**2).sum(axis=1)/(2*sigma*sigma))
    return points, density


def labels_strips(points, density, k):
    order = np.argsort(points[:,0], kind="stable")
    cumulative = np.cumsum(density[order])
    cuts = np.searchsorted(cumulative, np.arange(1,k)*cumulative[-1]/k)
    labels = np.zeros(len(points), dtype=int)
    start = 0
    for j, end in enumerate(list(cuts) + [len(points)]):
        labels[order[start:end]] = j
        start = end
    return labels


def init_sites(points, k, seed):
    rng = np.random.default_rng(seed + 90000)
    chosen = [int(rng.integers(len(points)))]
    distances = ((points-points[chosen[0]])**2).sum(axis=1)
    for _ in range(1,k):
        idx = int(np.argmax(distances))
        chosen.append(idx)
        distances = np.minimum(distances, ((points-points[idx])**2).sum(axis=1))
    return points[chosen].copy()


def labels_power(points, density, k, seed):
    sites = init_sites(points, k, seed)
    for _ in range(12):
        d2 = ((points[:,None,:]-sites[None,:,:])**2).sum(axis=2)
        labels = np.argmin(d2, axis=1)
        for j in range(k):
            mask = labels == j
            if mask.any():
                sites[j] = np.average(points[mask], axis=0, weights=density[mask])
    d2 = ((points[:,None,:]-sites[None,:,:])**2).sum(axis=2)
    target = density.sum()/k
    bias = np.zeros(k)
    for temperature in (.01,.005,.002,.001):
        for _ in range(160):
            logits = -(d2-bias[None,:])/temperature
            logits -= logits.max(axis=1, keepdims=True)
            probabilities = np.exp(logits)
            probabilities /= probabilities.sum(axis=1, keepdims=True)
            masses = (density[:,None]*probabilities).sum(axis=0)
            bias += .45*temperature*(target-masses)/target
            bias -= bias.mean()
    labels = np.argmin(d2-bias[None,:], axis=1)
    for j in range(k):
        if not np.any(labels == j):
            masses = np.bincount(labels, weights=density, minlength=k)
            donor = int(np.argmax(masses))
            candidates = np.where(labels == donor)[0]
            labels[candidates[np.argmax(d2[candidates,donor])]] = j
    return labels


def adjacency_from_points(points):
    ij = np.rint(points*GRID-.5).astype(int)
    lookup = {tuple(q):i for i,q in enumerate(ij)}
    adjacency = [[] for _ in range(len(points))]
    for i,(x,y) in enumerate(ij):
        for q in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            j = lookup.get(q)
            if j is not None:
                adjacency[i].append(j)
    return adjacency


def labels_connected_growth(points, density, k, seed):
    adjacency = adjacency_from_points(points)
    sites = init_sites(points, k, seed)
    seed_indices = [int(np.argmin(((points-s)**2).sum(axis=1))) for s in sites]
    used = set()
    for j in range(k):
        if seed_indices[j] in used:
            candidates = np.array([i for i in range(len(points)) if i not in used])
            seed_indices[j] = int(candidates[np.argmin(
                ((points[candidates]-sites[j])**2).sum(axis=1))])
        used.add(seed_indices[j])
    labels = np.full(len(points), -1, dtype=int)
    masses = np.zeros(k)
    heap = []
    for j, idx in enumerate(seed_indices):
        labels[idx] = j
        masses[j] += density[idx]
    for j, idx in enumerate(seed_indices):
        for neighbor in adjacency[idx]:
            if labels[neighbor] < 0:
                heapq.heappush(heap, (masses[j], j, neighbor))
    while np.any(labels < 0):
        if not heap:
            idx = int(np.where(labels < 0)[0][0])
            j = int(np.argmin(masses))
            labels[idx] = j
            masses[j] += density[idx]
            for neighbor in adjacency[idx]:
                if labels[neighbor] < 0:
                    heapq.heappush(heap, (masses[j], j, neighbor))
            continue
        _, j, idx = heapq.heappop(heap)
        if labels[idx] >= 0:
            continue
        labels[idx] = j
        masses[j] += density[idx]
        for neighbor in adjacency[idx]:
            if labels[neighbor] < 0:
                heapq.heappush(heap, (masses[j], j, neighbor))
    return labels


def metrics(points, density, labels, k):
    masses = np.array([density[labels==j].sum() for j in range(k)])
    counts = np.array([(labels==j).sum() for j in range(k)])
    adjacency = adjacency_from_points(points)
    components = []
    for j in range(k):
        remaining = set(np.where(labels==j)[0].tolist())
        count = 0
        while remaining:
            count += 1
            stack = [remaining.pop()]
            while stack:
                u = stack.pop()
                for v in adjacency[u]:
                    if v in remaining and labels[v] == j:
                        remaining.remove(v)
                        stack.append(v)
        components.append(count)
    boundary = sum(1 for i, neighbors in enumerate(adjacency)
                   for j in neighbors if j > i and labels[i] != labels[j])
    mean_mass = masses.mean()
    return {
        "value_cv": float(masses.std()/mean_mass),
        "max_value_dev_pct": float(np.max(np.abs(masses-mean_mass))/mean_mass*100),
        "area_cv": float(counts.std()/counts.mean()),
        "total_components": int(sum(components)),
        "max_components": int(max(components)),
        "boundary_edges": int(boundary),
    }


def main():
    rows = []
    for family in FAMILIES:
        for k in K_VALUES:
            for contrast in CONTRASTS:
                for seed in range(SEEDS):
                    polygon = make_domain(family, seed)
                    points, density = make_samples(polygon, seed, contrast)
                    methods = {
                        "equal_value_strips": lambda: labels_strips(points,density,k),
                        "weighted_power": lambda: labels_power(points,density,k,seed),
                        "connected_growth": lambda: labels_connected_growth(points,density,k,seed),
                    }
                    for method, algorithm in methods.items():
                        start = time.perf_counter()
                        labels = algorithm()
                        runtime = time.perf_counter()-start
                        rows.append({
                            "family":family, "k":k, "contrast":contrast, "seed":seed,
                            "method":method, "n_points":len(points),
                            "density_cv":float(density.std()/density.mean()),
                            "runtime_s":runtime, **metrics(points,density,labels,k)
                        })
    with (OUT/"e02_v0.2.csv").open("w",newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"Completed {len(rows)} evaluations across paired scenarios.")


if __name__ == "__main__":
    main()
