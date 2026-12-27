#!/usr/bin/env python3
"""Classify the files where the build and the deployed site disagree.

"Not matching" is not one condition, and each has a different fix:
  stale     the build produces the file and it differs from what is deployed -> redeploy
  orphan    the deployed file has no counterpart in the build -> the item left items.json
  manual    the deployed file differs and its last gh-pages commit is not a deploy commit

    python3 scripts/classify_build_drift.py [--examples N]
"""
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {".git", "__pycache__", "node_modules", "site"}


def digest(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def copy_repo(dst):
    for name in os.listdir(ROOT):
        if name in SKIP:
            continue
        src = os.path.join(ROOT, name)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(dst, name), symlinks=True)
        else:
            shutil.copy2(src, os.path.join(dst, name))


def git(args, cwd=ROOT):
    return subprocess.run(["git"] + args, cwd=cwd, capture_output=True, text=True)


def main():
    n = 5
    if "--examples" in sys.argv:
        n = int(sys.argv[sys.argv.index("--examples") + 1])
    tmp = tempfile.mkdtemp(prefix="qannas-drift-")
    repo = os.path.join(tmp, "repo")
    os.makedirs(repo)
    copy_repo(repo)
    subprocess.run([sys.executable, "build.py"], cwd=repo, check=True, capture_output=True)
    git(["fetch", "--depth", "1", "origin", "gh-pages:refs/remotes/origin/gh-pages"])
    tar = os.path.join(tmp, "p.tar")
    # binary output: text=True would decode the tarball and fail
    arch = subprocess.run(["git", "archive", "--format=tar", "origin/gh-pages"], cwd=ROOT,
                          capture_output=True)
    open(tar, "wb").write(arch.stdout)
    published = os.path.join(tmp, "published")
    os.makedirs(published, exist_ok=True)
    subprocess.run(["tar", "-xf", tar, "-C", published], check=True)

    built_root = os.path.join(repo, "site")
    built = {}
    for dirpath, _, files in os.walk(built_root):
        for name in files:
            p = os.path.join(dirpath, name)
            built[os.path.relpath(p, built_root)] = digest(p)
    pub = {}
    for dirpath, _, files in os.walk(published):
        for name in files:
            p = os.path.join(dirpath, name)
            pub[os.path.relpath(p, published)] = digest(p)

    same = [r for r in built if r in pub and built[r] == pub[r]]
    differ = [r for r in built if r in pub and built[r] != pub[r]]
    orphan = [r for r in pub if r not in built]
    extra = [r for r in built if r not in pub]

    print("build produces %d file(s); gh-pages publishes %d" % (len(built), len(pub)))
    print("  identical      %d" % len(same))
    print("  differ         %d  (stale or manual)" % len(differ))
    print("  published only %d  (orphan: no source in the build)" % len(orphan))
    print("  built only     %d  (never deployed)" % len(extra))

    def last_commit(rel):
        r = git(["log", "-1", "--format=%ad|%s", "--date=short", "origin/gh-pages", "--", rel])
        return r.stdout.strip() or "no commit found"

    for label, rows in (("DIFFER", differ), ("ORPHAN", orphan)):
        print("\n%s examples:" % label)
        for rel in rows[:n]:
            print("  %-62s %s" % (rel[:62], last_commit(rel)[:90]))

    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
