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

## E02 v0.1
- 40 deterministic irregular star-like polygon domains; 72×72 raster; four portions; three methods; 120 evaluations.
- Equal-value strips had the lowest value-imbalance CV (0.00123); power-diagram heuristic reduced boundary-grid-edge count but had longer runtime and connectivity issues.
- Code: experiments/e02_v01.py. Report: docs/e02-v0.1-report.md. Summary: results/e02_v0.1_summary.csv. Full raw output retained in local E02 v0.1 bundle.

## E02 v0.2 multi-domain benchmark (executed)
- Three connected domain families (irregular star, L-shape, dumbbell); 20 seeds per cell; k∈{2,4}; density contrast∈{0.5,2.0}; 48×48 grid.
- 240 paired scenarios × 3 methods = 720 evaluations.
- Methods: equal-value strips, heuristic weighted Euclidean power cells, connected greedy region growth.
- Mean value-imbalance CV: 0.00219, 0.00584, 0.09481 respectively.
- All-regions-connected rate: 90.0%, 87.5%, 100.0% respectively.
- Mean boundary grid edges: 65.18, 49.73, 61.93 respectively.
- Paired bootstrap (5,000 resamples, 240 paired scenarios) shows weighted power has more value imbalance than equal-value strips (difference +0.00366; 95% CI [0.00296,0.00444]) but fewer boundary edges (-15.45; 95% CI [-18.14,-12.98]). Connected growth ensures connectivity in all tested scenarios but has substantially greater value imbalance (+0.09263 vs strips; 95% CI [0.07844,0.10738]).
- Interpretation: a clear equality/connectivity/boundary trade-off; no method dominates. Connected growth is a greedy baseline, not a global optimum; power-cell construction is heuristic.
- Code: experiments/e02_v02.py. Report: docs/e02-v0.2-report.md. Aggregate summary: results/e02_v0.2_summary.csv. Paired comparisons: results/e02_v0.2_paired_comparisons.csv. Script generates the full 720-row raw output at results/e02_v0.2.csv.

## Important limitations
All computational data and parameters are synthetic, dimensionless, and uncalibrated to game lore. E01 v0.2 has edge-cost noise but not yet topology-observation errors, inferential confidence intervals, or full Pareto analysis. Full raw E01/E03 v0.2 outputs remain in the local experiment archive; only summaries are in GitHub. E02 uses raster proxies and heuristic algorithms; resolution sensitivity and stronger connected partition optimization remain open. Official archive/quest transcriptions need in-client capture before high-confidence quotation. Bibliographic existence is checked; full-text critical appraisal remains pending.

## Next milestone
1. E02 v0.3: grid convergence, additional domain families and a stronger connected-balance optimizer; stratified Pareto analysis.
2. Upgrade E01 with topology false-positive/false-negative observations, paired confidence intervals, and Pareto analysis.
3. Capture/version-tag exact in-game archive and quest evidence.
4. Validate E03 via continuation and long-horizon convergence; retain as exploratory unless assumptions can be defended.
5. Publish full reproducible raw outputs and then prepare manuscript Markdown/PDF.

No paid API calls or human-subject experiments. No changes to GPT-DragonGirl-Research.

## Integrated research workflow and progress
- User requests substantial integrated milestones rather than fragmented releases; combine related theory, experiments, analysis and archiving, minimize intermediate reports.
- See docs/integrated-research-audit.md for CPBM validation audit (432 local rows), E03 equilibrium stability and numerical stationary points, and E04 scalar robust-invariance theorem.
- CPBM resolution sensitivity remains unresolved; raw local data and source not yet published. E01 topology-noise experiments remain pending.

## Structural observation and fold analysis
- docs/topology-noise-and-fold-analysis.md: E01 1200 new synthetic evaluations with symmetric edge-flip noise; observed mincut success diverges from true success. Local raw CSV/source not yet uploaded.
- E03 rational polynomial root isolation and nondegenerate positive-drive saddle-node analysis completed. No character calibration.
- CPBM fair comparison, full archive publication and primary-client evidence remain pending.

## Evidence consolidation and recovery
- See docs/evidence-consolidation-and-recovery.md. Local E01/E03 v0.2 CSV consistency checked, not rerun; E02 v0.2 summary unverified pending raw rerun.
- E01 topology paired bootstrap completed; E03 constant recovery control c=5 yields unique equilibrium, eight integrations completed.
- Local evidence archive assembled; GitHub raw upload, CPBM fair baseline and canon verification pending.

