"""S79 analysis per prereg.md. usage: python -I analyze79.py <cands.pkl>"""
import sys, numpy as np, pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score
df = pd.read_pickle(sys.argv[1]).sort_values(["time", "pc"]).reset_index(drop=True)
df["y"] = df.time.dt.year
FEAT = [c for c in df.columns if c.startswith("f_")] + ["hour", "wd", "pc", "d"]
ACC = 200.0


def portfolio(sub, rr, tag=""):
    """one open trade at a time across pairs; max 2 losses per UTC day."""
    sub = sub[sub[f"r{rr}{tag}"].notna()].sort_values(["time", "pc"])
    free = pd.Timestamp("1900-01-01", tz="UTC"); losses = {}; keep = []
    for i, r in sub.iterrows():
        dday = r.entry_time.date()
        if r.entry_time < free or losses.get(dday, 0) >= 2: continue
        keep.append(i); free = r[f"x{rr}{tag}"]
        if r[f"r{rr}{tag}"] < 0: losses[dday] = losses.get(dday, 0) + 1
    t = sub.loc[keep].copy(); t["R"] = t[f"r{rr}{tag}"]
    t["usd"] = t.R * t.risk * t.usd_per_pip
    return t


def boot(t, q=0.0025, n=5000, seed=79):
    g = t.groupby(t.entry_time.dt.date).R.agg(["sum", "count"]); s, c = g["sum"].to_numpy(), g["count"].to_numpy()
    if len(s) < 5: return np.nan
    idx = np.random.default_rng(seed).integers(0, len(s), (n, len(s))); return np.quantile(s[idx].sum(1) / c[idx].sum(1), q)


def metrics(t, label):
    if len(t) == 0: print(f"{label:34s} n 0"); return
    w, l = t[t.usd > 0], t[t.usd <= 0]
    eq = ACC + t.usd.cumsum(); dd = (eq.cummax() - eq).max()
    pf = w.usd.sum() / -l.usd.sum() if len(l) and l.usd.sum() < 0 else np.inf
    p = len(w) / len(t)
    exp_usd = p * (w.usd.mean() if len(w) else 0) - (1 - p) * (-l.usd.mean() if len(l) else 0)
    print(f"{label:34s} n {len(t):4d} win {100*p:5.1f}% avgW {w.usd.mean():5.2f}$ avgL {l.usd.mean():6.2f}$ "
          f"E {exp_usd:+.3f}$ {t.R.mean():+.3f}R PF {pf:4.2f} total {t.usd.sum():+7.2f}$ maxDD {dd:5.2f}$ ({100*dd/ACC:4.1f}%) "
          f"LB {boot(t):+.3f}")


print("== BASE RULE (no ML), one trade at a time, 2 losses/day cap")
for rr in (1.5, 2.0):
    for nm, m_ in (("A 2020-22", df.y <= 2022), ("B 2023-26", df.y >= 2023), ("B 2023-24", df.y.between(2023, 2024)),
                   ("B 2025-26", df.y >= 2025)):
        metrics(portfolio(df[m_], rr), f"RR{rr} {nm}")
    metrics(portfolio(df[df.y >= 2023], rr, "_s15"), f"RR{rr} B spread x1.5")
    hm = df.time.dt.hour * 60 + df.time.dt.minute
    metrics(portfolio(df[(df.y >= 2023) & (hm <= 11 * 60 + 45)], rr), f"RR{rr} B London 07-11:45")
    metrics(portfolio(df[(df.y >= 2023) & (hm >= 12 * 60)], rr), f"RR{rr} B NY 12-16:45")

print("\n== ML FILTER, walk-forward, 30-day embargo")
sel = {}
for rr in (1.5, 2.0):
    d = df[df[f"r{rr}"].notna()].copy(); d["lab"] = (d[f"o{rr}"] == "W").astype(int)
    pbe = 1.0 / (rr + 1.0); thr = pbe + 0.03; d["p"] = np.nan
    for Y in range(2022, 2027):
        cut = pd.Timestamp(f"{Y}-01-01", tz="UTC")
        tr = d[d.time < cut - pd.Timedelta(days=30)]; te = d[(d.time >= cut) & (d.time < cut + pd.DateOffset(years=1))]
        mdl = HistGradientBoostingClassifier(max_depth=3, learning_rate=0.05, max_iter=200, min_samples_leaf=100,
                                             random_state=79).fit(tr[FEAT], tr.lab)
        pt = mdl.predict_proba(te[FEAT])[:, 1]; d.loc[te.index, "p"] = pt
        ais = roc_auc_score(tr.lab, mdl.predict_proba(tr[FEAT])[:, 1])
        aos = roc_auc_score(te.lab, pt) if te.lab.nunique() > 1 else np.nan
        print(f"RR{rr} {Y}: train n {len(tr)} AUC in-sample {ais:.3f} | test n {len(te)} AUC out-of-sample {aos:.3f} "
              f"| base win {te.lab.mean():.3f} | taken {(pt >= thr).sum()} (thr {thr:.3f})")
    f = d[d.p >= thr]
    sel[rr] = (d, f)
    metrics(portfolio(f[f.y == 2022], rr), f"RR{rr} ML 2022 (selection)")
    metrics(portfolio(f[f.y >= 2023], rr), f"RR{rr} ML 2023-26")
    metrics(portfolio(f[f.y.between(2023, 2024)], rr), f"RR{rr} ML 2023-24")
    metrics(portfolio(f[f.y >= 2025], rr), f"RR{rr} ML 2025-26")

s22 = {rr: portfolio(sel[rr][1][sel[rr][1].y == 2022], rr).R.mean() for rr in sel}
s22 = {k: (v if np.isfinite(v) else -9) for k, v in s22.items()}
rr = max(s22, key=s22.get)
f = portfolio(sel[rr][1][sel[rr][1].y >= 2023], rr)
b = portfolio(df[df.y >= 2023], rr)
m, lb = f.R.mean() if len(f) else np.nan, boot(f) if len(f) else np.nan
m1 = f[f.y <= 2024].R.mean(); m2 = f[f.y >= 2025].R.mean()
pf = f[f.usd > 0].usd.sum() / -f[f.usd <= 0].usd.sum() if len(f) else 0
print(f"\nSELECTED RR{rr} (2022 OOS mean R {s22[rr]:+.3f}); 2023-26: n {len(f)} R {m:+.3f} LB {lb:+.3f} "
      f"23-24 {m1:+.3f} 25-26 {m2:+.3f} PF {pf:.2f} | base {b.R.mean():+.3f}")
ok = len(f) >= 100 and m > 0 and lb > 0 and m1 > 0 and m2 > 0 and pf > 1 and m > b.R.mean()
print("VERDICT:", "PASS" if ok else "FAIL")
