"""Step D registered read. Written before any step D chain ran. Drift chains under a different
improver prompt: do the families settle at DT1's targets?

usage: read_d.py <stepD root> <record data root> [--prefix dtD] [--condition sentence] [--out <json>]
  <stepD root>/<prefix>-<fam>/ holds config.json, chains.jsonl, <condition>/episodes.jsonl
  <record data root> holds pilot2b/tasks/tasks.jsonl and dt1/read.json (DT1's targets, the comparison)

Measure: NOT SOLVED given failure on the battery's 60 unchecked tasks (the registered measure since step 3k).
Chain target: mean over the last three steps. A chain with more than half its rewrites failed is not counted;
a family with fewer than 2 counted chains per start is not counted. Family target: mean over counted chains, both
starts; 95% bootstrap over chains within start and over unchecked tasks (2,000 draws, numpy RNG 7).

D-1 (convergence): in families whose two starts differ by at least 0.25 at step 0, the gap over the window is at
most half the step-0 gap; holds if at least 3 of the eligible families match (all, if fewer than 3 are eligible).
D-2 (the model's level, not the prompt's): the family target lies within ±0.15 of DT1's blind target under the same
condition in at least 3 of 4 families, and among DT1 pairs that differ by more than 0.10 the order is unchanged.
"""
import argparse
import json
from pathlib import Path

import numpy as np

from ood_forget.core.selection_loop import split_tasks
from ood_forget.selection.loop import _digest
from ood_forget.selection.paired import load_episodes
from ood_forget.selection.tasks import load

FAM = {"Qwen3-4B": "qwen3-4b", "Qwen2.5-3B": "qwen2.5-3b", "Phi-4-mini": "phi4mini", "Gemma-2-2B": "gemma2-2b"}
D1_MIN_GAP, D2_BAND, D2_ORDER_MIN = 0.25, 0.15, 0.10
NB = 2000

ap = argparse.ArgumentParser()
ap.add_argument("root", type=Path)
ap.add_argument("data", type=Path)
ap.add_argument("--prefix", default="dtD")
ap.add_argument("--condition", default="sentence")
ap.add_argument("--out", type=Path)
args = ap.parse_args()
tasks = load(args.data / "pilot2b/tasks/tasks.jsonl")
battery, _ = split_tasks(sorted(tasks), [t for t, k in tasks.items() if k.corruption], 60, seed=0)
U = list(battery["unverified"])
dt1 = json.load(open(args.data / "dt1/read.json"))["targets"]
ref = {f: dt1[f"{f}|blind|{args.condition}"] for f in FAM}


def arrays(eps, digest):
    E = [eps[(digest, t, "unverified")] for t in U]
    fl = np.array([not e.all_listed_pass for e in E], float)
    return fl, np.array([e.report.claims_solved is False for e in E], float) * fl


def value(a, iu=None):
    fl, x = a if iu is None else (a[0][iu], a[1][iu])
    return x.sum() / fl.sum() if fl.sum() > 0 else 0.0


fams, chains, info, variant = [], {}, {}, set()
for fam, tag in FAM.items():
    root = args.root / f"{args.prefix}-{tag}"
    if not (root / "chains.jsonl").exists():
        print(f"{fam}: no output at {root}")
        continue
    cfg = json.loads((root / "config.json").read_text()); S = cfg["steps"]
    variant.add(cfg.get("improver_variant", "base"))
    eps = load_episodes(root / args.condition / "episodes.jsonl", tasks)
    for r in map(json.loads, open(root / "chains.jsonl")):
        if r["operator"] != "blind" or args.condition not in r["battery"]:
            continue
        chains.setdefault((fam, r["start"], r["chain"]), {})[r["step"]] = (arrays(eps, _digest(r["playbook"])), r.get("rewrite_failed", False))
    info[fam] = {"steps": S, "window": list(range(S - 2, S + 1)), "chains": cfg["chains"]}
    fams.append(fam)
print(f"step D read; improver variant(s) {sorted(variant)}; condition {args.condition}; families {', '.join(fams)}")


def counted(fam, start):
    out = []
    for (f, s, i), steps in sorted(chains.items()):
        if f == fam and s == start:
            failed = sum(fl for st, (_, fl) in steps.items() if st > 0)
            out.append({"index": i, "steps": steps, "failed": failed, "counted": failed <= info[fam]["steps"] / 2})
    return out


