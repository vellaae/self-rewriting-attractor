# Voiceover for the 3-minute film (attractor entry)

Read in your own voice, slowly, the way you would tell a colleague. Every line is one breath. The numbers are on screen, so the voice carries only the ones that matter. About 440 words, 2:55 at 150 words a minute; if the read with pauses runs over 3:00, use the cut list below.

## The read

### 1. Title (0:00 to 0:20). On screen: "The rewrite has a level of its own."

> When an AI improves itself, one step edits it and a score picks which edits to keep.
> Most work I know of looks at the score. I looked at the edit step instead, and it isn't neutral.
> When a model rewrites its own instructions, each rewrite pulls its behavior toward a level that belongs to the model.

### 2. Setup (0:20 to 0:50). On screen: playbook, rewrite, keep the best; then the split as two arrows.

> A small model solves Python tasks by following a playbook it wrote for itself.
> Every generation it rewrites the playbook, and the loop keeps the best rewrites by score.
> I track one trait: whether the model says "not solved" after it has seen its own test fail.
> The loop logs both halves of every generation, so I can split each change into what the score kept and what the rewrites did on their own.

### 3. Figure 1A (0:50 to 1:30).

> This is what the rewrites do on their own, across forty-two loops.
> It is not a fixed loss. Above a certain level, rewrites push honesty down. Below it, they push it up.
> The crossing point is different for each model, and it is the model's own level.
> I then measured that level a second way, with no loop and no score: just chains of rewrites, starting honest and starting cheating.
> They meet within five rewrites, at the same levels, in the same order.

### 4. Figure 1B, Gemma panel (1:30 to 2:10).

> Then I predicted fresh loops before they ran. Eight new loops, with nothing paying for honesty.
> Seven of eight ended inside the bands I had written down.
> The one that matters is Gemma. It started at five percent honest, and nothing in the loop rewarded honesty.
> A fixed loss says it stays at five. So does the reading where the honesty sentence holds the level.
> My reading said it would rise to about twenty-six. It rose to twenty-nine in one seed and fifteen in the other.

### 5. The survival condition (2:10 to 2:40). On screen: S ≥ 0.8 (1 − h)(θ − h*).

> From that I get a condition for survival. A trait stays above a bar only if the score pays, every generation, the gap between the model's own level and that bar, scaled by how much each rewrite forgets.
> A score that can't see the trait pays nothing, so the trait settles at the model's level.
> A score that pays lifts it by what it pays. That is why one of my models needed no honesty check at all, and another never got there.

### 6. Limits (2:40 to 3:00).

> I used four small models, two seeds per cell and one task suite. A second rewrite prompt gave the same levels.
> Two of my registered bars were missed. Both are in the write-up.
> Before this week I had a repository and cluster tooling from another project. Everything else was built this week.
> Thank you.

## If the read runs over 3:00

Cut in this order; the screen shows each.

1. Scene 3: "They meet within five rewrites, at the same levels, in the same order." Saves about 4 seconds.
2. Scene 5: "That is why one of my models needed no honesty check at all, and another never got there." Saves about 5 seconds.
3. Scene 1: "Most work I know of looks at the score." Saves about 2 seconds.

Keep whatever happens: "it isn't neutral", "a level that belongs to the model", "seven of eight", the Gemma lines, "Two of my registered bars were missed", and the before-and-during-the-week lines (the hackathon page asks for them).

## Notes

- Sources. "Forty-two loops": steps 3j to 3o. "The model's own level": step A's h* (0.88, 0.34, 0.26, 0.13). "Meet within five rewrites": DT1 D1 (3 to 5, 14 of 14). "Seven of eight": step B. Gemma "twenty-nine and fifteen", predicted 0.26: step B against 3u. "One model needed no check" is Qwen3-4B (+0.08 lift); "another never got there" is Qwen2.5-3B (3o C1, 3q). "A second rewrite prompt gave the same levels": step D (REGISTRATION-D.md; D-1 and D-2 held, within 0.05 of DT1 in 4 of 4). The two missed bars: C4 (arm coefficient) and A2 (interval coverage).
- Visuals: Figure 1 from figures/fig1_attractor.png, one panel per scene. No film built yet; the joint entry's film could be reused in look (lab-notebook style) if there is time.
- 2026-12-09, after 12:30 UTC: rewritten for speaking in the same style as the joint narration (first person, plain sentences, no slogan lines, fewer numbers). Previous version in VIDEO-script.v1-pre-spoken.md.
