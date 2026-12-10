"""Trade Watch: India's trade quarter by quarter, from the monthly files that
scripts/fetch_tradestat.py downloads from the Commerce Ministry's Export
Import Data Bank.

Quarters are financial-year quarters (Q1 April to June ... Q4 January to
March). Each quarter's value is the April-to-date total at the quarter's
last month minus the April-to-date total at the previous quarter's last
month (Q1 is the April-to-June total itself). The same quarter a year
earlier comes from the previous-year columns of the same files, which the
portal has already revised.

Writes public/data/tradewatch.json: for every quarter, India's totals and
balance, services trade (RBI, from the board's indicators), every HS
chapter with its contribution to growth, partner countries, the largest HS
8-digit products and the biggest movers among them, and the largest
partners by chapter. Run after fetch_tradestat.py:
    python3 scripts/build_trade_watch.py
"""

from __future__ import annotations

import glob
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "tradestat"
OUT = ROOT / "public" / "data" / "tradewatch.json"
THEME = ROOT / "data" / "tradewatch_theme.json"   # the quarter's thematic sector: name and HS chapters
TRADE = ROOT / "public" / "data" / "trade"
INDICATORS = ROOT / "public" / "data" / "indicators.json"
QMONTHS = {6: (1, "Apr-Jun"), 9: (2, "Jul-Sep"), 12: (3, "Oct-Dec"), 3: (4, "Jan-Mar")}


def load(p):
    return json.loads(Path(p).read_text())


def r1(x):
    return None if x is None else round(x, 1)


def growth(prev, cur):
    return None if not prev or prev <= 0 or cur is None else round((cur / prev - 1) * 100, 1)


def prev_qe(ym: str) -> str | None:
    y, m = map(int, ym.split("-"))
    if m == 6:
        return None                         # Q1: April-June is the cumulative itself
    m -= 3
    if m <= 0:
        y, m = y - 1, m + 12
    return f"{y:04d}-{m:02d}"


def fy_of(ym: str) -> tuple[int, int, str, str]:
    y, m = map(int, ym.split("-"))
    q, months = QMONTHS[m]
    start = y if m >= 4 else y - 1
    return start, q, f"{start}-{str(start + 1)[2:]}", f"{months} {y}"


def nice(s: str) -> str:
    s = re.sub(r"\s+", " ", s or "").strip().rstrip(".")
    return s[:1].upper() + s[1:].lower() if s.isupper() else s


def country_map() -> dict:
    """DGCI&S country names ("U S A", "CHINA P RP") -> the board's id and name."""
    m = {}
    for f in glob.glob(str(TRADE / "*" / "country" / "*.json")):
        d = load(f)
        m[d["dgcis_name"].strip().upper()] = (d["id"], d["name"])
    return m


def chapter_names() -> dict:
    out = {}
    for f in ("exports.json", "imports.json"):
        p = TRADE / f
        if p.exists():
            out.update({c["hs2"]: c["name"] for c in load(p)["chapters"]})
    return out


def quarter_rows(cur: dict, prv: dict | None) -> dict:
    """{key: [m_prev, m_cur, cum_prev, cum_cur]} x2 -> {key: (prev_year_quarter, quarter)}"""
    out = {}
    for k in set(cur) | set(prv or {}):
        a = cur.get(k, [0, 0, 0, 0])
        b = (prv or {}).get(k, [0, 0, 0, 0]) if prv is not None else [0, 0, 0, 0]
        q_prev = (a[2] or 0) - (b[2] or 0)
        q_cur = (a[3] or 0) - (b[3] or 0)
        if q_prev or q_cur:
            out[k] = (q_prev, q_cur)
    return out


