import networkx as nx
import numpy as np
import csv
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "results"
OUT.mkdir(parents=True, exist_ok=True)
rows = []

for seed in range(100):
    rng = np.random.default_rng(seed)
    graph = nx.stochastic_block_model(
        [10, 10], [[0.5, 0.12], [0.12, 0.5]], seed=seed
    )
    # Ensure each planted module is internally connected.
    for start in (0, 10):
        for i in range(start, start + 9):
            graph.add_edge(i, i + 1)

    edges = list(graph.edges())
    true_cost = {edge: float(rng.uniform(1, 5)) for edge in edges}
    cross_edges = [
        edge for edge in edges
        if (edge[0] < 10) != (edge[1] < 10)
    ]
    true_budget = sum(true_cost[edge] for edge in cross_edges)
    edge_betweenness = nx.edge_betweenness_centrality(graph)

    for noise in (0, 0.1, 0.3):
        observed_cost = {
            edge: max(0.01, true_cost[edge] * (1 + rng.normal(0, noise)))
            for edge in edges
        }
        orders = {
            "random": [edges[i] for i in rng.permutation(len(edges))],
            "weakest": sorted(edges, key=observed_cost.get),
            "centrality": sorted(
                edges, key=edge_betweenness.get, reverse=True
            ),
            # Privileged comparator: knows the planted cross-module edges.
            "targeted": sorted(cross_edges, key=observed_cost.get),
        }

        for method, order in orders.items():
            remaining = graph.copy()
            spent_observed = 0.0
            for edge in order:
                if spent_observed + observed_cost[edge] <= true_budget + 1e-9:
                    remaining.remove_edge(*edge)
                    spent_observed += observed_cost[edge]

            removed = set(edges) - set(remaining.edges())
            actual_cost = sum(true_cost[edge] for edge in removed)
            isolated = not any(
                nx.has_path(remaining, i, j)
                for i in range(10) for j in range(10, 20)
            )
            rows.append({
                "seed": seed,
                "noise": noise,
                "method": method,
                "isolated": int(isolated),
                "internal_removed": sum(edge not in cross_edges for edge in removed),
                "actual_cost": actual_cost,
                "budget": true_budget,
                "over_budget": int(actual_cost > true_budget + 1e-8),
            })

with (OUT / "e01.csv").open("w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)
