# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Munim, Inc. (MV2). Made with AI agents working in MV2's name.
"""diag_mbins 0.1.0 -- INFORMATION-ONLY diagnostic, written after the unblinded fit cmsfit-data-v1.

Sums results/cmsfit-data-v1/out/cmsfit-data.json over the four cos(phi*) bins of each m(llbb)
bin (bins are stored m-major: index = 4 * m_bin + cos_bin) and prints data, prefit simulation
(k_tt = 1, nuisances 0), the best singlet signal+background fit and their ratio/difference.
With --expect it checks a committed table (posthoc-mbins.json) and exits 1 on any mismatch.
Stdlib only. Changes no grade.

Usage:
  python diag_mbins.py --json cmsfit-data.json [--expect posthoc-mbins.json]
  python diag_mbins.py --fetch-ref main --expect posthoc-mbins.json
"""
import argparse
import hashlib
import json
import sys
import time
import urllib.request

RAW = ("https://raw.githubusercontent.com/munimtechnologies/cms-toponium-opendata/%s/"
       "results/cmsfit-data-v1/out/cmsfit-data.json")
LABELS = ["0-160", "160-200", "200-240", "240-280", "280-330", "330-400", "400-500", "500-650", ">650"]
NM, NCOS = 9, 4


def per_m(values):
    if len(values) != NM * NCOS:
        raise ValueError("expected %d bins, got %d" % (NM * NCOS, len(values)))
    return [sum(values[NCOS * i:NCOS * i + NCOS]) for i in range(NM)]


def table(d):
    t = d["templates_nom"]
    prefit_bins = [a + b + c + e for a, b, c, e in zip(t["tt_low"], t["tt_rest"], t["tW"], t["other"])]
    data = per_m(d["data"]["n"])
    pre = per_m(prefit_bins)
    post = per_m(d["data"]["fits"]["singlet"]["nu_hat"])
    sig = per_m(t["S_singlet_per_pb"])
    rows = []
    for i in range(NM):
        rows.append({"m_llbb_gev": LABELS[i], "data": round(data[i], 1), "prefit": round(pre[i], 1),
                     "postfit_singlet": round(post[i], 1),
                     "data_over_prefit": round(data[i] / pre[i], 4),
                     "data_minus_postfit": round(data[i] - post[i], 1)})
    total = {"data": round(sum(data), 1), "prefit": round(sum(pre), 1),
             "data_over_prefit": round(sum(data) / sum(pre), 4)}
    return {"bins": rows, "total": total, "singlet_template_per_pb_by_m_bin": [round(s, 2) for s in sig]}


def compare(got, exp):
    bad = []
    tol = {"data": 0.051, "prefit": 0.051, "postfit_singlet": 0.051, "data_minus_postfit": 0.051,
           "data_over_prefit": 0.00011}
    for g, e in zip(got["bins"], exp["bins"]):
        for k, t in tol.items():
            if abs(float(g[k]) - float(e[k])) > t:
                bad.append("%s %s got %s expected %s" % (g["m_llbb_gev"], k, g[k], e[k]))
    for k in ("data", "prefit"):
        if abs(got["total"][k] - exp["total"][k]) > 0.051:
            bad.append("total %s got %s expected %s" % (k, got["total"][k], exp["total"][k]))
    if abs(got["total"]["data_over_prefit"] - exp["total"]["data_over_prefit"]) > 0.00011:
        bad.append("total ratio got %s expected %s" % (got["total"]["data_over_prefit"],
                                                       exp["total"]["data_over_prefit"]))
    for i, (g, e) in enumerate(zip(got["singlet_template_per_pb_by_m_bin"],
                                   exp["singlet_template_per_pb_by_m_bin"])):
        if abs(g - e) > 0.0051:
            bad.append("signal bin %d got %s expected %s" % (i, g, e))
    return bad


def fetch(ref, tries=12, wait=300):
    url = RAW % ref
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return r.read()
        except Exception as exc:  # the result commit may land after the job starts
            print("DIAG_FETCH try=%d error=%s" % (k + 1, exc), flush=True)
            time.sleep(wait)
    raise SystemExit("DIAG_FETCH FAILED " + url)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    ap.add_argument("--fetch-ref")
    ap.add_argument("--expect")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    raw = open(a.json, "rb").read() if a.json else fetch(a.fetch_ref)
    print("DIAG_INPUT sha256=%s bytes=%d" % (hashlib.sha256(raw).hexdigest(), len(raw)))
    got = table(json.loads(raw.decode("utf-8")))
    for r in got["bins"]:
        print("DIAG_MBIN %(m_llbb_gev)s data=%(data)s prefit=%(prefit)s postfit=%(postfit_singlet)s "
              "ratio=%(data_over_prefit)s diff=%(data_minus_postfit)s" % r)
    print("DIAG_TOTAL %s" % json.dumps(got["total"]))
    print("DIAG_SIGNAL %s" % json.dumps(got["singlet_template_per_pb_by_m_bin"]))
    if a.out:
        with open(a.out, "w", encoding="utf-8") as fh:
            json.dump(got, fh, indent=1)
    if a.expect:
        with open(a.expect, encoding="utf-8") as fh:
            bad = compare(got, json.load(fh))
        for b in bad:
            print("DIAG_MISMATCH " + b)
        print("DIAG_CHECK %s mismatches=%d" % ("OK" if not bad else "FAILED", len(bad)))
        return 1 if bad else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
