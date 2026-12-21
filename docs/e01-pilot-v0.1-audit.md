# E01 Pilot v0.1 — Reproducibility and validity audit

Date: 2026-12-21

## Scope
The original pilot script was re-executed from the archived source. It evaluates 100 stochastic-block-model networks with 20 nodes, three multiplicative Gaussian observation-noise levels (0%, 10%, 30%), and four heuristics. This yields 1,200 strategy evaluations.

## Reproduced results

| Noise | Strategy | Isolation rate | Mean internal edges removed | Mean true cost | Mean budget | True-cost overrun rate |
|---:|---|---:|---:|---:|---:|---:|
| 0% | random | 0% | 10.08 | 35.567 | 36.026 | 0% |
| 0% | weakest | 0% | 17.16 | 34.836 | 36.026 | 0% |
| 0% | edge betweenness | 9% | 3.14 | 35.625 | 36.026 | 0% |
| 0% | targeted | 100% | 0.00 | 36.026 | 36.026 | 0% |
| 10% | random | 0% | 9.98 | 35.819 | 36.026 | 39% |
| 10% | weakest | 0% | 17.30 | 35.992 | 36.026 | 49% |
| 10% | edge betweenness | 4% | 3.27 | 35.723 | 36.026 | 36% |
| 10% | targeted | 55% | 0.00 | 33.973 | 36.026 | 0% |
| 30% | random | 0% | 10.20 | 36.608 | 36.026 | 58% |
| 30% | weakest | 0% | 18.90 | 45.899 | 36.026 | 100% |
| 30% | edge betweenness | 8% | 3.78 | 37.501 | 36.026 | 63% |
| 30% | targeted | 55% | 0.00 | 33.967 | 36.026 | 0% |

## Validity threats

1. **Oracle partition leakage:** targeted strategy is given the planted cross-community edge set. Other strategies are not given this information. This is an intentionally privileged upper-bound comparator, not a fair blind benchmark.
2. **Budget mismatch:** budget is computed using true costs of all planted boundary edges, while the algorithm spends noisy observed costs. Thus algorithms can exceed the true budget. The overrun rates above quantify this.
3. **Noise model limitation:** multiplicative Gaussian edge-cost noise is used; topology/edge-detection errors are not modeled.
4. **Limited graph family:** only a two-block 20-node stochastic block model with forced within-block chains is used.
5. **No inferential statistics:** rates are descriptive; no paired confidence intervals or preregistered hypothesis test were conducted.

## Interpretation
The data show that privileged boundary knowledge can isolate the planted modules without internal edge damage in this benchmark. Performance falls to 55% under 10% and 30% cost noise. This does not establish CUOP superiority over general graph algorithms.

## Required redesign for E01 v0.2
- Give every strategy the same terminals and observable graph; hide the planted partition.
- Define one common resource budget from observable quantities, not the true boundary cost.
- Include a weighted minimum-cut baseline and report its cost separately.
- Evaluate true isolation, collateral fragmentation, true cost, and budget overruns.
- Add topology-observation errors and more graph families.
- Use paired seeds and report uncertainty intervals.

## Reproduction
Run `python experiments/e01.py` from the project root with NetworkX, NumPy, and Pandas installed. The archived CSV is the original output and is not overwritten by this audit.
