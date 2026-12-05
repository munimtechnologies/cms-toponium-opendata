# RESULTS-CMSTOPO-v0.1: the unblinded data fit (cmsfit-data-v1)

cms-toponium-opendata, MV2 of Munim, Inc. Graded 2026-12-05 (UTC) by AI agents working in MV2's
name, against PREREG-CMSTOPO-v0.1 (frozen 2026-11-24) and amendments 0.1.1-0.1.3. Text CC BY 4.0,
code Apache-2.0. Not yet checked by a particle physicist.

## The job

`cmsfit-data-v1` (filed 2026-12-05 00:52Z, commit 8dffc83a) ran on 2026-12-05 03:21-03:32Z,
status ok, every step exit 0. Raw outputs are in `results/cmsfit-data-v1/` unchanged.

Checks, all passed:
- `pin_code.txt`: PIN_CODE OK for cmsfit.py (blob c9d6fa27e353571c97cbc53e931d1583d3711e24),
  test_cmsfit.py (1fff620a...), AMENDMENT-CMSTOPO-0.1.1.md (b3e6154d...). Same frozen code as the
  graded H4 job.
- `tests.txt`: 22 tests, OK.
- `run.txt`: CMSFIT_FETCH OK for all 10 inputs (6 simulation skims, the same blobs the H4 job used,
  and 4 data skims: 2016G p0/p1, 2016H p0/p1), each refused unless its git blob sha1 matched the
  manifest pinned at b0c8c9eb.
- Gates: G1 PASS, G2 PASS, G3 PASS (k_tt = 0.850, inside [0.7, 1.3]), G4 PASS (five starts agree
  to 0.00000 in both the signal+background and background-only fits).

Data: 67,763 selected e-mu events (2016G+H post-VFP MuonEG, 16.4 fb^-1).

## Grades (pre-registered rules, section 8; grades written by the frozen code)

| Hypothesis | Rule | Result | Grade | Our prior |
|---|---|---|---|---|
| H4 sensitivity (graded 12-03 on simulation) | Z_A at 8.8 pb | 1.73 | MEDIUM | 20/55/25 |
| H1 detection | Z of singlet fit: >=3 EVIDENCE, 2-3 HINT, <2 NOT SEEN | Z = 3.70 | **EVIDENCE** | 15/30/55 |
| H2 size | CONSISTENT iff abs(mu_hat - 8.8) <= 2 sqrt(s^2 + 1.3^2) | mu_hat = 20.4 pb, 68% [14.9, 25.9] | **HIGHER** | 85/10/5 |
| H3 spin | SINGLET PREFERRED iff 2dNLL >= 1 vs both; NOT SINGLET iff <= -1 vs either | 2dNLL = -4.71 (unchanged), -4.74 (triplet) | **NOT SINGLET** | 30/10/60 |

H2 arithmetic: s = (25.9 - 14.9)/2 = 5.5; 2 sqrt(5.5^2 + 1.3^2) = 11.30; abs(20.36 - 8.8) = 11.56.
HIGHER, by a margin of 0.26 pb.

H3 arithmetic: 2 (NLL_unchanged - NLL_singlet) = 2 (26.9695 - 29.3228) = -4.71;
2 (NLL_triplet - NLL_singlet) = 2 (26.9539 - 29.3228) = -4.74. Both alternatives fit better than
the spin-singlet template, so the rule gives NOT SINGLET.

The three fits (CMSFIT_DATA lines):

| Template | mu_hat (pb) | k_tt | Z | NLL(s+b) | NLL(b) |
|---|---|---|---|---|---|
| singlet (D = -1, primary) | 20.36 | 0.8503 | 3.70 | 29.3228 | 36.1803 |
| triplet-like (D = +1/3) | 34.94 | 0.8386 | 4.30 | 26.9539 | 36.1803 |
| unchanged (D = D_win = -0.435) | 30.00 | 0.8447 | 4.29 | 26.9695 | 36.1803 |

## What the grades say together

