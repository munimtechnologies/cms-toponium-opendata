# Apache-2.0. MV2 of Munim, Inc. (made with AI agents working in his name).
# Fetch the frozen analysis code from munimtechnologies/cms-toponium-opendata at a pinned
# commit, check each file's git blob sha1 and size, and write it into the working folder.
# Any mismatch aborts the job before any collision event is read.
import hashlib
import json
import sys
import urllib.request

RAW = "https://raw.githubusercontent.com/munimtechnologies/cms-toponium-opendata/"


def blob_sha1(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def main(pins_path):
    with open(pins_path) as f:
        pins = json.load(f)
    for p in pins:
        url = RAW + p["commit"] + "/" + p["path"]
        req = urllib.request.Request(url, headers={"User-Agent": "cmsskim-pin/0.1 (open-data research)"})
        with urllib.request.urlopen(req, timeout=300) as r:
            data = r.read()
        sha = blob_sha1(data)
        if sha != p["git_sha1"] or len(data) != p["size"]:
            print("PIN_CODE MISMATCH %s sha=%s size=%d" % (p["path"], sha, len(data)), flush=True)
            return 3
        with open(p["path"], "wb") as f:
            f.write(data)
        print("PIN_CODE OK %s %s %d" % (p["path"], sha, len(data)), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "code-pins.json"))
