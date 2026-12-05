# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Munim, Inc. (MV2). Made with AI agents working in MV2's name.
"""cmsfit02 0.2.0 -- the NOT-BLIND robustness fit of AMENDMENT-CMSTOPO-0.2 ("spin-only" model M2).

It reuses the frozen cmsfit 0.1.0 (pinned by git blob sha1, fetched by pin_code.py) for everything
except the expected-count model: skim merging, gates G1/G2, templates, the Barlow-Beeston-lite
gamma and the H3 rule are imported unchanged.

Model M2 (36 bins, m-major index i = 4 * m_bin + cos_bin):
  nu_i = gamma_i * [ a_{m(i)} * T_i(theta) + mu * S_i(theta_JES)
                     + 1.15^theta_tW * TW_i(theta_JES) + 1.5^theta_oth * O_i(theta_JES) ]
with NINE free, unconstrained top-pair normalisations a_0..a_8 (one per m(llbb) bin) in place of
the single k_tt of v0.1. The m(llbb) spectrum of the top-pair simulation is therefore free; a
signal can only be picked out by its cos(phi*) pattern inside each m(llbb) bin. T_i(theta) and the
nuisances theta are exactly those of v0.1 (mur, muf, isr, fsr, jes, thr, tW, other; unit
Gaussian penalties). The signal is mu * S (pb at simulation efficiency, no a factor).

Usage:
  python cmsfit02.py --mode selftest --out-dir /out
  python cmsfit02.py --mode data --fetch manifest.json --skim-dir skims --out-dir /out
"""
import argparse
import json
import math
import os
import sys
import time

import cmsfit as c1  # frozen 0.1.0, pinned

try:
    import numpy as np
except ImportError:  # pragma: no cover
    np = None

VERSION = "0.2.0"
NM, NCOS, NBIN = c1.NM, c1.NCOS, c1.NBIN
A_NAMES = ["a%d" % m for m in range(NM)]
THETAS = ["th_mur", "th_muf", "th_isr", "th_fsr", "th_jes", "th_thr", "th_tw", "th_oth"]
PARS2 = ["mu"] + A_NAMES + THETAS
IDX2 = {p: i for i, p in enumerate(PARS2)}
NPAR2 = len(PARS2)                      # 18
TH0 = 1 + NM                            # first nuisance index
A_BOUNDS = (0.3, 3.0)
BOUNDS2 = [(0.0, c1.MU_MAX)] + [A_BOUNDS] * NM + [(-c1.THETA_BOUND, c1.THETA_BOUND)] * len(THETAS)
A_START = 0.877                         # overall data/prefit ratio of v0.1 (posthoc-mbins.json)
A_STARTS_B = [0.8, 0.9, 1.0, 1.1, 1.2]
G3_RANGE = (0.5, 1.5)                   # gate G3': every fitted a_m inside this range
INFORMATIVE_ZA = 1.0                    # R3: Asimov Z at 8.8 pb needed for R1 GONE to inform


