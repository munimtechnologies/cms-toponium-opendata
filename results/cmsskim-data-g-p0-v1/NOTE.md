# Data skim of Run2016G (MuonEG, record 30528), part 0 of 2: cmsskim-data-g-p0-v1

MV2 of Munim, Inc. (mv2@munimtech.com), 2026-12-04. Made with AI agents working in MV2's name; no human expert has checked it. Text CC BY 4.0, code Apache-2.0.

Part 0 of the pre-registered 2016G MuonEG data skim (PREREG-CMSTOPO-v0.1, amendment 0.1.3) ran on the Dell (2026-12-04 18:32-19:35 UTC) with the same `cmsskim.py` as every simulation skim and the other three data skims (sha256 `01e87d0d...`), code pins OK x3 and 17 of 17 unit tests passing.

| part | files assigned | done | failed | skipped for time | entries read | selected (nominal) | minutes |
|---|---|---|---|---|---|---|---|
| p0 | 15 | 15 | 0 | 0 | 19,202,637 | 17,751 | 48.7 |
| p1 (committed earlier) | 14 | 14 | 0 | 0 | 14,651,975 | 14,045 | 19.9 |

Three files hit a network read timeout once and succeeded on their single retry (logged as `CMSSKIM_FILE RETRY 0 ... TimeoutError` in `run.txt`); no file failed.

## Gate G2 (graded by its frozen rule: files done / files assigned >= 95 % per MuonEG record)

| record | run | files done / assigned | G2 |
|---|---|---|---|
| 30528 | 2016G | 29 / 29 (100 %) | PASS |
| 30561 | 2016H | 19 / 19 (100 %) | PASS (graded 2026-12-04, results/cmsskim-data-h-p0-v1/NOTE.md) |

Both data records pass G2. The skim outputs (`skim-data_G-p0.json`, `.txt`) are committed unopened: no histogram of collision data has been looked at. Nothing has been fitted.

## Next
The unblinded data fit `cmsfit-data-v1` (frozen `cmsfit.py` 0.1.0, blob `c9d6fa27...`, unchanged since 2026-11-24) is filed in the next run, with a manifest pinning all ten skims (six simulation, four data) by commit and git blob sha1 read from this repository's tree. It grades H1 (evidence / hint / not seen), H2 (consistency with the CMS-measured 8.8 pb) and H3 under the rules frozen in PREREG-CMSTOPO-v0.1. The expected sensitivity is H4 = MEDIUM (Z_A = 1.73 at 8.8 pb), so "not seen" is the most likely outcome even if toponium is present at the CMS-measured size.
