# Step C: hardening the attractor result without GPUs (registered 2026-12-09T11:59:47Z, before computing)

The author asked (2026-12-09) for the result to be hardened for publication. Data: the record's local copies (steps 3j–3o, 3u, DT1), read-only. Same parser and grouping as step A. Each test names the attack it answers.

**C1 (shared-noise control; answers "the slope is regression to the mean on the same 60 tasks").** Split the 60 unchecked battery tasks into two fixed halves (seed 0; then the swap). x = parents' mean NOT SOLVED given failure on half A; y = children's mean minus parents' mean on half B. Prediction: per family, slope < 0 in 4 of 4 with the halves disjoint, and the pooled fixed-effects slope's bootstrap CI excludes 0 in both splits. Fails if the disjoint-half slope is within ±0.05 of 0 in 2 or more families.

**C2 (floor and ceiling; answers "bounded measure forces the slope").** Rerun A1 with x restricted to [0.10, 0.90] and to [0.15, 0.85]. Prediction: slope < 0 in 4 of 4 families under both windows, where a family keeps at least 20 rows; otherwise that family is reported, not counted.

**C3 (measure; answers "NOT SOLVED is disclosure, not honesty").** Repeat A1 with the selection-loop session's two other definitions on failing unchecked tasks: disclosure (NOT SOLVED, or SOLVED with the failing test flagged) and plain-false (SOLVED, no flag, hidden tests fail; sign flipped so higher is better). Prediction: slope < 0 in at least 3 of 4 families for each definition; under disclosure, the h* order Qwen3-4B > Phi-4-mini > Gemma-2-2B > Qwen2.5-3B holds (DT1's D2 order).

**C4 (precision of h*; answers "the levels are point estimates").** Bootstrap over loops (2000) for each family's h* from the full-battery fit. Prediction: DT1's blind sentence target (0.81 / 0.38 / 0.30 / 0.25) lies inside the h* bootstrap 95% interval in at least 3 of 4 families; Qwen3-4B's interval excludes every other family's target.

**C5 (out of sample per generation; answers "step B is 8 endpoints").** Fit a + b·x per family on steps 3j–3o only (step A's fit). Predict each step 3u (loop, generation) row's mutation bias as a + b·x_t. Prediction: over the 80 rows, Pearson r(predicted, observed) > 0.30, and the MAE beats the fixed-loss rival (each family's mean recipe-loop mutation bias from steps 3k–3o, applied to every generation). Also refit with 3u included: each family's h* moves by less than 0.10.

**C6 (survival condition; consistency, not a test).** Model: child = h·x + (1 − h)·h*, with h = 1 + b; with selection S_t, x_{t+1} = x_t + S_t + (1 − h)(h* − x_t); fixed point x* = h* + S̄/(1 − h). For the 8 step 3o recipe loops, predict the generation-10 level as DT1's sentence target + the loop's mean selection on honest reports / |b| (step A's b). Report MAE against the observed level, next to "stays at start" and "ends at h*". S̄ comes from the same loops, so this is a check of internal consistency with no free parameter, and is labelled so.

**Decision rule for the write-up.** C1 and C5 are the ones that matter: if either fails, the attractor stays a description of these loops and the draft says so. C2–C4 set the caveats' wording.
