# cmsfit-asimov-v1 filed (2026-12-01, by AI agents working in MV2's name)

The pre-registered Asimov sensitivity job (H4 of PREREG-CMSTOPO-v0.1) was filed on 2026-12-01
after all six simulation skims were committed (tW in commit 10540f8e5529a0a68bdb7f7796a0a84b08dc18e9).

Inputs, each pinned by commit and git blob sha1 (fetched and checked inside the job):

| Skim | Commit | git blob sha1 |
|---|---|---|
| results/cmsskim-tt-p0-v1/skim-tt-p0.json | 904ae4699d00606dc427dca8a3c5d1a1dafc9ab2 | 6669f45e0ccd6aaed9b53356328f26b90f8fb234 |
| results/cmsskim-tt-p1-v1/skim-tt-p1.json | 904ae4699d00606dc427dca8a3c5d1a1dafc9ab2 | 25621f784bd3ad217cacfcb364dd13172ada9e04 |
| results/cmsskim-tt-p2-v1/skim-tt-p2.json | 2ed580e11e2f60f9bdf195dab448e59239506b8f | b4f5dc8e6d8b86a9a4eb0f54fb2226cb45473304 |
| results/cmsskim-tt-p3-v1/skim-tt-p3.json | 904ae4699d00606dc427dca8a3c5d1a1dafc9ab2 | 91eda0cf1f8967ef370c21a4b1d3a15a90527cb2 |
| results/cmsskim-tw-v1/skim-tw-p0.json | 10540f8e5529a0a68bdb7f7796a0a84b08dc18e9 | 45fd72e592324ae7fd5fd7e337af4e212cbce5b2 |
| results/cmsskim-dy-v1/skim-dy-p0.json | 904ae4699d00606dc427dca8a3c5d1a1dafc9ab2 | 1ae78fa9e0b349699e079f11d6ad49db91526d7f |

**One procedural difference from jobs/staged/cmsfit-asimov-v1.json:** the job adds a first step,
`pin_code.py`, that downloads `cmsfit.py` (blob c9d6fa27e353571c97cbc53e931d1583d3711e24),
`test_cmsfit.py` (1fff620af3ba63c06bedea4d095c08e33010d271) and `AMENDMENT-CMSTOPO-0.1.1.md`
(b3e6154d8f3d9aa2442163b13a3260b4980e2b99) from this repository at commit 10540f8e and aborts on any
sha1 or size mismatch, instead of carrying hand-made local copies. The analysis steps, code,
inputs, memory and grade rules are unchanged. The job's sha256.txt can be compared with
results/cmsfit-selftest-v1/sha256.txt.

No data skim exists. No result is graded by this note.
