"""Draft Trade Watch report (Word) for the latest quarters, from
public/data/tradewatch.json (scripts/build_trade_watch.py).

The draft is a starting point for the E&F-II team: headline figures, charts,
tables and first-draft sentences written straight from the numbers, with an
empty section for the thematic analysis. Saved to
public/data/tradewatch/Trade_Watch_<quarter>_draft.docx; the file names are
recorded in tradewatch.json ("drafts") so the page can offer the download.

Run: python3 scripts/build_trade_watch_doc.py [--quarters 2]
"""

from __future__ import annotations

import argparse
import io
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from docx import Document  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH  # noqa: E402
from docx.shared import Cm, Pt, RGBColor  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "public" / "data" / "tradewatch.json"
OUT = ROOT / "public" / "data" / "tradewatch"
NAVY, TEAL, ORANGE, RED, GREEN = "#0f2147", "#0f766e", "#e8590c", "#c92a2a", "#2b8a3e"


def bn(mn, d=1):
    return "–" if mn is None else f"{abs(mn) / 1000:,.{d}f}"


def usd(mn):
    return "–" if mn is None else f"US$ {bn(mn)} bn"


def pct(g):
    return "–" if g is None else f"{'+' if g > 0 else '−' if g < 0 else ''}{abs(g):.1f}%"


def g_of(a, b):
    return None if not a else round((b / a - 1) * 100, 1)


def chart_quarters(series) -> bytes:
    fig, ax = plt.subplots(figsize=(7.2, 2.8), dpi=200)
    xs = range(len(series))
    ax.bar([x - 0.2 for x in xs], [s["exports"] / 1000 for s in series], 0.4, color=TEAL, label="Exports")
    ax.bar([x + 0.2 for x in xs], [s["imports"] / 1000 for s in series], 0.4, color=ORANGE, label="Imports")
    ax.set_xticks(list(xs), [s["label"] for s in series], fontsize=7, rotation=0)
    ax.set_ylabel("US$ bn", fontsize=8)
    ax.tick_params(axis="y", labelsize=7)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.legend(fontsize=7, frameon=False, loc="upper left", ncols=2)
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    b = io.BytesIO()
    fig.savefig(b, format="png")
    plt.close(fig)
    return b.getvalue()


def chart_drivers(sectors, title, up_color, down_color) -> bytes:
    rows = [s for s in sectors if s.get("contrib") is not None]
    up = sorted(rows, key=lambda s: -s["contrib"])[:7]
    down = [s for s in sorted(rows, key=lambda s: s["contrib"])[:5] if s["contrib"] < 0]
    sel = [s for s in up if s["contrib"] > 0] + down[::-1]
    fig, ax = plt.subplots(figsize=(7.2, 0.32 * len(sel) + 0.8), dpi=200)
    names = [(s["name"][:42] + "…") if len(s["name"]) > 43 else s["name"] for s in sel]
    vals = [s["contrib"] for s in sel]
    ax.barh(range(len(sel)), vals, color=[up_color if v >= 0 else down_color for v in vals])
    ax.set_yticks(range(len(sel)), names, fontsize=7)
    ax.invert_yaxis()
    ax.axvline(0, color="#888", lw=0.8)
    for i, v in enumerate(vals):
        ax.text(v + (0.03 if v >= 0 else -0.03), i, f"{v:+.2f}", va="center", ha="left" if v >= 0 else "right", fontsize=6.5)
    ax.set_xlabel("percentage points of growth", fontsize=7)
    ax.tick_params(axis="x", labelsize=7)
    ax.set_title(title, fontsize=8.5, loc="left")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    lo, hi = min(vals + [0]), max(vals + [0])
    pad = (hi - lo) * 0.18 or 0.5
    ax.set_xlim(lo - pad, hi + pad)
    fig.tight_layout()
    b = io.BytesIO()
    fig.savefig(b, format="png")
    plt.close(fig)
    return b.getvalue()


def table(doc, head, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(head))
    t.style = "Light Grid Accent 1"
    for i, h in enumerate(head):
        c = t.rows[0].cells[i]
        c.text = h
        c.paragraphs[0].runs[0].font.bold = True
    for r in rows:
        cells = t.add_row().cells
        for i, v in enumerate(r):
            cells[i].text = str(v)
            if i:
                cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(9)
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    doc.add_paragraph()


def para(doc, text, italic=False, size=10.5):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.italic = italic
    r.font.size = Pt(size)
    return p


