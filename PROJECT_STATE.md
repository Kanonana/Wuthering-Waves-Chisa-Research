# Project state — 2026-12-21

Independent Chisa research project; default branch: main. Previous GPT-DragonGirl-Research remains separate and unchanged.

## ChisaLab v0.1 and v0.2
- E01 v0.1: 100 synthetic 20-node two-block networks, three multiplicative Gaussian edge-cost noise levels, four strategies, 1,200 evaluations. Audit identified oracle partition leakage in the targeted method and a true/observed budget mismatch. See docs/e01-pilot-v0.1-audit.md.
- E01 v0.2: three synthetic graph families (SBM, modular Watts–Strogatz, modular Erdős–Rényi), 50 seeds/family, three cost-noise levels, four strategies; 1,800 evaluations. Shared graph, noisy edge costs, terminals (0,12), and observable budget (12% total observed edge cost). Weighted min-cut isolated terminals at 98.7–99.3% pooled rates, but caused protected-module fragmentation. No evidence of CUOP superiority. Code: experiments/e01_v02.py; summary: results/e01_v0.2_summary.csv.
- E03 v0.2: saturated-damage toy model; 78 initial-condition integrations at u=0.5 gave two endpoint clusters (12 near r=0.748; 66 near r=3.659). Three algebraic equilibria detected. Finite-rate sweeps are path-dependence diagnostics, not rigorous hysteresis or bifurcation proof. Parameters are synthetic and uncalibrated. Code: experiments/e03_v02.py; basin summary: results/e03_v0.2_basin_summary.csv.

## Official canon evidence audit v1.0
- Added docs/chisa-canon-evidence-register-v1.0.md.
- Primary sources reviewed: Kuro Games official Chisa profile announcement (2025-11-16); official Wuthering Waves Notion supplementary profile "About Chisa"; Kuro Games Head of Global Publishing Ken Zhu's Version 2.8 announcement hosted on PlayStation Blog (2025-11-14).
- Confirmed official material supports Chisa's thread-like weakness perception, practical fault identification, equal cake partitioning, geometric precision, tailor-family background, Honami safe-haven feat, structured note-taking and detective-fiction interests.
- Community-transcribed Forte Examination Report and later quest dialogue remain P3 pending direct in-client capture/version tagging. In particular, the "months versus twenty years" dialogue must not be treated as a precise clock-rate measurement.
- Official evidence register distinguishes canon, gameplay description, community transcription, and project hypotheses.

## Research framework v1.0
- Added docs/research-framework-v1.0.md.
- Main thesis direction selected: structural diagnosis + constrained intervention.
- Companion study: equal-value geometric partition, directly motivated by official profile's cake-slicing example.
- Spatial safe-haven modelling is a secondary robust-control analogy.
- E03 resonance-load model remains speculative and must not be presented as Chisa physiology.

## Important limitations
All computational data and parameters are synthetic, dimensionless, and uncalibrated to game lore. E01 v0.2 has edge-cost noise but not yet topology-observation errors, inferential confidence intervals, or full Pareto analysis. Full raw E01/E03 v0.2 outputs remain in the local experiment archive; only summaries are in GitHub. Official archive/quest transcriptions need in-client capture before high-confidence quotation.

## Next milestone
1. Implement E02 equal-value partition benchmark.
2. Upgrade E01 with topology false-positive/false-negative observations, paired confidence intervals, and Pareto analysis.
3. Capture/version-tag exact in-game archive and quest evidence; complete source bibliography.
4. Validate E03 via continuation and long-horizon convergence; retain as exploratory unless assumptions can be defended.
5. Publish full reproducible raw outputs and then prepare manuscript Markdown/PDF.

No paid API calls or human-subject experiments. No changes to GPT-DragonGirl-Research.
