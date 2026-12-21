# Manuscript readiness and evidence matrix — integrated v2.0

Date: 2026-12-21  
Purpose: editorial audit before drafting the integrated seven-part manuscript. This matrix records what the repository currently supports; it does not upgrade evidence merely because a result was previously reported.

## Executive decision

The project is ready to proceed with a **bounded, evidence-labelled integrated manuscript draft**, but it is not ready to claim a fully validated final scientific paper. The existing work contains substantial synthetic computational studies and useful mathematical analysis. Several raw datasets and local reproduction bundles are not yet committed to the repository, some historical results have been explicitly superseded, and the new E08–E10 studies are research plans rather than completed studies.

The manuscript should distinguish three layers throughout:
1. **Official character/game evidence** — what official sources actually state.
2. **Real scientific methods** — established mathematics and empirical science used as analytical tools.
3. **Project models** — hypothetical abstractions and synthetic simulations, never measurements of Chisa.

## E01–E10 evidence and manuscript readiness

| ID | Current evidence | What may be stated in manuscript | Open gate / restriction | Readiness |
|---|---|---|---|---|
| E01 | Synthetic planted two-community graph benchmarks; symmetric topology-error study (2,400 evaluations) and asymmetric FN/FP study (5,760 evaluations); reports and scripts committed; aggregate summaries committed | Under these specific synthetic conditions, observed graph disconnection can substantially overstate true-graph disconnection; false-negative topology observations leave hidden paths. Weighted min-cut performs best among tested baselines in this planted benchmark but loses true isolation under topology error and can damage protected internal edges. | Raw per-evaluation datasets are not in the repository; asymmetric budget definition is confounded by observed graph density; benchmark is not a general algorithm ranking. Preserve the fixed-budget confound in all interpretations. | Results usable with explicit synthetic/provenance caveat; raw-data publication pending |
| E02 | Raster partition experiments; confirmatory v0.3 report covers 192 paired scenarios / 960 evaluations; script and aggregate/paired summaries committed | Equality, connectivity and boundary complexity form a trade-off; no method dominates. CPBM connectivity was 100% in tested cases; lambda=0 CV advantage over strips is not statistically established because its paired interval includes zero. | Full raw confirmatory CSV is in a local archive, not repository. Four seeds and eight sweeps do not establish convergence. Historical v0.2 is provisional; stale heap priorities and shared-seed bootstrap issues were identified. Do not use v0.2 inferential claims. | Bounded v0.3 results usable; reproducibility package publication and stronger baseline pending |
| E03 | Dimensionless nonlinear ODE; 78 initial-condition integrations and finite-rate sweeps; algebraic equilibria; exploratory recovery-control analysis | The specified synthetic model exhibits two endpoint clusters under the reported initial-condition design. Finite-rate sweeps are path-dependence diagnostics only. | Do not claim rigorous hysteresis, bifurcation, Chisa-specific physiology or lore calibration. Historical raw outputs require source/provenance matching before final reproducibility claims. | Exploratory model only |
| E04 | 49-case DOP853 rerun agreeing with prior RK45 endpoint classifications; max coordinate difference 3.53e-10; analytic sufficient positive-invariance certificate for a rectangular safe set | Under the stated model and parameter inequalities, the certified set is positively invariant. Prevention, recovery and withdrawal are distinct questions. | Synthetic parameters only. Certificate is sufficient, not necessary, and does not guarantee recovery from outside the set. Raw rerun CSV is not committed. | Strongest bounded mathematical result; suitable for Part IV with assumptions stated |
| E05 | Corrected DOP853 variational integration and root refinement; two distinct minimal period-four locally attracting orbit candidates at one parameter point; max closure residual 1.03e-13; reported spectral radius about 0.198311096 | Numerical evidence supports two distinct locally attracting period-four orbits for the specified dimensionless forced oscillator at the stated parameter point. | No rigorous interval proof, global basin probability, bifurcation claim or Chisa calibration. Historical feedback and basin claims are excluded due to phase-coordinate / implementation errors. Corrected raw CSV is local, not committed. | Bounded local numerical result; superseded historical results must be excluded |
| E06 | Descriptive S1–S6 chain numeric inventory from guide/secondary mirrors: 17 effect quantities, 11 percentages, one rounded reciprocal-phi motif; two S1 values treated as one dependent motif | A numerical resemblance can be described as a post-hoc descriptive observation. | Not a p-value, not preregistered, not a game-wide null-model test, no developer-intent inference. Client screenshots/version-tagged capture and full skill inventory remain pending. | Bounded descriptive audit only |
| E07 | Text-derived partial hybrid automaton and finite-state enumeration at three grids; zero violations in the encoded abstraction | The encoded transition rules satisfy the tested abstract invariants on the enumerated state grids. | This is not a complete combat engine and not gameplay observation. Event ordering, timing, omitted substates and client validation remain unknown. Burnout must not be equated with lore Overclocking. | Formal abstraction result only |
| E08 | Research question and scenario model proposed; scope explicitly limited to Chisa while in Honami | Conditional analysis can compare continuous, full-reset and partial-reset assumptions for body/clothing hygiene states. | No canon evidence that Chisa did not bathe, lacked washing access, wore unchanged clothing, or retained biological state across cycles. No numerical odour result until assumptions/parameters and evidence are justified. | Planned; not yet executed |
| E09 | Official supplementary profile states that cats are unusually attracted to Chisa | The character detail may be reported as official profile characterization; real-world animal behaviour can be used to discuss plausible hypotheses. | No established causal mechanism, measured cat preference, or verified biological explanation. Do not invent an experiment or generalize to all cats. | Canon detail available; mechanism study remains hypothetical |
| E10 | Research concept grounded in character profile/interests and relationship theory; CWMI proposed | A playful, transparent, non-clinical rubric can organize a fan-oriented compatibility discussion; relationship dynamics can be presented as hypothetical models. | No canonical hidden affection score, no objective spouse/partner ranking, no validated predictor. Avoid presenting subjective weights as empirical measurements or manipulative攻略 advice. | Planned conceptual study; no empirical validation |

