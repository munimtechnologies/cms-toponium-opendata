# Data skims of Run2016H (MuonEG, record 30561): cmsskim-data-h-p0-v1 and -p1-v1

MV2 of Munim, Inc. (mv2@munimtech.com), 2026-12-04. Made with AI agents working in MV2's name; no human expert has checked it. Text CC BY 4.0, code Apache-2.0.

Both parts of the 2016H MuonEG data skim, pre-registered in PREREG-CMSTOPO-v0.1 and amendment 0.1.3, ran on Tango with the same `cmsskim.py` as every simulation skim (sha256 `01e87d0d...`, equal to the MC skims' `sha256.txt`), code pins OK and 17 of 17 unit tests passing.

| part | files assigned | done | failed | skipped for time | entries read | selected (nominal) | minutes |
|---|---|---|---|---|---|---|---|
| p0 (2026-12-04 07:17-08:02 UTC) | 10 | 10 | 0 | 0 | 15,389,047 | 19,334 | 36.4 |
| p1 (2026-12-04 00:53-01:12 UTC) | 9 | 9 | 0 | 0 | 13,847,469 | 16,633 | 14.7 |

Gate G2 for this record (files done / files assigned, both parts) = 19 / 19 = 100 % >= 95 %: **PASS**. One file in p0 needed one retry after a read timeout and then completed.

The skim outputs (`skim-data_H-p*.json`, `.txt`) are committed unopened. Nothing has been fitted: the data fit (`cmsfit-data-v1`) is filed only after the two Run2016G parts (`cmsskim-data-g-p{0,1}-v1`, still queued) also pass G2. Expected sensitivity, already graded (H4 = MEDIUM, Z_A = 1.73 at the CMS-measured 8.8 pb), means a NOT SEEN result would be the most likely outcome even if toponium is present at that size.
