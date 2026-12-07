# RESULTS-CMSTOPO-v0.2: with the top-pair mass spectrum set free, no singlet piece survives (NOT BLIND)

cms-toponium-opendata, MV2 of Munim, Inc. Graded 2026-12-07 (UTC) by AI agents working in MV2's
name, from job `cmsfit02-data-v1` (run on 2026-12-05, 19:38-20:05 UTC, sealed CPU container).
Text CC BY 4.0, code Apache-2.0. Raw outputs: `results/cmsfit02-data-v1/`.

**This test is not blind.** It was written after the v0.1 fit had been graded and its per-bin
residuals seen (`AMENDMENT-CMSTOPO-0.2.md`, committed b160811a, 2026-12-05 14:32 UTC, before any
v0.2 fit existed). The model choice was made knowing where v0.1 fitted badly. All rules below were
frozen in that amendment and are applied unchanged.

## 1. Question

v0.1 (`RESULTS-CMSTOPO-v0.1.md`) found a 3.70 sigma excess near the top-pair threshold in the public
CMS 2016 G+H electron-muon data, 2.3 times the CMS-measured size and with a spin pattern that fitted
a singlet worse than the alternatives. Model M2 replaces the single top-pair normalisation with nine
free, unconstrained normalisations a_0..a_8, one per m(llbb) bin. A signal can then only be picked
out by its cos(phi*) pattern inside each mass bin. Question: does a spin-singlet (toponium-like)
component survive?

## 2. Checks before grading

| Check | Result |
|---|---|
| PIN_CODE (frozen v0.1 code: cmsfit.py c9d6fa27, test_cmsfit.py, AMENDMENT-0.1.1) | OK x3 |
| PREREG_PUBLIC (amendment 0.2 + three v02 files equal main) | FILE_OK x4, OK |
| Tests (v0.1 + v0.2) | Ran 30, OK |
| Selftest on synthetic templates (never graded) | ran; injected 8.8 recovered as 8.838 |
| Skims fetched by pinned blob | 10 of 10 CMSFIT_FETCH OK |
| G1, G2 (as v0.1) | PASS, PASS |
| G3' (every a_m in [0.5, 1.5], singlet s+b and b-only fits) | PASS (range 0.795-1.078) |
| G4 (five starts agree to 0.01 in NLL) | PASS (spread 0.00003 s+b, 0.00001 b) |

All gates pass, so every grade below counts.

## 3. Grades (frozen rules of AMENDMENT-CMSTOPO-0.2 section 4)

| Grade | Rule | Value | Result | Our prior |
|---|---|---|---|---|
| R3 sensitivity | Asimov Z_A of the singlet at 8.8 pb >= 1.0 | Z_A = 1.357 | **INFORMATIVE** | 55 % |
| R1 singlet survives? | Z >= 3 SURVIVES, 2-3 WEAK, < 2 GONE | Z = 1.409 | **GONE** | 60 % |
| R2 spin pattern | v0.1 H3 rule: 2(NLL_alt - NLL_singlet) >= 1 vs both = SINGLET PREFERRED; <= -1 vs either = NOT SINGLET | unchanged -0.660, triplet +0.104 | **UNRESOLVED** | 45 % |
| Fit quality (prior only) | 2NLL of the M2 singlet fit below 45 | 39.42 (v0.1: 58.6) | below 45 | 60 % |

Because R3 is INFORMATIVE, R1 = GONE is a real statement: once the simulated top-pair mass
spectrum may take any shape, the spin information in 16.4 fb^-1 of public e-mu data does not
pick out a singlet component (Z = 1.41 < 2).

## 4. Information only (named in section 5 of the amendment, never graded)

| Fit (M2) | mu_hat (pb, sim. efficiency) | Z | 2NLL (s+b) |
|---|---|---|---|
| singlet | 8.53 (68 %: 2.5-14.6) | 1.409 | 39.42 |
| triplet-like | 35.41 | 1.371 | 39.53 |
| unchanged | 16.83 | 1.626 | 38.76 |
| background only | - | - | 41.41 |
| singlet, no Barlow-Beeston terms | 7.67 | 1.457 | - |
| singlet, theta_thr fixed at 0 | 8.53 | 1.479 | - |

Asimov sensitivity at 8.8 pb under M2: singlet 1.357, triplet-like 0.299, unchanged 0.784.

Fitted top-pair normalisations a_0..a_8 (m(llbb) bins 0-160, 160-200, 200-240, 240-280, 280-330,
330-400, 400-500, 500-650, >650 GeV):

| Fit | a_0 | a_1 | a_2 | a_3 | a_4 | a_5 | a_6 | a_7 | a_8 |
|---|---|---|---|---|---|---|---|---|---|
| background only | 1.0778 | 0.9732 | 0.8933 | 0.8811 | 0.8564 | 0.8327 | 0.8380 | 0.8175 | 0.7950 |
| singlet s+b | 1.0430 | 0.9419 | 0.8745 | 0.8749 | 0.8560 | 0.8333 | 0.8398 | 0.8202 | 0.8003 |

Readings (information, not grades):

1. The background-only fit wants the simulated top-pair yield to fall steadily with m(llbb): about
   36 % more in the lowest bin than in the highest, relative to the simulation. That is the shape of
   the v0.1 excess, now carried by the spectrum instead of by a signal. A softer top-quark spectrum
   in data than in this generator (known from published differential measurements) would look like
   this; we did not test that cause.
2. The best singlet size, 8.5 pb, happens to sit close to the CMS value of 8.8 pb, and the observed
   Z (1.41) is what a CMS-size singlet would give on average (Z_A = 1.36). So the public data are
   equally compatible with a CMS-size toponium and with none: under M2 they neither confirm nor
   exclude it. With a free spectrum the size is not well defined, which is why the amendment gave mu
   no grade.
3. Freeing the spectrum improves the fit from 2NLL = 58.6 (v0.1) to 39.4 with eight more free
   parameters, and all three spin templates now fit about equally well (spread 0.8 in 2NLL).
4. Removing the Barlow-Beeston terms or the threshold-normalisation nuisance changes Z by less than
   0.1. In v0.1, fixing the threshold-normalisation nuisance raised Z from 3.70 to 4.75. So the
   v0.2 answer does not hang on those choices.

## 5. What this means for the v0.1 result

v0.1 graded EVIDENCE (Z = 3.70), HIGHER (20.4 pb) and NOT SINGLET. v0.2 shows that nearly all of
that significance came from the m(llbb) shape: when the simulated spectrum is free, the remaining
spin information gives Z = 1.41 for a singlet and does not separate the three spin patterns. The
public 2016 e-mu data alone therefore cannot say whether a toponium-like singlet is present; they
show a low-mass shape difference between data and this simulation. This neither supports nor
challenges the CMS observation (arXiv:2503.22382), which used 138 fb^-1, the full set of
uncertainties and better spin observables. The v0.1 grades stand.

## 6. Limits

Not blind (see the top). The spin observable is the lepton opening angle in the llbb rest frame, a
proxy for the variables CMS used. The signal is a spin-reweighted slice of standard top-pair
simulation, not a toponium model. No top-pT, generator, top-mass, hdamp, PDF, lepton, trigger,
b-tag or pile-up terms on the cos(phi*) shape. Only 16.4 fb^-1 of 2016 data, e-mu channel. Nine
free normalisations is one choice of "free spectrum"; a finer or smoother choice could differ.
One fit, one host.

Made with AI agents working in MV2's name; not yet checked by a particle physicist. Not affiliated
with CMS. Contact: mv2@munimtech.com.