## Recovery withdrawal experiment
- Executed 42 scenarios locally: u=0,.25,.5,.75,1,2; control c=5 for T=0,.5,1,2,4,8,16, then c=0 for 100 time units. Initial state (4,.9); all integrations successful. Lowest tested duration yielding final r<1: 1,1,1,2,none,none respectively. Not exact minimum duration or proof of asymptotic recovery. Source experiments/recovery_release.py; local release.csv.
- Historical numerical claims must be treated as provisional unless raw data and execution provenance are verified; E02 v0.2 remains unverified. Canon and bibliography primary-source checks remain open. Do not cite historical summaries as independently reproduced.

## Recovery withdrawal validation
- docs/recovery-withdrawal-validation.md: 49 executed scenarios, all successful; low endpoint recovery depends on drive and duration. Local raw CSV/source available, not yet uploaded.
- E02 v0.2 numerical claims remain unverified; exclude from manuscript until reproduced. Primary canon and bibliography verification pending.

## Independent reproduction audit
- docs/independent-reproduction-audit.md: 2190 local rerun evaluations/integrations/steps; E01 v0.2 and E03 v0.2 CSVs byte-identical, E02 v0.1 core metrics reproduced. Local archive with hashes and environment created, not uploaded. Remote source equivalence not established.
- E02 v0.2 remains provisional; stale heap priorities and shared-seed bootstrap dependence identified. Canon verification and CPBM fair comparison pending.

## Manuscript integration
- docs/manuscript-integration-gate.md: matched CPBM baseline comparison, 144 scenarios, 288 new evaluations; primary text of two character sources retrieved.
- Local Chinese integration draft created. E02 v0.2 rerun, client archive, scientific full-text appraisal, raw upload and final PDF remain pending; do not claim completion.


## E02 v0.3 resolution/domain pilot (2026-12-21)
- docs/e02-v0.3-resolution-pilot.md records a new 96-scenario / 480-evaluation synthetic pilot across disk, annulus, L-shape and dumbbell domains; resolutions 24,40,56; k=2,4; density contrast 0.5,2.0.
- CPBM maintained 100% connectedness in tested cases; balance/boundary trade-off remains. Equal-value strips had lowest pooled CV but lower connectedness (86.46%). No method dominates.
- Sweep-budget sensitivity shows lambda=0.02 CV changes from 0.01551 at 4 sweeps to 0.00250 at 16 sweeps on a small matched subset. Fixed sweep budget confounds resolution analysis; no convergence claim.
- Raw CSV, scripts and complete local archive are available in the conversation deliverable; GitHub currently contains report and aggregate summary only.
- This work is placed under the original 12-chapter USIT outline: primarily Chapter 4 and Chapter 9. The initial USIT project proposal remains the governing scope; later structural-diagnosis framework is subordinate, not a replacement.


## USIT scope preservation and expanded validation milestone (2026-12-21)
- Governing source preserved at docs/original-usit-scope-v0.1.md. The original umbrella title, five theory modules and 12-chapter structure remain authoritative; research-framework-v1.0 is a subordinate focused framework, not a replacement.
- E01 topology observation validation: 3 graph families × 50 paired seeds × 4 topology error levels × 4 methods = 2,400 evaluations. Report: docs/e01-topology-observation-validation.md. Summary and paired bootstrap tables committed under results/.
- Weighted-mincut true isolation falls from 1.000 at p=0 to 0.773 at p=.05, .380 at p=.15 and .133 at p=.30, while the observed graph reports isolation at approximately 1.000 in noisy cases. This is a synthetic planted two-community benchmark only; collateral internal-edge removal remains nonzero.
- E02 CPBM expansion: 192 matched scenarios, 960 method evaluations, four seeds, three resolutions, four domain families, eight maximum sweeps. Report: docs/e02-v0.3-confirmatory-expansion.md. CPBM connectivity 100% in tested cases; lambda=0 CV advantage over strips is not statistically established (paired 95% CI includes zero); lambda=.02/.1 trade value balance for reduced boundary proxy.
- Scripts, raw data, summaries, paired confidence intervals and SHA-256 manifest are packaged in the local conversation deliverable chisa-validation-milestone.zip. GitHub currently contains experiment reports, original USIT scope and aggregate/paired summaries; full raw CSVs remain in the local archive and are not yet committed to GitHub.
- Still open: increase CPBM seed count and test stronger exact/approximate connected-partition baselines; extend E01 to asymmetric FP/FN and missing-node observations; primary-client capture of NHA archive and quest chronology; full-text appraisal of scientific references; E05 periodic-orbit experiments; E06 golden-ratio multiple-comparison audit; E07 gameplay state-transition capture.
- No claims of physical validation or character calibration. Synthetic, dimensionless models remain explicitly hypothetical.


