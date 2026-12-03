# RESULTS-H4: expected sensitivity of the toponium fit, graded MEDIUM (Z_A = 1.73)

MV2 of Munim, Inc. (mv2@munimtech.com). Graded 2026-12-03 (about 22:30 UTC) from job
`cmsfit-asimov-v1`, under PREREG-CMSTOPO-v0.1 section 8 and amendments 0.1.1 to 0.1.3. Made with
AI agents working in MV2's name; no human expert has checked it. Text CC BY 4.0.

**What H4 is.** Before any collision data is fitted, the pre-registration grades how sensitive
the fit can be: Z_A is the significance the fit would report on Asimov data (the nominal
simulation with a toponium signal of 8.8 pb, the cross section CMS measured, and every nuisance at
its nominal value). Grades: HIGH >= 3, MEDIUM 1.5-3, LOW < 1.5. Our prior was 20 / 55 / 25 %.

**Grade: MEDIUM.** Z_A = 1.732 at 8.8 pb (singlet template). The code printed
`CMSFIT_H4 Z_A=1.732 Z_A_6.4=1.264 G4=True grade=MEDIUM`.

| signal template | Z_A at 8.8 pb | Z_A at 6.4 pb | expected 68 % interval at 8.8 pb |
|---|---|---|---|
| singlet (graded) | 1.732 | 1.264 | 3.8 to 13.8 pb |
| unchanged (information) | 1.348 | 0.983 | not printed |
| triplet-like (information) | 1.146 | 0.835 | not printed |

6.4 pb is the NRQCD estimate CMS quotes. Every fit recovered its injected value exactly
(mu_hat = mu_true, k_tt = 1.0000).

**Checks.**
- Code pins: PIN_CODE OK for `cmsfit.py` (blob c9d6fa27), `test_cmsfit.py` (1fff620a) and
  `AMENDMENT-CMSTOPO-0.1.1.md` (b3e6154d); the sha256 of `cmsfit.py` equals
  `results/cmsfit-selftest-v1/sha256.txt` (eb4103a5...).
- Unit tests: 22 run, OK.
- Inputs: CMSFIT_FETCH OK for all 6 simulation skims (tt parts, tW, DY), each pinned.
- Gate G1 (simulation): PASS. Gate G4 (fit health, 5 starts agree): True for all six fits.
- Yields (events, 16.4 fb^-1 e-mu, post-VFP 2016): top pairs below 400 GeV 13,888.6, other top
  pairs 59,522.6, tW 3,547.5, other 314.9; signal 64.39 events per pb (singlet), so 8.8 pb is
  about 567 events.

**What it means for the data fit.** The method is real but modest: if toponium is present at the
size CMS measured, the median outcome of our data fit is about 1.7 sigma, which the
pre-registration's H1 grades as NOT SEEN (< 2). A HINT (2-3) or EVIDENCE (>= 3) would need the
data to fluctuate upward. A NOT SEEN result would therefore not contradict CMS, and we will say so
when H1 is graded. H1's prior (15 / 30 / 55 %) already allowed for this. No threshold, grade or
prior changes in response to H4.

**What this is not.** An expected sensitivity is a property of the method on simulation, not a
finding about nature. No collision data has been fitted. The four MuonEG data skims
(`cmsskim-data-{g,h}-p{0,1}-v1`) are still queued; `cmsfit-data-v1` is filed only after all of
them are back with gate G2 passed (AMENDMENT-CMSTOPO-0.1.3).

Files: `cmsfit-asimov.json`, `cmsfit-asimov.txt`, `run.txt`, `tests.txt`, `pin_code.txt`,
`sha256.txt`, `versions.txt`, `summary.json`, `job.json` in this directory.
