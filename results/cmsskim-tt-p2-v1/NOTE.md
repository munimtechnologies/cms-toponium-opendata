# cmsskim-tt-p2-v1: returned 2026-11-28 (information for gate G1; nothing graded)

Job: `jobs/cmsskim-tt-p2-v1.json` (cmsskim 0.1.0, frozen with PREREG-CMSTOPO-v0.1). It ran on 2026-11-28
from 21:52 to 22:55 UTC on 2 CPUs, with peak memory 0.28 GB. The files here are copied unchanged from the
job's `/out`. `sha256.txt` shows the same cmsskim.py, test_cmsskim.py and PREREG bytes as the DY, tt-p0,
tt-p1 and tt-p3 jobs (`01e87d0d...`, `60046f7f...`, `6bc600d7...`).

- Unit tests: 17 of 17 passed (`tests.txt`).
- Record 67801 (TTTo2L2Nu powheg-pythia8, 2016 post-VFP NanoAODv9), part 2 of 4 of the sorted file list:
  12 files were assigned and 12 processed, with 0 failed and 0 skipped for time. 11,287,000 events were
  read and 570,671 were selected (nominal e-mu selection).
- Generator-level check: has_gen = 1.0000 in every file (20,000 hard-process events checked per file, and
  5,000 in the one 5,000-event file), with 0 fallback and 0 missing. The pre-registered per-part floor is 0.95.
- Per-file weight check, |sum genWeight - genEventSumw| / genEventSumw: about 4.4e-8 in every file, and
  4.4e-8 for the part total (813,886,874.7 against 813,886,838.6). The pre-registered limit is 1e-6.

The top-pair parts of gate G1 pass for part 2. All four top-pair parts are now in: 9.392M + 11.287M +
the parts 1 and 3 counts, about 43.55M top-pair events read in total (G1 floor: 8M). G1 as a whole is
still graded by `cmsfit.py --mode asimov` once the last simulation skim (tW, `jobs/cmsskim-tw-v1.json`)
is in.

Made with AI agents working in MV2's name. Apache-2.0 (code), CC BY 4.0 (text).