def services(ind: dict, ym: str) -> dict | None:
    """Services exports and imports in the quarter and a year earlier (RBI, US$ bn -> mn)."""
    y, m = map(int, ym.split("-"))
    months = [(y, m - k) if m - k > 0 else (y - 1, m - k + 12) for k in range(3)]
    out = {}
    for key, iid in (("exports", "services_exports"), ("imports", "services_imports")):
        item = next((i for i in ind if i["id"] == iid), None)
        if not item:
            return None
        h = {p["date"][:7]: p["value"] for p in item["history"] if p.get("value") is not None}
        cur = [h.get(f"{a:04d}-{b:02d}") for a, b in months]
        prev = [h.get(f"{a - 1:04d}-{b:02d}") for a, b in months]
        if None in cur:
            return None
        out[key] = [r1(sum(prev) * 1000) if None not in prev else None, r1(sum(cur) * 1000)]
    return out


def theme_inputs(theme: dict, hs8: dict, names: dict, dep: dict) -> dict | None:
    """Imports of the theme's key inputs (named HS 4-digit headings), with main suppliers from dependence.json."""
    inp = theme.get("inputs")
    if not inp:
        return None
    heads = set(inp["headings"])
    rows = {k: v for k, v in hs8.items() if k[:4] in heads}
    t = (sum(v[0] for v in rows.values()), sum(v[1] for v in rows.values()))
    sup = {}
    if dep:
        i = dep["periods"].index(dep["latest_full"])
        sup = {p["hs8"]: (p["top"][i], p["share"][i]) for p in dep["products"] if p.get("top") and p["top"][i]}
    lines = [{"hs8": k, "name": nice(names["hs8"].get(k, k)), "prev": r1(v[0]), "cur": r1(v[1]), "growth": growth(*v),
              "supplier": sup.get(k, (None, None))[0], "supplier_share": sup.get(k, (None, None))[1]}
             for k, v in sorted(rows.items(), key=lambda kv: -kv[1][1])[:10]]
    return {"label": inp["label"], "label_hi": inp.get("label_hi"), "prev": r1(t[0]), "cur": r1(t[1]), "growth": growth(*t),
            "lines": lines, "supplier_year": dep.get("latest_full") if dep else None}


def theme_part(theme: dict, tot, hs2: dict, hs8: dict, cur: dict, prv: dict | None, pq, names, cmap, chap) -> dict:
    """The thematic sector inside one flow and quarter: chapters, products, partners."""
    ch = set(theme["chapters"])
    rows = {k: v for k, v in hs2.items() if k in ch}
    t = (sum(v[0] for v in rows.values()), sum(v[1] for v in rows.values()))
    prods = [{"hs8": k, "name": nice(names["hs8"].get(k, k)), "hs2": k[:2], "prev": r1(v[0]), "cur": r1(v[1]),
              "growth": growth(*v), "change": r1(v[1] - v[0])} for k, v in hs8.items() if k[:2] in ch]
    partners = []
    if cur.get("country_hs2") and (pq is None or (prv and prv.get("country_hs2"))):
        for k, crow in cur["country_hs2"].items():
            prow = (prv or {}).get("country_hs2", {}).get(k) if pq else None
            if pq and prow is None:
                continue
            qr = quarter_rows({h: v for h, v in crow.items() if h in ch}, {h: v for h, v in (prow or {}).items() if h in ch} if pq else None)
            a, b = sum(v[0] for v in qr.values()), sum(v[1] for v in qr.values())
            cid, cname = cmap.get(k.strip().upper(), (None, nice(k)))
            partners.append({"id": cid, "name": cname, "prev": r1(a), "cur": r1(b), "growth": growth(a, b),
                             "share": r1(b / t[1] * 100) if t[1] else None})
        partners.sort(key=lambda p: -(p["cur"] or 0))
    return {"prev": r1(t[0]), "cur": r1(t[1]), "growth": growth(*t), "share": r1(t[1] / tot[1] * 100) if tot[1] else None,
            "contrib": round((t[1] - t[0]) / tot[0] * 100, 2) if tot[0] else None,
            "chapters": sorted(({"hs2": k, "name": chap.get(k) or nice(names["hs2"].get(k, k)), "prev": r1(v[0]), "cur": r1(v[1]),
                                 "growth": growth(*v), "share": r1(v[1] / t[1] * 100) if t[1] else None} for k, v in rows.items()),
                               key=lambda r: -(r["cur"] or 0)),
            "products": sorted(prods, key=lambda p: -(p["cur"] or 0))[:15],
            "product_gains": sorted(prods, key=lambda p: -(p["change"] or 0))[:8],
            "product_falls": sorted(prods, key=lambda p: (p["change"] or 0))[:8],
            "lines": len(prods),
            "partners": partners[:12],
            "partners_note": "largest 15 partners of the flow only" if partners else None}


