"""Check every source link in facts/*.csv still answers. Writes link_report.md.
Exit code 1 if any link is broken, so the weekly Action shows a red mark."""
import csv, pathlib, re, sys, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent
urls = {}
for p in (ROOT / "facts").glob("*/*.csv"):
    for u in re.findall(r"https?://[^\s;|,\"]+", p.read_text(encoding="utf-8", errors="ignore")):
        urls.setdefault(u.split("#")[0], set()).add(p.parent.name)
bad = []
for u, codes in sorted(urls.items()):
    req = urllib.request.Request(u, method="GET", headers={"User-Agent": "Mozilla/5.0 (link check; juniorminingresearch.ca)"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            code = r.status
    except urllib.error.HTTPError as e:
        code = e.code
    except Exception as e:
        code = type(e).__name__
    if code not in (200, 301, 302, 403, 405, 429):
        bad.append((u, code, ", ".join(sorted(codes))))
lines = [f"# Link report\n", f"Checked {len(urls)} source links; {len(bad)} look broken.\n"]
lines += ["| Link | Result | Companies |", "|---|---|---|"] + [f"| {u} | {c} | {k} |" for u, c, k in bad]
(ROOT / "link_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(lines[1])
sys.exit(1 if bad else 0)
