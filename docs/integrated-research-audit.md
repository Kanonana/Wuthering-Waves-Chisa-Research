# Integrated research audit and analytical results

## Workflow agreement
Work in substantial integrated milestones, combining theory, experiments, statistics and archiving. Avoid unnecessary version releases and intermediate reports. Preserve history and distinguish synthetic results from canon.

## CPBM validation audit
Local validation.csv inspected: 432 rows, 144 scenarios, seeds 100–107, disk/hole/L domains, k=2,4, grids 24/40/56. Source uses 12 sweeps maximum, strict objective decrease and donor connectivity checks. Recipient connectivity follows from adjacency. Nonempty connected initial regions are required. Finite termination follows from finite label configurations and strict decrease if allowed to run without a sweep cap; capped runs do not certify local optimality. No global optimality claim.

Mean final CV and normalized boundary by grid and lambda:
| grid | lambda | CV | boundary |
|---|---|---|---|
|24|0|.001739|2.835069|
|40|0|.000611|3.609896|
|56|0|.000301|4.281250|
|24|.02|.014901|1.560764|
|40|.02|.024451|1.563542|
|56|.02|.042701|1.549851|
|24|.1|.214524|1.315972|
|40|.1|.304578|1.267708|
|56|.1|.350876|1.226935|

Resolution sensitivity is substantial; no continuum convergence established. Fixed sweep cap and single-cell moves can confound resolution comparisons. Random traversal is not reset across lambda values. Compare with stronger baselines and use matched initialization and convergence criteria. Raw local files not yet uploaded.

## E03 analytical stability
For r>=0, d in [0,1], u>=0, r'=u-.5r-.3r^3+5dr, d'=[r-1]_+^2(1-d)-d. Boundary vector field preserves the domain; cubic damping bounds r for bounded u. At positive equilibrium d=z/(1+z), z=[r-1]_+^2, u=F(r)=.5r+.3r^3-5rz/(1+z). J11=-u/r-.6r^2<0, J22=-(1+z)<0, determinant=(1+z)F'(r). Positive slope implies local asymptotic stability, negative slope saddle; no Hopf at positive equilibrium for nonnegative drive. Numerical sign-change scan of F' on [1,8] gives stationary points (r,u)=(1.1435533571,.9049588828) and (2.6486836949,-2.7826818953). Second is outside nonnegative drive domain. These are candidate folds; nondegeneracy and exhaustive root isolation still pending. High-load persistence under reducing nonnegative drive is plausible in this model, not a canon claim.

## E04 analytical safe-domain example
Scalar x'= -a x + v + w, a>0, |v|<=U, |w|<=W, safe interval [-R,R]. Feedback v=-U sign(x) at boundaries yields inward-pointing vector field for all disturbances iff W<=aR+U. Necessity follows from worst-case outward disturbance at either boundary; sufficiency can use continuous saturated linear feedback reaching +/-U at +/-R. This is a toy robust-invariance result, not a physical model of Honami.

## Outstanding
E01 topology noise, fair CPBM comparison, raw archive publication, in-client canon capture and full-text bibliography appraisal remain incomplete. No paid API or human subjects.
