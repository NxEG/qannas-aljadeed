#!/usr/bin/env python3
"""A build from data/ must reproduce what is published, or fail.

This repo publishes from the gh-pages branch and never commits the generated site to main
(site/ is gitignored), so the question is not "is the committed page what the build makes" -
there is no committed page. It is "is what is deployed what the build makes", because a hand
edit made straight on gh-pages is exactly as invisible as a hand edit on a generated page.

So: build in a throwaway copy, fetch the gh-pages tree, and compare every file the build
writes against the deployed one. A file that is missing on gh-pages, or differs, fails.

If gh-pages cannot be fetched the check says so and fails: "could not verify" is not "fine".

    python3 scripts/check_build_reproduces.py
"""
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {".git", "__pycache__", "node_modules", "site"}


def digest(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def copy_repo(dst):
    for name in os.listdir(ROOT):
        if name in SKIP:
            continue
        src = os.path.join(ROOT, name)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(dst, name), symlinks=True)
        else:
            shutil.copy2(src, os.path.join(dst, name))


def fetch_published(dst):
    """The gh-pages tree, as published."""
    r = subprocess.run(["git", "fetch", "--depth", "1", "origin", "gh-pages:refs/remotes/origin/gh-pages"], cwd=ROOT,
                       capture_output=True, text=True)
    if r.returncode != 0:
        return None, (r.stderr or r.stdout).strip().splitlines()[-1][:160]
    r = subprocess.run(["git", "archive", "--format=tar", "origin/gh-pages"], cwd=ROOT, capture_output=True)
    if r.returncode != 0:
        return None, "git archive origin/gh-pages failed"
    tar = os.path.join(dst, "published.tar")
    open(tar, "wb").write(r.stdout)
    out = os.path.join(dst, "published")
    os.makedirs(out, exist_ok=True)
    subprocess.run(["tar", "-xf", tar, "-C", out], check=True)
    return out, None


def main():
    tmp = tempfile.mkdtemp(prefix="qannas-build-")
    repo = os.path.join(tmp, "repo")
    os.makedirs(repo)
    copy_repo(repo)
    r = subprocess.run([sys.executable, "build.py"], cwd=repo, capture_output=True, text=True)
    if r.returncode != 0:
        print("FAIL build.py does not run: %s" % (r.stdout + r.stderr).strip().splitlines()[-1][:200])
        shutil.rmtree(tmp, ignore_errors=True)
        return 1
    published, err = fetch_published(tmp)
    if published is None:
        print("FAIL could not read what is published (gh-pages): %s" % err)
        shutil.rmtree(tmp, ignore_errors=True)
        return 1
    built_root = os.path.join(repo, "site")
    bad, checked = [], 0
    for dirpath, dirnames, filenames in os.walk(built_root):
        for name in filenames:
            p = os.path.join(dirpath, name)
            rel = os.path.relpath(p, built_root)
            checked += 1
            pub = os.path.join(published, rel)
            if not os.path.exists(pub):
                bad.append((rel, "the build writes it and it is not on gh-pages"))
            elif digest(pub) != digest(p):
                bad.append((rel, "what is published is not what the build makes"))
    shutil.rmtree(tmp, ignore_errors=True)
    for rel, why in bad[:40]:
        print("FAIL %s: %s" % (rel, why))
    if len(bad) > 40:
        print("... and %d more" % (len(bad) - 40))
    if bad:
        print("%d of %d built file(s) do not match what is published" % (len(bad), checked))
        return 1
    print("the build reproduces what is published: %d file(s)" % checked)
    return 0


if __name__ == "__main__":
    sys.exit(main())
