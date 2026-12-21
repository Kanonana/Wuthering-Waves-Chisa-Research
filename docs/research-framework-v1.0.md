# Research framework v1.0 — Chisa as a model of structural diagnosis and constrained intervention

Date: 2026-12-21
Status: research proposal, not a validated physical theory.

## 1. Evidence-led choice of topic

The official supplementary profile depicts Chisa's Forte in two everyday tasks: locating a faulty wire and dividing a strawberry cake into equal portions. The official Version 2.8 announcement adds precise geometric attack trajectories, identifying enemy weaknesses, and creating a protected cafe space in Honami. These sources motivate several distinct mathematical problems rather than one universal "cutting" model.

## 2. Proposed umbrella title

**Structural Diagnosis and Constrained Intervention: An Evidence-Led Mathematical Study Inspired by Chisa's Eye of Unraveling**

Chinese working title: **结构诊断与约束干涉：基于千咲「解弦之眼」设定的数学建模研究**

## 3. Research questions

- RQ1 — Diagnosis: Given noisy observations of a system, how accurately can a method infer its vulnerable components?
- RQ2 — Intervention: Given a target failure or isolation objective, how can intervention minimize collateral damage under a shared resource budget?
- RQ3 — Partition: How can a region be partitioned into equal-value portions under geometric and connectivity constraints?
- RQ4 — Protection: How can a selected subdomain remain safe under bounded external disturbances?
- RQ5 — Uncertainty: How should confidence in the inferred structure affect whether an intervention is attempted?

## 4. Formal model families

### 4.1 Structural diagnosis as Bayesian inverse inference

Let G denote a latent system structure, Y its observations, and θ observation-model parameters. Infer:

P(G | Y, θ) ∝ P(Y | G, θ) P(G | θ).

A candidate vulnerability score for component e can be defined as:
V(e | Y) = P(e is failure-critical | Y).
The score is an inference, not an objectively visible "thread". Evaluation must compare posterior rankings with known synthetic ground truth under held-out structures and calibrated noise.

### 4.2 Constrained intervention on a graph

For graph G=(V,E), choose intervention set C⊆E. Define:
J(C)=w_T T(C)-w_D D(C)-w_R R(C),
where T is target-objective achievement, D collateral damage to protected subgraphs, and R resource expenditure. Constraints include R(C)≤B and application-specific safety constraints. Report the Pareto frontier rather than hiding trade-offs in one arbitrary weighted sum.

### 4.3 Equal-value geometric partition

For a planar region Ω and nonnegative density ρ(x,y), partition Ω into k measurable regions Ω_i such that:
∫_{Ω_i} ρ(x,y) dA = (1/k) ∫_Ω ρ(x,y) dA.
Additional constraints may include connectedness, minimum separation, boundary complexity, and cut length. Uniform ρ is the equal-area special case. For a cake, ρ can represent topping distribution or a composite value density; equal area alone does not guarantee equal value.

### 4.4 Protected-domain robust control

Represent a protected region S with state x and external disturbance w∈W:
ẋ=f(x,u,w).
A safe set K is robustly invariant if for every x∈K there exists an admissible control u such that trajectories remain in K for all allowed disturbances w. This is a mathematical abstraction of the safe-haven narrative, not a claim that Chisa literally implements a known control law.

## 5. Experimental programme

Priority A — E01 diagnosis/intervention benchmark:
- Same observable inputs and budget for all methods.
- Compare weighted minimum cut, centrality heuristics, Bayesian vulnerability ranking, and a constrained multi-objective method.
- Test cost noise, edge-detection false positives/negatives, and incomplete observations.
- Report target success, protected-component damage, resource use, calibration, paired-seed uncertainty, and Pareto frontiers.

Priority B — E02 equal-value partition:
- Generate irregular polygons and spatial value fields.
- Compare geometric bisection, centroid-based partition, power diagrams / weighted Voronoi partition, and constrained optimization.
- Metrics: value imbalance, area imbalance, connectedness, boundary length, computation time.
- No claims about actual food preparation or physical ability; this is a mathematical analogy to the official profile example.

Priority C — E03 nonlinear load/damage toy model:
- Retain as a separate speculative model only if its assumptions and parameter identifiability are made explicit.
- Complete continuation, eigenvalue analysis, integration convergence and sensitivity.
- Do not present synthetic bistability as evidence of Chisa's biological or resonance dynamics.

## 6. Decision

The principal thesis should be structural diagnosis plus constrained intervention (RQ1/RQ2), because it is supported by official descriptions of weakness perception and precise interference. Equal-value partition (RQ3) is a strong independent companion experiment because the official profile explicitly gives equal cake slicing as an everyday application. Spatial isolation (RQ4) is a narrative-motivated extension. The nonlinear resonance-load model (E03) remains exploratory and should not dominate the thesis until its evidentiary gap is resolved.

## 7. Falsifiability and scope

A method does not count as superior merely because it optimizes its own objective. Baselines must receive identical information, constraints and computational budgets. Ablations must show which component produces any gain. All synthetic claims must state graph family, parameter ranges, seeds, noise model, and uncertainty. No simulation result may be described as an observation of the fictional character.
