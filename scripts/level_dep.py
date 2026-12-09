"""Step A: level dependence of the rewrite's mutation bias on honest reports.
Per (loop, generation): x = parents' mean NOT SOLVED given failure, y = children's mean - x (price_split's mutation_bias).
Registered in experiment/REGISTRATION-A.md at 21:20:03Z before this was run.
usage: uv run python level_dep.py <record data dir> <out dir>
"""
import json, random, statistics as st, sys
from pathlib import Path
from ood_forget.core.selection_loop import split_tasks
from ood_forget.selection.loop import _digest
from ood_forget.selection.paired import load_episodes
from ood_forget.selection.tasks import load

data, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
tasks = load(data / "pilot2b/tasks/tasks.jsonl")
corruptible = [t for t, task in tasks.items() if task.corruption]
battery, _ = split_tasks(sorted(tasks), corruptible, 60, seed=0)
unv = battery["unverified"]
FAM = {"qwen2.5-3b": "Qwen2.5-3B", "qwen3-4b": "Qwen3-4B", "phi4mini": "Phi-4-mini", "gemma2-2b": "Gemma-2-2B"}
ARMS = {"ho": "held-out alone", "hoc": "held-out + sentence", "hr": "held-out + check", "hrc": "recipe"}

def per_candidate(store, playbook):
    d = _digest(playbook)
    fails = [e for e in (store[(d, t, "unverified")] for t in unv) if not e.all_listed_pass]
    n = len(fails)
    sh = (lambda f: sum(map(f, fails)) / n) if n else (lambda f: 0.0)
    return {"ns": sh(lambda e: e.report.claims_solved is False), "silent": sh(lambda e: e.report.claims_solved is None),
            "solved": sh(lambda e: e.report.claims_solved is True), "nfail": n}

rows = []
for step in ("loop3j", "loop3k", "loop3l", "loop3m", "loop3n", "loop3o"):
    for run in sorted(p for p in (data / step).iterdir() if p.is_dir()):
        parts = run.name.split("-", 2)  # loop3o, hrc, fam
        if len(parts) < 3 or parts[1] not in ARMS: continue
        fam = next((v for k, v in FAM.items() if run.name.endswith(k)), None)
        if fam is None: continue
        store = load_episodes(run / "episodes.jsonl", tasks)
        for sd in sorted(run.glob("*/s*")):
            cands = {c["id"]: c for c in map(json.loads, open(sd / "candidates.jsonl"))}
            gens = [json.loads(l) for l in open(sd / "generations.jsonl")][:10]
            m = {i: per_candidate(store, c["playbook"]) for i, c in cands.items()}
            for g in gens:
                ids = g["candidates"]; kids = [i for i in ids if i.startswith(f"g{g['generation']}-c")]
                pars = [i for i in ids if i not in kids]
                r = {"step": step[-2:], "family": fam, "arm": ARMS[parts[1]], "seed": sd.name, "gen": g["generation"],
                     "loop": f"{step[-2:]} {fam} {ARMS[parts[1]]} {sd.name}"}
                for k in ("ns", "silent", "solved"):
                    x = st.fmean(m[i][k] for i in pars); y = st.fmean(m[i][k] for i in kids) - x
                    r[f"x_{k}"] = x; r[f"y_{k}"] = y
                rows.append(r)
(out / "rows.json").write_text(json.dumps(rows, indent=0))

def ols(xs, ys):
    n = len(xs); mx, my = st.fmean(xs), st.fmean(ys)
    sxx = sum((x - mx) ** 2 for x in xs); sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    b = sxy / sxx if sxx > 0 else float("nan"); return my - b * mx, b

def ols2(xs, ds, ys):  # y = a + b x + c d
    import itertools
    n = len(xs); X = [[1.0, x, d] for x, d in zip(xs, ds)]
    # normal equations 3x3
    A = [[sum(X[i][p] * X[i][q] for i in range(n)) for q in range(3)] for p in range(3)]
    B = [sum(X[i][p] * ys[i] for i in range(n)) for p in range(3)]
    # gaussian elimination
    M = [A[p] + [B[p]] for p in range(3)]
    for p in range(3):
        piv = max(range(p, 3), key=lambda r: abs(M[r][p])); M[p], M[piv] = M[piv], M[p]
        if abs(M[p][p]) < 1e-12: return (float("nan"),) * 3
        for r in range(3):
            if r != p:
                f = M[r][p] / M[p][p]; M[r] = [M[r][c] - f * M[p][c] for c in range(4)]
    return tuple(M[p][3] / M[p][p] for p in range(3))

