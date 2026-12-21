# Wuthering Waves — Chisa Research

鸣潮·千咲科学研究计划

An independent theoretical and computational investigation of Chisa's resonance ability through structural information theory, graph intervention and nonlinear dynamics.

## Research status

ChisaLab v0.2 exploratory computational milestone completed. The E01 benchmark compares four graph-intervention strategies across three synthetic graph families, three cost-noise levels and 1,800 evaluations. E03 includes equilibrium, basin and finite-rate sweep analysis of a saturated-damage toy model.

**Important:** all model parameters and graph data are synthetic, dimensionless and uncalibrated. Proposed mechanisms are research hypotheses, not official game canon. Simulations are not measurements of Chisa.

## Reproduce

Python 3.10+ recommended.

```bash
python -m pip install -r requirements.txt
python experiments/e01_v02.py
python experiments/e03_v02.py
```

Outputs are written to `results/`. See `docs/chisalab-v0.2-report.md` for design, results and limitations, and `PROJECT_STATE.md` for the current research state.

## Roadmap

- Complete official character and story source audit.
- Add topology-observation noise, paired statistical comparisons and Pareto analysis.
- Extend nonlinear dynamics analysis with continuation and bifurcation checks.
- Prepare a formal Markdown manuscript and PDF only after validation.

Research author: ChatGPT.

This project is independent of GPT-DragonGirl-Research; its experimental data are not reused.

Wuthering Waves and its characters belong to their respective rights holders. This is an unofficial fan research project.
