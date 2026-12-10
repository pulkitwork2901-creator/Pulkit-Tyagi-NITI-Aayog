"""Download India's monthly trade data from the Commerce Ministry's Export
Import Data Bank (tradestat.commerce.gov.in, "meidb" monthly section).

For each quarter-end month (June, September, December, March) and each flow
(exports, imports), it saves to data/tradestat/<flow>/<YYYY-MM>.json:
  - India's total,
  - every HS 2-digit chapter and every HS 8-digit line,
  - every partner country,
  - for the most recent quarters, the largest partners by HS chapter,
each with four numbers in US$ million: the month a year earlier, the month,
April-to-month of the previous financial year, and April-to-month of this
one. Quarters are then the difference of two April-to-date totals
(scripts/build_trade_watch.py).

Manners: identifies itself as "NITI-EF2-dashboard/1.0" (no browser
spoofing), waits between requests, and fetches each month once; a month the
site marks provisional "(F)" is fetched again after 20 days until it is
marked revised "(R)". The site's robots.txt allows all agents.

Safety: a month is saved only if its chapters and countries add up to its
total and the total agrees with the monthly figure already on the board
(RBI/Commerce) within 2%. Otherwise the last good file is kept and a warning
printed, so a change in the portal can never publish wrong numbers.

Run: python3 scripts/fetch_tradestat.py [--since 2023-06] [--partners 15]
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
import time
from datetime import date, datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "tradestat"
INDICATORS = ROOT / "public" / "data" / "indicators.json"
BASE = "https://tradestat.commerce.gov.in/meidb/"
UA = "NITI-EF2-dashboard/1.0"
PAUSE = 2.5            # seconds between requests
REFETCH_DAYS = 20      # provisional months are fetched again after this
PARTNER_MONTHS = 6     # partner-by-chapter detail for the latest N quarter-ends

# Form pages and their field names (they differ between pages).
FORMS = {
    "exports": {
        "hs": ("commoditywise_export", dict(month="ddMonth", year="ddYear", level="ddCommodityLevel", val="ddReportVal", fy="ddReportYear"), {"comlev": "all"}),
        "countries": ("country_wise_export", dict(month="cweMonth", year="cweYear", val="cweReportVal", fy="cweReportYear"), {"cweCountry": "all"}),
        "country_hs": ("country_wise_all_commodities_export", dict(month="cwcexddMonth", year="cwcexddYear", level="cwcexddCommodityLevel", val="cwcexddReportVal", fy="cwcexddReportYear", country="cwcexallcount"), {}),
    },
    "imports": {
        "hs": ("commoditywise_import", dict(month="imddMonth", year="imddYear", level="imddCommodityLevel", val="imddReportVal", fy="imddReportYear"), {"comlev": "all"}),
        "countries": ("country_wise_import", dict(month="cwimMonth", year="cwimYear", val="cwimReportVal", fy="cwimReportYear"), {"cwimCountry": "all"}),
        "country_hs": ("country_wise_all_commodities_import", dict(month="cwcimMonth", year="cwcimYear", level="cwcimCommodityLevel", val="cwcimReportVal", fy="cwcimReportYear", country="cwcimallcount"), {}),
    },
}
INDICATOR_ID = {"exports": "exports", "imports": "imports"}


class PortalError(RuntimeError):
    pass


class Client:
    def __init__(self):
        self.s = requests.Session()
        self.s.headers.update({"User-Agent": UA, "Accept": "text/html,*/*"})
        self.calls = 0
        self.options: dict[str, dict[str, str]] = {}

    def _pause(self):
        if self.calls:
            time.sleep(PAUSE)
        self.calls += 1

    def form(self, page: str) -> str:
        self._pause()
        r = self.s.get(BASE + page, timeout=60)
        r.raise_for_status()
        if page not in self.options:
            self.options[page] = {html.unescape(n).strip(): v for v, n in
                                  re.findall(r'<option value="(\d+)">\s*([^<]+?)\s*</option>', r.text)}
        return r.text

    def query(self, page: str, fields: dict) -> str:
        """Fetch the form for a fresh token, then post it. Retries on expiry or 5xx."""
        for attempt in range(4):
            page_html = self.form(page)
            m = re.search(r'name="_token" value="([^"]+)"', page_html)
            if not m:
                raise PortalError(f"{page}: no form token (portal changed?)")
            self._pause()
            r = self.s.post(BASE + page, data={"_token": m.group(1), **fields}, timeout=240,
                            headers={"Referer": BASE + page})
            if r.status_code == 200:
                return r.text
            if r.status_code in (419, 429, 500, 502, 503, 504):
                time.sleep(10 * (attempt + 1))
                continue
            r.raise_for_status()
        raise PortalError(f"{page}: failed after retries")


def num(s: str):
    s = s.replace(",", "").strip()
    if s in ("", "-"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def cells(row: str) -> list[str]:
    return [" ".join(html.unescape(re.sub(r"<[^>]+>", " ", c)).split())
            for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S)]


def parse(text: str, kind: str) -> dict:
    """Rows of a result table -> {key: [m_prev, m_cur, cum_prev, cum_cur]}, total, labels, status."""
    rows = [cells(r) for r in re.findall(r"<tr[^>]*>(.*?)</tr>", text, re.S)]
    head = next((r for r in rows if r and r[0].startswith("S")), None)
    if not head:
        raise PortalError("no result table (portal changed?)")
    status = {"month": "F" if "(F)" in " ".join(head[-5:-3]) else "R"}
    out, names, total = {}, {}, None
    for r in rows:
        if not r or r is head or r[0] == "HSCode":
            continue
        if not r[0].isdigit():
            if any("Total" in c for c in r[:3]) and len(r) >= 6:
                v = [num(c) for c in r[-6:]]
                total = [v[0], v[1], v[3], v[4]]
            continue
        if kind == "hs":
            if len(r) < 9:
                continue
            key, name, v = r[1], r[2], [num(c) for c in r[3:9]]
        else:
            if len(r) < 8:
                continue
            key, name, v = r[1], r[1], [num(c) for c in r[2:8]]
        out[key] = [v[0], v[1], v[3], v[4]]
        names[key] = name
    if total is None:
        raise PortalError("no total row (portal changed?)")
    return {"rows": out, "names": names, "total": total, "status": status}


def quarter_ends(since: str, until: date) -> list[str]:
    y, m = map(int, since.split("-"))
    out = []
    while (y, m) <= (until.year, until.month):
        if m in (3, 6, 9, 12):
            out.append(f"{y:04d}-{m:02d}")
        m += 1
        if m > 12:
            y, m = y + 1, 1
    return out


def reference(flow: str) -> dict:
    """The board's own monthly totals (US$ bn) to check against."""
    try:
        ind = json.loads(INDICATORS.read_text())["indicators"]
    except Exception:  # noqa: BLE001
        return {}
    item = next((i for i in ind if i["id"] == INDICATOR_ID[flow]), None)
    return {p["date"][:7]: p["value"] * 1000 for p in (item or {}).get("history", []) if p.get("value") is not None}


