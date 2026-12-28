"""Build WordPress block markup for a company profile from facts/<code>/*.csv.
Usage: python web_page.py <code> <version> <date>  -> web/<code>.html"""
import csv, sys, html, re
from pathlib import Path
from urllib.parse import urlsplit, unquote

def rows(p):
    if not Path(p).exists():
        return []
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def kv(p):
    return {r["key"]: r["value"] for r in rows(p)}

def e(s):
    return html.escape(s or "", quote=False)

def para(t, cls=""):
    if cls:
        return (f'<!-- wp:paragraph {{"className":"{cls}"}} -->\n'
                f'<p class="{cls}">{t}</p>\n<!-- /wp:paragraph -->\n')
    return f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->\n'

def head(t, lvl=2):
    return f'<!-- wp:heading {{"level":{lvl}}} -->\n<h{lvl} class="wp-block-heading">{e(t)}</h{lvl}>\n<!-- /wp:heading -->\n'

ROOT = Path("facts")

URL = re.compile(r"https?://[^\s;|]+")

def source_label(url):
    """A readable destination label for citations that include multiple URLs."""
    parsed = urlsplit(url)
    leaf = unquote(parsed.path.rstrip("/").rsplit("/", 1)[-1])
    if re.search(r"mda|md[&_-]?a|management-discussion", leaf, re.I):
        return "MD&A"
    if re.search(r"(?:^|[-_ ])fs(?:[-_. ]|$)|financial[-_ ]statements", leaf, re.I):
        return "Financial statements"
    if re.search(r"43[-_ ]?101|technical[-_ ]report", leaf, re.I):
        return "Technical report"
    if re.fullmatch(r"[a-z0-9-]{20,}", leaf, re.I) and "-" in leaf:
        words = re.sub(r"-\d{4}-\d{2}-\d{2}$", "", leaf).replace("-", " ")
        if re.search(r"[a-z]{3,} [a-z]{3,}", words, re.I):
            return words[:1].upper() + words[1:]
    if parsed.path.lower().endswith(".pdf"):
        return "Open source PDF"
    return "Open source (" + (parsed.hostname or "website").removeprefix("www.") + ")"


def linkify(s):
    """Escape a cell and turn citation URLs into descriptive links."""
    s = s or ""
    urls = URL.findall(s)
    text = URL.sub("", s)
    text = re.sub(r"\s*\|\s*(?=;|$)", "", text)
    text = re.sub(r"\s*\|\s*", " ", text).strip(" ;")
    text = re.sub(r"\s*;\s*", "; ", text)
    if not urls:
        return e(text)
    if len(urls) == 1 and text:
        return f'<a href="{html.escape(urls[0], quote=True)}">{e(text)}</a>'
    def anchor(url):
        label = source_label(url)
        context = html.escape(f"{label} — {text or url}", quote=True)
        return f'<a href="{html.escape(url, quote=True)}" aria-label="{context}">{e(label)}</a>'
    links = " ".join(anchor(u) for u in urls)
    return (e(text) + " · " if text else "") + links


def table(hdr, body):
    th = "".join(f"<th>{e(h)}</th>" for h in hdr)
    tr = "".join("<tr>" + "".join(f'<td data-label="{e(h)}">{linkify(c)}</td>' for h, c in zip(hdr, r)) + "</tr>" for r in body)
    return ('<!-- wp:table {"className":"is-style-stripes"} -->\n<figure class="wp-block-table is-style-stripes">'
            f'<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></figure>\n<!-- /wp:table -->\n')

def ul(items, ordered=False):
    tag = "ol" if ordered else "ul"
    attr = ' {"ordered":true}' if ordered else ""
    li = "".join(f'<!-- wp:list-item -->\n<li>{x}</li>\n<!-- /wp:list-item -->\n' for x in items)
    return f'<!-- wp:list{attr} -->\n<{tag} class="wp-block-list">{li}</{tag}>\n<!-- /wp:list -->\n'


SPECIAL = {
    "resource": ("resource_history.csv", "year", ["indicated_moz", "inferred_moz"], "Moz gold", "Resource by year"),
    "studies": ("studies.csv", None, ["npv_cad_b"], "C$ billions", "After-tax NPV by study"),
    "production": ("production.csv", "period", ["koz_aueq"], "koz AuEq per year", "Planned annual production"),
    "drilling": ("drilling.csv", "period", ["metres"], "metres", "Drilling over time"),
    "financing": ("financing.csv", "date", ["cad_m"], "C$ millions", "Money raised"),
    "npv": ("npv.csv", None, ["npv_cad_b"], "C$ billions", "After-tax NPV at two gold prices"),
}

def fmt(v, mx, decimals=2):
    if decimals == 3:
        return f"{v:,.3f}".rstrip("0").rstrip(".")
    if mx < 100:
        s = f"{v:,.2f}".rstrip("0").rstrip(".")
        return s
    return f"{v:,.0f}"

