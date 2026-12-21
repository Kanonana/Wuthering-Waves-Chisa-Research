# Structural observation noise and fold analysis

E01 new synthetic experiment: 100 paired graph seeds, 24 nodes, two planted blocks, forced internal paths and terminal edge (0,12), independent per-pair edge flips with p=0,.05,.15,.30, unit intervention costs and budget 8. Methods share observed graph; attempts to delete false-positive edges consume budget but do not affect true graph. 1200 evaluations. Terminal isolation rates (observed / true):
|p|random|centrality|mincut|
|---|---|---|---|
|0|0/0|.01/.01|.92/.92|
|.05|0/0|0/0|.90/.63|
|.15|0/0|.01/0|.77/.22|
|.30|0/0|0/0|.43/.14|

Observed success is not a reliable proxy for true intervention success. This is one graph family and symmetric pair-flip noise, not calibrated sensor error. Forced terminal edge disadvantages heuristics; no claim of general superiority. Raw CSV and code generated locally, not uploaded in this commit.

E03: for r>1, F'(r) has numerator P=9r^6-36r^5+27r^4+108r^3-374r^2+360r-80 over positive denominator 10(1+(r-1)^2)^2. SymPy rational root isolation finds exactly four real simple roots, two above 1: 1.1435533571 and 2.6486836949. F'' at these is -10.7896151 and 6.0690881 respectively. Drives .9049588828 and -2.7826818953. Since F_u in equilibrium residual F(r)-u is -1 and the other Jacobian eigenvalue is strictly negative at the positive-drive fold, the first is a nondegenerate saddle-node. The negative-drive stationary point is outside the admissible model domain. For 0<u<.90495888 there are three positive equilibria (two stable, one saddle); above the fold only the high branch remains. Reducing u to zero does not eliminate the high stable branch. This is an analytical result for an uncalibrated toy model, not character evidence.
