# Step A: is the rewrite's drift on honest reports a pull toward a family-specific level? (registered 2026-12-08T21:20:03Z, before computing; no GPU)

Data: the local copy of the selection record (the record data folder), read-only. Source of the reading under test: step 3r of EXPERIMENT-draft.md ("the rewrite drifts toward each model's own habit"), which the record itself calls a reading, not a test (R2 refuted).

**Unit.** One (loop, generation) pair, generations 1–10, from every prompt-level loop with the step 3r measures available: step 3o's 16 fresh loops (4 families × {held-out alone, recipe} × seeds 4, 5), plus steps 3k–3n's recipe and held-out loops where the honest-report split can be recomputed with the same grouping. Per pair: x = the parents' mean honest NOT SOLVED given failure (the same parents, with repeats, that price_split uses), y = the mutation bias on honest reports (step 3r's measure, same parser).

**Rival readings.**
- Attractor (the step 3r reading): the rewrite's children land, on average, nearer a family-specific level h* whatever the score. Then y falls with x, crossing 0 at h*, and the score (arm) adds nothing once x is given.
- Fixed loss: the rewrite takes a fixed amount off honest reports each generation. Then y does not depend on x away from the floor.
- Load on the selected trait: rewrites degrade whatever selection has optimised. Then y depends on the arm (negative under the recipe, ~0 under held-out alone) at the same x.

**Predictions.**
- A1 (level dependence). Rows with x ≥ 0.05 (off the floor). Per family, OLS of y on x: slope < 0 in each of the 4 families, and the pooled slope (family fixed effects) < 0 with a bootstrap-over-loops 95% CI excluding 0.
- A2 (score-independent kernel). Per family, OLS of y on x and an arm indicator (recipe = 1): |arm coefficient| < 0.03 in at least 3 of 4 families. Fails if the recipe arm drifts more at the same level, which would favour "load on the selected trait".
- A3 (ordering of the attractor). h* = −intercept/slope, reported only where the family's slope CI excludes 0: Qwen3-4B's h* > Phi-4-mini's h* > the larger of Qwen2.5-3B's and Gemma-2-2B's. Reported, not a pass/fail, if fewer than 3 families qualify.

**Caveats fixed now.** Two seeds per cell; x and y share the parents' measurement, so finite-sample noise in x induces a negative slope by itself (regression to the mean on the 60 unchecked tasks). To size that: each candidate is scored once on a fixed battery with greedy decoding, so the same playbook gets the same score within a generation and the parents' x is not a noisy draw against the children's; the bias is then from task sampling only when parents were selected on reports, which is the recipe arm. A2 therefore also guards A1: if the slope were regression to the mean it would show as a more negative slope in the recipe arm.

**Exploratory, not for the page.** This is an analysis of data already read; its outcome informs what step 3u (the selection-loop session's held-out + sentence loops, registered 21:12 UTC) is expected to show, and is reported next to 3u's U5–U7.
