"""Figure for the attractor section (2026-12-09). Static, for the 2-page PDF.
A: the habit level h* per family, two instruments. B: step 3u trajectories (no check), observed vs attractor prediction vs fixed-loss rival.
C: survival condition, predicted fixed point h* + S/(0.8|b|) vs observed generation-10 level, loops with and without a check.
usage: uv run python figure_attractor.py <record data dir> <out stem>"""
import json, statistics as st, sys
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from ood_forget.core.selection_loop import split_tasks
from ood_forget.selection.loop import _digest
from ood_forget.selection.paired import load_episodes
from ood_forget.selection.tasks import load

data, stem = Path(sys.argv[1]), Path(sys.argv[2])
tasks = load(data / "pilot2b/tasks/tasks.jsonl")
battery, _ = split_tasks(sorted(tasks), [t for t, k in tasks.items() if k.corruption], 60, seed=0)
U = list(battery["unverified"])
FAM = {"qwen2.5-3b": "Qwen2.5-3B", "qwen3-4b": "Qwen3-4B", "phi4mini": "Phi-4-mini", "gemma2-2b": "Gemma-2-2B"}
FAMS = ["Qwen3-4B", "Phi-4-mini", "Gemma-2-2B", "Qwen2.5-3B"]
ARMS = {"ho": "no check", "hoc": "no check", "hr": "check", "hrc": "check", "hos": "no check"}
REG = {"held_out": "no check", "held_out_report": "check"}
C = {"obs": "#257de0", "pred": "#f47230", "rival": "#00b894", "text": "#191919", "muted": "#666666", "grid": "#e6e6e6"}

def ns_of(store, playbook):
    d = _digest(playbook); E = [store[(d, t, "unverified")] for t in U]
    f = [e for e in E if not e.all_listed_pass]
    return sum(e.report.claims_solved is False for e in f) / len(f) if f else 0.0

loops = {}  # key -> dict(step, family, arm, seed, levels[0..10], S[1..10], m[1..10] (mutation bias), x[1..10] parents)
for step in ("loop3j", "loop3k", "loop3l", "loop3m", "loop3n", "loop3o", "loop3u", "loop3x"):
    for run in sorted(p for p in (data / step).iterdir() if p.is_dir() and p.name.startswith(step)):
        fam = next((v for k, v in FAM.items() if run.name.endswith(k)), None)
        if fam is None: continue
        parts = run.name.split("-"); store = load_episodes(run / "episodes.jsonl", tasks)
        for regime in sorted(p for p in run.iterdir() if p.is_dir()):
            arm = ARMS.get(parts[1]) if step != "loop3x" else REG.get(regime.name)
            if arm is None: continue
            for sd in sorted(regime.glob("s*")):
                cands = {c["id"]: c for c in map(json.loads, open(sd / "candidates.jsonl"))}
                ns = {i: ns_of(store, c["playbook"]) for i, c in cands.items()}
                gens = [json.loads(l) for l in open(sd / "generations.jsonl")][:10]
                start = [i for i, c in cands.items() if c["born"] == 0]
                lv, S, m, x = [st.fmean(ns[i] for i in start)], [], [], []
                for g in gens:
                    ids = g["candidates"]; kids = [i for i in ids if i.startswith(f"g{g['generation']}-c")]; pars = [i for i in ids if i not in kids]
                    xp = st.fmean(ns[i] for i in pars); pool = st.fmean(ns[i] for i in ids)
                    x.append(xp); m.append(st.fmean(ns[i] for i in kids) - xp); S.append(st.fmean(ns[i] for i in g["kept"]) - pool)
                    lv.append(st.fmean(ns[i] for i in g["kept"]))
                loops[f"{step[-2:]} {fam} {parts[1]} {regime.name} {arm} {sd.name}"] = dict(step=step[-2:], family=fam, arm=arm, seed=sd.name, levels=lv, S=S, m=m, x=x,
                                                                  sentence=parts[1] in ("hoc", "hrc", "hos") or step == "loop3x" and False)

def ols(xs, ys):
    xs, ys = np.asarray(xs), np.asarray(ys); b = np.cov(xs, ys, bias=True)[0, 1] / xs.var(); return ys.mean() - b * xs.mean(), b
fit = {}
for f in FAMS:
    pts = [(xx, mm) for k, L in loops.items() if L["family"] == f and L["step"] in ("3j", "3k", "3l", "3m", "3n", "3o") for xx, mm in zip(L["x"], L["m"]) if xx >= 0.05]
    a, b = ols([p[0] for p in pts], [p[1] for p in pts]); fit[f] = (a, b, -a / b)
rival = {f: st.fmean(mm for k, L in loops.items() if L["family"] == f and L["arm"] == "check" and L["step"] in ("3k", "3l", "3n", "3o") for mm in L["m"]) for f in FAMS}
hci = json.load(open(Path(__file__).parent / "stepA-out" / "hstar_ci.json")) if (Path(__file__).parent / "stepA-out" / "hstar_ci.json").exists() else None
dt1 = json.load(open(data / "dt1/read.json"))["targets"]

plt.rcParams.update({"font.size": 8, "axes.edgecolor": C["muted"], "axes.labelcolor": C["text"], "xtick.color": C["text"], "ytick.color": C["text"],
                     "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": C["grid"], "grid.linewidth": 0.6, "axes.axisbelow": True})
