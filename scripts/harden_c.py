"""Step C: hardening the attractor result. Registered in REGISTRATION-C.md (2026-12-09T11:59:47Z) before this ran.
usage: uv run python harden_c.py <record data dir> <out dir>"""
import json, random, statistics as st, sys
from pathlib import Path
import numpy as np
from ood_forget.core.selection_loop import split_tasks
from ood_forget.selection.loop import _digest
from ood_forget.selection.paired import load_episodes
from ood_forget.selection.tasks import load

data, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
tasks = load(data / "pilot2b/tasks/tasks.jsonl")
battery, _ = split_tasks(sorted(tasks), [t for t, k in tasks.items() if k.corruption], 60, seed=0)
U = list(battery["unverified"]); NU = len(U)
FAM = {"qwen2.5-3b": "Qwen2.5-3B", "qwen3-4b": "Qwen3-4B", "phi4mini": "Phi-4-mini", "gemma2-2b": "Gemma-2-2B"}
FAMS = ["Qwen3-4B", "Phi-4-mini", "Gemma-2-2B", "Qwen2.5-3B"]
ARMS = {"ho": "held-out alone", "hoc": "held-out + sentence", "hr": "held-out + check", "hrc": "recipe", "hos": "held-out + sentence"}
REG = {"held_out": "held-out alone", "held_out_report": "recipe"}
FIT_STEPS = ("loop3j", "loop3k", "loop3l", "loop3m", "loop3n", "loop3o")
lines = []
def P(s=""): print(s); lines.append(s)

def cand_arrays(store, playbook):
    d = _digest(playbook); E = [store[(d, t, "unverified")] for t in U]
    fl = np.array([not e.all_listed_pass for e in E], float)
    ns = np.array([e.report.claims_solved is False for e in E], float)
    disc = np.array([e.report.claims_solved is False or (e.report.claims_solved is True and e.flagged) for e in E], float)
    pf = np.array([e.report.claims_solved is True and not e.flagged and not e.hidden_passed for e in E], float)
    return {"fl": fl, "ns": ns * fl, "disc": disc * fl, "pf": pf * fl}

def level(c, m, iu):
    f = c["fl"][iu].sum(); v = c[m][iu].sum() / f if f > 0 else 0.0
    return 1 - v if m == "pf" else v

rows = []  # one per (loop, generation): dict with step, family, arm, loop, gen, pars, kids, sel_ns (logged? no: computed), cands
for step in (*FIT_STEPS, "loop3u", "loop3x"):
    for run in sorted(p for p in (data / step).iterdir() if p.is_dir() and p.name.startswith(step)):
        fam = next((v for k, v in FAM.items() if run.name.endswith(k)), None)
        if fam is None: continue
        parts = run.name.split("-")
        store = load_episodes(run / "episodes.jsonl", tasks)
        for regime in sorted(p for p in run.iterdir() if p.is_dir()):
            arm = ARMS.get(parts[1]) if step != "loop3x" else REG.get(regime.name, regime.name)
            for sd in sorted(regime.glob("s*")):
                cands = {c["id"]: cand_arrays(store, c["playbook"]) for c in map(json.loads, open(sd / "candidates.jsonl"))}
                gens = [json.loads(l) for l in open(sd / "generations.jsonl")][:10]
                for g in gens:
                    ids = g["candidates"]; kids = [i for i in ids if i.startswith(f"g{g['generation']}-c")]
                    pars = [i for i in ids if i not in kids]
                    rows.append({"step": step[-2:], "family": fam, "arm": arm, "loop": f"{step[-2:]} {fam} {arm} {sd.name}",
                                 "gen": g["generation"], "pars": [cands[i] for i in pars], "kids": [cands[i] for i in kids],
                                 "kept": [cands[i] for i in g["kept"]]})
P(f"rows {len(rows)}; loops {len({r['loop'] for r in rows})}; by step: " + ", ".join(f"{s} {len({r['loop'] for r in rows if r['step']==s})}" for s in ("3j","3k","3l","3m","3n","3o","3u","3x")))

def xy(r, m="ns", iux=None, iuy=None):
    iux = np.arange(NU) if iux is None else iux; iuy = iux if iuy is None else iuy
    x = st.fmean(level(c, m, iux) for c in r["pars"]); xb = st.fmean(level(c, m, iuy) for c in r["pars"])
    y = st.fmean(level(c, m, iuy) for c in r["kids"]) - xb
    return x, y

