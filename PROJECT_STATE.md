# Project state — 2026-12-21

Independent Chisa research project; default branch: main.

## E01 pilot v0.1 (executed and audited)
- 100 synthetic 20-node two-block networks, three multiplicative Gaussian edge-cost noise levels, four strategies, 1,200 evaluations.
- Validity issues: privileged oracle partition for targeted strategy; budget computed from true boundary costs while strategies spend noisy observed costs.
- Audit: docs/e01-pilot-v0.1-audit.md. Original v0.1 source archived at experiments/e01.py; E03 source at experiments/e03.py.

## ChisaLab v0.2 (executed)
- E01 v0.2: 3 synthetic graph families (SBM, modular Watts–Strogatz, modular Erdős–Rényi), 50 paired seeds per family, 3 cost-noise levels, 4 strategies; 1,800 evaluations.
- All strategies share graph, noisy edge costs, terminals (0,12), and observable budget (12% of total observed edge cost). Planted partition withheld from strategies and used only for evaluation.
- Weighted min-cut achieved 98.7–99.3% pooled terminal-isolation rate across noise levels, but also produced collateral fragmentation in protected modules. It is a classical baseline, not evidence of CUOP superiority.
- Pooled true-cost budget overrun for weighted min-cut: 0%, 0.7%, 1.3% at 0%, 10%, 30% noise. Heuristics had substantially higher overruns at high noise.
- E01 code: experiments/e01_v02.py. Summary data: results/e01_v0.2_summary.csv. Full 1,800-row output is retained in the local experiment bundle; not yet published to GitHub.
- E03 v0.2: 78 initial-condition integrations at u=0.5; 12 trajectories converged near r=0.748 and 66 near r=3.659. Three algebraic equilibria detected. Finite-rate up/down sweep performed; this is path-dependence evidence, not rigorous hysteresis/bifurcation proof.
- E03 code: experiments/e03_v02.py. Basin summary: results/e03_v0.2_basin_summary.csv. Full basin and sweep data remain in local experiment bundle.

## Key interpretation limits
All model parameters and graph data are synthetic, dimensionless, and uncalibrated to game lore. No result is a measurement of Chisa. E01 currently models edge-cost noise only, not topology-observation error. No confidence intervals or inferential tests have yet been reported. E03 finite-rate sweep depends on integration duration and branch initialization.

## Next steps
1. Add confidence intervals and paired-seed comparisons for E01; test sensitivity to budget fraction and terminal choice.
2. Add topology-observation errors and quantify the collateral-damage/target-isolation Pareto frontier.
3. Extend E03 with systematic continuation, longer-time convergence checks, and local bifurcation conditions.
4. Complete official canon/source audit and scientific bibliography verification.
5. Publish full raw outputs and a clean environment specification; then proceed to manuscript drafting.

No paid API calls or human-subject experiments. This project is independent of GPT-DragonGirl-Research; no files in that repository have been changed.