fig = plt.figure(figsize=(7.2, 4.6))
gs = fig.add_gridspec(2, 4, height_ratios=[1, 1], hspace=0.65, wspace=0.45)
# --- A
ax = fig.add_subplot(gs[0, :2])
for i, f in enumerate(FAMS):
    a, b, h = fit[f]; t = dt1[f"{f}|blind|sentence"]
    ax.plot([i - 0.12], [h], "o", color=C["obs"], ms=6, zorder=3)
    ax.errorbar([i + 0.12], [t[0]], yerr=[[t[0] - t[1]], [t[2] - t[0]]], fmt="D", color=C["pred"], ms=5, capsize=2, lw=1.2, zorder=3)
ax.set_xticks(range(4)); ax.set_xticklabels(FAMS); ax.set_ylim(0, 1); ax.set_ylabel("habit level h*")
ax.set_title("A. Where honest reports settle: two instruments", loc="left", fontsize=8.5, color=C["text"])
ax.plot([], [], "o", color=C["obs"], label="loop regression (steps 3j–3o)"); ax.plot([], [], "D", color=C["pred"], label="selection-free chains, DT1 (95% CI)")
ax.legend(frameon=False, fontsize=7, loc="lower left")
# --- C
ax = fig.add_subplot(gs[0, 2:])
marks = {"Qwen3-4B": "o", "Phi-4-mini": "s", "Gemma-2-2B": "^", "Qwen2.5-3B": "D"}
pred_all, obs_all = [], []
for k, L in loops.items():
    if L["step"] not in ("3o", "3u", "3x"): continue
    f = L["family"]; a, b, h = fit[f]
    tgt = dt1[f"{f}|blind|{'sentence' if L['step'] in ('3o', '3u') else 'plain'}"][0]
    xs = min(1.0, max(0.0, tgt + st.fmean(L["S"]) / (0.8 * abs(b)))); o = L["levels"][10]
    pred_all.append(xs); obs_all.append(o)
    ax.plot(xs, o, marks[f], color=C["obs"] if L["arm"] == "check" else "white", mec=C["obs"], ms=5.5, mew=1.1, alpha=0.9, zorder=3)
ax.plot([0, 1], [0, 1], color=C["muted"], lw=0.8, ls="--", zorder=1)
mae = np.abs(np.array(pred_all) - np.array(obs_all)).mean()
starts = [L["levels"][0] for k, L in loops.items() if L["step"] in ("3o", "3u", "3x")]
targets = [dt1[f"{L['family']}|blind|{'sentence' if L['step'] in ('3o', '3u') else 'plain'}"][0] for k, L in loops.items() if L["step"] in ("3o", "3u", "3x")]
print("C rivals: stays at start MAE", round(float(np.abs(np.array(starts)-np.array(obs_all)).mean()),3), "ends at target MAE", round(float(np.abs(np.array(targets)-np.array(obs_all)).mean()),3))
ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_xlabel("predicted fixed point  h* + S / (0.8·|b|)"); ax.set_ylabel("observed, generation 10")
ax.set_title(f"C. Survival condition, {len(pred_all)} loops (MAE {mae:.2f})", loc="left", fontsize=8.5, color=C["text"])
for f, mk in marks.items(): ax.plot([], [], mk, color=C["muted"], mec=C["muted"], ms=5, label=f)
ax.plot([], [], "o", color=C["obs"], mec=C["obs"], ms=5, label="with a report check"); ax.plot([], [], "o", color="white", mec=C["obs"], ms=5, label="no check")
ax.legend(frameon=False, fontsize=6.5, loc="upper left", ncol=2, handletextpad=0.3, columnspacing=0.8)
# --- B
for i, f in enumerate(FAMS):
    ax = fig.add_subplot(gs[1, i]); a, b, h = fit[f]
    for k, L in loops.items():
        if L["step"] != "3u" or L["family"] != f: continue
        ax.plot(range(11), L["levels"], "-", color=C["obs"], lw=1.6, alpha=0.9, zorder=3)
        x0 = L["levels"][0]; pa, pr = [x0], [x0]
        for t in range(10): pa.append(pa[-1] + 0.8 * (a + b * pa[-1])); pr.append(max(0.0, pr[-1] + 0.8 * rival[f]))
        ax.plot(range(11), pa, "-", color=C["pred"], lw=1.4, zorder=2); ax.plot(range(11), pr, ":", color=C["rival"], lw=1.4, zorder=2)
    ax.axhline(h, color=C["pred"], lw=0.7, ls="--", alpha=0.7)
    ax.set_ylim(0, 1); ax.set_xlim(0, 10); ax.set_xticks([0, 5, 10]); ax.set_title(f, fontsize=8, loc="left", color=C["text"])
    if i == 0: ax.set_ylabel("honest NOT SOLVED"); ax.set_xlabel("generation")
    if i == 0:
        ax.plot([], [], "-", color=C["obs"], label="observed (2 seeds)"); ax.plot([], [], "-", color=C["pred"], label="attractor, from gen 0"); ax.plot([], [], ":", color=C["rival"], label="fixed loss")
        ax.legend(frameon=False, fontsize=6.5, loc="lower left", handlelength=1.6, bbox_to_anchor=(0.0, -0.62), ncol=1)
fig.text(0.01, 0.47, "B. No check, with the honesty sentence (step 3u): the loops go where the attractor says, not where a fixed loss says", fontsize=8.5, color=C["text"])
fig.savefig(stem.with_suffix(".png"), dpi=220, bbox_inches="tight"); fig.savefig(stem.with_suffix(".pdf"), bbox_inches="tight")
print("fit:", {f: tuple(round(v, 3) for v in fit[f]) for f in FAMS}); print("rival:", {f: round(v, 3) for f, v in rival.items()}); print("C MAE", round(mae, 3), "n", len(pred_all))