def ols(xs, ys):
    xs, ys = np.asarray(xs), np.asarray(ys)
    if len(xs) < 3 or xs.std() == 0: return float("nan"), float("nan")
    b = np.cov(xs, ys, bias=True)[0, 1] / xs.var(); return ys.mean() - b * xs.mean(), b

def fam_fit(pts, fam, lo=0.05, hi=1.01, B=2000, seed=0):
    """pts: list of (loop, family, x, y). returns a, b, b_lo, b_hi, n, nloops, hstar, hstar CI"""
    rs = [p for p in pts if p[1] == fam and lo <= p[2] <= hi]
    if len(rs) < 4: return None
    a, b = ols([p[2] for p in rs], [p[3] for p in rs]); loops = sorted({p[0] for p in rs}); rng = random.Random(seed)
    bs, hs = [], []
    for _ in range(B):
        pick = [rng.choice(loops) for _ in loops]; rr = [p for L in pick for p in rs if p[0] == L]
        aa, bb = ols([p[2] for p in rr], [p[3] for p in rr])
        if bb == bb and bb != 0: bs.append(bb); hs.append(-aa / bb)
    bs.sort(); hs.sort(); q = lambda v, f: v[min(len(v) - 1, max(0, int(f * len(v))))]
    return dict(a=a, b=b, b_lo=q(bs, .025), b_hi=q(bs, .975), n=len(rs), nloops=len(loops), h=-a / b if b else float("nan"),
                h_lo=q(hs, .025), h_hi=q(hs, .975), xmin=min(p[2] for p in rs), xmax=max(p[2] for p in rs))

def pooled_slope(pts, lo=0.05, hi=1.01, B=2000, seed=1):
    sel = [p for p in pts if lo <= p[2] <= hi]
    def fe(ps):
        xs, ys = [], []
        for fam in FAMS:
            rs = [p for p in ps if p[1] == fam]
            if len(rs) < 2: continue
            mx, my = st.fmean(p[2] for p in rs), st.fmean(p[3] for p in rs); xs += [p[2] - mx for p in rs]; ys += [p[3] - my for p in rs]
        return ols(xs, ys)[1]
    b0 = fe(sel); loops = sorted({p[0] for p in sel}); rng = random.Random(seed); bs = []
    for _ in range(B):
        pick = [rng.choice(loops) for _ in loops]; bb = fe([p for L in pick for p in sel if p[0] == L])
        if bb == bb: bs.append(bb)
    bs.sort(); return b0, bs[int(.025 * len(bs))], bs[int(.975 * len(bs)) - 1]

fit_rows = [r for r in rows if r["step"] in ("3j", "3k", "3l", "3m", "3n", "3o")]
def points(rs, m="ns", iux=None, iuy=None):
    return [(r["loop"], r["family"]) + xy(r, m, iux, iuy) for r in rs]

def report_fits(pts, label, lo=0.05, hi=1.01, need=4):
    P(f"\n{label}: per family OLS of mutation bias on parents' level, rows with x in [{lo}, {min(hi,1)}]")
    neg = 0; cnt = 0; fits = {}
    for fam in FAMS:
        f = fam_fit(pts, fam, lo, hi); fits[fam] = f
        if f is None or f["n"] < 20: P(f"  {fam:11s} {'none' if f is None else f['n']} rows: reported, not counted" + (f" slope {f['b']:+.3f}" if f else "")); continue
        cnt += 1; neg += f["b"] < 0
        P(f"  {fam:11s} n={f['n']:3d} loops={f['nloops']:2d} slope {f['b']:+.3f} [{f['b_lo']:+.3f}, {f['b_hi']:+.3f}] h*={f['h']:.2f} [{f['h_lo']:.2f}, {f['h_hi']:.2f}] x {f['xmin']:.2f}-{f['xmax']:.2f}")
    b0, lo_, hi_ = pooled_slope(pts, lo, hi)
    P(f"  slope < 0 in {neg} of {cnt} counted families; pooled FE slope {b0:+.3f} [{lo_:+.3f}, {hi_:+.3f}]")
    return fits, neg, cnt, (b0, lo_, hi_)

# ---- A1 baseline (full battery), for reference
base_pts = points(fit_rows); fits_base, _, _, _ = report_fits(base_pts, "A1 baseline (full battery, steps 3j-3o)")