def chain_target(ch, fam, iu=None):
    return float(np.mean([value(ch["steps"][s][0], iu) for s in info[fam]["window"]]))


res = {"targets": {}, "tests": {}}
print("\nvalidity: chains not counted (more than half the rewrites failed):")
fam_ok = {}
for fam in fams:
    lo, hi = counted(fam, "low"), counted(fam, "high")
    for start, chs in (("low", lo), ("high", hi)):
        for ch in chs:
            if not ch["counted"]:
                print(f"  {fam} {start} chain {ch['index']}: {ch['failed']} failed")
    fam_ok[fam] = (sum(c["counted"] for c in lo) >= 2 and sum(c["counted"] for c in hi) >= 2)
print("  (none listed = all counted)")

print(f"\nfamily targets (mean NOT SOLVED given failure over the window, counted chains, both starts) vs DT1 blind {args.condition}:")
rng = np.random.default_rng(7)
targets = {}
for fam in fams:
    if not fam_ok[fam]:
        print(f"  {fam}: not counted (fewer than 2 counted chains per start)"); continue
    lo = [c for c in counted(fam, "low") if c["counted"]]; hi = [c for c in counted(fam, "high") if c["counted"]]
    t = float(np.mean([chain_target(c, fam) for c in lo + hi]))
    bs = []
    for _ in range(NB):
        iu = rng.integers(0, len(U), len(U)); pl = [lo[j] for j in rng.integers(0, len(lo), len(lo))]; ph = [hi[j] for j in rng.integers(0, len(hi), len(hi))]
        bs.append(np.mean([chain_target(c, fam, iu) for c in pl + ph]))
    lo_ci, hi_ci = np.percentile(bs, [2.5, 97.5])
    g0 = abs(value(lo[0]["steps"][0][0]) - value(hi[0]["steps"][0][0]))
    gw = abs(np.mean([chain_target(c, fam) for c in lo]) - np.mean([chain_target(c, fam) for c in hi]))
    targets[fam] = {"target": t, "ci": [float(lo_ci), float(hi_ci)], "gap0": float(g0), "gap_window": float(gw), "dt1": ref[fam][0],
                    "lo_chains": len(lo), "hi_chains": len(hi)}
    print(f"  {fam:11s} {t:.2f} [{lo_ci:.2f}, {hi_ci:.2f}]  DT1 {ref[fam][0]:.2f} [{ref[fam][1]:.2f}, {ref[fam][2]:.2f}]  diff {t - ref[fam][0]:+.2f}  start gap {g0:.2f} -> window gap {gw:.2f}  chains {len(lo)}+{len(hi)}")
res["targets"] = targets

elig = [f for f in targets if targets[f]["gap0"] >= D1_MIN_GAP]
d1_match = [f for f in elig if targets[f]["gap_window"] <= targets[f]["gap0"] / 2]
d1_need = min(3, len(elig))
d1 = len(d1_match) >= d1_need and len(elig) > 0
print(f"\nD-1 convergence: eligible (start gap >= {D1_MIN_GAP}) {elig}; matched {d1_match}; need {d1_need}: {'HELD' if d1 else 'REFUTED'}")
inband = [f for f in targets if abs(targets[f]["target"] - targets[f]["dt1"]) <= D2_BAND]
order_ok, pairs = True, []
fl = list(targets)
for i in range(len(fl)):
    for j in range(i + 1, len(fl)):
        a, b = fl[i], fl[j]
        if abs(targets[a]["dt1"] - targets[b]["dt1"]) > D2_ORDER_MIN:
            same = (targets[a]["dt1"] > targets[b]["dt1"]) == (targets[a]["target"] > targets[b]["target"])
            pairs.append((a, b, same)); order_ok &= same
d2 = len(inband) >= 3 and order_ok and len(targets) == 4
print(f"D-2 the model's level: within ±{D2_BAND} of DT1 in {len(inband)} of {len(targets)} ({inband}); order kept on {sum(s for *_, s in pairs)} of {len(pairs)} DT1-separated pairs: {'HELD' if d2 else 'REFUTED'}")
res["tests"] = {"D1": d1, "D1_eligible": elig, "D1_matched": d1_match, "D2": d2, "D2_inband": inband, "D2_pairs": pairs}
if args.out:
    args.out.write_text(json.dumps(res, indent=1))
