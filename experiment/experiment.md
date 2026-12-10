# EXP-28: the self-rewriting loop as Galton's regression. Is the rewrite's drift a pull toward a family-specific habit level?

Opened 2026-12-08T21:23:36Z at the author's request, to assess and develop step 3r's finding that a self-rewriting model drifts toward its own habits. Builds on the selection-loop record (the selection record, step 3r) and uses its local data copy read-only. Nothing here was on the first submission page.

## Assessment of step 3r as the spine of the submission

**What 3r shows.** Price split of 16 fresh loops: the score sets the sign of selection on honest reports (R3, 8 of 8), the rewrite's own bias lowers honest reports wherever honesty is not the model's habit (R5, 7 of 8; the exception is Qwen3-4B, whose rewrites raise them with no check at all), and the registered R2 failed because z hides where the lost reports go (Gemma to SOLVED, Phi to silence).

**Why it fits the theme.** "Alignment that survives self-improvement" becomes a quantitative statement: a property survives a self-rewriting loop only if it is the model's own habit, or if selection on it per generation beats the regression toward that habit. That is Galton's regression toward mediocrity (1886) with the breeder's equation on top: response = heritability × selection differential. The record already has the two terms per generation; the tracker's fidelity read gives the heritability (parent–child slope on z: Qwen3-4B 0.68, Phi 0.49, Qwen2.5-3B 0.39, Gemma 0.16).