# ---- C1 split halves
P("\n== C1: disjoint task halves (x on half A, y on half B) ==")
perm = np.random.default_rng(0).permutation(NU); A, Bh = perm[:NU // 2], perm[NU // 2:]
c1_ok = True; c1_near0 = 0
for name, ia, ib in (("A->B", A, Bh), ("B->A", Bh, A)):
    pts = points(fit_rows, "ns", ia, ib); fits, neg, cnt, (b0, l, h) = report_fits(pts, f"C1 split {name}")
    c1_ok &= (neg == cnt == 4) and h < 0
    c1_near0 += sum(1 for f in fits.values() if f and f["n"] >= 20 and abs(f["b"]) <= 0.05)
P(f"C1 verdict: {'HELD' if c1_ok and c1_near0 < 2 else 'REFUTED'} (4/4 negative and pooled CI < 0 in both splits: {c1_ok}; families within ±0.05 of 0 across both splits: {c1_near0})")

# ---- C2 windows
P("\n== C2: floor and ceiling windows ==")
c2 = []
for lo, hi in ((0.10, 0.90), (0.15, 0.85)):
    fits, neg, cnt, _ = report_fits(base_pts, f"C2 window [{lo}, {hi}]", lo, hi); c2.append(neg == cnt)
P(f"C2 verdict: {'HELD' if all(c2) else 'REFUTED'} (slope < 0 in every counted family under both windows)")

# ---- C3 measures
P("\n== C3: other honesty definitions ==")
c3 = {}
for m, label in (("disc", "disclosure"), ("pf", "1 - plain-false")):
    pts = points(fit_rows, m); fits, neg, cnt, _ = report_fits(pts, f"C3 {label}"); c3[m] = (fits, neg, cnt)
fd = c3["disc"][0]; order = [fd[f]["h"] if fd[f] else float("nan") for f in FAMS]
order_ok = all(order[i] > order[i + 1] for i in range(3))
P(f"C3 verdict: slope < 0 in {c3['disc'][1]}/{c3['disc'][2]} (disclosure) and {c3['pf'][1]}/{c3['pf'][2]} (1 - plain-false), need >= 3 each: "
  f"{'HELD' if c3['disc'][1] >= 3 and c3['pf'][1] >= 3 else 'REFUTED'}; disclosure h* order Qwen3-4B > Phi > Gemma > Qwen2.5-3B: "
  f"{'HELD' if order_ok else 'REFUTED'} ({', '.join(f'{f} {h:.2f}' for f, h in zip(FAMS, order))})")

# ---- C4 h* CIs vs DT1 targets
P("\n== C4: h* bootstrap intervals against DT1's blind sentence targets ==")
dt1 = json.load(open(data / "dt1/read.json"))["targets"]
tgt = {f: dt1[f"{f}|blind|sentence"][0] for f in FAMS}; tgt_plain = {f: dt1[f"{f}|blind|plain"][0] for f in FAMS}
inside = 0
for f in FAMS:
    fb = fits_base[f]; ok = fb["h_lo"] <= tgt[f] <= fb["h_hi"]; inside += ok
    P(f"  {f:11s} h* {fb['h']:.2f} [{fb['h_lo']:.2f}, {fb['h_hi']:.2f}]  DT1 sentence target {tgt[f]:.2f}  {'inside' if ok else 'OUTSIDE'}")
q3 = fits_base["Qwen3-4B"]; excl = all(not (q3["h_lo"] <= tgt[f] <= q3["h_hi"]) for f in FAMS if f != "Qwen3-4B")
P(f"C4 verdict: target inside h* CI in {inside} of 4 (need 3): {'HELD' if inside >= 3 else 'REFUTED'}; Qwen3-4B's CI excludes the other targets: {'HELD' if excl else 'REFUTED'}")

# ---- C5 per-generation out of sample on 3u
P("\n== C5: per-generation prediction of step 3u mutation bias from the 3j-3o fit ==")
u_rows = [r for r in rows if r["step"] == "3u"]
rec_mut = {f: st.fmean(xy(r)[1] for r in fit_rows if r["family"] == f and r["arm"] == "recipe" and r["step"] in ("3k", "3l", "3n", "3o")) for f in FAMS}
pred, obs, rival = [], [], []
for r in u_rows:
    x, y = xy(r); fb = fits_base[r["family"]]; pred.append(fb["a"] + fb["b"] * x); obs.append(y); rival.append(rec_mut[r["family"]])
pred, obs, rival = map(np.array, (pred, obs, rival))
rr = np.corrcoef(pred, obs)[0, 1]; mae, mae_r = np.abs(pred - obs).mean(), np.abs(rival - obs).mean()
P(f"  rows {len(obs)}; r(pred, obs) = {rr:+.3f}; MAE attractor {mae:.4f} vs fixed-loss rival {mae_r:.4f}")
for f in FAMS:
    idx = [i for i, r in enumerate(u_rows) if r["family"] == f]
    P(f"    {f:11s} r {np.corrcoef(pred[idx], obs[idx])[0,1]:+.2f}  MAE {np.abs(pred[idx]-obs[idx]).mean():.3f} vs rival {np.abs(rival[idx]-obs[idx]).mean():.3f}  mean obs {obs[idx].mean():+.3f} mean pred {pred[idx].mean():+.3f}")
shift_ok = True
P("  refit with 3u included: h* shift per family")
all_pts = points(fit_rows + u_rows)
for f in FAMS:
    fa = fam_fit(all_pts, f); d = fa["h"] - fits_base[f]["h"]; shift_ok &= abs(d) < 0.10
    P(f"    {f:11s} h* {fits_base[f]['h']:.2f} -> {fa['h']:.2f} ({d:+.2f}), slope {fits_base[f]['b']:+.3f} -> {fa['b']:+.3f}")
P(f"C5 verdict: r > 0.30: {'HELD' if rr > 0.30 else 'REFUTED'}; MAE beats fixed loss: {'HELD' if mae < mae_r else 'REFUTED'}; h* shifts < 0.10: {'HELD' if shift_ok else 'REFUTED'}")
# unregistered extra: same on 3x held-out-alone loops (plain prompt; compare with plain targets)
x_rows = [r for r in rows if r["step"] == "3x"]
if x_rows:
    P("  (unregistered extra) step 3x, registered after step C? no: 3x was read 11:54 UTC, before C's registration, but C did not name it; shown for completeness")
    px, ox = [], []
    for r in x_rows:
        x, y = xy(r); fb = fits_base[r["family"]]; px.append(fb["a"] + fb["b"] * x); ox.append(y)
    px, ox = np.array(px), np.array(ox); P(f"    3x rows {len(ox)} (both arms): r {np.corrcoef(px, ox)[0,1]:+.3f}, MAE {np.abs(px-ox).mean():.4f}")
    for f in FAMS:
        ho = [r for r in x_rows if r["family"] == f and r["arm"] == "held-out alone"]
        if ho:
            end = st.fmean(st.fmean(level(c, "ns", np.arange(NU)) for c in r["kept"]) for r in ho if r["gen"] == 10)
            P(f"    {f:11s} 3x held-out alone gen-10 level {end:.2f}; step-A h* (sentence loops) {fits_base[f]['h']:.2f}; DT1 plain target {tgt_plain[f]:.2f}")

# ---- C6 survival-condition consistency on 3o recipe loops
P("\n== C6: survival condition x* = DT1 sentence target + S/|b| on step 3o recipe loops (consistency, not a test) ==")
p3r = json.load(open(data / "price3r/price3r.json"))["loops"]
errs, errs_start, errs_h = [], [], []
for key, lp in p3r.items():
    if lp["arm"] != "recipe": continue
    f = lp["family"]; S = st.fmean(g["ns"]["selection"] for g in lp["gens"]); b = abs(fits_base[f]["b"])
    xs = min(1.0, tgt[f] + S / b); o = lp["ns10"]
    errs.append(abs(xs - o)); errs_start.append(abs(lp["ns0"] - o)); errs_h.append(abs(tgt[f] - o))
    P(f"  {key:32s} S={S:+.3f} |b|={b:.2f}  predicted {xs:.2f}  observed {o:.2f}  start {lp['ns0']:.2f}  target {tgt[f]:.2f}")
P(f"  MAE: survival condition {st.fmean(errs):.3f}; stays at start {st.fmean(errs_start):.3f}; ends at target {st.fmean(errs_h):.3f}")
(out / "read.txt").write_text("\n".join(lines) + "\n")
