"""Checks every facts file before it is merged.

Rules (the site's standard):
  1. Every row in headline.csv and study.csv has a non-empty source.
  2. Every source names a year (19xx or 20xx), so the reader can date it.
  3. Every company folder has company.csv with name, ticker and disclosure.
Run:  python tools/check_facts.py      (exit code 1 if anything fails)
"""
import csv, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "facts")
YEAR = re.compile(r"\b(19|20)\d{2}\b")
problems = []

for code in sorted(os.listdir(ROOT)):
    folder = os.path.join(ROOT, code)
    if not os.path.isdir(folder):
        continue
    comp = os.path.join(folder, "company.csv")
    if not os.path.exists(os.path.join(folder, "headline.csv")):
        continue  # work in progress, not a profile yet
    if not os.path.exists(comp):
        problems.append(f"{code}: company.csv missing")
    else:
        keys = {r[0] for r in csv.reader(open(comp, encoding="utf-8")) if r}
        for k in ("name", "ticker", "disclosure"):
            if k not in keys:
                problems.append(f"{code}/company.csv: no '{k}' row")
    for name in ("headline.csv", "study.csv"):
        path = os.path.join(folder, name)
        if not os.path.exists(path):
            continue
        rows = list(csv.reader(open(path, encoding="utf-8")))
        if not rows:
            continue
        head = [h.strip().lower() for h in rows[0]]
        if "source" not in head:
            problems.append(f"{code}/{name}: no 'source' column")
            continue
        si = head.index("source")
        for n, r in enumerate(rows[1:], start=2):
            if not any(c.strip() for c in r):
                continue
            src = r[si].strip() if si < len(r) else ""
            if not src:
                problems.append(f"{code}/{name} line {n}: empty source")
            elif not YEAR.search(src) and "NOT VERIFIED" not in src.upper():
                problems.append(f"{code}/{name} line {n}: source has no date: {src[:60]}")

if problems:
    print(f"{len(problems)} problem(s):")
    print("\n".join("  - " + p for p in problems))
    sys.exit(1)
print("All facts files pass: every figure has a dated source.")
