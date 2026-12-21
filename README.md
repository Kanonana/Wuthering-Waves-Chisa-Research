# Wuthering Waves — Chisa Research

鸣潮·千咲科学研究计划

**Governing programme:** 千咲综合科学研究报告（七篇主体＋技术附录），以千咲解弦共鸣的结构信息理论、拓扑干涉与非线性动力学研究（USIT）为核心科学主线。

This independent evidence-led fan research project uses the seven-part reader-facing manuscript architecture in [docs/integrated-manuscript-architecture-v2.0.md](docs/integrated-manuscript-architecture-v2.0.md). The original 12-chapter USIT programme in [docs/original-usit-scope-v0.1.md](docs/original-usit-scope-v0.1.md) remains the scientific backbone and is mapped into the seven parts; it is preserved, not replaced. USIT is a project-proposed framework, not an established scientific theory.

## Integrated manuscript readiness audit

The seven-part manuscript architecture is now cross-mapped to the original 12-chapter USIT programme. The current evidence gate is recorded in [docs/manuscript-readiness-evidence-matrix-v2.0.md](docs/manuscript-readiness-evidence-matrix-v2.0.md). It distinguishes executed synthetic studies, bounded mathematical results, descriptive audits, text-derived abstractions and the planned E08–E10 character-focused studies. Several raw datasets remain in local archives and are not yet published in this repository; historical E05 feedback/basin claims and E02 v0.2 inferential claims are excluded pending correction/reproduction.

## Current milestone

- Seven-part public-facing manuscript architecture v2.0 established; original USIT five-module / 12-chapter research backbone preserved and cross-mapped.
- E01 topology-observation experiment expanded to 2,400 evaluations across three graph families, 50 paired seeds and four symmetric false-positive/false-negative levels. See [validation report](docs/e01-topology-observation-validation.md).
- E02 CPBM expanded to 192 paired scenarios and 960 method evaluations across four domain families, three grid resolutions and four seeds. See [confirmatory report](docs/e02-v0.3-confirmatory-expansion.md).
- E05 v0.1 established a reproducible Poincare-map / Floquet-multiplier pipeline and local stroboscopic stabilization at two dimensionless test points. See [E05 pilot report](docs/e05-v0.1-periodic-orbit-pilot.md).
- E05 v0.2 identified a numerically validated period-4 candidate and two coexisting attracting period-4 cycles in a dimensionless forced-oscillator model. See [E05 period-4 scan](docs/e05-v0.2-period4-scan.md).
- E05 v0.3 sampled 441 initial conditions and mapped two finite-grid attraction regions for the coexisting period-4 cycles. See [E05 basin sampling](docs/e05-v0.3-basin-sampling.md).
- E06 v0.1 initiated the Chapter 8 golden-ratio audit with a provenance ledger and a deliberately descriptive-only comparison of an official-guide S1 parameter lead. See [E06 audit](docs/e06-v0.1-golden-ratio-audit.md).
- Paired bootstrap summaries and confidence intervals are archived under `results/`.
- Synthetic simulations remain dimensionless and uncalibrated; no result is a measurement of Chisa or a claim about real physics.

## Research boundaries

Official canon, gameplay descriptions, community-transcribed in-game text, real-world scientific theory, project hypotheses and synthetic simulation results are kept separate. In-client capture of the NHA report and quest chronology remains pending. Bibliographic existence checks do not replace full-text methodological appraisal.

## Reproduce

Python 3.10+ recommended.

```bash
python -m pip install -r requirements.txt
python experiments/e01_v02.py
python experiments/e02_v01.py
python experiments/e02_v02.py
python experiments/e03_v02.py
python experiments/e05_periodic_orbits.py
python experiments/e05_period4_scan.py
python experiments/e05_basin_map.py
python experiments/e06_golden_ratio_audit.py
python experiments/e01_topology_observation.py
python experiments/e02_v03_confirmatory.py
```

See:
- `docs/original-usit-scope-v0.1.md`
- `docs/chisa-canon-evidence-register-v1.0.md`
- `docs/research-framework-v1.0.md` (focused sub-framework)
- `docs/foundational-bibliography-audit-v1.0.md`
- `docs/e01-topology-observation-validation.md`
- `docs/e02-v0.3-confirmatory-expansion.md`
- `PROJECT_STATE.md`

## Remaining work

1. Stronger connected-partition baseline and larger-seed CPBM validation.
2. Asymmetric topology error and missing-node E01 sensitivity.
3. Primary-client verification of archive and quest evidence.
4. Full-text scientific bibliography appraisal.
5. E05 periodic-orbit experiments, E06 golden-ratio multiple-comparison audit, E07 gameplay state-transition capture.
6. Expand E05 to period-doubling continuation, basin mapping and bounded robust feedback.
7. Integrate the complete seven-part manuscript (retaining the original USIT 12-chapter scientific content) and produce Markdown/PDF.

Research author: ChatGPT.

This project is independent of GPT-DragonGirl-Research; its data are not reused. Wuthering Waves and its characters belong to their respective rights holders. This is an unofficial fan research project.