def flow_section(doc, q, flow, noun):
    F = q["flows"][flow]
    up_c, dn_c = (GREEN, RED) if flow == "exports" else (ORANGE, "#5f3dc4")
    doc.add_heading(f"{noun}", level=2)
    top_up = sorted([s for s in F["sectors"] if s.get("contrib") is not None], key=lambda s: -s["contrib"])[:3]
    top_dn = sorted([s for s in F["sectors"] if s.get("contrib") is not None], key=lambda s: s["contrib"])[:2]
    p0, p1 = F["partners"][0], F["partners"][1]
    para(doc, f"{noun} were {usd(F['cur'])} in {q['label']}, {pct(F['growth'])} on a year earlier "
              f"({usd(F['prev'])}). The largest contributions to the change came from "
              + ", ".join(f"{s['name'].lower()} ({s['contrib']:+.2f} points)" for s in top_up)
              + "; the largest drags were "
              + " and ".join(f"{s['name'].lower()} ({s['contrib']:+.2f} points)" for s in top_dn)
              + f". {p0['name']} ({p0['share']:.1f}%) and {p1['name']} ({p1['share']:.1f}%) were the largest "
              + ("markets." if flow == "exports" else "suppliers."))
    doc.add_picture(io.BytesIO(chart_drivers(F["sectors"], f"What drove {flow}, {q['label']}: contribution to growth by product group", up_c, dn_c)), width=Cm(16))
    doc.add_heading("Largest product groups", level=3)
    table(doc, ["Product group (HS chapter)", "US$ bn", "A year earlier", "Change", "Share"],
          [[f"{s['name']} ({s['hs2']})", bn(s["cur"]), bn(s["prev"]), pct(s["growth"]), f"{s['share']:.1f}%"] for s in F["sectors"][:10]],
          [8, 2, 2.4, 2, 1.8])
    doc.add_heading("Largest " + ("markets" if flow == "exports" else "suppliers"), level=3)
    table(doc, ["Country", "US$ bn", "A year earlier", "Change", "Share"],
          [[p["name"], bn(p["cur"]), bn(p["prev"]), pct(p["growth"]), f"{p['share']:.1f}%"] for p in F["partners"][:10]],
          [6, 2.2, 2.6, 2.2, 2])
    doc.add_heading("Biggest product movers (HS 8-digit)", level=3)
    gains = [p for p in F["product_gains"] if (p["change"] or 0) > 0][:6]
    falls = [p for p in F["product_falls"] if (p["change"] or 0) < 0][:6]
    table(doc, ["Product", "HS code", "Change, US$ mn", "Growth"],
          [[p["name"][:60], p["hs8"], f"{p['change']:+,.0f}", pct(p["growth"])] for p in gains + falls],
          [8.5, 2.4, 3, 2])


