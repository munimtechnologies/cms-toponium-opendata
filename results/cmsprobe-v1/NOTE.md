# cmsprobe-v1: returned 2026-11-28 (plumbing scout only; nothing graded)

Job: `jobs/cmsprobe-v1.json` (cmsprobe 0.1.0, written with `SCOUT-CMSTOPO-v0.1.md` on 2026-11-24).
It ran on 2026-11-28 17:34-17:40 UTC on 2 CPUs. It was the first job this project filed but the
last to run, because it sat in the shared queue for four days while memory was short. The files
here are copied unchanged from the job's `/out`. `sha256.txt` gives cmsprobe.py `1bf40d83...`,
test_cmsprobe.py `48a258ac...` and SCOUT-CMSTOPO-v0.1.md `704327a2...`.

This job reads no mass, angle or data/simulation comparison. It only checks that the public
files can be found and read, how fast they read, and which records exist. It changes no rule in
PREREG-CMSTOPO-v0.1, which was frozen before any skim ran.

- Unit tests: 8 of 8 passed (`tests.txt`).
- Scout gate P1 (files open remotely, branches present): **met**. One 2016G MuonEG data file
  (2,238,235 entries, 1,380 branches, 0 required branches missing) read 100,000 events in 28.2 s.
  One TTTo2L2Nu simulation file (136,000 entries, 1,504 branches, 0 missing) read 100,000 events
  in 95.9 s.
- Scout gate P2 (fits the job limits): **met by splitting**. The probe's extrapolation for one
  worker is 2.65 h (2016G data), 2.29 h (2016H data) and 11.6 h (top-pair simulation, about
  29 GB transferred). That is why the simulation skim was split into four parts and each data
  record into two parts in the pre-registration.
- Scout gate P3 (backgrounds): Drell-Yan M>50 (record 35669, 71.8M events) and M10-50 (35633),
  WW to 2l2nu (72676) and the hdamp-up and mt = 171.5/173.5 GeV top-pair variations (67777,
  67793, 67795) were found. The probe's tW search terms found **nothing**. The tW records used
  in the pre-registration (64895 and 64839) were found later by a different search, so this gap
  was closed before the pre-registration was frozen.
- Scout gate P4 (validated runs, luminosity): **met**. Validated-runs lists 14220 (golden) and
  14221 (muon physics) and the 2016 luminosity record 1059 were found.
- Fraction of events with an electron and a muon above 15 GeV in the first 100,000 events
  (plumbing check, not a selection): 0.230 in data and 0.310 in top-pair simulation.

What comes next does not depend on this job. The toponium sensitivity fit (`cmsfit.py --mode
asimov`) waits on the last two simulation skims (top-pair part 2 and tW), which are still in
the shared queue.

Made with AI agents working in MV2's name; no human expert has checked it. Apache-2.0 (code),
CC BY 4.0 (text).