## E01 asymmetric topology stress test (2026-12-21)
- Added a full factorial p_FN × p_FP experiment: 3 graph families × 30 seeds × 4 false-negative levels × 4 false-positive levels × 4 methods = 5,760 evaluations.
- Report: docs/e01-asymmetric-topology-validation.md. Aggregate summaries are under results/; full raw output is in the local validation archive, not committed to GitHub.
- Weighted-mincut observed isolation averages 0.9965, but true isolation averages 0.5653 across the full factorial design. True isolation declines strongly as false-negative probability increases. False-positive probability effects are non-monotone because the budget is defined as a fraction of observed total cost; this is explicitly documented as a confound, not interpreted as a dose-response.
- 95% percentile bootstrap intervals for each p_FN/p_FP cell are in results/e01_asymmetric_mincut_summary.csv (90 matched family/seed units per cell, 20,000 resamples).
- Next E01 improvement: hold budget fixed independently of observed graph density, then test missing-node observations and uncertainty-aware decision rules.


## E05 v0.1 Poincare / periodic-orbit pilot (2026-12-21)
- Added a reproducible periodically forced Van der Pol oscillator experiment: experiments/e05_periodic_orbits.py.
- Model is dimensionless and explicitly not calibrated to Chisa, Honami or a physical resonance mechanism.
- Two parameter points (A=0.3 and 0.4, omega=1, mu=1.2) converge to period-1 Poincare fixed points. RK4 resolution sensitivity was checked at 100/200/400 steps per forcing period after 400 transient periods; fixed-point residuals are approximately 1e-12 or smaller.
- Finite-difference Poincare Jacobians give open-loop spectral radii 0.94271 and 0.63035. A once-per-period velocity impulse feedback designed for local poles (0.35,0.45) yields closed-loop spectral radius 0.45 in both cases. The finite perturbation trajectories show faster convergence for these two test cases.
- Report: docs/e05-v0.1-periodic-orbit-pilot.md; data: results/e05_v01_feedback.csv and results/e05_v01_convergence.csv.
- Interpretation strictly limited to a local stabilization demonstration around two already-stable period-1 orbits. No period-doubling, chaos, or Chisa-specific dynamics have been established.
- Next E05: broader parameter continuation, validated period-2/higher-period detection, basin analysis, bounded feedback and robustness to model/measurement error.


## E05 v0.2 period-4 parameter scan (2026-12-21)
- Added experiments/e05_period4_scan.py and docs/e05-v0.2-period4-scan.md.
- Coarse scan: 49 (A, omega) pairs at mu=1.2; 11 classified period-1, one candidate period-4, 37 unresolved under the recurrence threshold. Unresolved cases are not labeled chaotic.
- Candidate (A=1.0, omega=0.5) rechecked after 600 transients at 100/200/400 RK4 steps per forcing period. Four-period recurrence remains at numerical precision; one-period displacement is about 1.36, supporting period-4 rather than period-1.
- Seven initial conditions converged to two distinct attracting period-4 cycles at this parameter point. Four-period return-map Floquet radii are approximately 0.19636 for both cycles. This is model-specific multistability, not a Chisa-specific result.
- Scan summary and orbit-phase data committed under results/e05_v02_*.csv. The scan's unresolved cases retain their minimum recurrence residuals for audit.
- Next: finer parameter continuation around the candidate, repeat scan at multiple resolutions and initial conditions, estimate basin fractions, and test bounded feedback / robustness.


