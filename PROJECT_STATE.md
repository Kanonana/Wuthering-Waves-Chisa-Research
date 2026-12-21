# Project state — 2026-12-21

Independent Chisa research project; default branch: main. Previous GPT-DragonGirl-Research remains separate and unchanged.

## ChisaLab v0.1 and v0.2
- E01 v0.1: 100 synthetic 20-node two-block networks, three multiplicative Gaussian edge-cost noise levels, four strategies, 1,200 evaluations. Audit identified oracle partition leakage in the targeted method and a true/observed budget mismatch. See docs/e01-pilot-v0.1-audit.md.
- E01 v0.2: three synthetic graph families (SBM, modular Watts–Strogatz, modular Erdős–Rényi), 50 seeds/family, three cost-noise levels, four strategies; 1,800 evaluations. Shared graph, noisy edge costs, terminals (0,12), and observable budget (12% total observed edge cost). Weighted min-cut isolated terminals at 98.7–99.3% pooled rates, but caused protected-module fragmentation. No evidence of CUOP superiority. Code: experiments/e01_v02.py; summary: results/e01_v0.2_summary.csv.
- E03 v0.2: saturated-damage toy model; 78 initial-condition integrations at u=0.5 gave two endpoint clusters (12 near r=0.748; 66 near r=3.659). Three algebraic equilibria detected. Finite-rate sweeps are path-dependence diagnostics, not rigorous hysteresis or bifurcation proof. Parameters are synthetic and uncalibrated. Code: experiments/e03_v02.py; basin summary: results/e03_v0.2_basin_summary.csv.

## Official canon evidence audit v1.0
- docs/chisa-canon-evidence-register-v1.0.md.
- Primary sources reviewed: Kuro Games official Chisa profile announcement (2025-11-16); official Wuthering Waves Notion supplementary profile "About Chisa"; Kuro Games Head of Global Publishing Ken Zhu's Version 2.8 announcement hosted on PlayStation Blog (2025-11-14).
- Official material supports Chisa's thread-like weakness perception, practical fault identification, equal cake partitioning, geometric precision, tailor-family background, Honami safe-haven feat, structured note-taking and detective-fiction interests.
- Community-transcribed Forte Examination Report and later quest dialogue remain P3 pending direct in-client capture/version tagging. The "months versus twenty years" dialogue must not be treated as a precise clock-rate measurement.

## Research framework and bibliography v1.0
- docs/research-framework-v1.0.md: principal thesis direction is structural diagnosis + constrained intervention; companion study is equal-value geometric partition; safe-haven modelling is a secondary robust-control analogy; E03 remains exploratory.
- docs/foundational-bibliography-audit-v1.0.md: checked foundational references include Stuart (2010), Fiedler (1973), Aurenhammer (1991), Griffith (1921), and Ames et al. (2017), with DOI identifiers and scoped relevance.

## Important limitations
All computational data and parameters are synthetic, dimensionless, and uncalibrated to game lore. E01 v0.2 has edge-cost noise but not yet topology-observation errors, inferential confidence intervals, or full Pareto analysis. Full raw E01/E03 v0.2 outputs remain in the local experiment archive; only summaries are in GitHub. Official archive/quest transcriptions need in-client capture before high-confidence quotation. Bibliographic existence is checked; full-text critical appraisal remains pending.

## E02 v0.1 equal-value partition benchmark (executed)
- 40 deterministic irregular star-like polygon domains; 72×72 raster; approximately 1,852 in-domain samples/domain; four portions; three methods; 120 evaluations.
- Compared equal-area vertical strips, equal-value vertical strips, and a discrete weighted power-diagram heuristic.
- Mean value-imbalance CV: 0.11074, 0.00123, and 0.00384 respectively. Equal-value strips performed best for value balance in this specific design; power diagrams produced fewer interface grid edges (108.78 vs 170.43) and four connected raster components on average, but were substantially slower (~0.31 s vs <0.001 s).
- This is a synthetic raster benchmark, not physical evidence. The power-diagram weighting is heuristic, topology/boundary measures are grid proxies, and bootstrap intervals are per-method mean intervals rather than paired inferential tests.
- Code: experiments/e02_v01.py. Summary: results/e02_v0.1_summary.csv. Full raw 120-row output is retained in local archive ChisaLab-E02-v0.1.zip.
- Report: docs/e02-v0.1-report.md.

## Next milestone
1. E02 v0.2: vary polygon families, portion count, density contrast and grid resolution; add connected-partition baselines and paired-seed comparisons.
2. Upgrade E01 with topology false-positive/false-negative observations, paired confidence intervals, and Pareto analysis.
3. Capture/version-tag exact in-game archive and quest evidence.
4. Validate E03 via continuation and long-horizon convergence; retain as exploratory unless assumptions can be defended.
5. Publish full reproducible raw outputs and then prepare manuscript Markdown/PDF.

No paid API calls or human-subject experiments. No changes to GPT-DragonGirl-Research.
