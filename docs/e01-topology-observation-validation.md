# E01 — Topology observation error validation

**Status:** synthetic computational experiment, not a measurement of Chisa or a real physical system.

## Design
- Three graph families: stochastic block model, modular Watts–Strogatz, modular Erdős–Rényi; 50 paired seeds each.
- Four symmetric topology error levels p = 0, 0.05, 0.15, 0.30. True edges are hidden with probability p; absent pairs are added as false-positive observed edges with probability p.
- Four strategies: random, lowest observed cost, edge betweenness, weighted minimum cut.
- Same observed graph, observed costs and budget (12% of total observed cost) are used by all methods within each scenario.
- Each method acts until its observed graph reports target disconnection or budget is exhausted; selected interventions are evaluated against the latent true graph.
- Total: 150 graph-seed cases × 4 noise levels × 4 methods = 2,400 evaluations.

## Weighted-minimum-cut results

| Topology error | True isolation | 95% percentile CI | Observed isolation after intervention | Protected internal edges removed | False-positive interventions |
|---:|---:|---:|---:|---:|---:|
| 0% | 100.0% | [100.0, 100.0] | 100.0% | 3.12 | 0.00 |
| 5% | 77.3% | [70.7, 84.0] | 100.0% | 3.73 | 0.64 |
| 15% | 38.0% | [30.0, 46.0] | 98.7% | 3.40 | 2.17 |
| 30% | 13.3% | [8.0, 19.3] | 100.0% | 2.88 | 4.59 |

## Paired comparisons against weighted minimum cut

Differences are alternative method minus weighted minimum cut; negative values indicate lower true isolation success. Bootstrap resampling uses matched graph-family/seed units within each noise level (20,000 replicates).

| Noise | Alternative | Mean difference | 95% paired CI |
|---:|---|---:|---:|
| 0% | Random | -0.987 | [-1.000, -0.967] |
| 0% | Lowest cost | -0.973 | [-0.993, -0.947] |
| 0% | Edge betweenness | -0.633 | [-0.713, -0.553] |
| 5% | Random | -0.773 | [-0.840, -0.707] |
| 5% | Lowest cost | -0.753 | [-0.820, -0.680] |
| 5% | Edge betweenness | -0.700 | [-0.773, -0.620] |
| 15% | Random | -0.380 | [-0.460, -0.307] |
| 15% | Lowest cost | -0.360 | [-0.440, -0.280] |
| 15% | Edge betweenness | -0.360 | [-0.433, -0.280] |
| 30% | Random | -0.120 | [-0.173, -0.067] |
| 30% | Lowest cost | -0.120 | [-0.180, -0.067] |
| 30% | Edge betweenness | -0.113 | [-0.167, -0.060] |

## Interpretation and limitations
Weighted minimum cut has the highest true target-isolation rate in this planted two-module benchmark, but success degrades sharply as topology error rises. At nonzero noise, the observed graph often reports disconnection while the latent true graph remains connected. Hidden edges create residual paths; false-positive observed edges consume budget without altering the true system.

Target isolation is not collateral-free: weighted mincut also removes protected internal edges. External validity is limited because all graph families share a planted two-community target, costs are synthetic, topology errors are symmetric and independent, and budget is a fixed fraction of observed cost. This does not establish universal superiority of minimum cut.

Reproduce with `python experiments/e01_topology_observation.py`; raw records and bootstrap tables are in `results/`.
