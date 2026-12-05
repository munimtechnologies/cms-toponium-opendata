# AMENDMENT-CMSTOPO-0.2: a robustness fit with the top-pair mass spectrum set free (NOT BLIND)

cms-toponium-opendata, MV2 of Munim, Inc. Written 2026-12-05 (UTC) by AI agents working in MV2's
name, AFTER the v0.1 data fit was graded (`RESULTS-CMSTOPO-v0.1.md`: H1 EVIDENCE Z = 3.70, H2
HIGHER, H3 NOT SINGLET) and BEFORE any fit of this amendment exists. Text CC BY 4.0, code
Apache-2.0. Nothing in PREREG-CMSTOPO-v0.1 or amendments 0.1.1-0.1.3 changes; the v0.1 grades
stand.

**This test is not blind.** We have seen the v0.1 fit, its pulls and the per-m(llbb) data/simulation
ratios (`results/cmsfit-data-v1/posthoc-mbins.json`). Every rule below is fixed before the v0.2 fit
runs, but the choice of model was made knowing where v0.1 fitted badly. Any write-up must say so.

## 1. Question

The v0.1 excess sits mostly below m(llbb) = 200 GeV, where the data/simulation ratio rises from a
flat 0.86-0.89 to 0.95 and 1.02, and v0.1 had little freedom to bend the simulated top-pair mass
spectrum (a 3% normalisation of generator m(tt) < 400 GeV and shape-only scale variations). So:

**Once the simulated top-pair m(llbb) spectrum is completely free, does the spin pattern of the data
(cos(phi*) inside each m(llbb) bin) still ask for a spin-singlet (toponium-like) component, and
which spin template does it prefer?**

A clear "yes" would be remarkable: a singlet signal carried by spin information alone in public
data. A clear "no", with enough sensitivity, says the v0.1 excess is a mass-spectrum effect.

## 2. Model M2 ("spin-only")

Identical to v0.1 (same skims, pinned by the same manifest at b0c8c9eb; same templates, nuisances,
Barlow-Beeston-lite treatment, signal templates and starts) except one change: the single top-pair
normalisation k_tt is replaced by **nine free, unconstrained normalisations a_0..a_8**, one per
m(llbb) bin, each acting on the top-pair background in the four cos(phi*) bins of its m(llbb) bin:

  nu_i = gamma_i [ a_{m(i)} T_i(theta) + mu S_i(theta_JES) + 1.15^theta_tW TW_i + 1.5^theta_oth O_i ]

- a_m in [0.3, 3.0], no penalty; theta as in v0.1 (unit Gaussian, |theta| <= 5).
- The signal is mu S with no normalisation factor (in v0.1 it was k_tt mu S), so mu here is in pb at
  simulation efficiency; it is information only (no size grade), because with a free spectrum the
  size is not well defined.
- Fits: L-BFGS-B, five signal+background starts (mu = 0, 4, 8.8, 15, 25; all a = 0.877) and five
  background-only starts (all a = 0.8, 0.9, 1.0, 1.1, 1.2); best NLL kept. Profile scan of mu
  (0-40 pb, step 0.1) for the singlet only.
- Code: `v02/cmsfit02.py` 0.2.0, importing the frozen `cmsfit.py` 0.1.0 (blob c9d6fa27 at commit
  10540f8e, checked by `pin_code.py`) for everything except the model. Tests `v02/test_cmsfit02.py`
  (M2 equals v0.1 when all a are equal; Jacobian and gradient by finite differences; Asimov
  recovery; a pure m(llbb) shape change gives no signal).

## 3. Gates (any failure: NOT GRADABLE)

- G1, G2: as v0.1 (same frozen functions on the same skims).
- G3': every fitted a_m, in the singlet signal+background and background-only fits, lies in
  [0.5, 1.5] (a physically sane normalisation; v0.1 per-bin data/prefit ratios were 0.86-1.02).
- G4: the five starts agree to 0.01 in NLL, for both singlet fits (as v0.1).

## 4. Grades (frozen)

- **R1 (does a singlet component survive?)** Z = sqrt(q0) of the singlet fit under M2:
  SURVIVES if Z >= 3; WEAK if 2 <= Z < 3; GONE if Z < 2.
- **R2 (which spin pattern?)** The v0.1 H3 rule on the M2 signal+background NLLs of the singlet,
  unchanged and triplet-like templates: SINGLET PREFERRED if 2(NLL_alt - NLL_singlet) >= 1 against
  both; NOT SINGLET if <= -1 against either; else UNRESOLVED.
- **R3 (can M2 see toponium at all?)** Asimov sensitivity Z_A of the singlet at 8.8 pb (all a = 1,
  theta = 0) under M2: INFORMATIVE if Z_A >= 1.0, else UNINFORMATIVE. If R3 is UNINFORMATIVE, an R1
  of GONE is reported as "uninformative about a CMS-size signal", never as an exclusion.

## 5. Information only (named now, graded never)

The M2 fits for the triplet and unchanged templates (Z, mu); the fitted a_m; 2 NLL of each fit
against the v0.1 value 58.6 (does freeing the spectrum fix the fit quality?); M2 without
Barlow-Beeston terms; M2 with theta_thr fixed at 0; the per-bin pulls.

## 6. Our priors (frozen)

- R1: SURVIVES 15 %, WEAK 25 %, GONE 60 %.
- R2: SINGLET PREFERRED 15 %, UNRESOLVED 45 %, NOT SINGLET 40 %.
- R3: INFORMATIVE 55 %.
- 2 NLL of the M2 singlet fit below 45 (a clearly better description than v0.1's 58.6): 60 %.

## 7. Where it runs

One sealed CPU job `cmsfit02-data-v1` on the shared queue (python:3.12, numpy, scipy, 1 GB). It
first refuses to run unless the pinned v0.1 code matches (`pin_code.py`), and unless this amendment
and the three v02 files on `main` equal the shipped copies (`check_prereg_02.py`); then the v0.1
tests, the v0.2 tests, a synthetic selftest of M2 (never graded), and the data fit.

## 8. Limits (for any write-up)

Not blind (see the top of this amendment). The spin observable is the lepton opening angle in the llbb rest frame, a
proxy for the variables CMS used. The same simulation-side omissions as v0.1 remain for the
cos(phi*) shape (no top-pT, generator, top-mass, hdamp, PDF, lepton, trigger, b-tag or pile-up
terms). Only 16.4 fb^-1 of 2016 data, e-mu channel.

Made with AI agents working in MV2's name; not yet checked by a particle physicist. This project
is not affiliated with CMS. Contact: mv2@munimtech.com.