def theme_section(doc, q, series_theme):
    th = q.get("theme")
    if th and series_theme.get("quarter") and series_theme["quarter"] != q["id"]:
        th = None                      # the theme belongs to another quarter
    if not th:
        doc.add_heading("3. Thematic analysis", level=1)
        para(doc, "[To be written by the team: a sector or theme of the quarter.]", italic=True)
        return
    X, M = th["exports"], th["imports"]
    doc.add_heading(f"3. Thematic analysis: {th['name']}", level=1)
    if series_theme.get("why"):
        para(doc, series_theme["why"])
    us = next((p for p in X.get("partners", []) if p["id"] == "united-states"), None)
    top_up = sorted([c for c in X["chapters"] if c["growth"] is not None], key=lambda c: -(c["cur"] - c["prev"]))[:2]
    top_dn = sorted([c for c in X["chapters"] if c["growth"] is not None], key=lambda c: (c["cur"] - c["prev"]))[:2]
    para(doc, f"In {q['label']} India exported {usd(X['cur'])} of {th['name'].lower()} ({pct(X['growth'])} on a year earlier), "
              f"{X['share']:.1f}% of all merchandise exports, against {pct(q['flows']['exports']['growth'])} for exports as a whole; "
              f"the sector contributed {X['contrib']:+.2f} points to India's export growth. Imports were {usd(M['cur'])} ({pct(M['growth'])}). "
              + (f"Exports to the United States were {usd(us['cur'])} ({pct(us['growth'])}), {us['share']:.1f}% of the sector. " if us else "")
              + ("The largest gains were in " + " and ".join(f"{c['name'].lower()} ({pct(c['growth'])})" for c in top_up)
                 + "; the largest falls in " + " and ".join(f"{c['name'].lower()} ({pct(c['growth'])})" for c in top_dn) + "."
                 if len(X["chapters"]) > 1 else
                 "Among products, the largest increase was in " + X["product_gains"][0]["name"].lower()
                 + f" ({X['product_gains'][0]['change']:+,.0f} US$ mn) and the largest fall in " + X["product_falls"][0]["name"].lower()
                 + f" ({X['product_falls'][0]['change']:+,.0f} US$ mn)."))
    ser = series_theme.get("series", [])
    if ser:
        fig, ax = plt.subplots(figsize=(7.2, 2.6), dpi=200)
        xs = range(len(ser))
        ax.bar([x - 0.2 for x in xs], [s["exports"] / 1000 for s in ser], 0.4, color=TEAL, label="Exports")
        ax.bar([x + 0.2 for x in xs], [s["imports"] / 1000 for s in ser], 0.4, color=ORANGE, label="Imports")
        ax.set_xticks(list(xs), [s["label"] for s in ser], fontsize=7)
        ax.set_ylabel("US$ bn", fontsize=8)
        ax.tick_params(axis="y", labelsize=7)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        ax.legend(fontsize=7, frameon=False, ncols=2)
        ax.set_title(f"{th['name']}: exports and imports by quarter", fontsize=8.5, loc="left")
        fig.tight_layout()
        b = io.BytesIO()
        fig.savefig(b, format="png")
        plt.close(fig)
        doc.add_picture(io.BytesIO(b.getvalue()), width=Cm(16))
    doc.add_heading("Exports by product group", level=3)
    table(doc, ["Product group (HS chapter)", "US$ bn", "A year earlier", "Change", "Share of sector"],
          [[f"{c['name']} ({c['hs2']})", bn(c["cur"], 2), bn(c["prev"], 2), pct(c["growth"]), f"{c['share']:.1f}%"] for c in X["chapters"]],
          [7.5, 2, 2.4, 2, 2.4])
    if X.get("partners"):
        doc.add_heading("Markets", level=3)
        table(doc, ["Country", "US$ bn", "A year earlier", "Change", "Share of sector"],
              [[p["name"], bn(p["cur"], 2), bn(p["prev"], 2), pct(p["growth"]), f"{p['share']:.1f}%"] for p in X["partners"][:10]],
              [6, 2.2, 2.6, 2.2, 2.6])
        para(doc, "Among India's 15 largest export markets overall.", italic=True, size=8.5)
    doc.add_heading("Biggest product movers (HS 8-digit exports)", level=3)
    gains = [p for p in X["product_gains"] if (p["change"] or 0) > 0][:6]
    falls = [p for p in X["product_falls"] if (p["change"] or 0) < 0][:6]
    table(doc, ["Product", "HS code", "Change, US$ mn", "Growth"],
          [[p["name"][:60], p["hs8"], f"{p['change']:+,.0f}", pct(p["growth"])] for p in gains + falls], [8.5, 2.4, 3, 2])
    inp = th.get("inputs")
    if inp:
        doc.add_heading(f"Imported inputs: {inp['label']}", level=3)
        para(doc, f"India imported {usd(inp['cur'])} of these inputs in {q['label']} ({pct(inp['growth'])} on a year earlier). "
                  f"The main supplier and its share are from the {inp['supplier_year']} import dependence data on the Monitor.")
        table(doc, ["Input", "HS code", "US$ mn", "Change", "Main supplier"],
              [[l["name"][:55], l["hs8"], f"{l['cur']:,.0f}", pct(l["growth"]), f"{l['supplier']} {l['supplier_share']:.0f}%" if l["supplier"] else "–"] for l in inp["lines"]],
              [6.5, 2.2, 2, 2, 3.2])
    for h in ("Global context", "Competitiveness and constraints", "Way forward"):
        doc.add_heading(h, level=3)
        para(doc, "[For the team: " + {"Global context": "world demand and India's share (ITC Trade Map, WTO), main competitors and their tariff treatment.",
                                        "Competitiveness and constraints": "costs, scale, raw materials, standards, market access, industry consultations.",
                                        "Way forward": "policy options, with evidence from the tables above."}[h] + "]", italic=True)


