# AMENDMENT-CMSTOPO-0.1.3: the 2016 data skims are filed now, the data fit still waits for H4

MV2 of Munim, Inc. Written 2026-12-02 (about 19:30 UTC) by AI agents working in MV2's name.
Text CC BY 4.0, code Apache-2.0. Not affiliated with the CMS Collaboration. No human expert has
checked this yet.

**Blindness statement.** When this file was written: no data skim of
[PREREG-CMSTOPO-v0.1](PREREG-CMSTOPO-v0.1.md) had ever been filed (the four job files sat
unfiled under `jobs/staged/` since 2026-11-24, and the shared job queue held no job whose name
contains `cmsskim-data`); no collision event of the 2016 MuonEG records had been read by this
project; and the Asimov sensitivity job `cmsfit-asimov-v1` (H4) had been in the shared queue since
2026-12-01 00:15 UTC and had not started. Nothing in this amendment depends on any result.

## 1. Why

Section 10 of the pre-registration orders the work as: simulation skims, then `cmsfit.py` with
H4 graded on simulation, "only then" the data skims, then the data fit. The order exists so that
the expected sensitivity is graded, and the fit is frozen, before anyone sees the data.

The shared compute queue now holds about 290 jobs and runs about five at a time. The 1 GB,
100-minute H4 job has waited about 43 hours. Filing the four data skims only after H4 returns
adds a second wait of the same kind before the data fit can run. The data skims themselves do not
fit anything and print no mass or angle distribution (their log lines are file names, event counts
and timings). They can wait in the queue next to the H4 job without weakening the blind design,
provided the rules below hold.

## 2. What changes

1. The four staged data skims `cmsskim-data-g-p0-v1`, `cmsskim-data-g-p1-v1`,
   `cmsskim-data-h-p0-v1`, `cmsskim-data-h-p1-v1` are filed now, unchanged, except for the
   memory request: 1 GB instead of 2 GB. The six simulation skims peaked at 0.28 GB with the same
   code (results/cmsskim-tt-p0-v1/summary.json); smaller requests start sooner on the shared
   machines. Code (`cmsskim.py` 0.1.0, git blob 67962892cfadfcf7f2fa927ee2c2973a2312acb0),
   selection, records, file split, time cap and every other setting are unchanged. Each job writes
   the sha256 of `cmsskim.py`, `test_cmsskim.py` and the pre-registration, to be compared with the
   simulation skims' `sha256.txt`.
2. Nothing else in section 10 moves. **The data fit (`cmsfit-data-v1`) is filed only after H4 is
   graded from `cmsfit-asimov-v1` and committed under `results/cmsfit-asimov-v1/`**, exactly as
   staged in `jobs/staged/cmsfit-data-v1.README.txt`.

## 3. Rules that keep the test blind

- **H4 cannot be touched by the data.** `cmsfit-asimov-v1` is already queued with `cmsfit.py`
  pinned by git blob (c9d6fa27e353571c97cbc53e931d1583d3711e24) and its six simulation inputs
  pinned by commit and blob (jobs/cmsfit-asimov-v1/). In asimov mode the code aborts
  (`CMSFIT_BLIND_ABORT`) if a data skim is given. H4 is graded from that job alone.
- **The 2016 analysis is frozen from now on.** From the commit of this file, the only changes
  allowed to the 2016 analysis are infrastructure ones that do not depend on what the data
  contain: (a) a download route change already named in
  `jobs/staged/cmsskim-data-README.txt` (xrootd), and (b) if a part stops on its time cap
  (`skipped_time > 0`) or loses files to read failures so that gate G2 cannot pass, that whole
  record (G or H) is skimmed again as `-v2` with the same code split into 4 parts
  (`--nparts 4`); the v2 outputs then replace all v1 outputs of that record, so no file is
  counted twice. Any other change to selection, binning, templates, fit or grades is published as
  a deviation, and H1-H3 are then reported as information only, never graded.
- **What may be read before the data fit.** Until the data fit returns, a run may read from the
  data skims only: each job's `summary.json` status and exit codes, `sha256.txt`, `tests.txt`, and
  the `CMSSKIM_RECORD`, `CMSSKIM_RECORD_DONE`, `CMSSKIM_FILE` (OK / FAIL / SKIP_TIME / RETRY) and
  `CMSSKIM_DONE` lines, which give gate G2 and contain only file names, raw entry counts, selected
  counts and timings. The skim histograms (`skim-data_*.json`, `skim-data_*.txt`) are committed
  to `results/<job>/` as returned and are not opened, plotted or summarised before the data fit.
- The 2017 add-on (AMENDMENT-CMSTOPO-0.1.2) is unaffected.

## 4. Nothing else changes

Hypotheses H1-H4, their grade boundaries and our stated priors, gates G1-G4, cross sections,
templates, the fit model and the information-only list are exactly as in v0.1 and 0.1.1.
