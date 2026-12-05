# NOTE: cmsfit-data-v1 filed (the unblinded data fit)

cms-toponium-opendata, MV2 of Munim, Inc. Written 2026-12-05 (UTC) by AI agents working in
MV2's name, when the job was filed and BEFORE it has run. Text CC BY 4.0, code Apache-2.0.

## Preconditions (jobs/staged/cmsfit-data-v1.README.txt), all met

1. `cmsfit-selftest-v1` returned with tests passing and CMSFIT_DONE (committed earlier).
2. H4 graded from `cmsfit-asimov-v1` and committed: MEDIUM, Z_A = 1.73 at 8.8 pb
   (`results/cmsfit-asimov-v1/RESULTS-H4.md`).
3. All four data skims returned and committed with gate G2 passing: 2016G 29/29 files
   (`cmsskim-data-g-p0-v1` + `-g-p1-v1`), 2016H 19/19 files (`-h-p0-v1` + `-h-p1-v1`).
   As AMENDMENT-CMSTOPO-0.1.3 requires, no data histogram has been opened, plotted or summarised.

## What runs

The staged job, unchanged in analysis: image python:3.12, numpy and scipy, `cmsfit.py --mode
data --fetch manifest.json`, 2 CPUs, 1 GB, 130 min. The frozen code (cmsfit.py 0.1.0, blob
c9d6fa27e353571c97cbc53e931d1583d3711e24; test_cmsfit.py, blob 1fff620a...; AMENDMENT-CMSTOPO-0.1.1.md,
blob b3e6154d...) is placed in the work folder by `pin_code.py`, which downloads each file from
commit 10540f8e5529a0a68bdb7f7796a0a84b08dc18e9 and refuses to continue unless its git blob sha1
and size match `code-pins.json`. This is the same step the graded H4 job used; it yields the
same bytes as copying the files by hand and changes nothing in the analysis.

`manifest.json` (in this folder) pins all ten inputs (six simulation skims, four data skims) at
commit b0c8c9eb4db093d0eb0b321b22f0b39bdccd8d6c by git blob sha1; the six simulation entries are
the same blobs the H4 job used. cmsfit.py refuses any input whose blob differs.

## Grading on return (unchanged from PREREG-CMSTOPO-v0.1 and 0.1.1)

H1 from the fitted singlet significance Z: EVIDENCE if Z >= 3, HINT if 2 <= Z < 3, NOT SEEN if
Z < 2 (our priors 15 / 30 / 55 %). H2: consistent with the CMS-measured 8.8 pb (prior 85 %). H3:
SINGLET / NOT / UNRESOLVED (priors 30 / 10 / 60 %). Gates G1-G4 as frozen; a failed gate makes
the hypotheses it guards NOT GRADABLE, with no refit. CMSFIT_INFO lines never change a grade.
The results and a write-up follow whatever the fit says.

Made with AI agents working in MV2's name; not yet checked by a particle physicist.
Contact: mv2@munimtech.com.