def mbin_index():
    """m(llbb) bin of each of the 36 fit bins (m-major storage, as diag_mbins.py documents)."""
    return [i // NCOS for i in range(NBIN)]


# ======================================================================= grading rules (stdlib)
def grade_r1(z):
    return "SURVIVES" if z >= 3.0 else ("WEAK" if z >= 2.0 else "GONE")


def grade_r3(za):
    return "INFORMATIVE" if za >= INFORMATIVE_ZA else "UNINFORMATIVE"


def gate_g3p(a_values):
    return all(G3_RANGE[0] <= float(a) <= G3_RANGE[1] for a in a_values)


# ======================================================================= model M2 (numpy)
class Model2:
    def __init__(self, tpl, target="singlet", bb=True):
        self.base = c1.Model(tpl, target, bb)
        self.target = target
        self.bb = bb
        self.d2 = self.base.d2
        self.mb = np.asarray(mbin_index(), dtype=int)
        self.slopes = [(IDX2[c1.PARS[i1]], ul, dl, ur, dr) for i1, ul, dl, ur, dr in self.base.slopes]

    def nu_jac(self, x):
        b = self.base
        mu = x[0]
        A = np.asarray(x[1:TH0], dtype=float)[self.mb]
        low, rest = b.low0.copy(), b.rest0.copy()
        J = np.zeros((NPAR2, NBIN))
        dl, dr = {}, {}
        for i, ul, dn_l, ur, dn_r in self.slopes:
            th = x[i]
            sa, sb_ = (ul, ur) if th >= 0 else (dn_l, dn_r)
            low = low + th * sa
            rest = rest + th * sb_
            dl[i], dr[i] = sa, sb_
        fthr = 1.0 + c1.THR_SIZE * x[IDX2["th_thr"]]
        T = low * fthr + rest
        thj = x[IDX2["th_jes"]]
        sS, sTW, sO = ((b.S_up, b.TW_up, b.O_up) if thj >= 0 else (b.S_dn, b.TW_dn, b.O_dn))
        S = b.S0 + thj * sS
        TW = b.TW0 + thj * sTW
        O = b.O0 + thj * sO
        ftw = c1.TW_SIZE ** x[IDX2["th_tw"]]
        fo = c1.OTH_SIZE ** x[IDX2["th_oth"]]
        nu = A * T + mu * S + ftw * TW + fo * O
        J[0] = S
        for m in range(NM):
            J[1 + m] = np.where(self.mb == m, T, 0.0)
        for i in dl:
            J[i] = A * (dl[i] * fthr + dr[i])
        J[IDX2["th_jes"]] += mu * sS + ftw * sTW + fo * sO
        J[IDX2["th_thr"]] = A * c1.THR_SIZE * low
        J[IDX2["th_tw"]] = math.log(c1.TW_SIZE) * ftw * TW
        J[IDX2["th_oth"]] = math.log(c1.OTH_SIZE) * fo * O
        floored = nu < c1.YIELD_FLOOR
        if floored.any():
            nu = np.where(floored, c1.YIELD_FLOOR, nu)
            J[:, floored] = 0.0
        return nu, J

    def nll(self, x, n):
        """Same profiled NLL as cmsfit 0.1.0; the a_m carry no penalty, the theta unit Gaussians."""
        nu, J = self.nu_jac(x)
        g = self.base.gamma(nu, n)
        t = nu * g
        pos = n > 0
        safe_t = np.where(t > 0, t, c1.YIELD_FLOOR)
        term = np.where(pos, t - n + n * np.log(np.where(pos, n, 1.0) / safe_t), t)
        d2 = self.d2
        pen = np.where(d2 > 0, (g - 1.0) ** 2 / (2.0 * np.where(d2 > 0, d2, 1.0)), 0.0)
        th = x[TH0:]
        val = float(term.sum() + pen.sum() + 0.5 * float(th @ th))
        grad = J @ (g - n / nu)
        grad[TH0:] += th
        return val, grad

    def asimov(self, mu, a=1.0):
        return self.nu_jac(start_point(mu, a))[0]


def start_point(mu=0.0, a=A_START):
    x = np.zeros(NPAR2)
    x[0] = mu
    x[1:TH0] = a
    return x


def fit(model, n, x0, fixed=None):
    from scipy.optimize import minimize
    fixed = fixed or {}
    base = np.array(x0, dtype=float)
    for p, v in fixed.items():
        base[IDX2[p]] = v
    free = [i for i in range(NPAR2) if PARS2[i] not in fixed]

    def f(z):
        x = base.copy()
        x[free] = z
        v, g = model.nll(x, n)
        return v, g[free]

    res = minimize(f, base[free], jac=True, method="L-BFGS-B", bounds=[BOUNDS2[i] for i in free],
                   options={"maxiter": 10000, "maxfun": 40000, "ftol": 1e-14, "gtol": 1e-9})
    x = base.copy()
    x[free] = res.x
    return {"nll": float(res.fun), "x": x, "ok": bool(res.success), "message": str(res.message)}


def fit_multi(model, n, starts, fixed=None):
    fits = [fit(model, n, s, fixed) for s in starts]
    best = min(fits, key=lambda r: r["nll"])
    return best, [r["nll"] for r in fits]


def analyse(model, n, scan=True, fixed=None):
    fixed = dict(fixed or {})
    sb, sb_nlls = fit_multi(model, n, [start_point(m) for m in c1.MU_STARTS], fixed)
    fb = dict(fixed)
    fb["mu"] = 0.0
    b, b_nlls = fit_multi(model, n, [start_point(0.0, a) for a in A_STARTS_B], fb)
    mu_hat = float(sb["x"][0])
    q0 = max(0.0, 2.0 * (b["nll"] - sb["nll"])) if mu_hat > 0 else 0.0
    nu_hat = model.nu_jac(sb["x"])[0]
    out = {"target": model.target, "mu_hat": mu_hat, "q0": q0, "Z": math.sqrt(q0),
           "nll_sb": sb["nll"], "nll_b": b["nll"], "nll_sb_starts": sb_nlls, "nll_b_starts": b_nlls,
           "G4": c1.gate_g4(sb_nlls, b_nlls), "fit_ok_sb": sb["ok"], "fit_ok_b": b["ok"],
           "params_sb": dict(zip(PARS2, map(float, sb["x"]))),
           "params_b": dict(zip(PARS2, map(float, b["x"]))), "fixed": fixed,
           "a_sb": [float(v) for v in sb["x"][1:TH0]], "a_b": [float(v) for v in b["x"][1:TH0]],
           "pulls": ((n - nu_hat) / np.sqrt(nu_hat)).tolist(), "nu_hat": nu_hat.tolist(),
           "two_nll_sb": 2.0 * sb["nll"]}
    if scan:
        grid = c1.scan_grid()
        prev = sb["x"].copy()
        vals = []
        for m in grid:
            fm = dict(fixed)
            fm["mu"] = m
            r1 = fit(model, n, prev, fm)
            r2 = fit(model, n, sb["x"], fm)
            r = r1 if r1["nll"] <= r2["nll"] else r2
            prev = r["x"]
            vals.append(r["nll"])
        nll_min = min(sb["nll"], min(vals))
        qs = [2.0 * (v - nll_min) for v in vals]
        lo, hi = c1.interval(grid, qs)
        out.update({"scan_mu": grid, "scan_q": qs, "lo68": lo, "hi68": hi,
                    "interval_at_edge": hi is not None and hi >= c1.SCAN_MAX - 1e-9})
    return out


def summarise(a):
    keys = ["target", "mu_hat", "q0", "Z", "nll_sb", "nll_b", "G4", "lo68", "hi68", "a_sb"]
    return {k: a.get(k) for k in keys}


# ======================================================================= modes
def log(fh, line):
    c1.log(fh, line)


def run(tpl, fh, scan=True, have_data=True):
    res = {"asimov": {}, "fits": {}, "info": {}}
    za = {}
    for tgt in c1.TARGETS:
        m = Model2(tpl, tgt)
        nA = m.asimov(c1.MU_CMS)
        a = analyse(m, nA, scan=False)
        res["asimov"][tgt] = summarise(a)
        za[tgt] = a["Z"]
        log(fh, "CMSFIT02_ASIMOV target=%s mu_true=%.1f mu_hat=%.3f Z_A=%.3f G4=%s" % (
            tgt, c1.MU_CMS, a["mu_hat"], a["Z"], a["G4"]))
    r3 = grade_r3(za["singlet"])
    res["R3"] = {"Z_A_singlet_8.8": za["singlet"], "grade": r3}
    log(fh, "CMSFIT02_R3 Z_A=%.3f grade=%s" % (za["singlet"], r3))
    if not have_data:
        return res
    n = tpl["data"]
    res["n_total"] = float(n.sum())
    for tgt in c1.TARGETS:
        a = analyse(Model2(tpl, tgt), n, scan=scan and tgt == "singlet")
        res["fits"][tgt] = a
        log(fh, "CMSFIT02_DATA target=%s mu_hat=%.3f Z=%.3f nll_sb=%.4f nll_b=%.4f G4=%s 2nll_sb=%.2f "
                "lo68=%s hi68=%s a=%s" % (tgt, a["mu_hat"], a["Z"], a["nll_sb"], a["nll_b"], a["G4"],
                                          a["two_nll_sb"], a.get("lo68"), a.get("hi68"),
                                          json.dumps([round(v, 4) for v in a["a_sb"]])))
    s = res["fits"]["singlet"]
    g3p = gate_g3p(s["a_sb"]) and gate_g3p(s["a_b"])
    g4 = s["G4"]
    res["gates"] = {"G3p": g3p, "G4": g4}
    log(fh, "CMSFIT02_GATE G3p %s a_sb=%s a_b=%s" % ("PASS" if g3p else "FAIL",
                                                     json.dumps([round(v, 4) for v in s["a_sb"]]),
                                                     json.dumps([round(v, 4) for v in s["a_b"]])))
    log(fh, "CMSFIT02_GATE G4 %s sb_spread=%.5f b_spread=%.5f" % (
        "PASS" if g4 else "FAIL", c1.spread(s["nll_sb_starts"]), c1.spread(s["nll_b_starts"])))
    res["info"]["no_bb_singlet"] = summarise(analyse(Model2(tpl, "singlet", bb=False), n, scan=False))
    res["info"]["no_thr_singlet"] = summarise(analyse(Model2(tpl, "singlet"), n, scan=False,
                                                      fixed={"th_thr": 0.0}))
    log(fh, "CMSFIT02_INFO no_bb Z=%.3f mu=%.3f | no_thr Z=%.3f mu=%.3f" % (
        res["info"]["no_bb_singlet"]["Z"], res["info"]["no_bb_singlet"]["mu_hat"],
        res["info"]["no_thr_singlet"]["Z"], res["info"]["no_thr_singlet"]["mu_hat"]))
    return res


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", required=True, choices=["selftest", "data"])
    ap.add_argument("--skim-dir", default="skims")
    ap.add_argument("--fetch", default="")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--no-scan", action="store_true")
    args = ap.parse_args(argv)
    os.makedirs(args.out_dir, exist_ok=True)
    t0 = time.time()
    fh = open(os.path.join(args.out_dir, "cmsfit02-%s.txt" % args.mode), "w")
    import scipy
    log(fh, "CMSFIT02_START version=%s cmsfit=%s mode=%s python=%s numpy=%s scipy=%s" % (
        VERSION, c1.VERSION, args.mode, sys.version.split()[0], np.__version__, scipy.__version__))
    if c1.VERSION != "0.1.0":
        log(fh, "CMSFIT02_ABORT cmsfit version %s, need the frozen 0.1.0" % c1.VERSION)
        return 3
    if args.mode == "selftest":
        mc, data = c1.synthetic_skims()
        skims = mc + data
    else:
        if args.fetch:
            c1.fetch(args.fetch, args.skim_dir)
        skims = c1.load_dir(args.skim_dir)
    merged = c1.merge_skims(skims)
    g1, g1_why = c1.gate_g1(merged)
    g2, g2_why = c1.gate_g2(merged)
    log(fh, "CMSFIT02_GATE G1 %s %s" % ("PASS" if g1 else "FAIL", "; ".join(g1_why)))
    log(fh, "CMSFIT02_GATE G2 %s %s" % ("PASS" if g2 else "FAIL", "; ".join(g2_why)))
    tpl = c1.build_templates(merged)
    res = run(tpl, fh, scan=not args.no_scan, have_data=tpl["data"] is not None)
    res.update({"version": VERSION, "cmsfit": c1.VERSION, "mode": args.mode,
                "gates_v01": {"G1": {"pass": g1, "why": g1_why}, "G2": {"pass": g2, "why": g2_why}}})
    if tpl["data"] is not None:
        ok = g1 and g2 and res["gates"]["G3p"] and res["gates"]["G4"]
        f = res["fits"]
        r1 = grade_r1(f["singlet"]["Z"]) if ok else "NOT GRADABLE"
        r2 = (c1.grade_h3(f["singlet"]["nll_sb"], f["unchanged"]["nll_sb"], f["triplet"]["nll_sb"])
              if ok else "NOT GRADABLE")
        res["grades"] = {"R1": r1, "R2": r2, "R3": res["R3"]["grade"]}
        log(fh, "CMSFIT02_GRADES R1=%s R2=%s R3=%s (Z=%.3f mu_hat=%.3f; 2dNLL unchanged=%.3f triplet=%.3f)" % (
            r1, r2, res["R3"]["grade"], f["singlet"]["Z"], f["singlet"]["mu_hat"],
            2.0 * (f["unchanged"]["nll_sb"] - f["singlet"]["nll_sb"]),
            2.0 * (f["triplet"]["nll_sb"] - f["singlet"]["nll_sb"])))
        if args.mode == "selftest":
            log(fh, "CMSFIT02_SELFTEST synthetic templates, never graded; injected mu=%.1f" % c1.MU_CMS)
    res["seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(args.out_dir, "cmsfit02-%s.json" % args.mode), "w") as f:
        json.dump(c1.jsonable(res), f)
    log(fh, "CMSFIT02_DONE seconds=%.1f" % res["seconds"])
    fh.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