## Official canon anchor points for the seven parts

The current canon register supports the following limited claims:
- Official profile framing: “Eye of Unraveling” and “Just an ordinary student.”
- Publisher-authored Version 2.8 announcement describes Chisa as a science-minded student, from a tailor family, using giant scissors, and establishing a safe cafe haven in Honami.
- The official supplementary “About Chisa” profile supports thread-like weakness perception, practical fault identification, equal cake partitioning, structured notes, detective-fiction interests, and the detail that cats are unusually attracted to her.
- Honami is described in the publisher announcement as a city sealed in a Sonoro Sphere after a Lament, with recurring cycle phenomena.

Evidence cautions:
- The supplementary profile is hosted on the game's Notion site, but the exact publication/maintainer provenance should be retained as documented in the canon register rather than casually calling every statement a client archive.
- Community-transcribed Forte Examination Report details and later quest chronology remain P3 until direct client capture/version tagging.
- “Months in Honami versus more than twenty years outside” is approximate narrative dialogue, not a measured clock-rate ratio.
- No official evidence currently supports the assumption that Chisa went without bathing or that clothing/body states reset in a particular way.

## Seven-part manuscript placement

| Part | Content | Evidence treatment |
|---|---|---|
| I. Who is Chisa? | Official profile, story, personality, Forte, Honami context | Cite official publisher/profile sources; flag transcription-only material |
| II. Why is Chisa captivating? | Long black hair/red eyes, visual contrast, character appeal, audience affinity | Separate visual analysis from measured player preference; no invented survey |
| III. Unraveling and structural information science | E01–E03, graph diagnosis, partition, information limits | Clearly label synthetic and exploratory models; include negative/trade-off findings |
| IV. Overclocking and anomalous spacetime | E04–E07, stability, periodic orbits, parameter audit, state abstraction | Distinguish proved conditional theorem, numerical evidence, descriptive audit and text-derived abstraction |
| V. Everyday-life science | E08 Honami-only hygiene; E09 cat affinity | E08 scenario analysis only; E09 official character detail plus plausible mechanisms, not proven causation |
| VI. Optimal route to Chisa's affection | E10 relationship compatibility, dates/shared interests, CWMI | Explicitly playful/non-clinical; character-grounded and respectful |
| VII. Bonds, emotion and conclusions | Existing Chapter 10 identifiability analysis, limits of structural cognition, synthesis | Mathematical claims are conditional on stated observation model; no universal psychological law |

## Mandatory exclusions / corrections before final manuscript

1. Exclude historical E05 feedback gains, Floquet values and 188/253 basin proportions superseded by the phase-coordinate audit and corrected stability work.
2. Exclude E02 v0.2 inferential claims; use only bounded, documented results after reproducibility issues are resolved.
3. Do not label E07 as observed gameplay or measured timing.
4. Do not describe E06 as a statistically significant golden-ratio discovery.
5. Do not describe E03 sweeps as rigorous hysteresis or bifurcation evidence.
6. Do not claim E01 weighted min-cut is universally optimal or collateral-free.
7. Do not present E08–E10 as completed experiments.
8. Do not conflate Chisa's gameplay mechanics, lore abilities and real physical mechanisms.

## Immediate next work package

1. Publish the missing raw datasets and local reproduction bundles with SHA-256 manifests where source and provenance can be established.
2. Verify source-to-result equivalence for the committed scripts and any historical CSVs; if equivalence cannot be established, label the data historical/unverified.
3. Perform the remaining E02 fair-baseline and convergence work only if it materially changes the manuscript conclusion.
4. Write Parts I–IV using the evidence gates above, preserving the original USIT theory as the scientific backbone.
5. Develop E08–E10 as transparent, bounded studies; do not fabricate observations or numerical calibration.
6. Assemble figures and the Markdown manuscript before final PDF typesetting.
