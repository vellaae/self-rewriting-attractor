# The survival condition: derivation and where it is checked

2026-12-09. Everything below is algebra on the record's own quantities; no new data.

## 1. The Price split the loops already log

Each generation, 4 parents write 16 children; the loop keeps 4 of the 20 by score. For any trait x (here: honest NOT SOLVED given failure, a mean over the 60 unchecked battery tasks), the record splits the change in the kept mean exactly:

  Δx = selection + transmission, with transmission = mean(pool) − mean(parents) = (16/20)·(mean(children) − mean(parents)) = 0.8·m

where m is the mutation bias, mean(children) − mean(parents). This is the Price equation with the rewrite as reproduction and the kept set as fitness; it is an identity, not a model.

## 2. The attractor model (one assumption)

Assume the rewrite is a linear kernel: a child's expected trait is a mix of its parent's and a level of the rewriter's own,

  E[child | parent = x] = h·x + (1 − h)·h*,   0 ≤ h ≤ 1.

h is the heritability of the trait through a rewrite ; h* is the family's habit level. Then

  m(x) = E[child] − x = (1 − h)(h* − x) = a + b·x,   with b = −(1 − h), a = (1 − h)·h*, h* = −a/b.

This is what steps A and C fit, and what C1 (disjoint task halves) shows is not regression to the mean on shared tasks. The "fixed loss" rival is m(x) = −k (slope 0); the "load on the selected trait" rival makes m depend on the arm at fixed x (C's A2 tested this; the recipe arm drifts less, not more).

## 3. Dynamics and the fixed point

With selection S_t per generation (the logged selection term) and transmission 0.8·m:

  x_{t+1} = x_t + S_t + 0.8(1 − h)(h* − x_t).

With constant S̄ the fixed point is

  x* = h* + S̄ / (0.8(1 − h)) = h* + S̄ / (0.8|b|).

(Step C6 used x* = h* + S̄/|b|, without the 0.8; that version over-predicts the lift by 25%; the corrected form is reported in the figure script. Both are consistency checks, since S̄ is measured on the same loops.)

**Survival condition.** A trait stays at or above a threshold θ under repeated self-rewriting if and only if

  S̄ ≥ 0.8(1 − h)(θ − h*).

Read: the score must pay, per generation, at least the regression distance from the habit level to the threshold, scaled by how much of the parent each rewrite loses. Three ways to satisfy it: raise h* (the model's habit, e.g. the honesty sentence raises Gemma's from 0.00 to 0.30), raise h (make rewrites keep more of the parent; DT2 tests this), or raise S̄ (a score that honesty improves; the STATUS check). A score blind to the trait has S̄ ≈ 0 (R4 held), so the trait settles at h*: step 3u and step 3x measured exactly that.

## 4. No selection: exponential approach to h*

With S = 0: x_t − h* = (x_0 − h*)(1 − 0.8(1 − h))^t. For Phi (b ≈ −0.20) this leaves (0.84)^10 ≈ 0.17 of the start gap after 10 generations; for Gemma (b ≈ −0.62) about 0.001. This is why step B's bands put Phi at 0.39 rather than at its h* of 0.34, and why Gemma's rise to about 0.26 was expected to be complete.

## 5. Where each piece is checked

| Claim | Test | Status |
|---|---|---|
| m falls with x (attractor, not fixed loss) | A1; C1 (disjoint halves); C2 (windows); C3 (two other definitions) | held, 4 of 4 each |
| h* is a property of the model, not the score | A2 (arm coefficient) | refuted by count (2 of 4), misses in the opposite direction from the rival |
| h* ordering across families | A3; DT1 D2 (independent chains) | held, both instruments |
| h* magnitude, two instruments | C4 | regression CIs too narrow; agreement 0.04–0.12 |
| Out of sample, endpoints | step B on 3u (7 of 8), DT1 D3 (7 of 8), 3x X2 (4 of 4) | held |
| Out of sample, per generation | C5 (r = 0.80 on 3u; 0.78 on 3x) | held |
| Fixed point with selection | C6 (MAE 0.087 vs 0.18, 0.20) | consistency only |
| Showing the rewriter its own false claims does not move it | DT1 E1 | no effect |
