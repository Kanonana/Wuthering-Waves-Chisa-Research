# ChisaLab v0.2 — exploratory computational report

Date: 2026-12-21. All parameters are synthetic and dimensionless.

## E01: fair-information structural decoupling benchmark

Design: 3 graph families (two-block SBM, modular Watts–Strogatz, modular Erdős–Rényi), 50 paired seeds per family, 3 multiplicative Gaussian edge-cost noise levels (0%, 10%, 30%), 4 strategies. Total = 1,800 evaluations. All strategies receive the same graph, noisy edge costs, terminals (0,12), and budget defined as 12% of the sum of observable edge costs. The planted partition is withheld from strategies and used only for evaluation. Each strategy stops immediately when the terminals disconnect.

Strategies: random ordering; lowest observed cost first; edge-betweenness descending; weighted minimum cut between the shared terminals.

### Pooled descriptive outcomes (averaged across graph families)

| Noise | Method | Isolation rate | True-cost budget overrun rate |
|---:|---|---:|---:|
| 0% | Random | 0.7% | 0.0% |
| 0% | Lowest observed cost | 2.7% | 0.0% |
| 0% | Edge betweenness | 39.3% | 0.0% |
| 0% | Weighted min-cut | 99.3% | 0.0% |
| 10% | Random | 0.7% | 38.0% |
| 10% | Lowest observed cost | 4.7% | 34.0% |
| 10% | Edge betweenness | 38.0% | 22.0% |
| 10% | Weighted min-cut | 99.3% | 0.7% |
| 30% | Random | 0.7% | 64.0% |
| 30% | Lowest observed cost | 4.0% | 97.3% |
| 30% | Edge betweenness | 36.0% | 38.7% |
| 30% | Weighted min-cut | 98.7% | 1.3% |

The min-cut method is highly effective at disconnecting the specified terminals under this benchmark. However, it can fragment protected modules: its mean protected-internal-edge removals and collateral-component counts are nonzero. Thus isolation success alone is insufficient; the multi-objective trade-off remains open. Noise also causes actual true expenditure to exceed the observable budget for heuristic methods. These findings do not demonstrate CUOP superiority; this v0.2 benchmark tests classical baselines under shared information and budget definitions.

Limitations: only 24-node synthetic graphs; fixed terminal pair; only edge-cost noise (no topology observation error); 50 seeds per cell; descriptive rates without confidence intervals or inferential tests; graph families and parameters are not calibrated to game lore.

## E03: time-domain basin and quasi-static sweep diagnostic

Model:
dr/dt = u - 0.5 r - 0.3 r^3 + 5 d r
dd/dt = max(r-1,0)^2 (1-d) - d

At u=0.5, algebraic root finding returns r approximately 0.748446, 1.421581, and 3.659333. A 78-initial-condition integration experiment (26 initial r values × 3 initial d values; t=0..300) converges to two endpoint clusters: 12 trajectories near r=0.75 and 66 near r=3.66. This is numerical evidence of coexisting attractors for this specific synthetic parameterization. It is not evidence about Chisa's actual physiology.

Upward/downward finite-rate sweeps were also run (96 drive values each, 80 time units per step). The downward sweep remains on a high-load branch down to the lowest tested drive. This is a path-dependence diagnostic, not a rigorous hysteresis loop or bifurcation proof: finite sweep rate, integration duration, and initial branch selection affect the result.

## Reproducibility
- `experiments/e01_v02.py` writes full per-evaluation data and summary CSVs.
- `experiments/e03_v02.py` writes basin and sweep CSVs.
- Install: Python 3, NumPy, NetworkX, SciPy.
- Run each script from any working directory; output paths are resolved relative to the script.

## Interpretation discipline
All outputs are synthetic simulations with dimensionless, uncalibrated parameters. They must not be described as measurements, tests, or confirmed mechanisms of the game character.