## E05 v0.3 basin sampling (2026-12-21)
- Added experiments/e05_basin_map.py and docs/e05-v0.3-basin-sampling.md.
- Sampled a 21×21 initial-condition grid over [-3,3]^2 at (mu,A,omega)=(1.2,1.0,0.5), using 600 transient forcing periods and RK4 with 400 steps per period.
- 441/441 trajectories remained finite and were assigned to one of the two reference period-4 cycles: 188 (42.63%) to attractor A and 253 (57.37%) to attractor B. These are finite-grid sample proportions, not invariant basin probabilities.
- The reproducible script writes pointwise assignments to results/e05_v03_basin_grid.csv when run; the committed results/e05_v03_basin_summary.csv stores aggregate counts.
- Next: refine basin boundary with denser/adaptive grids, verify stability under numerical-method changes, and map period-4 continuation with bounded intervention.


## E06 v0.1 golden-ratio audit initiated (2026-12-21)
- Returned to the governing original 12-chapter USIT outline: E05 is treated as a Chapter 7 stage result; current work moves to Chapter 8 / E06 rather than expanding E05 indefinitely.
- Added docs/e06-v0.1-golden-ratio-audit.md, experiments/e06_golden_ratio_audit.py and results/e06_v01_candidate_ledger.csv.
- Initial official-guide search-index lead: Kuro Games Wuthering Waves Guide Chisa page (role_id=1508) exposes S1 values 61,803 fixed Havoc DMG and 61.80% target-HP lower bound. The page is JS-rendered and not fully extractable in this audit; exact in-client/page capture remains pending.
- Both values belong to the same S1 effect and are treated as one dependent candidate motif, not independent hits.
- 61.80% differs from 100/phi by about 0.003399 percentage points; 61,803 differs from 100000/phi by about 0.398875. These are descriptive numerical similarities only; scale selection and post-selection prevent inferential claims.
- No p-value or developer-intent claim is made. E06 next requires a version-tagged full Chisa parameter inventory, primary client captures, pre-registered candidate transforms, dependence groups, and an appropriate null model / multiple-comparison correction.

## E06 chapter-8 bounded conclusion (2026-12-21)
- Official guide indexed text directly retrieved for S1; secondary mirrors corroborate. Full six-chain inventory: 17 explicit effect quantities, 11 percentages, one rounded reciprocal-phi match. S1 fixed damage and HP floor are one dependent motif.
- See docs/e06-chain-audit-conclusion.md and results/e06_chain_inventory.csv. Arithmetic and illustrative multiplicity sensitivity computed in JS; no inferential p-value. Full skill-level inventory, version-tagged client capture and confirmatory null model remain open. Bounded descriptive chapter-8 audit closed; proceed to E07 without claiming full statistical validation.
- Prior numerical experiment outputs, including E05, require independent execution and provenance checks before manuscript acceptance; repository presence alone does not verify execution.

## E07 text-derived model (2026-12-21)
- Added docs/e07-hybrid-state-model.md and results/e07_transition_ledger.csv: 3 macro modes, 11 textual transition/reset rules, observation protocol. Secondary skill descriptions retrieved; no actual gameplay footage or timing measurements. Empirical validation remains open. Burnout is not equated with lore overclocking. Chapter 9 textual model ready for provisional integration.

## Chapter 10 and E07 video discovery (2026-12-21)
- Chapter 10 theoretical draft: docs/chapter10-bond-identifiability.md; analytic binary-channel values computed in JS and archived in results/chapter10_binary_channel_analytic.csv. Conditional irreducibility, data processing, Bayes error and counterexample; no human data or universal psychological claim.
- Four Bilibili release-day video candidates registered in results/e07_bilibili_candidate_sources.csv. Metadata only retrieved; no decoded frames, no measured timing, E07 empirical validation pending.
- Next: E04 closure and independent numerical reproduction, source verification and original 12-chapter manuscript integration.

## E04 bounded closure (2026-12-21)
- Actual local DOP853 rerun of 49 withdrawal combinations: all labels agree with earlier RK45 CSV; maximum endpoint difference 3.53e-10. Raw local CSV, repository reproducible script and report docs/e04-final-verification.md. Conditional rectangular invariance certificate established; prevention distinct from recovery and withdrawal. E04 ready for chapter 6 within synthetic-model scope. Remaining evidence gates unchanged.

## E05 phase-coordinate audit
- Actual local corrected RK4 rerun reproduces 49 scan classifications and two distinct period-4 candidates at three resolutions across seven initial states. See docs/e05-phase-coordinate-audit.md. Historical scalar and basin scripts use inconsistent phase step; exclude old Floquet radii and basin fractions pending corrected rerun. Initial-state assignments sensitive to resolution. Local scan CSV retained; raw not committed.