def build_quarter(ym: str, flows: dict, names: dict, cmap: dict, chap: dict, ind: list, theme: dict | None = None) -> dict | None:
    start, q, fy, label = fy_of(ym)
    pq = prev_qe(ym)
    out = {"id": f"fy{str(start + 1)[2:]}-q{q}", "label": f"Q{q} FY{str(start + 1)[2:]}", "fy": fy, "months": label,
           "quarter_end": ym, "flows": {}}
    for flow, files in flows.items():
        cur = files.get(ym)
        prv = files.get(pq) if pq else None
        if cur is None or (pq and prv is None):
            return None
        tot = quarter_rows({"_": cur["total"]}, {"_": prv["total"]} if prv else None)["_"]
        hs2 = quarter_rows(cur["hs2"], prv["hs2"] if prv else None)
        hs8 = quarter_rows(cur["hs8"], prv["hs8"] if prv else None)
        cty = quarter_rows(cur["countries"], prv["countries"] if prv else None)
        dp = tot[1] - tot[0]
        sectors = sorted(({"hs2": k, "name": chap.get(k) or nice(names["hs2"].get(k, k)), "prev": r1(v[0]), "cur": r1(v[1]),
                           "growth": growth(*v), "share": r1(v[1] / tot[1] * 100) if tot[1] else None,
                           "contrib": round((v[1] - v[0]) / tot[0] * 100, 2) if tot[0] else None}
                          for k, v in hs2.items()), key=lambda s: -(s["cur"] or 0))
        partners = []
        for k, v in cty.items():
            cid, cname = cmap.get(k.strip().upper(), (None, nice(k)))
            partners.append({"id": cid, "name": cname, "dgcis": k, "prev": r1(v[0]), "cur": r1(v[1]), "growth": growth(*v),
                             "share": r1(v[1] / tot[1] * 100) if tot[1] else None, "change": r1(v[1] - v[0])})
        partners.sort(key=lambda p: -(p["cur"] or 0))
        prods = [{"hs8": k, "name": nice(names["hs8"].get(k, k)), "hs2": k[:2], "prev": r1(v[0]), "cur": r1(v[1]),
                  "growth": growth(*v), "change": r1(v[1] - v[0])} for k, v in hs8.items()]
        ph = {}
        if cur.get("country_hs2") and (pq is None or (prv and prv.get("country_hs2"))):
            for k, rows in cur["country_hs2"].items():
                pr = (prv or {}).get("country_hs2", {}).get(k) if pq else None
                if pq and pr is None:
                    continue
                qr = quarter_rows(rows, pr if pq else None)
                cid, cname = cmap.get(k.strip().upper(), (None, nice(k)))
                top = sorted(qr.items(), key=lambda kv: -kv[1][1])[:6]
                ph[cname] = {"id": cid, "rows": [{"hs2": h, "name": chap.get(h) or nice(names["hs2"].get(h, h)), "prev": r1(v[0]),
                                                  "cur": r1(v[1]), "growth": growth(*v)} for h, v in top]}
        out["flows"][flow] = {
            "status": cur["status"]["month"], "prev": r1(tot[0]), "cur": r1(tot[1]), "growth": growth(*tot),
            "ytd": [r1(cur["total"][2]), r1(cur["total"][3])], "ytd_growth": growth(cur["total"][2], cur["total"][3]),
            "partners_count": sum(1 for p in partners if (p["cur"] or 0) > 0),
            "sectors": sectors,
            "partners": partners[:30],
            "partner_gains": sorted(partners, key=lambda p: -(p["change"] or 0))[:8],
            "partner_falls": sorted(partners, key=lambda p: (p["change"] or 0))[:8],
            "products": sorted(prods, key=lambda p: -(p["cur"] or 0))[:25],
            "product_gains": sorted(prods, key=lambda p: -(p["change"] or 0))[:12],
            "product_falls": sorted(prods, key=lambda p: (p["change"] or 0))[:12],
            "lines": len(prods),
            "by_partner": ph,
        }
        if theme:
            out.setdefault("theme", {"name": theme["name"], "chapters": theme["chapters"]})[flow] = \
                theme_part(theme, tot, hs2, hs8, cur, prv, pq, names, cmap, chap)
            if flow == "imports" and theme.get("inputs"):
                dp_path = TRADE / "dependence.json"
                out["theme"]["inputs"] = theme_inputs(theme, hs8, names, load(dp_path) if dp_path.exists() else None)
        if dp:
            out["flows"][flow]["drivers_note"] = "contrib = change in the chapter as % of total in the same quarter a year earlier"
    x, m = out["flows"]["exports"], out["flows"]["imports"]
    out["balance"] = [r1(x["prev"] - m["prev"]), r1(x["cur"] - m["cur"])]
    out["services"] = services(ind, ym)
    out["provisional"] = x["status"] == "F" or m["status"] == "F"
    return out


