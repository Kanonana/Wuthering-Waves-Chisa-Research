# E07 replacement: finite-state rule verification

Approved replacement of video-dependent E07 with computational verification of a text-derived abstraction. Historical observation protocol retained as optional future work. Model uses S/C/B modes, Ring and Fever on grids of 5,10,20 units. Gain and tick are hypothetical grid increments, not measured rates; entry/reset sets fever to 100 by convention; disabled events stutter; burnout recovery by hit is modeled as unconditional within B; intro/liberation grant 20/40 with saturation. Ring consumption during C is omitted, so many enumerated states are unreachable; this is not a complete combat engine. Jetstream and cooldown omitted. No game validation claimed.

Actual JS enumeration of every abstract state and nine event labels, BFS from S,0,0, and tick/hit order comparison. Results:
k,states,checks,violations,illegal,dead,reached,modes,burnout,recovery,conflicts
5,461,4149,0,0,0,61,SCB,20,20,440
10,131,1179,0,0,0,31,SCB,10,10,120
20,41,369,0,0,0,16,SCB,5,5,35

Dead means no state-changing event among modeled labels, not real gameplay deadlock. Recovery means existence of a hit transition, not guaranteed recovery under arbitrary scheduling. Conflicts count states where tick then hit differs from hit then tick; no claim about actual client priority. Resource closure and legal entry are properties of encoded rules, not independent evidence of canon. Grid sensitivity changes counts, not proof for continuous dynamics. Chapter 9 may include these results as formal model checks.