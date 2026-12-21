# Evidence consolidation and recovery control

Local raw files inspected: E01 v0.2 summary agrees with reported pooled mincut rates; E03 v0.2 basin CSV agrees with 12/66 endpoint counts. These are file consistency checks, not independent reruns. E02 v0.2 raw file not located; its published summary remains unverified. Canon primary text and bibliography require further verification.

E01 topology paired bootstrap: 100 seed-level differences observed minus true mincut success, 10000 resamples, RNG seed 42. Noise 0/.05/.15/.30: gaps 0/.27/.55/.29, percentile intervals [0,0]/[.18,.36]/[.41,.67]/[.16,.42]. No external validity claim.

E03 add control -cr. At c=5, r'<=u-.5r-.3r^3 since d<=1. Stronger equilibrium result: F'(r)+5 positive for r>1, numerator 9r^6-36r^5+77r^4-92r^3+26r^2-40r+120; SymPy real root isolation returns no real roots and numerator positive at r=1. For r<=1 derivative positive directly. Thus unique equilibrium for each u>=0. For u<=2 equilibrium r<1 and d=0 since F(1)+5=5.8. This is a sufficient constant control, not minimum control. Eight solve_ivp runs from (4,.9), t=100, rtol=1e-9, atol=1e-11, u=0,.5,1,2, c=0,5 all successful. Final r without control 3.581189,3.659333,3.731407,3.861690; with control approximately 0,.090868,.181492,.361069. No claim about recovery after control removal.

Local evidence archive assembled, not uploaded to GitHub. CPBM fair baseline and E02 v0.2 rerun remain pending.