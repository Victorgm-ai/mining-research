"""Build the catalyst calendar from every facts/<code>/next.csv.

Outputs:
  docs/catalysts.ics  - subscribe in Google/Apple/Outlook calendar
  docs/catalysts.csv  - flat table of all announced catalysts
  web/calendar.html   - WordPress block markup for the calendar page
Each event sits on the first day of the company's announced window (a month or quarter);
the title says the window, because companies rarely give exact dates.
"""
import csv, datetime, html, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
F = ROOT / "facts"
today = datetime.date.today()

# Companies kept out of the public calendar and feed while their section is private on the site.
# Mexico coverage was hidden on Dec 9, 2026; delete codes from this set to publish them again.
HIDDEN = {"ggd", "ktn", "priz", "slvr", "sm", "ssv", "txr", "vzla"}

def rows(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def company(code):
    kv = {r["key"]: r["value"] for r in rows(F / code / "company.csv")}
    name = re.sub(r"\s*\(formerly[^)]*\)", "", kv.get("name", code))
    name = re.sub(r",?\s+(Inc\.|Corp\.|Corporation|Ltd\.|Limited)$", "", name)
    return name, kv.get("ticker", "")

events = []
for nx in sorted(F.glob("*/next.csv")):
    code = nx.parent.name
    if code in HIDDEN:
        continue
    name, ticker = company(code)
    for r in rows(nx):
        start = r.get("window_start") or ""
        if not start:
            continue
        end = r.get("window_end") or start
        if end < today.isoformat():
            continue
        url = (re.findall(r"https?://[^\s;|]+", r.get("source", "")) or [""])[0]
        events.append(dict(code=code, name=name, ticker=ticker, when=r["when"], start=start, end=end,
                           catalyst=r["catalyst"], status=r.get("status", ""), conditions=r.get("conditions", ""), url=url))
events.sort(key=lambda x: (x["start"], x["end"], x["name"]))

def esc(s):
    return s.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", " ")

stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
ics = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Junior Mining Research//Catalysts//EN",
       "X-WR-CALNAME:Junior mining catalysts", "CALSCALE:GREGORIAN"]
for i, ev in enumerate(events):
    d0 = ev["start"].replace("-", "")
    d1 = (datetime.date.fromisoformat(ev["start"]) + datetime.timedelta(days=1)).strftime("%Y%m%d")
    ics += ["BEGIN:VEVENT", f"UID:{ev['code']}-{d0}-{i}@juniorminingresearch.ca", f"DTSTAMP:{stamp}",
            f"DTSTART;VALUE=DATE:{d0}", f"DTEND;VALUE=DATE:{d1}",
            "SUMMARY:" + esc(f"{ev['name']}: {ev['catalyst']} ({ev['when']} window)"),
            "DESCRIPTION:" + esc(f"{ev['status']}. {ev['conditions']} Source: {ev['url']} Independent research; not investment advice."),
            "URL:" + ev["url"], "END:VEVENT"]
ics.append("END:VCALENDAR")
(ROOT / "docs" / "catalysts.ics").write_text("\r\n".join(ics) + "\r\n", encoding="utf-8")

with open(ROOT / "docs" / "catalysts.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(events[0].keys()) if events else ["code"])
    w.writeheader(); w.writerows(events)

e = lambda s: html.escape(s or "", quote=False)
tr = "".join(f"<tr><td>{e(ev['when'])}</td><td>{e(ev['name'])}</td><td>{e(ev['catalyst'])}</td><td>{e(ev['status'][:1].upper() + ev['status'][1:].lower().replace('not verified', 'NOT VERIFIED'))}</td><td><a href=\"{html.escape(ev['url'])}\">source</a></td></tr>" for ev in events)
page = (f'<!-- wp:paragraph -->\n<p>Upcoming events that the Metals Investor Forum 2027 companies have announced themselves: resource updates, studies, construction milestones, first production. Listed {len(events)} events from today; updated {today.isoformat()}.</p>\n<!-- /wp:paragraph -->\n'
        '<!-- wp:group {"layout":{"type":"default"}} -->\n<div class="wp-block-group"><!-- wp:paragraph -->\n<p><strong>Add these events to your calendar.</strong> The calendar updates itself when we add or change an event. Each event sits on the first day of the announced window.</p>\n<!-- /wp:paragraph -->\n'
        '<!-- wp:buttons -->\n<div class="wp-block-buttons">'
        '<!-- wp:button {"backgroundColor":"theme-2","textColor":"theme-1"} -->\n<div class="wp-block-button"><a class="wp-block-button__link has-theme-1-color has-theme-2-background-color has-text-color has-background wp-element-button" href="https://calendar.google.com/calendar/render?cid=webcal%3A%2F%2Fraw.githubusercontent.com%2FVictorgm-ai%2Fmining-research%2Fmain%2Fdocs%2Fcatalysts.ics" target="_blank" rel="noreferrer noopener">Add to Google Calendar</a></div>\n<!-- /wp:button -->\n'
        '<!-- wp:button {"backgroundColor":"theme-2","textColor":"theme-1"} -->\n<div class="wp-block-button"><a class="wp-block-button__link has-theme-1-color has-theme-2-background-color has-text-color has-background wp-element-button" href="webcal://raw.githubusercontent.com/Victorgm-ai/mining-research/main/docs/catalysts.ics">Add to Apple or Outlook</a></div>\n<!-- /wp:button --></div>\n<!-- /wp:buttons --></div>\n<!-- /wp:group -->\n'
        '<!-- wp:table {"className":"is-style-stripes"} -->\n<figure class="wp-block-table is-style-stripes"><table><thead><tr><th>Window</th><th>Company</th><th>Catalyst</th><th>Status</th><th>Source</th></tr></thead>'
        f'<tbody>{tr}</tbody></table></figure>\n<!-- /wp:table -->\n'
        '<!-- wp:paragraph {"fontSize":"small"} -->\n<p class="has-small-font-size"><em>Dates are company targets from forward-looking statements. A month or quarter is the announced window, not an exact date, and targets often move. Independent research from public information; not investment advice.</em></p>\n<!-- /wp:paragraph -->\n')
(ROOT / "web").mkdir(exist_ok=True)
(ROOT / "web" / "calendar.html").write_text(page, encoding="utf-8")
print(f"{len(events)} upcoming catalysts")