## E05 corrected local stability closure
- Actual DOP853 variational integration and root refinement: 14 evaluations, two distinct minimal period-four orbit candidates, spectral radius .198311096, max closure residual 1.03e-13. See docs/e05-corrected-stability.md and experiments/e05_stability_verify.py. Old feedback, Floquet and basin claims excluded; no global basin inference. Local CSV retained. Chapter 7 bounded numerical evidence ready. E01/E02/E03 provenance, E07 footage and primary source checks remain open.

## Manuscript evidence gate
- Local raw CSV inspection: 9390 E01–E03 rows across five files; no duplicate complete rows. Not a fresh rerun. E01/E02 descriptive only; source equivalence pending. See docs/manuscript-evidence-gate-final.md.
- E07 alternate YouTube sources located, wiki text directly retrieved; no decoded frames. Proceed to original 12-chapter draft with explicit evidence limitations, no fabricated measurements.

## Revised E07 formal verification
- User approved replacing video-dependent experiment. Actual JS finite-state enumeration at grid steps 5,10,20; source, CSV and report committed. All checks concern encoded abstraction only. Video observation optional future work, no longer manuscript gate. Proceed to original 12-chapter manuscript; primary source verification remains pending.

## Manuscript v0.3 local milestone
- Local Markdown/PDF drafts v0.1 (7 pages), v0.2 (12 pages), v0.3 (15 pages); v0.3 retains original 12 chapters, 16 numbered equations and four existing figures. Seven new subsections on decision risk, safe action interface, fold conditions, transient bounds, map perturbation and relational identifiability. No new E01–E07 runs. Fixed subsection numbering and PDF missing-glyph warnings. Manuscript files not yet committed; official source and bibliography verification, historical provenance and full visual proofread remain pending.

## Manuscript v0.5 local milestone
- Read v0.4 Markdown and retained six existing figures. Added USIT conceptual framework, E01 algorithm comparison from local raw CSV, E07 macro state diagram and reachable-state counts from committed results. Ten figures, 19-page PDF, original 12 chapters; added section 9.6 on reproduction and figure provenance. All pages rendered for overview inspection; build log has no missing-glyph warnings. No new full experiment runs. Local source/PDF/ZIP not committed. Primary source and bibliography verification and historical provenance remain open.

## Manuscript v0.6 review candidate
- Local 19-page PDF and Markdown, ten figures retained. Directly checked Kuro Games developer-authored PlayStation Blog version 2.8 article and About Chisa Notion text; latter publisher identity unverified, wiki access failed. Revised chapter 2, corrected figure references and equal-prior Bayes wording, replaced chapter 11 version logs with validity discussion, appended evidence manifest and local CSV recomputation. E04 endpoint difference 3.5304070777897323e-10, labels agree; E05 recorded rho range .198311091–.198311112. No new integration. Local review ZIP contains eight CSVs and six scripts; not a complete standalone reproduction package. Bibliography external checks and full proofread pending; manuscript files not committed.

## Manuscript v0.7 character integration
- Reopened v0.6 Markdown and directly rechecked developer PlayStation Blog and About Chisa Notion text (publisher unverified). Added character background, cafe protection, everyday cake partition thought experiment, detective interests and relational interpretation across chapters 1,2,4,7,10,12. Original 12 chapters and ten figures retained. Local 19-page PDF built with XeLaTeX; page 4 rendered and inspected, ZIP integrity checked. No new experiments; no character images embedded. Full bibliography/provenance audit and manuscript repository archive still pending.


## Integrated manuscript architecture v2.0 (2026-12-21)
- Added `docs/integrated-manuscript-architecture-v2.0.md` as the editorial crosswalk for the newly approved seven-part public-facing manuscript.
- Reconciled the new seven-part structure with the original 12-chapter USIT programme: the seven parts are the reader-facing organization; the original chapters and E01–E07 remain the scientific backbone and are mapped into Parts III, IV and VII. Neither outline is discarded.
- Part V contains exactly two standalone daily-life studies: E08, hygiene/odour thought experiment strictly while Chisa is in Honami; and E09, plausible cat-affinity hypotheses grounded in the official supplementary profile.
- Part VI contains E10, a respectful character-grounded relationship strategy and explicitly playful/non-validated CWMI rubric.
- The wardrobe/collaboration-clothing concept is not a standalone study.
- Length estimate 59–93 pages including appendices is a planning range, not a quota.
- Current work milestone: establish this architecture before continuing the full source audit and manuscript consolidation. Existing manuscript v0.7 is a local milestone and not yet a repository-archived final deliverable.


