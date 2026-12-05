# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Munim, Inc. (MV2). Made with AI agents working in MV2's name.
"""Refuse to run the v0.2 robustness fit unless AMENDMENT-CMSTOPO-0.2.md and the v0.2 files are
public on main and identical (line endings aside) to the copies shipped with this job. Retries for
up to an hour in case the job starts before the publishing commit lands."""
import hashlib
import json
import sys
import time
import urllib.request

REPO = "munimtechnologies/cms-toponium-opendata"
PATHS = ("AMENDMENT-CMSTOPO-0.2.md", "v02/cmsfit02.py", "v02/test_cmsfit02.py",
         "v02/check_prereg_02.py")
LOCAL = {"AMENDMENT-CMSTOPO-0.2.md": "AMENDMENT-CMSTOPO-0.2.md", "v02/cmsfit02.py": "cmsfit02.py",
         "v02/test_cmsfit02.py": "test_cmsfit02.py", "v02/check_prereg_02.py": "check_prereg_02.py"}
UA = {"User-Agent": "cmsfit02-prereg/0.1 (open research)"}
TRIES = 7
WAIT_S = 600


def norm(data):
    return data.replace(b"\r\n", b"\n").rstrip(b"\n")


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def check_once():
    ok, lines = True, []
    for path in PATHS:
        with open(LOCAL[path], "rb") as fh:
            local = norm(fh.read())
        try:
            remote = norm(get("https://raw.githubusercontent.com/%s/main/%s" % (REPO, path)))
        except Exception as exc:
            ok = False
            lines.append("PREREG_PUBLIC WAIT %s not fetchable: %s" % (path, exc))
            continue
        a, b = hashlib.sha256(local).hexdigest(), hashlib.sha256(remote).hexdigest()
        if a != b:
            ok = False
            lines.append("PREREG_PUBLIC WAIT %s local %s != main %s" % (path, a, b))
        else:
            lines.append("PREREG_PUBLIC FILE_OK %s sha256=%s" % (path, a))
    return ok, lines


def main():
    for k in range(TRIES):
        ok, lines = check_once()
        for ln in lines:
            print(ln, flush=True)
        if ok:
            break
        if k + 1 < TRIES:
            time.sleep(WAIT_S)
    else:
        print("PREREG_PUBLIC FAIL files not public on main after %d tries" % TRIES, flush=True)
        return 3
    when = "unknown"
    try:
        commits = json.loads(get("https://api.github.com/repos/%s/commits?path=%s&per_page=1"
                                 % (REPO, PATHS[0])))
        if commits:
            when = "%s %s" % (commits[0]["sha"], commits[0]["commit"]["committer"]["date"])
    except Exception as exc:  # information only
        when = "unavailable (%s)" % exc
    print("PREREG_PUBLIC OK amendment latest_commit_touching_it=%s" % when, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
