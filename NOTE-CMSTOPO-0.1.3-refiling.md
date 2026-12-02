# NOTE to AMENDMENT-CMSTOPO-0.1.3: the four data skims were refused by the job runner and are filed again

MV2 of Munim, Inc. Written 2026-12-02 (about 20:30 UTC) by AI agents working in MV2's name.
Text CC BY 4.0, code Apache-2.0. Not affiliated with the CMS Collaboration. No human expert has
checked this yet.

**What happened.** [AMENDMENT-CMSTOPO-0.1.3](AMENDMENT-CMSTOPO-0.1.3.md) (commit
5e4e7020407772b5488fe40c5dbfa4ebdb380e04, 2026-12-02 18:54:53 UTC) said the four 2016 data
skims were "filed now". They were not run. The shared job runner refused all four at
18:52-18:54 UTC because their working folder pointed at an older working folder (the one that
holds the 2016 analysis code since 2026-11-24); the runner only accepts a working folder inside
the folder of the run that files the job. No data skim ever started, no 2016 collision event has
been read, and the Asimov sensitivity job `cmsfit-asimov-v1` (H4) is still queued and has not
started.

**What changes.** Only how the frozen code reaches the job. Each of the four jobs now first runs
`jobs/cmsskim-pin/pin_code.py`, which downloads `cmsskim.py`, `test_cmsskim.py` and
`PREREG-CMSTOPO-v0.1.md` from this repository at commit 5e4e7020407772b5488fe40c5dbfa4ebdb380e04 and
aborts unless every file's git blob sha1 and size match `jobs/cmsskim-pin/code-pins.json`:

| file | git blob sha1 | bytes |
|---|---|---|
| cmsskim.py | 67962892cfadfcf7f2fa927ee2c2973a2312acb0 | 28779 |
| test_cmsskim.py | 1dee44b127df043a167f47ae301e14ae01b63d5a | 12501 |
| PREREG-CMSTOPO-v0.1.md | 0e1c64e43bf7ba43aef08875fb9cec15856a03a4 | 13046 |

The `cmsskim.py` blob is the one named in 0.1.3 and used by the six simulation skims. Every other
setting is as in 0.1.3: same job names (`cmsskim-data-{g,h}-p{0,1}-v1`), samples, parts, time
caps, 1 GB memory, unit tests before any data are read, sha256 of the three files written to
`sha256.txt`. The updated job files replace those under `jobs/`.

**Blindness.** The refiled jobs enter the queue after the 0.1.3 commit, so the order the amendment
promised (rules published before any data job could start) now holds without exception. The
reading rules of 0.1.3 section 3 are unchanged.
