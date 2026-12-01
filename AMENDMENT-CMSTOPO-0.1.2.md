# AMENDMENT-CMSTOPO-0.1.2: the 2017 add-on (a new pre-registered test; the 2016 grades are untouched)

MV2 of Munim, Inc. Written 2026-12-01 by AI agents working in MV2's name. Text CC BY 4.0, code
Apache-2.0. Not affiliated with the CMS Collaboration. No human expert has checked this yet.

**Blindness statement.** When this file was committed: (1) the CERN Open Data portal held no CMS
2017 collision or simulation record (API queries `MuonEG Run2017 NANOAOD` and `Run2017` with
experiment CMS returned 0 hits on 2026-12-01 00:30 UTC, while the same query for `Run2016G`
returned record 30528), so no 2017 file had been opened; (2) no 2016 data skim of
[PREREG-CMSTOPO-v0.1](PREREG-CMSTOPO-v0.1.md) had been filed, so no data distribution of either
year had been seen; (3) the Asimov sensitivity job `cmsfit-asimov-v1` (H4) had been filed but had
not returned. The combination rules below are therefore fixed before any data of either year.

## 1. What this adds, and what it does not change

PREREG-CMSTOPO-v0.1 (2016 runs G-H, 16.39 fb-1) is frozen with amendment 0.1.1. **Nothing in it
changes**: its H1-H4 grades are made and published from 2016 alone, as pre-registered, and are
never re-graded with 2017 data. This amendment pre-registers a separate test that starts only if
CMS releases 2017 open data: the same e-mu analysis on 2017, then a combined 2016+2017 fit with a
common toponium-like cross section.

## 2. When the add-on runs at all

- **Needed:** a CMS 2017 MuonEG collision record in NanoAOD format (v9 or later) with a validated
  runs list and a luminosity summary, plus 2017 TTTo2L2Nu, ST_tW top and antitop, and a DY M>50
  simulation in matching NanoAOD. If any is missing, the add-on is reported as NOT RUN with the
  reason. MiniAOD-only releases need a further amendment before any file is opened.
- **G5 luminosity:** the validated 2017 luminosity must be at least 5 fb-1, else NOT RUN.
- Every released 2017 era with a validated runs list is used; none is chosen by looking at data.

## 3. 2017 inputs and selection (era parameters only)

`cmsskim.py` 0.2.0 = 0.1.0 plus an `--era 2017` switch that changes **only** these items:

| Item | 2016 (frozen) | 2017 add-on |
|---|---|---|
| Records | section 2 of v0.1 | the 2017 records of section 2 above; DY: the first 6 files in sorted order of the DYJetsToLL_M-50 amcatnloFXFX record (MLM if no FXFX) |
| Validated runs, luminosity | 14220, 1059 | the portal's 2017 validated-runs JSON and its brilcalc summary |
| Trigger (OR of those present in the file) | four Mu23-Ele12 / Mu8-Ele23 paths | HLT_Mu23_TrkIsoVVL_Ele12_CaloIdL_TrackIdL_IsoVL(_DZ), HLT_Mu12_TrkIsoVVL_Ele23_CaloIdL_TrackIdL_IsoVL_DZ, HLT_Mu8_TrkIsoVVL_Ele23_CaloIdL_TrackIdL_IsoVL_DZ |
| Noise flags (those present) | v0.1 list | v0.1 list plus ecalBadCalibFilter |
| b tag, DeepJet medium | btagDeepFlavB > 0.2489 | btagDeepFlavB > 0.3040 (UL2017) |

Everything else is unchanged: lepton and jet definitions, the m(llbb) x cos(phi*) 36-bin fit
histogram, the generator classes, the reweighted-window signal templates (singlet primary),
cross sections and normalisation. If a pre-registered branch is missing from the 2017 files, the
simulation skim aborts (it runs first) and a numbered amendment comes before any data skim.
No L1 pre-firing or pile-up weights, as in 2016 (rate effects go into the free normalisation).

## 4. Combined fit (`cmsfit.py` 0.2.0)

NLL = NLL_2016 + NLL_2017, each exactly the v0.1 section 6 form on its own 36 bins, with:
- **shared:** mu = sigma(eta_t) in pb; theta_muR, theta_muF, theta_ISR, theta_FSR, theta_thr
  (same generator setup both years); theta_tW, theta_oth;
- **per year:** k_tt (k16, k17, each in [0.3, 3]); theta_JES (detector calibration differs);
  the Barlow-Beeston gamma_i of each bin;
- starts, bounds, scan, interval and Asimov construction as in v0.1 section 6 and 0.1.1 (a)-(j),
  with the background-only starts of 0.1.1 (b) applied to both k_tt together.
On a 2016-only input, `cmsfit.py` 0.2.0 must reproduce 0.1.0's NLL values to 1e-6 (a unit test).

## 5. Hypotheses, gates and our predictions (fixed now)

| | Quantity | Grades | Our prior |
|---|---|---|---|
| H5A (simulation only, before any 2017 data skim) | combined Z_A at 8.8 pb, singlet | HIGH >= 3; MEDIUM 1.5-3; LOW < 1.5 | 35 / 50 / 15 % |
| H5 detection | combined Z, singlet | EVIDENCE >= 3; HINT 2-3; NOT SEEN < 2 | 25 / 35 / 40 % |
| H6 year agreement | \|mu16 - mu17\| / sqrt(s16^2 + s17^2), s = half-width of each year's own 68 % interval | CONSISTENT < 2, else TENSION | 90 / 10 % |
| H7 spin | the v0.1 H3 rule on the combined NLL | SINGLET PREFERRED / NOT SINGLET / UNRESOLVED | 35 / 10 / 55 % |

mu17 comes from a 2017-only fit with the same model (information only apart from its use in H6).
Gates: G1-G4 of v0.1 apply to each year (G1 for 2017: >= 8,000,000 tt events and the same
generator and weight checks; G2: >= 95 % of the files of every 2017 MuonEG record) and G4 to the
combined fit; G5 as above. Any failed gate makes the dependent grades NOT GRADABLE, published
with the reason. Information only: per-year pulls, fitted nuisances, the combined fit with the
unchanged and triplet-like templates, and Z_A(combined) / Z_A(2016) against the statistics-only
expectation sqrt(1 + L17 / L16).

## 6. Order of operations and the guard against tuning

1. This amendment is committed (now). 2. `cmsskim.py` 0.2.0 and `cmsfit.py` 0.2.0 with tests are
published, then the 2017 simulation skims run and H5A is graded on simulation only. 3. Only then
are the 2017 data skims filed; then the 2017-only and combined fits; H5-H7 graded and published
whatever they say.

**Guard.** The 2016 data fit may be unblinded before 2017 is released. After that moment, a
change to the 2017 analysis may touch only the era parameters of section 3 (record ids, file
lists, validated runs, luminosity, trigger names actually present, branch names renamed by a
newer NanoAOD). Any other change is published as a deviation, and H5-H7 are then reported as
information only, not graded. Nothing changes after the combined fit runs.

## 7. Limits known now

All v0.1 limits apply to 2017 too (e-mu only, proxies for m(tt) and c_hel, no scale factors, flat
JES proxy, reweighted-window signal). 2017 has more pile-up than 2016; pile-up is not reweighted.
The year split of nuisances (JES per year, theory shared) is a simple choice, not the CMS model.
Even with 2017, the combined data stay a fraction of the 138 fb-1 CMS used; a positive H5 would
show the excess is visible in public data, not measure it better than CMS.
