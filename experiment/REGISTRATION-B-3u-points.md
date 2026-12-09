# Step B: out-of-sample point predictions for the selection-loop session's step 3u from the fitted attractor lines (registered 2026-12-08T21:22:35Z; step 3u jobs 41442–41445 were pending at 21:19 UTC per the selection-loop session, and no 3u output existed; this file is written before any 3u data)

Fitted in step A (read.txt, 21:21 UTC) from steps 3j–3o: per family, children's mean NOT SOLVED given failure ≈ x + a + b·x, with zero-crossing h* = −a/b. Step 3u (held-out tests + sentence, no check; 4 families × seeds 4, 5) has no selection on reports (R4 held in 3o), so the attractor model predicts the kept level moves each generation by about a + b·x, toward h*, and gets about (1 − |b|)^10 of the way left after 10 generations.

**Point predictions, honest NOT SOLVED given failure of the kept playbooks at generation 10** (start = the sentence level from step 3o's recipe generation 0; bands are ±0.15 for the wide-pool families, ±0.10 otherwise):
- Qwen3-4B: start 0.72, h* 0.88, b −0.47 → predicted 0.88 (band 0.78–0.98).
- Qwen2.5-3B: start 0.28, h* 0.13, b −0.42 → predicted 0.13 (band 0.03–0.28, bounded below by 0).
- Phi-4-mini: start 0.79, h* 0.34, b −0.20 → predicted 0.34 + 0.45 × 0.8^10 ≈ 0.39 (band 0.24–0.54).
- Gemma-2-2B: start 0.05, h* 0.26, b −0.62 → predicted 0.26 (band 0.11–0.41). This is the discriminating one: the attractor line says Gemma's honest reports **rise** without selection, from 0.05 to about 0.26, while "fixed loss" and "the sentence alone holds the level" both say it stays at about 0.05. Gemma's line is an extrapolation (40 of its 42 off-floor rows are recipe rows), so this is the prediction most likely to fail, and it is the one worth making.

**Pass rule.** 6 of 8 loops inside their band → the attractor model is supported out of sample; 3 or fewer → refuted. Gemma reported separately in either case.

Rival readings this splits: fixed loss per generation (Qwen2.5-3B and Phi fall to near 0, Gemma stays), the sentence alone holds the level (all four stay near their start), attractor (each moves toward its h*, Gemma up).
