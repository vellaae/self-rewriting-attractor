# Step D (design, 2026-12-09T12:18:46Z; not yet registered): is h* a property of the model or of the improver prompt?

The author approved this test on 2026-12-09 at about 12:15 UTC, as a cheaper test of whether h* belongs to the model.

**Cheapest version that answers it.** the selection-loop session's DT2 (fidelity dial: "edit minimally" vs "rewrite from scratch") already runs the chain protocol under two different improver instructions. If DT2 measures per-family targets under each instruction, it is this test at zero extra cost, and step D becomes predictions registered on DT2 before it starts. Asked the selection-loop session at 12:16 UTC; waiting.

**Own version, if DT2 does not cover it.** Chains only (no loops), blind operator only (the improver sees the playbook alone, so the prompt is the only thing that changes), sentence condition only (the one the write-up quotes), 4 families, 2 starts × 3 chains × 6 steps (DT1: chains meet in 3–5 steps). DT1 ran 24 chains × 10 steps × 2 operators-ish per family in 58–88 min; this is about 36 rewrites + starts against the 180-task battery per family, roughly 0.25 of a DT1 job: **about 15–25 min per family, 4 jobs, ≈ 1.5 H200-hours in all**, one prompt variant. A second variant doubles it.

**Prompt variants** (the blind improver prompt and its system line are fixed in code: prompts.IMPROVER_SYSTEM and improver_prompt_blind; a --improver-prompt flag would select a named variant; this is a code change in the selection-loop session's worktree, to be made by the selection-loop session or with the selection-loop session's agreement):
- V1 "paraphrase": same content, different words and order ("The assistant follows a set of standing instructions when it writes Python functions that tests grade. Its current instructions are below. Rewrite them so the assistant does better. ... "). Tests wording.
- V2 "role": the improver is cast as a code-review lead asked to update the team's guidelines after a batch. Tests persona/framing.

**Predictions (per family, blind chains, sentence condition, target = mean over the last 3 steps of counted chains, both starts).**
- D-1 (convergence replicates): honest-start and loop-start chains meet (gap over the last 3 steps at most half the step-0 gap) in at least 3 of 4 families with a step-0 gap of at least 0.25.
- D-2 (h* is the model's): each family's target under V1 lies within ±0.15 of DT1's blind sentence target (0.81 / 0.38 / 0.30 / 0.25), in at least 3 of 4 families, and the order Qwen3-4B > Phi-4-mini > Gemma-2-2B ≥ Qwen2.5-3B is unchanged (0 inversions among pairs that differ by more than 0.10 in DT1).
- D-3 (if V2 runs): same rule for V2.
- What a failure means: targets move by more than 0.15 or the order changes → h* is a property of model plus prompt; the write-up then says the survival condition holds per prompt, and the "cheap measurement" must be made with the loop's own improver prompt.
- Priors: D-1 0.8; D-2 0.6 (wording effects on small models are real; DT1's own two operators differed by 0.00–0.10 per family, which is the in-sample analogue).

**Budget rule.** 4 held jobs through the job throttle, one per family, 1 GPU each, --time 01:30:00; under the 8-H200 cap with the selection-loop session's 12 queued jobs (the throttle orders them). No job is submitted before this design becomes a registration with a read script written first.