## Integrated manuscript evidence/readiness audit v2.0 (2026-12-21)
- Added `docs/manuscript-readiness-evidence-matrix-v2.0.md`, auditing E01–E10 and mapping their evidence status into the seven-part manuscript.
- E01: synthetic topology-observation studies (2,400 symmetric-error and 5,760 asymmetric-error evaluations) support a bounded conclusion about observed-vs-true disconnection under planted two-community benchmarks; raw row-level data are not in the repository; asymmetric observed-cost budget is confounded.
- E02: use the v0.3 confirmatory report only for bounded trade-off claims. Its paired interval does not establish lambda=0 CV superiority; raw confirmatory CSV remains local; four seeds/eight sweeps do not establish convergence. E02 v0.2 inferential claims remain excluded pending correction/reproduction.
- E03: retain as exploratory synthetic nonlinear model; no rigorous hysteresis/bifurcation or Chisa calibration.
- E04: conditional analytic positive-invariance certificate plus 49-case DOP853 endpoint rerun; suitable for bounded Part IV treatment under explicit assumptions.
- E05: only corrected local period-four orbit/stability result is retained. Historical feedback gains, old Floquet values and 188/253 basin proportions are excluded due to phase-coordinate/implementation issues. Corrected raw CSV remains local.
- E06: bounded descriptive chain-number audit only; no p-value, confirmatory golden-ratio discovery or developer-intent claim.
- E07: finite-state verification of a partial text-derived abstraction only; not observed gameplay or a complete combat engine.
- E08: planned conditional hygiene/odour scenario study strictly within Honami; no canon claim that Chisa did not bathe or that body/clothing state resets in a specific way.
- E09: official supplementary profile supplies the character detail that cats are unusually attracted to Chisa; causal mechanism remains hypothetical.
- E10: proposed playful, non-clinical CWMI/relationship-compatibility discussion; no canonical affection score or validated predictor.
- Next integrated milestone: publish missing raw/reproduction bundles with provenance and SHA-256 manifests where possible, then draft Parts I–IV under the evidence gates. No results are promoted solely from historical summaries.

## Integrated draft and local evidence recovery (2026-12-21)
- Located 26 local source/data files and packaged them with SHA-256 manifest. Recomputed E01 pooled mincut true/observed separation: symmetric .571667/.996667, asymmetric .565278/.996528; E02 960 rows. This was file inspection, not a fresh simulation.
- Assembled a local seven-part Markdown working draft from v0.7, preserving figures and adding initial character appeal, E08 reset/decay recurrence, E09 uncalibrated hypotheses, and E10 illustrative compatibility/decision models. No empirical claims for new studies.
- Local archives are delivered in chat, not uploaded to GitHub. Historical source equivalence, official-source verification, new-study literature and final PDF remain pending. E04/E05 local CSV existence verified, not independently rerun this turn.

## Character-focused manuscript expansion (2026-12-21)
- Reopened actual integrated Markdown and expanded Parts II, V and VI. Retrieved publication records for Callewaert et al. 2014 (10.1128/AEM.01422-14), Humphrey et al. 2020 (10.1038/s41598-020-73426-0), and Laurenceau et al. 1998 (10.1037/0022-3514.74.5.1238).
- Generated E08 four-scenario, 20-cycle analytic recurrence dataset (80 rows) and manuscript figure; explicitly distinguish pre/post reset, natural loss and fixed net generation. E09 competing hypotheses and encounter-count example; E10 utility sensitivity and minimax regret example. No empirical character or animal measurements.
- Expanded Markdown and source ZIP delivered locally; final PDF, official art, full provenance and repository manuscript upload remain pending. No historical results overwritten.

## Integrated PDF review edition (2026-12-21)
- Reopened expanded local Markdown; added abstract, keywords, contents, part page breaks and corrected appendix figure index (11 figures). Built 22-page A4 PDF with XeLaTeX; visually inspected pages 1 and 15. Local PDF and source archive delivered in chat; not final publication.
- Remaining: official artwork and source permissions, fuller character-focused narrative, complete page-by-page QA, source-to-data verification and repository manuscript archive. No new experiments or external source checks this turn.

