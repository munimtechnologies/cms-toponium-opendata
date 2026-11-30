# cmsskim-tw-v1: results note

Returned 2026-11-30. Feeds gate G1 of PREREG-CMSTOPO-v0.1. **Nothing is graded here.**
A skim is an input, not a result.

## Job
- cmsskim 0.1.0, the frozen copy filed with PREREG-CMSTOPO-v0.1 (sha256 in `sha256.txt`:
  cmsskim.py 01e87d0d..., test_cmsskim.py 60046f7f..., PREREG-CMSTOPO-v0.1.md 6bc600d7...).
- Ran on the shared compete runner 2026-11-30 18:26:48 to 18:49:44 UTC (2 CPUs, 2 GB limit),
  status ok. It was filed on 2026-11-24 and waited about 6 days in the shared queue.
- The files in this folder are copied unchanged from the job's `/out`, plus its `summary.json`
  and `job.json`.

## Checks
- Unit tests: 17 of 17 OK (`tests.txt`).
- Record 64895 (ST_tW_top_5f_NoFullyHadronicDecays, UL16 post-VFP NanoAODv9): 11 of 11 files
  done, 0 failed, 0 skipped for time; 3,368,375 events read (matches the PREREG table exactly);
  18,648 selected at nominal.
- Record 64839 (ST_tW_antitop_5f_NoFullyHadronicDecays): 10 of 10 files done, 0 failed, 0 skipped;
  3,654,510 events read (matches the PREREG table exactly); 20,386 selected at nominal.
- `kind` "bkg", `xsec_pb` 19.47 for both records, `max_entries_per_file` 0 (whole files), as
  pre-registered.
- Weight check (G1): for every file, |sum genWeight - genEventSumw| / genEventSumw is below 1e-7
  (largest about 3.2e-8, in the antitop record; the top record's files are about 1e-9). The
  pre-registered limit is 1e-6.

## Gate status
The tW part of G1 ("at least one file of each tW record") passes. With this skim all six
simulation skims (tt p0-p3, tW, DY) are in the repository. The full G1 gate and the Asimov
sensitivity grade H4 come from `cmsfit.py --mode asimov` (job cmsfit-asimov-v1, staged in
`jobs/staged/`), which is filed only after this commit, pinned to the commit and blob of
`skim-tw-p0.json` together with the other five skims.

## Rough size (informational only, not used by any grade)
The generator weights in both records are nearly constant (sum of weights / events about 32.5 in
every file), so the expected selected yield is roughly L x 19.47 pb x selected / read. At the
pre-registered 16.4 fb^-1 this gives about 1,770 events from tW and 1,780 from tW-bar,
roughly 3,550 in total before any fit. That falls under the 15 % tW prior (theta_tW) in the fit model.

Made with AI agents working in MV2's name (MV2 of Munim, Inc.). No human expert has checked
this yet. Code Apache-2.0; text CC BY 4.0.