def chart_block(code):
    d = ROOT / code
    caps = rows(d / "captions.csv") if (d / "captions.csv").exists() else []
    for cap in caps:
        name = cap["chart"]
        title = cap.get("title") or ""
        unit = cap.get("unit") or ""
        if (d / f"bars_{name}.csv").exists():
            data = rows(d / f"bars_{name}.csv")
            keys = list(data[0].keys())
            lab, cols = keys[0], keys[1:]
            labels = [r[lab].replace(" | ", " ") for r in data]
            if not unit:
                unit = cols[0]
        elif name in SPECIAL and (d / SPECIAL[name][0]).exists():
            f, lab, cols, u, t = SPECIAL[name]
            data = rows(d / f)
            title = title or t
            unit = unit or u
            if name == "studies":
                labels = [f'{r["study"]} {r["date"]} (US${int(float(r["gold_usd"])):,} gold)' for r in data]
            elif name == "npv":
                labels = [f'At US${int(float(r["gold_price"])):,} gold' for r in data]
            else:
                labels = [r[lab] for r in data]
        else:
            continue
        vals = [[float(r[c] or 0) for c in cols] for r in data]
        mx = max(sum(v) for v in vals) or 1
        out = [f'<div class="vgc"><h3>{e(title)}</h3><p class="sub">{e(unit)}</p>']
        stacked = len(cols) == 2 and any("ind" in c.lower() for c in cols)
        if len(cols) == 2 and not stacked:
            mx = max(max(v) for v in vals) or 1
            for l, v in zip(labels, vals):
                for i, x in enumerate(v):
                    nm = f"{l} ({cols[i]})"
                    out.append(f'<div class="row"><div class="nm">{e(nm)}</div><div class="track"><div class="seg {"ind" if i == 0 else "inf"}" style="width:{x/mx*100:.1f}%"></div></div><div class="tot">{fmt(x, mx)}</div></div>')
        else:
            for l, v in zip(labels, vals):
                cls0 = "inf" if "inferred" in l.lower() else "ind"
                segs = "".join(f'<div class="seg {cls0 if i == 0 else "inf"}" style="width:{x/mx*100:.1f}%"></div>' for i, x in enumerate(v))
                out.append(f'<div class="row"><div class="nm">{e(l)}</div><div class="track">{segs}</div><div class="tot">{fmt(sum(v), mx, 3 if name == "resource" and stacked else 2)}</div></div>')
        if stacked:
            n1, n2 = [c.replace("_moz", "").replace("_", " ").capitalize() for c in cols]
            out.append(f'<div class="key"><span><i style="background:#0F2A1D"></i>{e(n1)}</span><span><i style="background:#A8946A"></i>{e(n2)}</span></div>')
        out.append(f'<p class="note">{e(cap["caption"])}</p></div>')
        return "<!-- wp:html -->\n" + "".join(out) + "\n<!-- /wp:html -->\n"
    return ""

def build(code, version, date):
    d = ROOT / code
    c = kv(d / "company.csv")
    out = para(f'<strong>{e(c["ticker"])}</strong> · {e(c["project"])}')
    out += para(f'<em>Stage:</em> {e(c["stage"])}')
    out += para(f'<em>Profile {e(version)}, updated {e(date)}. Built from public company disclosures; every figure carries its source and date.</em>', "jmr-stamp")
    out += chart_block(code)
    out += head("Key numbers")
    out += table(["Figure", "What it is", "Source"],
                 [[r["value"], r["label"], r["source"]] for r in rows(d / "headline.csv")])
    out += head(c.get("table_title") or "Key facts")
    out += table(["Item", "Detail", "Source"],
                 [[r["item"], r["value"], r["source"]] for r in rows(d / "study.csv")])
    if (d / "next.csv").exists():
        out += head("What comes next (company plans)")
        nx = rows(d / "next.csv")
        conds = [r.get("conditions", "") for r in nx]
        common = max(set(conds), key=conds.count) if len(nx) > 2 and conds.count(max(set(conds), key=conds.count)) > 2 else None
        items = []
        for r in nx:
            st = r.get("status", "")
            st = st[0] + st[1:].lower().replace("not verified", "NOT VERIFIED") if st else ""
            cx = "" if r.get("conditions", "") == common else (" " + r.get("conditions", ""))
            cond = f' <em>{e(st)}.{e(cx)}</em>' if st else ""
            items.append(f'<strong>{e(r["when"])}:</strong> {e(r["catalyst"])}.{cond} {linkify(r.get("source", ""))}')
        out += ul(items)
        if common:
            out += f'<!-- wp:paragraph {{"fontSize":"small"}} -->\n<p class="has-small-font-size"><em>{e(common)}</em></p>\n<!-- /wp:paragraph -->\n'

        out += head("Recent milestones", 3)
        out += ul([f'<strong>{e(r["when"])}:</strong> {e(r["what"])}' + (f' {linkify(r["source"])}' if r.get("source") else "") for r in rows(d / "milestones.csv")])
    else:
        out += head("What comes next (company plans)")
        out += ul([f'<strong>{e(r["when"])}:</strong> {e(r["what"])}' for r in rows(d / "milestones.csv")])
    out += head("Questions I'd ask management")
    out += ul([e(r["question"]) for r in rows(d / "questions.csv")], ordered=True)
    out += head("Sources")
    out += ul([linkify(r["source"]) for r in rows(d / "sources.csv")])
    out += para(f'<em>Disclosure: {e(c["disclosure"])} Independent research from public information; not investment advice and no price targets. Items marked NOT VERIFIED could not be confirmed in a primary source.</em>', "jmr-disclosure")
    out = ('<!-- wp:group {"className":"jmr-profile","layout":{"type":"constrained"}} -->\n<div class="wp-block-group jmr-profile">'
           + out + '</div>\n<!-- /wp:group -->\n')
    return c["name"], out

if __name__ == "__main__":
    code, ver, date = sys.argv[1:4]
    name, markup = build(code, ver, date)
    Path("web").mkdir(exist_ok=True)
    Path(f"web/{code}.html").write_text(markup)
    print(name, len(markup))
