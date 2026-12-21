# Project state — 2026-12-21

Independent Chisa research project; default branch: main.

## Local pilot v0.1 (executed and re-audited)
- E01: 100 synthetic 20-node two-block networks, 3 multiplicative Gaussian edge-cost noise levels, 4 strategies, 1,200 evaluations.
- Audit: targeted strategy has oracle knowledge of planted cross-block edges; this is not a fair blind comparison. Budget is based on true boundary cost while algorithms spend noisy observed costs. At 10% noise, observed true-cost overrun rates were 36% (edge betweenness), 39% (random), and 49% (weakest); at 30%, 63%, 58%, and 100%, respectively. Targeted isolation success fell from 100% at 0% noise to 55% at 10% and 30%.
- Full audit: docs/e01-pilot-v0.1-audit.md.
- E03: saturated-damage model, 16 parameter combinations, numerical equilibrium scan and local Jacobian eigenvalues. No time integration or hysteresis experiment yet; tangent roots may be missed. Parameters are uncalibrated.
- Original local pilot CSV and scripts remain in the working artifact; they have not yet been uploaded to GitHub.

## Next steps
1. Build E01 v0.2 with identical observable inputs, a common observable budget, weighted minimum-cut baseline, paired seeds, topology noise, and collateral-fragmentation metrics.
2. Extend E03 with continuation, time integration, basin analysis, and bifurcation checks.
3. Complete official canon/source audit and scientific bibliography verification.
4. Publish reproducible source and result artifacts; preserve all prior pilot outputs.
5. Draft manuscript and PDF only after evidence and model validation.

No paid API calls or human-subject experiments. This project is independent of GPT-DragonGirl-Research.