def main() -> int:
    flows = {}
    for flow in ("exports", "imports"):
        flows[flow] = {Path(f).stem: load(f) for f in sorted(glob.glob(str(SRC / flow / "*.json")))}
    if not flows["exports"]:
        print("No tradestat files yet; run scripts/fetch_tradestat.py first.")
        return 0
    names = load(SRC / "names.json")
    cmap, chap = country_map(), chapter_names()
    ind = load(INDICATORS)["indicators"]
    theme = load(THEME) if THEME.exists() else None
    months = sorted(set(flows["exports"]) & set(flows["imports"]))
    quarters = [q for ym in months if (q := build_quarter(ym, flows, names, cmap, chap, ind, theme))]
    quarters.sort(key=lambda q: q["quarter_end"])
    doc = {"generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "source": "Ministry of Commerce and Industry, Export Import Data Bank (tradestat.commerce.gov.in), monthly data by HS code and country; services: RBI",
           "unit": "US$ million",
           "series": [{"id": q["id"], "label": q["label"], "months": q["months"],
                       "exports": q["flows"]["exports"]["cur"], "imports": q["flows"]["imports"]["cur"],
                       "exports_prev": q["flows"]["exports"]["prev"], "imports_prev": q["flows"]["imports"]["prev"],
                       "services_exports": (q["services"] or {}).get("exports", [None, None])[1],
                       "services_imports": (q["services"] or {}).get("imports", [None, None])[1],
                       "provisional": q["provisional"]} for q in quarters],
           "theme": ({k: theme[k] for k in ("name", "name_hi", "chapters", "quarter", "why", "why_hi", "inputs") if k in theme} | {
               "series": [{"id": q["id"], "label": q["label"], "exports": q["theme"]["exports"]["cur"], "imports": q["theme"]["imports"]["cur"],
                           "exports_prev": q["theme"]["exports"]["prev"], "share": q["theme"]["exports"]["share"]}
                          for q in quarters if q.get("theme")]}) if theme else None,
           "quarters": quarters}
    OUT.write_text(json.dumps(doc, ensure_ascii=False, separators=(",", ":")))
    last = quarters[-1] if quarters else None
    print(f"Wrote {OUT.relative_to(ROOT)}: {len(quarters)} quarters"
          + (f"; latest {last['label']} ({last['months']}): exports {last['flows']['exports']['cur']:,.0f} "
             f"({last['flows']['exports']['growth']}%), imports {last['flows']['imports']['cur']:,.0f} "
             f"({last['flows']['imports']['growth']}%)" if last else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
