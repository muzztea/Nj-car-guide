#!/usr/bin/env python3
"""Sanity check: build every post (as of a far-future date) into a temp copy and
confirm all internal links resolve, then exit non-zero on problems.
Usage: python3 src/check.py"""
import glob, os, re, shutil, subprocess, sys, tempfile

repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tmp = tempfile.mkdtemp()
shutil.copytree(os.path.join(repo, "src"), os.path.join(tmp, "src"), ignore=shutil.ignore_patterns("__pycache__"))
out = subprocess.run([sys.executable, os.path.join(tmp, "src", "build.py"), "--date", "2099-01-01"], capture_output=True, text=True)
print(out.stdout.strip() or out.stderr.strip())
if out.returncode:
    sys.exit(out.returncode)
bad = []
for f in glob.glob(os.path.join(tmp, "**", "*.html"), recursive=True):
    if "/src/" in f:
        continue
    for h in re.findall(r'href="([^"#]+)"', open(f, encoding="utf-8").read()):
        if h.startswith(("http", "/", "mailto", "tel")):
            continue
        p = os.path.normpath(os.path.join(os.path.dirname(f), h))
        if h.endswith("/"):
            p = os.path.join(p, "index.html")
        if not os.path.exists(p):
            bad.append(f"{os.path.relpath(f, tmp)} -> {h}")
sys.path.insert(0, os.path.join(tmp, "src"))
import schedule
from build import ALL  # noqa: E402  (already built; import is cheap)
missing = [s for s in schedule.QUEUE if s not in ALL]
dupes = {s for s in schedule.QUEUE if schedule.QUEUE.count(s) > 1}
shutil.rmtree(tmp)
for b in bad: print("BROKEN LINK", b)
for m in missing: print("QUEUED BUT NOT WRITTEN", m)
for d in dupes: print("DUPLICATE IN QUEUE", d)
print(f"Total posts: {len(ALL)} (target {schedule.TARGET_TOTAL})")
sys.exit(1 if (bad or missing or dupes) else 0)