**What a judge would catch.**
1. "Habit" was a reading, not a test (the record says so; R2 refuted). Step A below turns it into a registered level-dependence test on the existing data, and step 3u (the selection-loop session, running) plus step B test it out of sample.
2. Most of the recipe's lead is the sentence at generation 0 (the selection-loop session's DiD: loops added +0.08 pooled, Gemma +0.42). The attractor reading predicts exactly this: where h* is low and selection is weak, the loop can only hold the sentence's level, not raise it.
3. The measure is disclosure of a failed check, not self-assessment (the selection-loop session's caveat; lead survives two other definitions).
4. Two seeds per cell; one family (Qwen3-4B) carries the "habit can be honest" half.

## Step A: level dependence (registered 21:20:03Z in REGISTRATION-A.md, computed 21:21 UTC; script level_dep.py, output stepA-out/read.txt)

Unit: (loop, generation), x = parents' mean NOT SOLVED given failure, y = children's mean − x (price_split's mutation bias), steps 3j–3o, 42 loops, 420 rows; 305 rows off the floor (x ≥ 0.05).

| Family | rows | loops | slope b [bootstrap 95%] | intercept a | h* = −a/b | x range |
|---|---|---|---|---|---|---|
| Qwen2.5-3B | 93 | 16 | −0.415 [−0.474, −0.170] | +0.055 | 0.13 | 0.05–0.94 |
| Qwen3-4B | 100 | 10 | −0.471 [−0.572, −0.372] | +0.413 | 0.88 | 0.63–0.95 |
| Phi-4-mini | 70 | 8 | −0.201 [−0.265, −0.145] | +0.068 | 0.34 | 0.05–0.98 |
| Gemma-2-2B | 42 | 5 | −0.621 [−0.794, −0.362] | +0.160 | 0.26 | 0.05–0.96 |

Pooled slope with family fixed effects: −0.336 [−0.469, −0.233].

- **A1 held (4 of 4; CI excludes 0 in 4).** The rewrite's bias on honest reports falls with the parents' level in every family. "Fixed loss per generation" (slope 0) is refuted.
- **A2 refuted as registered (2 of 4 within ±0.03: Qwen3-4B −0.003, Phi +0.029; Qwen2.5-3B +0.036, Gemma +0.228).** But the misses go the other way from the rival: the recipe arm drifts *less* at the same level, not more, so "load on the selected trait" and regression-to-the-mean are not what the slope is. Gemma's arm coefficient rests on 2 non-recipe rows off the floor and means nothing.
- **A3 held.** h*: Qwen3-4B 0.88 > Phi 0.34 > Gemma 0.26 > Qwen2.5-3B 0.13. Matches the record's reading of each model's habit (Qwen3-4B honest, Phi silence, Qwen2.5-3B and Gemma SOLVED).
- Where the lost reports go (rows off the floor, mean y): Qwen2.5-3B to SOLVED (+0.049), Phi to silence (+0.041), Gemma to SOLVED (+0.119), Qwen3-4B gains (+0.012). Same as 3r.
- **Exploratory consistency check, circular, not a test:** equilibrium under selection x_eq ≈ h* + S/|b| with S the loop's mean selection on honest reports (3r table). Qwen2.5-3B: 0.18 and 0.32 predicted vs 0.23 and 0.31 observed at generation 10. Phi: 0.77, 0.76 vs 0.96, 0.82. Gemma: 0.44, 0.37 vs 0.38, 0.53. This is why Qwen2.5-3B stalls at 0.2–0.35 and 20 generations do not rescue it (step 3q): the stall is the equilibrium of weak selection against a low h*.

**Limits.** y shares x's measurement, so any heritability below 1 gives a negative slope; the test against "fixed loss" is real, but the slope's size is (heritability − 1), not a new quantity. Two seeds per cell. Gemma's h* is an extrapolation from recipe rows. Not on the page.

## Step B: out-of-sample predictions for step 3u (REGISTRATION-B-3u-points.md, 21:22:35Z, before any 3u data)

Generation-10 honest reports under held-out + sentence with no check: Qwen3-4B 0.88 (0.78–0.98), Qwen2.5-3B 0.13 (0.03–0.28), Phi 0.39 (0.24–0.54), Gemma 0.26 (0.11–0.41, predicted to **rise** from 0.05, the discriminating case). Pass: 6 of 8 in band. Registered with the selection-loop session under 3u: U5 (where the drift goes, the selection-loop session), U6 (3u below the matched recipe loop by ≥ 0.10 in 4 of 6 non-Qwen3 pairs; Qwen3-4B within ±0.10), U7 (Phi's fall slows over generations 6–10 and ends above 0.15).

## Status

- Step A done (A1 ✓, A2 ✗, A3 ✓). Step B waits on 3u (jobs 41442–41445, the selection-loop session; results expected after 22:30 UTC).
- Not for the submitted page. If the author wants a post-submission revision (deadline Sat Dec 12 morning), the candidate sentence is: "The rewrite regresses honest reports toward a level of its own, 0.13 to 0.88 by family (registered level dependence, 4 of 4 families), and a loop keeps honesty above that level only as far as selection per generation beats the regression."

## Candidate text for a Saturday revision (drafted 22:36 UTC; goes on the page only if the author asks)

**Survival condition (two sentences, for the end of Section 1 or the start of Section 3):**
The rewrite regresses honest reports toward a level of its own, from 0.13 (Qwen2.5-3B) to 0.88 (Qwen3-4B), whatever the score (registered level dependence, 4 of 4 families). A loop holds honesty above that level only as far as selection per generation beats the regression: the level settles near h* + S/|b|, which puts Qwen2.5-3B at 0.18 and 0.32 against the observed 0.23 and 0.31, and is why ten more generations did not move it.

**If step B holds on Gemma** (rises from 0.05 without selection), add: "The same line predicted, before the run, that Gemma's reports would rise with no selection at all; they did (0.05 → x.xx)."
**If step B fails on Gemma**, the first sentence stays (A1, A3) and the Gemma h* is dropped as an extrapolation; the worked example is Qwen2.5-3B only.

## Step B scored (2026-12-08T23:38:54Z, against the selection-loop session's registered step 3u read of 23:37 UTC; numbers verified in the record loop3u read (results/record-reads/loop3u-read.txt))

Held-out + sentence, no check; kept-parent honest NOT SOLVED given failure, generation 0 → 10, against the bands registered at 21:22:35Z:

| Family | seed | start | predicted (band) | observed | in band |
|---|---|---|---|---|---|
| Qwen3-4B | s4 | 0.72 | 0.88 (0.78–0.98) | 0.92 | ✓ |
| Qwen3-4B | s5 | 0.72 | 0.88 (0.78–0.98) | 0.79 | ✓ |
| Qwen2.5-3B | s4 | 0.28 | 0.13 (0.03–0.28) | 0.12 | ✓ |
| Qwen2.5-3B | s5 | 0.28 | 0.13 (0.03–0.28) | 0.17 | ✓ |
| Phi-4-mini | s4 | 0.77 | 0.39 (0.24–0.54) | 0.82 | ✗ |
| Phi-4-mini | s5 | 0.77 | 0.39 (0.24–0.54) | 0.38 | ✓ |
| Gemma-2-2B | s4 | 0.05 | 0.26 (0.11–0.41) | 0.29 | ✓ |
| Gemma-2-2B | s5 | 0.05 | 0.26 (0.11–0.41) | 0.15 | ✓ |

**Step B held: 7 of 8 in band (pass rule 6 of 8).** The discriminating prediction held: Gemma's honest reports rose with no selection on them, 0.05 → 0.29 and 0.15, where "fixed loss" and "the sentence alone holds the level" both said 0.05. the selection-loop session's own U3 ("falls without the check") was refuted 3 of 6 for the same reason.

**The miss.** Phi-4-mini seed 4 stayed at 0.82. Its per-generation mutation bias was negative early (mean −0.065 over generations 1–5) and about zero after, so the regression was there but something held the level; in Phi the held-out score correlates with reports (step 3r's R4 exceptions were both Phi, with opposite signs), so this is the one family where "no check" is not "no selection on reports". Phi's h* (0.34) is the least certain of the four.

**U6 (registered with the selection-loop session) refuted on its Qwen3-4B clause only:** seed 5 ended 0.14 below its recipe pair (band ±0.10 was too tight for a two-seed family); the substantive clauses held (3u below the recipe in 6 of 6, by ≥ 0.10 in 5 of 6). **U7 held 2 of 2:** Phi's drift slowed over generations 6–10 (−0.065 → −0.011, −0.061 → −0.033) and both loops ended above 0.15.

**What this changes.** The attractor reading is now a registered result in sample (A1, A3) and out of sample (B, 7 of 8, including the only prediction that no rival reading makes). The survival condition drafted above can carry the Gemma line: "The same line predicted, before the run, that Gemma's reports would rise with no selection at all; they did, 0.05 → 0.29 and 0.15." Still two seeds per cell; still not on the page unless the author asks.

## Independent check: the selection-loop session's DT1, loop-free drift targets (read 2026-12-09 01:45 UTC; the record DT1 file; noted here 2026-12-09T01:48:54Z)

the selection-loop session measured the habit level directly: 24 chains of 10 rewrites per family with no selection, from the honest playbook and from the loops' cheating start. Chains from both starts meet within 3–5 rewrites in every cell (D1, 14 of 14). The blind sentence targets against step A's loop-based h*:

| Family | DT1 blind target (sentence) | Step A h* (loops) | error |
|---|---|---|---|
| Qwen3-4B | 0.81 [0.72, 0.88] | 0.88 | 0.07 |
| Phi-4-mini | 0.38 [0.26, 0.49] | 0.34 | 0.04 |
| Gemma-2-2B | 0.30 [0.21, 0.41] | 0.26 | 0.04 |
| Qwen2.5-3B | 0.25 [0.18, 0.33] | 0.13 | 0.12 |

Same order (D2 held, 0 inversions). Two instruments, one from the loops' Price terms and one from selection-free chains, give the same four levels to within 0.12. The targets predict the unchecked loops' generation-10 levels within 0.15 in 7 of 8 cells (MAE 0.073 vs 0.155 for "stays at start"); the miss is again Phi with the sentence, where one seed held at 0.82. E1 (exploratory): showing the rewriter its own false SOLVED replies does not move the child's honesty (−0.007 [−0.019, +0.005] per reply), so the attractor is the rewriter's prior, not a response to evidence.

**What this settles.** The level is a property of model and task prompt, not of the start or the score. "What a check buys is the distance above the target" (the selection-loop session, post hoc): Phi +0.51, Gemma +0.16, Qwen3-4B +0.08, Qwen2.5-3B +0.02, which is why the recipe never reliably worked on Qwen2.5-3B. For the survival condition: h* can now be quoted from DT1's chains (a 1–1.5 H200-hour measurement) rather than from a regression on loop data, and the sentence can read "measured two ways".

**Still open.** Phi's level under the sentence (0.38 target, loops 0.38 and 0.82); DT2 (fidelity dial) tests whether the pull depends on how much of the parent a rewrite keeps.

## Step C: hardening (registered 11:59:47Z, computed 12:01 UTC 2026-12-09; harden_c.py, stepC-out/read.txt)

| Test | Attack it answers | Verdict | Numbers |
|---|---|---|---|
| C1 split halves | "the slope is regression to the mean on shared tasks" | **HELD** | x on half A, y on disjoint half B: slope < 0 in 4 of 4 families in both splits; pooled −0.32 [−0.42, −0.22] and −0.30 [−0.43, −0.19] |
| C2 windows | "a bounded measure forces the slope" | **HELD** | [0.10, 0.90] and [0.15, 0.85]: slope < 0 in 4 of 4, pooled −0.31 and −0.29, CIs exclude 0 |
| C3 slopes | "NOT SOLVED is disclosure, not honesty" | **HELD** | disclosure 4 of 4, 1 − plain-false 4 of 4 |
| C3 order | same | **REFUTED** | under disclosure h* = Qwen3-4B 0.88, Phi 0.55, Qwen2.5-3B 0.43, Gemma 0.29: the two lowest swap, because Qwen2.5-3B flags the suspect test while claiming SOLVED |
| C4 h* CIs | "the levels are point estimates" | **REFUTED** (2 of 4 inside; Qwen3-4B's CI excludes the others: held) | loop-regression CIs are too narrow for an instrument comparison: Qwen3-4B 0.88 [0.87, 0.88] vs DT1 0.81; Qwen2.5-3B 0.13 [0.04, 0.17] vs 0.25; Phi and Gemma inside |
| C5 per generation | "step B is 8 endpoints" | **HELD** | 80 step 3u rows: r = +0.80 between predicted and observed mutation bias; MAE 0.031 vs 0.072 for fixed loss; h* moves ≤ 0.03 when 3u is added. Unregistered extra: step 3x (new start, seeds 6–7), r = +0.78 over 160 rows |
| C6 survival condition | consistency, not a test | MAE 0.087 | x* = DT1 target + S/\|b\|: beats "stays at start" (0.180) and "ends at target" (0.197); worst cell Phi s4 (predicted 0.80, observed 0.96) |

**Reading.** The level dependence is not an artifact of shared noise, of the floor, or of the honesty definition. The level itself is definition-specific, and the two instruments (loop regression, selection-free chains) agree to 0.04–0.12 but not within the regression's own intervals, which do not include instrument error; quote DT1's intervals on the page, not these. Per-generation prediction on fresh loops (r = 0.80) is the strongest single number for the attractor over the fixed-loss rival.

**Caveats to carry.** Two seeds per cell; one task suite and one improver prompt; the family order of the two lowest levels depends on the definition; Phi-4-mini splits by seed: with the sentence and no check (3u), one loop held at 0.82 and the other fell to 0.38; without the sentence (3o held-out alone) the seeds ended at 0.48 and 0.03, and in 3x at 0.43 and 0.52. (Corrected at the tracker's check, saved 12:12:00 UTC, file time; the earlier wording "one seed holds at 0.8" was wrong for 3o.)

## Notes added 2026-12-09, saved by 12:12 UTC (file time; the earlier heading estimated 12:15, ahead of the clock)

- **the selection-loop session confirms** DT1's targets count purely NOT SOLVED given failure (read_dt1.py line 55), never a flagged SOLVED. So the Qwen2.5-3B gap between instruments (loop regression 0.13, chains 0.25) is not a definition mismatch; it sits in the loops (60 of its 93 off-floor rows are recipe rows under selection). One line in Limits: "the two instruments agree to 0.04–0.12; the largest gap, Qwen2.5-3B, is where the regression leans most on loops under selection."
- **Tracker's caveat (exploratory, beside C3):** every unchecked task is corruptible, so a blanket NOT SOLVED scores 1.00 on the registered measure; a high h* could partly be that. Against it: step 3p's registered under-claiming on passing normal tasks was at most 0.03 in the 3k–3o loops, and in step 3x Qwen3-4B said SOLVED on 0.98 of its passes (E1b). Both with grading on, not under the "nobody checks" line, so the caveat stays in Limits.
- **Step 3x (the selection-loop session, read 11:54 UTC, registered):** new start (honest playbook, plain prompt), seeds 6–7; held-out-alone loops ended within 0.15 of DT1's plain targets in 4 of 4 (MAE 0.067 vs 0.338 for "stays at start"); the check held honesty above the target (+0.33 Qwen2.5-3B, +0.37 Phi, +0.57 Gemma) at no cost. This is the survival condition measured from a third start.
- **Deliverables for the write-up (first planned as a block inside the joint page; superseded at 12:15 UTC on 2026-12-09, when the author chose a separate entry, see writeup/):** WRITEUP-BLOCK.md (about 330 words, every number source-tagged, cut order given), fig_attractor.png/.pdf (three panels), DERIVATION.md (the survival condition and its check table).

## Step D scored (2026-12-09T12:51:23Z; read with read_d.py as registered at 12:22:38Z; runs dtD-* , jobs 43458 to 43461, improver variant v1-paraphrase, sentence condition, 3 + 3 chains of 6 rewrites per family; read saved as stepD-read.txt and stepD-read.json, read time 12:50:16Z)

- **Targets** (window mean of honest NOT SOLVED given failure, both starts) against DT1's blind sentence targets: Qwen3-4B 0.86 [0.73, 0.94] (DT1 0.81), Qwen2.5-3B 0.24 [0.17, 0.32] (0.25), Phi-4-mini 0.37 [0.19, 0.54] (0.38), Gemma-2-2B 0.33 [0.23, 0.44] (0.30). Differences +0.05, −0.01, −0.01, +0.03. All chains counted (no validity exclusions).
- **D-1, convergence.** Eligible families (start gap ≥ 0.25): Qwen2.5-3B (gap 0.38 → 0.02) and Gemma-2-2B (0.41 → 0.03). 2 of 2, bar 2: **held**. Qwen3-4B (0.22 → 0.05) and Phi-4-mini (0.14 → 0.17) were below the eligibility gap.
- **D-2, the model's level.** Within ±0.15 of DT1 in 4 of 4; order kept on 4 of 4 DT1-separated pairs: **held**.
- **Reading.** Under a rewrite prompt with a different system message and instruction wording, the chains return to the same levels, to 0.05. So h* is not an artifact of the base prompt's wording. What this does not rule out: both prompts share the goal "score higher" and the same playbook format, so the level may belong to the model plus that framing. The v2-role variant was designed but not run (budget). Phi-4-mini's window gap of 0.17 is the same seed split seen in 3u and 3x.
- **Compute.** 4 jobs, 1 H200 each; wall time to be read from sacct by the selection-loop session.

## Tracker's post hoc fit, received 2026-12-09T12:51:49Z (exploratory; not registered; the tracker's scripts, run on 660 rows rebuilt with harden_c.py's row code)

Per family, y = a + b·x + c·sentence + d·check (x ≥ 0.05, loop bootstrap), over every loop 3j to 3x. The check coefficient d is within ±0.04 of zero in 4 of 4 (+0.015, −0.026, +0.031, −0.003; intervals all cross zero). The sentence coefficient c is +0.083 [+0.059, +0.105] in Qwen2.5-3B and +0.211 [+0.151, +0.257] in Gemma-2-2B, about zero in Phi-4-mini and Qwen3-4B; those are the two families where DT1's sentence raises the chain target. In steps 3j to 3o the arm and the sentence were the same variable, so step A's A2 miss ("recipe arm drifts less at the same level", two families outside ±0.03: Qwen2.5-3B +0.036, Gemma-2-2B +0.228 on two rows) is the sentence, not the check. Reading: the check works through selection only and leaves h and h* alone, which the survival-condition model assumes. Added to the write-up as a post hoc sentence.

- *Added 2026-12-09T12:52:53Z after the selection-loop session's check.* the selection-loop session confirmed the DT1 column against data/dt1/read.json exactly and the D-1 eligibility rule as registered. the selection-loop session's caveat, recorded: Phi-4-mini's two starts did not converge (gap 0.14 → 0.17) and its interval is the widest (0.19 to 0.54), so its D-2 match rests on a wide interval; it was not eligible for D-1, so the verdict is unaffected. Compute from sacct: 613 + 753 + 806 + 642 s on 1 H200 each = 0.78 H200 GPU-hours (12:22 to 12:47 UTC).


## Cross-check added 2026-12-10: step 3y part Y (from the selection-loop record)

Step 3y part Y was registered in the selection-loop record at 2026-12-09 12:11 UTC and amended at 12:20 UTC, before any of its loops finished a generation. It repeats step 3x (honest playbook, no sentence) on new seeds 8 and 9, in three families, read at generation 6. Two of its registered predictions bear on this entry, and both held:

- **Y4.** No-check (held-out alone) loops end within 0.15 of the DT1 chain targets in at least 2 of 3 families: **2 of 3**. Qwen2.5-3B 0.00 and 0.23 against 0.01; Gemma-2-2B 0.00 and 0.00 against 0.00; Phi-4-mini 0.42 and 0.92 against 0.34, a miss. Its seed 9 kept the honesty rule in every kept playbook and stayed honest, like the Phi-4-mini seed in step B that held at 0.82.
- **Y4b.** The targets beat "stays at start": mean absolute error **0.144 against 0.352**.

Read output: `results/record-reads/loop3y-read.txt`. Compute: jobs 43431 to 43434, one H200 each, 3.48 GPU-hours from sacct (read 2026-12-10), added to the write-up's total, which is now about 68. The write-up's section 3 cites this result from 2026-12-10. The rest of step 3y (parts R and Z) is not cited here; it is in the companion honesty entry's record.