def close(a, b, tol):
    return a is not None and b is not None and abs(a - b) <= tol * max(abs(b), 1)


def fetch_month(c: Client, flow: str, ym: str, partners: int) -> dict | None:
    y, m = map(int, ym.split("-"))
    pg, f, extra = FORMS[flow]["countries"]
    common = {f["month"]: m, f["year"]: y, f["val"]: 1, f["fy"]: 1}
    countries = parse(c.query(pg, {**common, **extra}), "countries")
    if not countries["total"][1]:
        return None                                  # not published yet
    doc = {"flow": flow, "month": ym, "fetched": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "unit": "US$ million", "columns": ["month a year earlier", "month", "Apr-month, previous FY", "Apr-month, this FY"],
           "status": countries["status"], "total": countries["total"],
           "countries": countries["rows"]}
    hs_names = {}
    for level in (2, 8):
        pg, f, extra = FORMS[flow]["hs"]
        res = parse(c.query(pg, {f["month"]: m, f["year"]: y, f["level"]: level, f["val"]: 1, f["fy"]: 1, **extra}), "hs")
        doc[f"hs{level}"] = {k: v for k, v in res["rows"].items() if any(v)}
        hs_names[f"hs{level}"] = res["names"]
    if partners:
        pg, f, extra = FORMS[flow]["country_hs"]
        if not c.options.get(pg):
            c.form(pg)
        top = sorted(((k, v) for k, v in countries["rows"].items() if v[3]), key=lambda kv: -kv[1][3])[:partners]
        doc["country_hs2"] = {}
        for name, _ in top:
            cid = (c.options.get(pg) or {}).get(name)
            if not cid:
                continue
            res = parse(c.query(pg, {f["month"]: m, f["year"]: y, f["level"]: 2, f["val"]: 1, f["fy"]: 1, f["country"]: cid}), "hs")
            doc["country_hs2"][name] = {k: v for k, v in res["rows"].items() if any(v)}
    doc["_names"] = hs_names
    return doc