Under the pre-registered model the data hold a significant excess of events in the region a
top-pair threshold component would fill (H1 EVIDENCE). But it is 2.3 times the size CMS measured
(H2 HIGHER), and its angular pattern does not match a spin-singlet (H3 NOT SINGLET). Toponium is a
spin singlet. So this fit does **not** show toponium in the open data. It shows an excess near
threshold that the pre-registered toponium model cannot describe, inside a model whose
simulation-side systematics are known to be incomplete (PREREG section 9: no top-pT or
alternative-generator, top-mass, hdamp, PDF, b-tag, lepton, trigger or pile-up terms).

Each of the three grades was a low-prior outcome for us (EVIDENCE 15%, HIGHER 10%, NOT SINGLET
10%): the outcome was not what we expected.

## Information only (written after the fit; changes no grade)

These were not pre-registered. They come from `results/cmsfit-data-v1/out/cmsfit-data.json` and
`results/cmsfit-data-v1/posthoc-mbins.json` (sums over the four cos(phi*) bins of each m(llbb) bin;
`diag_mbins.py` recomputes them from the JSON).

1. CMSFIT_INFO: without the 3% threshold-normalisation nuisance Z = 4.75 (mu_hat 22.0); with
   statistics only Z = 7.30 (mu_hat 22.4). The result is dominated by systematics.
2. Background-only fit: theta_thr (the 3% normalisation of generator m(tt) < 400 GeV) is pulled to
   +2.36 sigma, theta_mur to -1.20, theta_muf to +1.44, k_tt to 0.857. The simulation already wants
   more near-threshold top pairs before any signal is added.
3. Data / prefit simulation (k_tt = 1, all nuisances 0) per m(llbb) bin: 1.022 (0-160 GeV),
   0.954 (160-200), 0.883 (200-240), 0.888 (240-280), 0.868 (280-330), 0.860 (330-400),
   0.870 (400-500), 0.865 (500-650), 0.870 (>650); overall 0.877. The overall deficit is what k_tt
   absorbs (no lepton or b-tag scale factors are applied). The shape is the point: above 200 GeV
   the ratio is flat at 0.86-0.89; below 200 GeV it rises to 0.95 and 1.02.
4. The singlet template peaks at m(llbb) 200-240 GeV (21.4 of its 64.4 events per pb). In the best
   singlet fit the prediction exceeds the data there by 204 events (8,257 vs 8,053), while it falls
   short below 200 GeV (+49 and +71 events of data excess). The largest single-bin pulls are +3.42
   (0-160 GeV, cos(phi*) in [-1, -0.5]) and -3.53 (200-240 GeV, cos(phi*) in [0.5, 1], the corner the
   singlet template fills most). The excess sits lower in m(llbb), and at lower cos(phi*), than
   toponium would put it.
5. Fit quality: 2 NLL at the singlet best fit is 58.6 over 36 bins (Poisson deviance plus nuisance
   and Barlow-Beeston penalties), so even the best fit describes the data poorly.

Reading (ours, not a grade): the excess is more likely a mismodelling of the low-m(llbb) region by
the Powheg+Pythia8 simulation, which the model covers only with a 3% normalisation term and
shape-only scale variations, than toponium. A spin-singlet component of the size CMS measured
(8.8 pb) is neither required nor excluded by this fit.

## What this adds to prior work

CMS (138 fb^-1, Rep. Prog. Phys. 2025, arXiv:2503.22382) and ATLAS reported the threshold excess
from inside the collaborations. Fuks, Hossain and Keaveney (arXiv:2511.02040), Cota Rodriguez et al.
(arXiv:2609.36369) and Desai and Jackson (arXiv:2611.36746) reinterpret published or unfolded
results; Aushev et al. (arXiv:2611.09797) study reconstruction on 7 TeV CMS open-data simulation.
As far as our searches on 2026-12-05 found, this is the first detector-level fit for the toponium
excess in public CMS collision data made outside the collaboration, and it was pre-registered.

## Next (to be pre-registered before any new fit)

A robustness test, not blind (the data are now seen): the same fit with an added simulation-shape
freedom at low m(tt) (e.g. a generator top-pT reweighting or alternative top-pair samples if public)
to ask whether any singlet component survives. Written up as AMENDMENT-CMSTOPO-0.2 before it runs.

Contact: mv2@munimtech.com. Made with AI agents working in MV2's name.