def build(q, series, path, series_theme=None):
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = "Calibri"
    st.font.size = Pt(10.5)
    t = doc.add_heading(f"Trade Watch: {q['label']} ({q['months']})", level=0)
    t.runs[0].font.color.rgb = RGBColor(0x0F, 0x21, 0x47)
    para(doc, "Draft generated automatically by the E&F-II Economic Monitor from official data, for the team to "
              "check, edit and complete. Figures in US$; the latest months are provisional." + (" This quarter is still provisional." if q["provisional"] else ""), italic=True, size=9)
    X, M = q["flows"]["exports"], q["flows"]["imports"]
    s = q.get("services")
    doc.add_heading("1. Overview", level=1)
    para(doc, f"In {q['label']} ({q['months']}) India's merchandise exports were {usd(X['cur'])}, {pct(X['growth'])} on a year earlier, "
              f"and imports {usd(M['cur'])} ({pct(M['growth'])}). The merchandise trade deficit was {usd(-q['balance'][1])}, "
              f"against {usd(-q['balance'][0])} a year earlier."
              + (f" Services exports were {usd(s['exports'][1])} ({pct(g_of(s['exports'][0], s['exports'][1]))}) and services imports "
                 f"{usd(s['imports'][1])}, a services surplus of {usd(s['exports'][1] - s['imports'][1])}." if s else "")
              + f" From April to the end of the quarter, exports were {pct(X['ytd_growth'])} and imports {pct(M['ytd_growth'])} on the same months of {q['fy'][:4]}.")
    rows = [["Merchandise exports", bn(X["cur"]), bn(X["prev"]), pct(X["growth"])],
            ["Merchandise imports", bn(M["cur"]), bn(M["prev"]), pct(M["growth"])],
            ["Merchandise balance", f"{q['balance'][1] / 1000:+,.1f}", f"{q['balance'][0] / 1000:+,.1f}", ""]]
    if s:
        rows += [["Services exports", bn(s["exports"][1]), bn(s["exports"][0]), pct(g_of(s["exports"][0], s["exports"][1]))],
                 ["Services imports", bn(s["imports"][1]), bn(s["imports"][0]), pct(g_of(s["imports"][0], s["imports"][1]))],
                 ["Services balance", f"{(s['exports'][1] - s['imports'][1]) / 1000:+,.1f}", f"{(s['exports'][0] - s['imports'][0]) / 1000:+,.1f}", ""]]
    table(doc, ["US$ bn", q["label"], "A year earlier", "Change"], rows, [6, 3, 3, 3])
    doc.add_picture(io.BytesIO(chart_quarters(series)), width=Cm(16))
    para(doc, "Merchandise exports and imports by quarter, US$ bn. Source: Ministry of Commerce and Industry, Export Import Data Bank.", italic=True, size=8.5)
    doc.add_heading("2. Merchandise trade", level=1)
    flow_section(doc, q, "exports", "Exports")
    flow_section(doc, q, "imports", "Imports")
    theme_section(doc, q, series_theme or {})
    doc.add_heading("4. Notes and sources", level=1)
    for line in [
        "Merchandise trade: Ministry of Commerce and Industry, Export Import Data Bank (tradestat.commerce.gov.in), monthly data by HS code and country, downloaded automatically.",
        "A quarter is the April-to-date total at its last month minus the April-to-date total at the previous quarter-end; the year-earlier quarter uses the revised previous-year figures.",
        "Services: Reserve Bank of India, monthly data on India's international trade in services.",
        "Country means the country of destination or consignment, not always where goods were made or consumed.",
        "Very large percentage changes in single HS 8-digit lines can reflect changes in tariff codes rather than in trade; check the code history before quoting them.",
    ]:
        doc.add_paragraph(line, style="List Bullet")
    doc.save(path)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quarters", type=int, default=2)
    a = ap.parse_args()
    if not SRC.exists():
        print("No tradewatch.json yet.")
        return 0
    d = json.loads(SRC.read_text())
    OUT.mkdir(parents=True, exist_ok=True)
    drafts = {}
    for q in d["quarters"][-a.quarters:]:
        name = f"Trade_Watch_{q['label'].replace(' ', '_')}_draft.docx"
        idx = d["quarters"].index(q)
        st = dict(d.get("theme") or {})
        st["series"] = st.get("series", [])[max(0, idx - 9): idx + 1]
        build(q, d["series"][max(0, idx - 9): idx + 1], OUT / name, st)
        drafts[q["id"]] = name
        print(f"Wrote public/data/tradewatch/{name}")
    keep = set(drafts.values())
    for f in OUT.glob("Trade_Watch_*_draft.docx"):
        if f.name not in keep:
            f.unlink()
    d["drafts"] = drafts
    SRC.write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