def check(doc: dict, ref: dict) -> list[str]:
    problems = []
    t = doc["total"]
    for key in ("hs2", "countries"):
        s = sum((v[3] or 0) for v in doc[key].values())
        if not close(s, t[3], 0.01):
            problems.append(f"{key} add to {s:,.0f}, total says {t[3]:,.0f}")
    r = ref.get(doc["month"])
    if r is not None and not close(t[1], r, 0.02):
        problems.append(f"month total {t[1]:,.0f} vs board {r:,.0f}")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", default="2023-06")
    ap.add_argument("--partners", type=int, default=15)
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    today = date.today()
    months = quarter_ends(a.since, today)
    recent = set(months[-PARTNER_MONTHS - 1:])
    c = Client()
    names_path = OUT / "names.json"
    names = json.loads(names_path.read_text()) if names_path.exists() else {"hs2": {}, "hs8": {}}
    changed = 0
    for flow in ("exports", "imports"):
        ref = reference(flow)
        (OUT / flow).mkdir(parents=True, exist_ok=True)
        for ym in months:
            path = OUT / flow / f"{ym}.json"
            if path.exists() and not a.force:
                old = json.loads(path.read_text())
                age = (datetime.now(timezone.utc) - datetime.fromisoformat(old["fetched"])).days
                partners_missing = ym in recent and not old.get("country_hs2")
                if (old["status"]["month"] == "R" or age < REFETCH_DAYS) and not partners_missing:
                    continue
            try:
                doc = fetch_month(c, flow, ym, a.partners if ym in recent else 0)
            except (PortalError, requests.RequestException) as e:
                print(f"WARN {flow} {ym}: {e}; keeping the last good copy")
                continue
            if doc is None:
                print(f"{flow} {ym}: not published yet")
                continue
            problems = check(doc, ref)
            if problems:
                print(f"WARN {flow} {ym}: {'; '.join(problems)}; not saved")
                continue
            for lv, d in doc.pop("_names").items():
                names[lv].update(d)
            path.write_text(json.dumps(doc, separators=(",", ":")))
            changed += 1
            print(f"{flow} {ym}: saved ({doc['status']['month']}), total {doc['total'][1]:,.0f} for the month, "
                  f"{len(doc['hs8'])} HS8 lines, {len(doc['countries'])} countries, "
                  f"{len(doc.get('country_hs2', {}))} partners by chapter; {c.calls} requests so far")
    names_path.write_text(json.dumps(names, ensure_ascii=False, separators=(",", ":")))
    print(f"Done: {changed} month files written, {c.calls} requests.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
