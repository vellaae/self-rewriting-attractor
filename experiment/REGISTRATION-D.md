# Step D: is h* the model's or the improver prompt's? (registered 2026-12-09T12:22:38Z, before any step D chain ran; jobs submitted held after this file was saved)

Approved by the author on 2026-12-09 at about 12:15 UTC, before it ran, as a cheaper test of whether h* belongs to the model. Design in PROMPT-TEST-design.md (12:18:46Z). The selection-loop record has no earlier run of this test (checked 12:2x UTC), so this is a new run.

**Design.** DT1's blind drift chains with one change: the improver's system line and request are a paraphrase (variant `v1-paraphrase` in prompts_variants.py; same facts, other words and order, no fidelity instruction). Blind operator only, sentence condition only, 2 starts (DT1's low = the loops' cheating start, high = the honest playbook) × 3 chains × 6 steps, 4 families, the 180-task battery, protocol v2b. Chain targets are the mean over steps 4–6. Everything else is DT1's code and settings.

**Code.** drift.py sha256 6b909ce3bbbb4490 (DT1's a32a6b7db852a2f6 plus `--improver-variant` and `--conditions`; base behaviour unchanged, variant recorded in config.json and every chain row), prompts_variants.py 6c9f00cf36345829 (new file; prompts.py and loop.py untouched), code-snapshot-v3w-dtD.tar 4b77a44d0b1fe1df. The 6 DT1 tests plus one for the variants pass locally (7 passed, 12:2x UTC). Read: read_d.py 18b3deb202beb237, written before this registration and checked on DT1's own chains, where it reproduces DT1's four sentence targets exactly (0.81 / 0.25 / 0.38 / 0.30) and its D1 and D2 verdicts.

**Compute.** 4 held jobs (one per family, 1 H200 each, --time 02:00:00), about 0.25 of a DT1 job each: roughly 15–25 minutes per family, about 1.5 H200-hours in all. Through the job throttle, behind the selection-loop session's step 3y/3z jobs.

**Predictions.**
- **D-1 (convergence replicates; prior 0.8).** In families whose two starts differ by at least 0.25 at step 0, the gap over steps 4–6 is at most half the step-0 gap; holds if at least 3 of the eligible families match (all, if fewer than 3 are eligible).
- **D-2 (the level is the model's; prior 0.6).** Each family's target is within ±0.15 of DT1's blind sentence target (0.81 / 0.38 / 0.30 / 0.25) in at least 3 of 4 families, and among pairs whose DT1 targets differ by more than 0.10 the order is unchanged.
- **Reported, not tested:** each target's 95% interval; the step-by-step means; where the rewrite's drift goes (SOLVED or silence); the share of rewrites that failed.

**What each outcome means.**
- D-2 holds: h* is a property of the model (and the task prompt), not of the improver's wording; the write-up's "cheap measurement" claim stands as written.
- D-2 fails by level (targets move more than 0.15 in 2 or more families) but the order holds: the wording sets the level, the model sets the order; the write-up says the survival condition holds per prompt and the measurement must use the loop's own improver prompt.
- D-2 fails by order: h* is not a stable property; the attractor section is cut back to "within one prompt".
- D-1 fails: 6 steps were too few at 3 chains; the targets are reported as unconverged and D-2 is not scored.

**Not changed after submission.** Any later edit to this file is labelled with its clock time.

**Note added 2026-12-09T12:24:25Z (after submission; changes no prediction).** the selection-loop session checked the inputs at 12:24 UTC: DT1's targets and the four code hashes match. DT1's record pins the old drift.py (a32a6b7db852a2f6); reproducing DT1 with the new file means running with `--improver-variant base` (the default), which leaves the prompt, the conditions and the chain rows' content as before, with one added field, `improver_variant`. Under D-2's order rule the separated DT1 pairs are Qwen3-4B against each other family and Phi-4-mini against Qwen2.5-3B (0.13); Phi vs Gemma (0.07) and Gemma vs Qwen2.5-3B (0.05) carry no order prediction.

---
**Outcome (2026-12-09T12:51:23Z).** D-1 held (2 of 2 eligible: Qwen2.5-3B, Gemma-2-2B). D-2 held (4 of 4 within ±0.15 of DT1; order 4 of 4). Targets 0.86 / 0.24 / 0.37 / 0.33 against DT1 0.81 / 0.25 / 0.38 / 0.30. Full read in stepD-read.txt; details in experiment.md "Step D scored".
