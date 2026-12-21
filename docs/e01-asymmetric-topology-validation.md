# E01 asymmetric topology observation validation

**Status:** synthetic computational stress test; not calibrated to Chisa, game lore or physical systems.

## Design
- Three planted two-community graph families (SBM, modular Watts–Strogatz, modular Erdős–Rényi), 30 seeds each.
- False-negative edge-observation probability p_FN ∈ {0,.05,.15,.30}; false-positive probability p_FP ∈ {0,.05,.15,.30}, independently varied in a full factorial design.
- Four methods: random, lowest observed cost, edge betweenness, weighted minimum cut. Shared budget is 12% of observed total edge cost.
- Each method acts until its observed graph reports target disconnection or budget exhaustion; outcome is checked on the latent true graph.
- Total: 3 × 30 × 4 × 4 × 4 = 5,760 evaluations.

## Weighted-mincut true isolation matrix
Rows are p_FN; columns are p_FP. Cells show true isolation rate.

| p_FN \ p_FP | 0 | .05 | .15 | .30 |
|---:|---:|---:|---:|---:|
| 0 | 1.000 | 1.000 | 1.000 | 1.000 |
| .05 | .689 | .722 | .711 | .811 |
| .15 | .389 | .467 | .333 | .356 |
| .30 | .156 | .100 | .122 | .189 |

## Pooled method results

| Method | True isolation rate | Observed isolation after intervention | Protected internal edges removed | False-positive actions |
|---|---:|---:|---:|---:|
| Weighted minimum cut | 0.565 | 0.997 | 3.24 | 1.86 |
| Edge betweenness | 0.089 | 0.122 | 3.18 | 4.35 |
| Lowest observed cost | 0.036 | 0.023 | 11.56 | 6.25 |
| Random | 0.006 | 0.010 | 6.27 | 3.26 |

## Interpretation and limitation
The discrepancy between observed and true isolation remains large under asymmetric errors. Weighted minimum cut reports observed disconnection in nearly all cases (0.9965), while true isolation is 0.5653. False-negative observations leave hidden true edges that preserve paths; false-positive edges can consume intervention budget.

The matrix is not monotone in p_FP because the budget is defined as a fraction of total observed edge cost: false-positive edges can increase nominal budget as well as consume it. Thus p_FP contrasts are confounded and must not be interpreted as a clean dose-response. A follow-up should hold budget fixed relative to true-edge costs or normalize it independently of observed graph density.

The main robust conclusion is that observed disconnection is not equivalent to true disconnection when edge detection has false negatives. This remains a stylized planted graph benchmark, not a general ranking of algorithms.

Reproduce with `python experiments/e01_asymmetric_topology.py`; the full raw CSV is in the downloadable local validation archive; summary tables are committed under `results/`.
