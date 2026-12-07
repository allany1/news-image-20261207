"""Entry program for the news-image-20261207 bounty (photo edition).

Copies this repository's front-page PNG to the output directory as
entry.png and prints its sha256 digest, so two consecutive runs can be
checked byte-identical. Standard library only; no network access.
"""
import glob
import hashlib
import os
import shutil
import sys


def pick_source(root):
    hits = sorted(glob.glob(os.path.join(root, "*.png")))
    for h in hits:
        if os.path.basename(h) == "entry.png":
            return h
    return hits[0] if hits else None


def main():
    root = os.path.dirname(os.path.abspath(__file__))
    src = pick_source(root)
    if src is None:
        print("no PNG found in repository root", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    digest = hashlib.sha256(open(dst, "rb").read()).hexdigest()
    print("entry.png sha256:", digest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