## Reader-oriented layout review (2026-12-21)
- Reopened local 22-page review Markdown/PDF. Added reading guide, recognition-versus-preference discussion and character-linked activity table; retained 11 figures and seven parts. Built 25-page PDF with red section headings and running headers; rendered all pages and inspected overview. Source ZIP integrity passed.
- This is a layout review, not final release. Float placement produces sparse pages (notably 9 and 19); artwork and source verification remain pending. No new empirical results or source retrieval. Local source/PDF not yet committed.

## Integrated copyediting milestone (2026-12-21)
- Reopened actual edition Markdown. Added E08 steady-state retention sensitivity and E10 expected value of perfect preference information (0.03 illustrative utility units under uniform weight on [0.3,0.7]). No empirical claims.
- Corrected heading hierarchy and paragraph boundaries, removed forced part breaks, pinned figures, and built 28-page PDF with Noto Serif CJK SC and DejaVu Serif; build log has zero missing-character warnings. Rendered page thumbnails and packaged Markdown, figures, theme and build script; ZIP integrity passed. Local deliverables only. Official artwork, primary-source audit and final visual QA remain open.

## Primary-source recheck (2026-12-21)
- Directly reopened publisher-authored PlayStation Blog version 2.8 article and About Chisa Notion text. Confirmed publisher attribution and character/Honami descriptions; supplementary page describes no cat ownership and spontaneous cat approaches, but publisher identity remains unverified. Updated local manuscript E09 and source audit appendix; rebuilt 28-page PDF. Official artwork not embedded because redistribution permission remains unresolved. No new empirical experiments.

## Publication candidate preflight (2026-12-21)
- Inspected 28-page PDF overview and page 2 at larger scale; found heading/body overlaps. Removed sectsty overrides and used explicit ctex heading spacing. Rebuilt 31-page candidate and visually checked corrected page 2. All 11 Markdown figure paths resolve; independently checked illustrative EVPI = 0.03. Packaged PDF, Markdown, build files, figures, SHA256 manifest and two existing evidence archives locally; ZIP integrity passed. No new experiments or source claims. Full-resolution page QA, official artwork permissions and remote binary archive still pending.

## A4 and original cover candidate
- Verified local 28-page A4 body, added original black/red/white graph-themed cover (no third-party artwork), producing 29-page PDF. Inspected cover rendering and verified extracted text of all 28 body pages unchanged. Local ZIP of 22 entries passed integrity test; includes cover PDF, body, combined PDF, Markdown and evidence. Full-resolution body visual QA, cover generation script, official artwork permissions and remote binary archive remain pending. No new experiments.


## Public manuscript publication (2026-12-26)
- User authorized publication after removing experiment identifiers from the table of contents and corresponding headings. Final manuscript: 34 A4 pages, seven parts, 19 chapters, 11 figures; title and date retained. Only three chapter heading suffixes (E08, E09, E10) were removed; body experiment indices and evidence retained. PDF bookmarks checked; visual comparison found changes only on physical pages 3, 22, 24 and 26. Cover embedded font subset without visual or text change. No new experiments or scientific claims.
- Publication files: `publication/Chisa-publication.pdf`, `publication/Chisa-source-audit.md`, `publication/Chisa-research-publication-source.zip`. Archive contains 55 files and passed ZIP integrity test; SHA-256 manifest, source, figures, evidence, build and audit scripts included. PDF SHA-256: 2e3d2898f52a4a56f9894cb9d89edd6c90774aadd484fd455fd9289638558256. Historical repository records and prior results retained; superseded E05 claims excluded from current manuscript. README now points to the publication.


## Public-facing README redesign (2026-12-26)
- Replaced the developer-oriented landing page with a Chinese-first black/red research showcase: publication links, seven-part guide, selected results, experiment index, reproduction steps and historical archive links.
- Added an original AI fan illustration informed by official Chisa character design (not an official image), plus three previews rendered from the published source archive's original figures. All four image blobs checked against local Git hashes. Official visual reference linked; no changes to published manuscript, research data or prior repository history. External static Shields.io badges are decorative; core assets are hosted in the repository.
