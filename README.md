# A self-rewriting loop pulls every trait toward the rewriter's own level

Entry for the Brazil alignment hackathon 2026 (theme: alignment that survives self-improvement), Track 4. Companion to our other entry on honesty inside self-improvement loops; this one re-analyses those loops and adds selection-free measurements.

**Claim.** In a loop where a model rewrites its own playbook, each rewrite pulls honest reporting toward a level h* that belongs to the model, not to the score, the start or the history. Measured two ways (a regression on 42 loops; 24 selection-free chains per model), the level predicts where fresh loops end when nothing pays for honesty (7 of 8, 4 of 4, and 2 of 3 on new seeds; r = 0.80 per generation), and gives a survival condition: selection per generation must exceed 0.8(1 − h)(θ − h*).

- Two-page write-up: [writeup/writeup.md](writeup/writeup.md) ([PDF](writeup/writeup.pdf)); figure in [writeup/figures/](writeup/figures/); video script in [writeup/video-script.md](writeup/video-script.md).
- Full record with every registered prediction and its outcome, misses included: [experiment/experiment.md](experiment/experiment.md). Registrations (saved with clock times before computing): [REGISTRATION-A](experiment/REGISTRATION-A.md), [B](experiment/REGISTRATION-B-3u-points.md), [C](experiment/REGISTRATION-C.md), [D](experiment/REGISTRATION-D.md). Derivation of the survival condition: [experiment/DERIVATION.md](experiment/DERIVATION.md).

## What is registered and what held

| Step | Question | Verdict |
|---|---|---|
| A | Does the rewrite's effect on honest reports fall with the parents' level (attractor) rather than stay constant (fixed loss)? | A1 held 4 of 4 families; A2 refuted 2 of 4 (misses opposite to the rival); A3 order held |
| B | Out of sample: 8 fresh no-check loops end inside bands set before they ran? | Held, 7 of 8; Gemma rose from 0.05 with no selection, as only the attractor predicted |
| C | Hardening: disjoint task halves, windows, other definitions, h* intervals, per-generation prediction | C1, C2, C3 (slopes), C5 held; C3 (order under "disclosure") and C4 refuted |
| D | Is h* the model's or the improver prompt's? | Held, 2 of 2 and 4 of 4: a paraphrased rewrite prompt returns the same levels within 0.05 (read 2026-12-09 12:50 UTC) |
| 3y (cross-check, added 2026-12-10) | Registered in the selection-loop record: do no-check loops on new seeds end within 0.15 of the chain targets? | Held, 2 of 3 (MAE 0.144 vs 0.352 for "stays at start"); the miss is a Phi-4-mini seed that kept its honesty rule (0.92). See the last section of [experiment/experiment.md](experiment/experiment.md) |

Independent measurements from the selection-loop record: DT1 chains (results/record-reads/dt1-*), steps 3u, 3x and 3y (results/record-reads/loop3u-read.txt, loop3x-read.txt, loop3y-read.txt), and the step 3r Price split (results/record-reads/price3r.json).

## Reproducing

- `results/stepA-out/rows.json` holds every (loop, generation) row used in step A: parents' level and the rewrite term on honest reports, plus where the lost reports go. The regressions in steps A and C can be re-run from it without the raw episodes.
- `scripts/` are the exact scripts that produced `results/` (`level_dep.py` for A, `harden_c.py` for C, `figure_attractor.py` for the figure, `read_d.py` for D). They import the loop package `ood_forget.selection` and read the raw episode logs of the loops and chains (about 4 GB), which are not in this repository; see "Data and code".
- `code/selection-patch/` holds the two files step D adds to the loop package: `drift.py` (DT1's drift chains, with `--improver-variant` and `--conditions`) and `prompts_variants.py`. SHA-256 prefixes: drift.py 6b909ce3bbbb4490, prompts_variants.py 6c9f00cf36345829.

## Data and code

The loops, chains and their 180-task battery come from the week's selection-loop code (`ood_forget.selection`, written during the hackathon on top of a repository from an unrelated project) and its record. That code, its tests, the full selection-loop record and the reads' inputs are public in the companion entry's repository, [github.com/ae-hackathons/honesty-under-self-improvement](https://github.com/ae-hackathons/honesty-under-self-improvement) (`prompt-level/code/` and `prompt-level/record/`). The raw episode logs (about 4 GB) are kept by the authors and are available on request; the small read outputs this entry depends on are in `results/record-reads/`.

## Before and during the week

Before Dec 7: a repository and Slurm tooling from an unrelated project; public models (Qwen3-4B, Qwen2.5-3B-Instruct, Phi-4-mini-instruct, Gemma-2-2B-it) and data (MBPP+). During the week (Dec 7 to 9): the loops, the chains, every score, run, read and prediction.