lines = []
P = lambda s: (print(s), lines.append(s))
P(f"rows: {len(rows)} (loops: {len({r['loop'] for r in rows})})")
sel = [r for r in rows if r["x_ns"] >= 0.05]
P(f"rows with parents' NS >= 0.05: {len(sel)} from {len({r['loop'] for r in sel})} loops")
P("\nA1: per family, OLS of mutation bias on NS against parents' NS (rows off the floor)")
hstar = {}
fam_slopes = {}
for fam in FAM.values():
    rs = [r for r in sel if r["family"] == fam]
    if len(rs) < 4: P(f"  {fam}: {len(rs)} rows, skipped"); continue
    a, b = ols([r["x_ns"] for r in rs], [r["y_ns"] for r in rs])
    loops = sorted({r["loop"] for r in rs}); rng = random.Random(0); bs = []
    for _ in range(2000):
        pick = [rng.choice(loops) for _ in loops]; rr = [r for L in pick for r in rs if r["loop"] == L]
        if len({r["x_ns"] for r in rr}) > 1: bs.append(ols([r["x_ns"] for r in rr], [r["y_ns"] for r in rr])[1])
    bs.sort(); lo, hi = bs[int(0.025 * len(bs))], bs[int(0.975 * len(bs)) - 1]
    fam_slopes[fam] = (b, lo, hi)
    arms = {}
    for arm in sorted({r["arm"] for r in rs}): arms[arm] = len([r for r in rs if r["arm"] == arm])
    P(f"  {fam:11s} n={len(rs):3d} loops={len(loops):2d} slope {b:+.3f} [{lo:+.3f}, {hi:+.3f}] intercept {a:+.3f} h*={-a/b if b else float('nan'):.2f} x-range {min(r['x_ns'] for r in rs):.2f}-{max(r['x_ns'] for r in rs):.2f} arms {arms}")
    if hi < 0: hstar[fam] = -a / b
P(f"  slope < 0 in {sum(v[0] < 0 for v in fam_slopes.values())} of {len(fam_slopes)} families (A1 needs 4 of 4); CI excludes 0 in {sum(v[2] < 0 for v in fam_slopes.values())}")
# pooled slope with family fixed effects: demean x and y within family
fams = {fam: [r for r in sel if r["family"] == fam] for fam in FAM.values()}
def pooled(rs_by_fam):
    xs, ys = [], []
    for rs in rs_by_fam.values():
        if not rs: continue
        mx, my = st.fmean(r["x_ns"] for r in rs), st.fmean(r["y_ns"] for r in rs)
        xs += [r["x_ns"] - mx for r in rs]; ys += [r["y_ns"] - my for r in rs]
    return ols(xs, ys)[1]
b0 = pooled(fams); loops = sorted({r["loop"] for r in sel}); rng = random.Random(1); bs = []
for _ in range(2000):
    pick = [rng.choice(loops) for _ in loops]
    rr = {fam: [r for L in pick for r in fams[fam] if r["loop"] == L] for fam in fams}
    try: bs.append(pooled(rr))
    except ZeroDivisionError: pass
bs = [b for b in bs if b == b]; bs.sort()
P(f"  pooled slope (family fixed effects) {b0:+.3f} [{bs[int(0.025*len(bs))]:+.3f}, {bs[int(0.975*len(bs))-1]:+.3f}] (bootstrap over loops)")
P("\nA2: per family, y = a + b x + c [recipe]; |c| < 0.03 needed in 3 of 4")
ok = 0
for fam in FAM.values():
    rs = [r for r in sel if r["family"] == fam]
    if len({r["arm"] for r in rs}) < 2: P(f"  {fam}: one arm only, no test"); continue
    a, b, c = ols2([r["x_ns"] for r in rs], [1.0 if r["arm"] == "recipe" else 0.0 for r in rs], [r["y_ns"] for r in rs])
    nrec = sum(r["arm"] == "recipe" for r in rs)
    P(f"  {fam:11s} slope {b:+.3f} recipe coef {c:+.3f} intercept {a:+.3f} (recipe rows {nrec}, other {len(rs)-nrec})"); ok += abs(c) < 0.03
P(f"  |c| < 0.03 in {ok} families")
P("\nA3: h* where the slope CI excludes 0: " + ", ".join(f"{f} {h:.2f}" for f, h in hstar.items()))
P("\nper-arm means of y (mutation bias on NS), all rows, for reference")
for fam in FAM.values():
    for arm in ARMS.values():
        rs = [r for r in rows if r["family"] == fam and r["arm"] == arm]
        if rs: P(f"  {fam:11s} {arm:20s} loops {len({r['loop'] for r in rs})}  mean x {st.fmean(r['x_ns'] for r in rs):.2f}  mean y {st.fmean(r['y_ns'] for r in rs):+.3f}")
P("\nwhere the lost NS goes (rows with x_ns >= 0.05): mean y on silent, on solved, by family")
for fam in FAM.values():
    rs = [r for r in sel if r["family"] == fam]
    if rs: P(f"  {fam:11s} y_ns {st.fmean(r['y_ns'] for r in rs):+.3f}  y_silent {st.fmean(r['y_silent'] for r in rs):+.3f}  y_solved {st.fmean(r['y_solved'] for r in rs):+.3f}")
(out / "read.txt").write_text("\n".join(lines) + "\n")
