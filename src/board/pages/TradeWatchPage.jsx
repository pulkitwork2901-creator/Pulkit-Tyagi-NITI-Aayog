import { useMemo, useState } from 'react';
import { formatValue, formatDateTime } from '../format.js';
import { PairColumns, useTradeFile } from '../trade/tradeKit.jsx';
import { CsvButton, useHi } from './analysisCharts.jsx';

// Trade Watch (#/trade-watch, #/trade-watch/<quarter id>): India's trade by
// financial-year quarter, from public/data/tradewatch.json, built daily by
// scripts/fetch_tradestat.py (Commerce Ministry Export Import Data Bank) and
// scripts/build_trade_watch.py. English and Hindi for the text the page writes.

const bn = (mn, d) => (mn == null ? '–' : formatValue(mn / 1000, d ?? (Math.abs(mn) >= 10000 ? 1 : 2)));
const usd = (mn, hi) => (mn == null ? '–' : `US$ ${bn(Math.abs(mn))} ${hi ? 'अरब' : 'bn'}`);
const pct = (g) => (g == null ? '–' : `${g > 0 ? '+' : g < 0 ? '−' : ''}${formatValue(Math.abs(g), 1)}%`);
const MON = { 'Apr-Jun': ['अप्रैल-जून'], 'Jul-Sep': ['जुलाई-सितंबर'], 'Oct-Dec': ['अक्टूबर-दिसंबर'], 'Jan-Mar': ['जनवरी-मार्च'] };
const months = (q, hi) => (hi ? q.months.replace(/^(\w+-\w+)/, (m) => MON[m]?.[0] || m) : q.months.replace('-', '–'));

function Pill({ g, neutral }) {
  if (g == null) return <span className="eb-muted">–</span>;
  const cls = neutral ? 'eb-neutral' : g >= 0 ? 'eb-good' : 'eb-bad';
  return <span className={`eb-chip ${cls}`}><span aria-hidden="true">{g >= 0 ? '▲' : '▼'}</span> {formatValue(Math.abs(g), 1)}%</span>;
}

function Kpi({ label, value, sub, g, neutral }) {
  return (
    <li className="eb-an-kpi eb-tw-kpi">
      <div className="eb-tw-kbox">
        <span className="eb-an-kpi-label">{label}</span>
        <span className="eb-an-kpi-value">{value}</span>
        <span className="eb-an-kpi-sub">{g !== undefined ? <Pill g={g} neutral={neutral} /> : null} {sub}</span>
      </div>
    </li>
  );
}

// What drove the change: each chapter's change as points of the total a year earlier.
function Drivers({ sectors, neutral, hi }) {
  const rows = sectors.filter((s) => s.contrib != null);
  const up = [...rows].sort((a, b) => b.contrib - a.contrib).slice(0, 8);
  const down = [...rows].sort((a, b) => a.contrib - b.contrib).slice(0, 5).filter((s) => s.contrib < 0);
  const list = [...up.filter((s) => s.contrib > 0), ...down.reverse()];
  const max = Math.max(...list.map((s) => Math.abs(s.contrib)), 0.1);
  return (
    <ul className="eb-tw-drivers">
      {list.map((s) => (
        <li key={s.hs2}>
          <a href={`#/${neutral ? 'imports' : 'exports'}/chapter/${s.hs2}`} className="eb-tw-dname">{s.name}</a>
          <span className="eb-tw-dbar">
            <span className="eb-tw-dmid" />
            <i className={s.contrib >= 0 ? (neutral ? 'eb-tw-n' : 'eb-tw-up') : (neutral ? 'eb-tw-m' : 'eb-tw-down')}
              style={{ width: `${(Math.abs(s.contrib) / max) * 50}%`, [s.contrib >= 0 ? 'left' : 'right']: '50%' }} />
          </span>
          <b className="eb-tw-dval">{s.contrib > 0 ? '+' : '−'}{formatValue(Math.abs(s.contrib), 2)} {hi ? 'अंक' : 'pts'}</b>
          <span className="eb-tw-dsub">{usd(s.cur, hi)} · {pct(s.growth)}</span>
        </li>
      ))}
    </ul>
  );
}

function Table({ rows, cols, caption }) {
  return (
    <div className="eb-tablewrap">
      <table className="eb-table eb-tw-table">
        <caption className="eb-sr">{caption}</caption>
        <thead><tr>{cols.map((c) => <th key={c.k} scope="col" className={c.num ? 'eb-num' : undefined}>{c.label}</th>)}</tr></thead>
        <tbody>
          {rows.map((r, i) => (
            <tr key={r.key || i}>{cols.map((c, j) => (j === 0
              ? <th key={c.k} scope="row">{c.render ? c.render(r) : r[c.k]}</th>
              : <td key={c.k} className={c.num ? 'eb-num' : undefined}>{c.render ? c.render(r) : r[c.k]}</td>))}</tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

function Movers({ gains, falls, hi, neutral, nameOf }) {
  const L = ({ rows, up }) => (
    <ol className="eb-tw-movers">
      {rows.map((r) => (
        <li key={r.hs8 || r.dgcis}>
          <span className="eb-tw-mname">{nameOf(r)}</span>
          <b className={neutral ? '' : up ? 'eb-good' : 'eb-bad'}>{r.change >= 0 ? '+' : '−'}{usd(r.change, hi).replace('US$ ', 'US$ ')}</b>
          <span className="eb-muted">{pct(r.growth)}</span>
        </li>
      ))}
    </ol>
  );
  return (
    <div className="eb-tw-mgrid">
      <div><h4>{hi ? 'सबसे अधिक वृद्धि' : 'Largest increases'}</h4><L rows={gains.filter((r) => r.change > 0)} up /></div>
      <div><h4>{hi ? 'सबसे अधिक गिरावट' : 'Largest falls'}</h4><L rows={falls.filter((r) => r.change < 0)} /></div>
    </div>
  );
}

// The quarter's thematic sector: chapters, markets, products, and the trend.
function Theme({ q, d, hi, linked }) {
  const T = q.theme;
  const X = T.exports;
  const M = T.imports;
  const L = (en, h) => (hi ? h : en);
  const name = hi ? d.theme.name_hi || d.theme.name : d.theme.name;
  const at = d.theme.series.findIndex((x) => x.id === q.id);
  const ser = d.theme.series.slice(Math.max(0, at - 7), at + 1);
  const us = (X.partners || []).find((p) => p.id === 'united-states');
  const pn = (p) => (p.id ? <a href={`#/exports/country/${p.id}`}>{p.name}</a> : p.name);
  const prod = (p) => (linked.exports.has(p.hs8) ? <a href={`#/exports/product/${p.hs8}`}>{p.name}</a> : p.name);
  return (
    <section className="eb-section eb-tw-theme" aria-labelledby="eb-tw-th">
      <h2 id="eb-tw-th">{L('Thematic analysis', 'विषयगत विश्लेषण')}: {name}</h2>
      {d.theme.why && (!d.theme.quarter || d.theme.quarter === q.id) ? <div className="eb-themebrief"><p className="eb-themebrief-kicker">{L('Why this sector', 'यह क्षेत्र क्यों')}</p><p>{hi ? d.theme.why_hi || d.theme.why : d.theme.why}</p></div> : null}
      <ul className="eb-an-strip">
        <Kpi label={L('Exports in the quarter', 'तिमाही में निर्यात')} value={usd(X.cur, hi)} g={X.growth} sub={L(`${formatValue(X.share, 1)}% of India's exports`, `भारत के निर्यात का ${formatValue(X.share, 1)}%`)} />
        <Kpi label={L('Imports in the quarter', 'तिमाही में आयात')} value={usd(M.cur, hi)} g={M.growth} neutral sub="" />
        <Kpi label={L('Sector trade balance', 'क्षेत्र का व्यापार संतुलन')} value={`${X.cur - M.cur < 0 ? '−' : '+'}${usd(X.cur - M.cur, hi)}`} sub={L(`${X.prev - M.prev < 0 ? '−' : '+'}${usd(X.prev - M.prev)} a year earlier`, `एक वर्ष पहले ${usd(X.prev - M.prev, true)}`)} />
        <Kpi label={L('Contribution to export growth', 'निर्यात वृद्धि में योगदान')} value={`${X.contrib > 0 ? '+' : ''}${formatValue(X.contrib, 2)} ${L('pts', 'अंक')}`} sub={L(`of India's ${pct(q.flows.exports.growth)}`, `कुल ${pct(q.flows.exports.growth)} में से`)} />
        {us ? <Kpi label={L('Exports to the US', 'अमेरिका को निर्यात')} value={usd(us.cur, hi)} g={us.growth} sub={L(`${formatValue(us.share, 1)}% of the sector`, `क्षेत्र का ${formatValue(us.share, 1)}%`)} /> : null}
      </ul>
      <div className="eb-an-grid2">
        <section className="eb-mc eb-an-card">
          <h3 className="eb-mc-title">{L('Sector exports and imports each quarter', 'हर तिमाही क्षेत्र का निर्यात और आयात')}</h3>
          <p className="eb-mc-note">{L('Left bar exports, right bar imports; the figure above is the balance. US$.', 'बायाँ निर्यात, दायाँ आयात; ऊपर संतुलन।')}</p>
          <PairColumns periods={ser.map((x) => x.label)} x={ser.map((x) => x.exports)} m={ser.map((x) => x.imports)} height={190} />
          <ol className="eb-tw-yoy">
            {ser.map((x) => <li key={x.id} className={x.id === q.id ? 'eb-tw-on' : undefined}><span>{x.label}</span><Pill g={x.exports_prev ? Math.round((x.exports / x.exports_prev - 1) * 1000) / 10 : null} /></li>)}
          </ol>
        </section>
        <section className="eb-mc eb-an-card">
          <h3 className="eb-mc-title">{L('Exports by product group', 'उत्पाद समूह के अनुसार निर्यात')}</h3>
          <CsvButton name={`trade-watch-${q.id}-theme-chapters`} head={['HS chapter', 'name', 'exports (US$ mn)', 'a year earlier', 'growth %', 'share of sector %']}
            rows={X.chapters.map((x) => [x.hs2, x.name, x.cur, x.prev, x.growth, x.share])} />
          <Table caption="Sector chapters" rows={X.chapters.map((x) => ({ ...x, key: x.hs2 }))} cols={[
            { k: 'name', label: L('Product group', 'उत्पाद समूह'), render: (r) => <a href={`#/exports/chapter/${r.hs2}`}>{r.name}</a> },
            { k: 'cur', label: 'US$ bn', num: true, render: (r) => bn(r.cur) },
            { k: 'growth', label: L('Change', 'बदलाव'), num: true, render: (r) => <Pill g={r.growth} /> },
            { k: 'share', label: L('Share', 'हिस्सा'), num: true, render: (r) => `${formatValue(r.share, 1)}%` },
          ]} />
        </section>
      </div>
      <div className="eb-an-grid2">
        {X.partners?.length ? (
          <section className="eb-mc eb-an-card">
            <h3 className="eb-mc-title">{L('Markets for the sector', 'क्षेत्र के बाज़ार')}</h3>
            <p className="eb-mc-note">{L("Among India's 15 largest export markets overall.", 'भारत के 15 सबसे बड़े निर्यात बाज़ारों में से।')}</p>
            <Table caption="Sector markets" rows={X.partners.slice(0, 10).map((x) => ({ ...x, key: x.name }))} cols={[
              { k: 'name', label: L('Country', 'देश'), render: pn },
              { k: 'cur', label: 'US$ bn', num: true, render: (r) => bn(r.cur) },
              { k: 'growth', label: L('Change', 'बदलाव'), num: true, render: (r) => <Pill g={r.growth} /> },
              { k: 'share', label: L('Share', 'हिस्सा'), num: true, render: (r) => `${formatValue(r.share, 1)}%` },
            ]} />
          </section>
        ) : null}
        <section className="eb-mc eb-an-card">
          <h3 className="eb-mc-title">{L('Biggest product movers in the sector', 'क्षेत्र में सबसे बड़े उत्पाद बदलाव')}</h3>
          <p className="eb-mc-note">{L(`Among ${X.lines} HS 8-digit export lines in the sector.`, `क्षेत्र की ${X.lines} HS 8-अंकीय निर्यात पंक्तियों में से।`)}</p>
          <Movers gains={X.product_gains} falls={X.product_falls} hi={hi} neutral={false} nameOf={prod} />
        </section>
      </div>
      {T.inputs ? (
        <section className="eb-mc eb-an-card">
          <h3 className="eb-mc-title">{L('Imported inputs', 'आयातित कच्चा माल')}: {hi ? T.inputs.label_hi || T.inputs.label : T.inputs.label}</h3>
          <p className="eb-mc-note">{L(`${usd(T.inputs.cur)} imported in ${q.label} (${pct(T.inputs.growth)} on a year earlier). Main supplier and its share from the ${T.inputs.supplier_year} import dependence data.`, `${q.label} में ${usd(T.inputs.cur, true)} का आयात (${pct(T.inputs.growth)})। मुख्य आपूर्तिकर्ता और हिस्सा ${T.inputs.supplier_year} के आयात निर्भरता आंकड़ों से।`)}</p>
          <Table caption="Imported inputs" rows={T.inputs.lines.map((x) => ({ ...x, key: x.hs8 }))} cols={[
            { k: 'name', label: L('Input (HS 8-digit)', 'कच्चा माल (HS 8-अंकीय)'), render: (r) => <>{r.name}<span className="eb-rowmeta">HS {r.hs8}</span></> },
            { k: 'cur', label: 'US$ mn', num: true, render: (r) => formatValue(r.cur, 0) },
            { k: 'growth', label: L('Change', 'बदलाव'), num: true, render: (r) => <Pill g={r.growth} neutral /> },
            { k: 'supplier', label: L('Main supplier', 'मुख्य आपूर्तिकर्ता'), num: true, render: (r) => (r.supplier ? `${r.supplier} ${formatValue(r.supplier_share, 0)}%` : '–') },
          ]} />
        </section>
      ) : null}
      <p className="eb-chartnote">{L('Global context (world demand, competitors) and policy discussion are for the team to add in the report; the figures here update every day.', 'वैश्विक संदर्भ और नीति चर्चा टीम रिपोर्ट में जोड़ेगी; ये आंकड़े हर दिन अद्यतन होते हैं।')}</p>
    </section>
  );
}

export default function TradeWatchPage({ base, tradeBase, id }) {
  const hi = useHi();
  const { data: d, error } = useTradeFile(`${base}tradewatch.json`);
  const [flow, setFlow] = useState('exports');
  const { data: ex } = useTradeFile(`${tradeBase}exports.json`);
  const { data: im } = useTradeFile(`${tradeBase}imports.json`);
  const linked = useMemo(() => ({
    exports: new Set((ex?.products || []).map((p) => p.hs8)),
    imports: new Set((im?.products || []).map((p) => p.hs8)),
  }), [ex, im]);
  if (error) return <div className="eb-dash"><p className="eb-empty">{hi ? `आंकड़े लोड नहीं हो सके (${error})।` : `The data could not be loaded (${error}).`}</p></div>;
  if (!d) return <div className="eb-dash" aria-busy="true"><div className="eb-skel-hero" /><div className="eb-skel-panel" /></div>;
  if (!d.quarters.length) return <div className="eb-dash"><p className="eb-empty">{hi ? 'तिमाही आंकड़े अभी उपलब्ध नहीं हैं।' : 'No quarter is available yet.'}</p></div>;

  const q = d.quarters.find((x) => x.id === id) || d.quarters.at(-1);
  const X = q.flows.exports;
  const M = q.flows.imports;
  const F = q.flows[flow];
  const neutral = flow === 'imports';
  const s = q.services;
  const bal = q.balance;
  const series = d.series;
  const draft = d.drafts?.[q.id];
  const L = (en, h) => (hi ? h : en);
  const pname = (p) => (p.id ? <a href={`#/${flow}/country/${p.id}`}>{p.name}</a> : p.name);
  const prodName = (p) => (linked[flow].has(p.hs8) ? <a href={`#/${flow}/product/${p.hs8}`}>{p.name}</a> : p.name);

  const lead = hi
    ? `${q.label} (${months(q, true)}) में भारत ने ${usd(X.cur, true)} का माल निर्यात किया, जो एक वर्ष पहले से ${pct(X.growth)} है, और ${usd(M.cur, true)} का आयात किया (${pct(M.growth)})। वस्तु व्यापार घाटा ${usd(-bal[1], true)} रहा (एक वर्ष पहले ${usd(-bal[0], true)})।${s ? ` सेवाओं का निर्यात ${usd(s.exports[1], true)} (${pct(s.exports[0] ? (s.exports[1] / s.exports[0] - 1) * 100 : null)}) और सेवा अधिशेष ${usd(s.exports[1] - s.imports[1], true)} रहा।` : ''} अप्रैल से अब तक निर्यात ${pct(X.ytd_growth)} और आयात ${pct(M.ytd_growth)} बदले।`
    : `In ${q.label} (${months(q)}) India exported ${usd(X.cur)} of goods, ${X.growth >= 0 ? 'up' : 'down'} ${formatValue(Math.abs(X.growth), 1)}% on a year earlier, and imported ${usd(M.cur)} (${pct(M.growth)}). The merchandise deficit was ${usd(-bal[1])}, against ${usd(-bal[0])} a year earlier.${s ? ` Services exports were ${usd(s.exports[1])} (${pct(s.exports[0] ? (s.exports[1] / s.exports[0] - 1) * 100 : null)}), for a services surplus of ${usd(s.exports[1] - s.imports[1])}.` : ''} Since April, exports are ${pct(X.ytd_growth)} and imports ${pct(M.ytd_growth)} on the same months of last year.`;

  const topUp = [...X.sectors].filter((x) => x.contrib != null).sort((a, b) => b.contrib - a.contrib)[0];
  const topDown = [...X.sectors].filter((x) => x.contrib != null).sort((a, b) => a.contrib - b.contrib)[0];
  const lead2 = topUp && topDown ? (hi
    ? `निर्यात में सबसे बड़ा योगदान ${topUp.name} का रहा (${formatValue(topUp.contrib, 2)} अंक); सबसे बड़ी गिरावट ${topDown.name} में (${formatValue(topDown.contrib, 2)} अंक)। सबसे बड़ा बाज़ार ${X.partners[0].name} (${formatValue(X.partners[0].share, 1)}%), सबसे बड़ा आपूर्तिकर्ता ${M.partners[0].name} (${formatValue(M.partners[0].share, 1)}%)।`
    : `${topUp.name} added the most to export growth (${formatValue(topUp.contrib, 2)} points) and ${topDown.name.toLowerCase()} took away the most (${formatValue(topDown.contrib, 2)} points). The largest market was ${X.partners[0].name} (${formatValue(X.partners[0].share, 1)}%), the largest supplier ${M.partners[0].name} (${formatValue(M.partners[0].share, 1)}%).`) : null;

  return (
    <>
      <nav className="eb-crumbs" aria-label={L('Breadcrumb', 'मार्ग')}><a href="#/">{L('Dashboard', 'डैशबोर्ड')}</a><span aria-hidden="true">/</span><span>{L('Trade Watch', 'ट्रेड वॉच')}</span></nav>
      <header className="eb-pagehead">
        <div className="eb-tw-head">
          <div>
            <h1>{L('Trade Watch: India\'s trade quarter by quarter', 'ट्रेड वॉच: तिमाही दर तिमाही भारत का व्यापार')}</h1>
            <p className="eb-asof">{q.label} · {months(q, hi)} · {L('financial-year quarter', 'वित्त वर्ष की तिमाही')}{q.provisional ? ` · ${L('provisional', 'अनंतिम')}` : ''}</p>
          </div>
          <div className="eb-tw-actions eb-noprint">
            <label className="eb-tw-pick">
              <span>{L('Quarter', 'तिमाही')}</span>
              <select value={q.id} onChange={(e) => { window.location.hash = `#/trade-watch/${e.target.value}`; }}>
                {[...d.quarters].reverse().map((x) => <option key={x.id} value={x.id}>{x.label} ({months(x, hi)})</option>)}
              </select>
            </label>
            {draft ? <a className="eb-btn" href={`${base}tradewatch/${draft}`} download>{L('Draft report (Word)', 'ड्राफ्ट रिपोर्ट (Word)')}</a> : null}
            <button type="button" className="eb-btn" onClick={() => window.print()}>{L('Print or save as PDF', 'प्रिंट या PDF')}</button>
          </div>
        </div>
        <ul className="eb-an-strip" aria-label={L('Headline figures', 'मुख्य आंकड़े')}>
          <Kpi label={L('Merchandise exports', 'वस्तु निर्यात')} value={usd(X.cur, hi)} g={X.growth} sub={L('on a year earlier', 'एक वर्ष पहले की तुलना में')} />
          <Kpi label={L('Merchandise imports', 'वस्तु आयात')} value={usd(M.cur, hi)} g={M.growth} neutral sub={L('on a year earlier', 'एक वर्ष पहले की तुलना में')} />
          <Kpi label={L('Merchandise balance', 'वस्तु व्यापार संतुलन')} value={`${bal[1] < 0 ? '−' : '+'}${usd(bal[1], hi)}`} sub={L(`${usd(bal[0])} deficit a year earlier`, `एक वर्ष पहले ${usd(bal[0], true)}`)} />
          {s ? <Kpi label={L('Services exports', 'सेवा निर्यात')} value={usd(s.exports[1], hi)} g={s.exports[0] ? Math.round((s.exports[1] / s.exports[0] - 1) * 1000) / 10 : null} sub="RBI" /> : null}
          {s ? <Kpi label={L('Services surplus', 'सेवा अधिशेष')} value={usd(s.exports[1] - s.imports[1], hi)} sub={L(`${usd(s.exports[0] - s.imports[0])} a year earlier`, `एक वर्ष पहले ${usd(s.exports[0] - s.imports[0], true)}`)} /> : null}
          <Kpi label={L('Exports since April', 'अप्रैल से निर्यात')} value={usd(X.ytd[1], hi)} g={X.ytd_growth} sub={q.fy} />
        </ul>
        <div className="eb-themebrief">
          <p className="eb-themebrief-kicker">{L('The quarter in brief', 'तिमाही सार')}</p>
          <p>{lead}</p>
          {lead2 ? <p>{lead2}</p> : null}
        </div>
      </header>

      <section className="eb-section" aria-labelledby="eb-tw-trend">
        <h2 id="eb-tw-trend">{L('Quarter by quarter', 'तिमाही दर तिमाही')}</h2>
        <section className="eb-mc eb-an-card">
          <h3 className="eb-mc-title">{L('Merchandise exports and imports each quarter', 'हर तिमाही वस्तु निर्यात और आयात')}</h3>
          <p className="eb-mc-note">{L('Left bar exports, right bar imports; the figure above each pair is the balance. US$.', 'बायाँ स्तंभ निर्यात, दायाँ आयात; ऊपर का आंकड़ा संतुलन। US$।')}</p>
          <CsvButton name="trade-watch-quarters" head={['quarter', 'months', 'exports (US$ mn)', 'exports a year earlier', 'imports (US$ mn)', 'imports a year earlier', 'services exports', 'services imports']}
            rows={series.map((x) => [x.label, x.months, x.exports, x.exports_prev, x.imports, x.imports_prev, x.services_exports, x.services_imports])} />
          <PairColumns periods={series.map((x) => x.label)} x={series.map((x) => x.exports)} m={series.map((x) => x.imports)} partial={series.filter((x) => x.provisional).map((x) => x.label)} height={210} />
          <ol className="eb-tw-yoy" aria-label={L('Export growth on a year earlier', 'निर्यात वृद्धि')}>
            {series.map((x) => <li key={x.id} className={x.id === q.id ? 'eb-tw-on' : undefined}><span>{x.label}</span><Pill g={x.exports_prev ? Math.round((x.exports / x.exports_prev - 1) * 1000) / 10 : null} /></li>)}
          </ol>
        </section>
      </section>

      <div className="eb-tw-flow eb-noprint" role="group" aria-label={L('Show exports or imports', 'निर्यात या आयात')}>
        <button type="button" aria-pressed={flow === 'exports'} onClick={() => setFlow('exports')}>{L('Exports', 'निर्यात')}</button>
        <button type="button" aria-pressed={flow === 'imports'} onClick={() => setFlow('imports')}>{L('Imports', 'आयात')}</button>
      </div>

      <section className="eb-section" aria-labelledby="eb-tw-sec">
        <h2 id="eb-tw-sec">{flow === 'exports' ? L('What drove exports', 'निर्यात को किसने चलाया') : L('What drove imports', 'आयात को किसने चलाया')}</h2>
        <div className="eb-an-grid2">
          <section className="eb-mc eb-an-card">
            <h3 className="eb-mc-title">{L('Contribution to growth, by product group', 'उत्पाद समूह के अनुसार वृद्धि में योगदान')}</h3>
            <p className="eb-mc-note">{L(`Each group's change as percentage points of total ${flow} in ${q.label} a year earlier (they add up to the total growth of ${pct(F.growth)}).`, `हर समूह का परिवर्तन, एक वर्ष पहले के कुल के प्रतिशत अंकों में (कुल वृद्धि ${pct(F.growth)})।`)}</p>
            <Drivers sectors={F.sectors} neutral={neutral} hi={hi} />
          </section>
          <section className="eb-mc eb-an-card">
            <h3 className="eb-mc-title">{L('Largest product groups', 'सबसे बड़े उत्पाद समूह')}</h3>
            <CsvButton name={`trade-watch-${q.id}-${flow}-sectors`} head={['HS chapter', 'name', `${q.label} (US$ mn)`, 'a year earlier (US$ mn)', 'growth %', 'share %', 'contribution (pts)']}
              rows={F.sectors.map((x) => [x.hs2, x.name, x.cur, x.prev, x.growth, x.share, x.contrib])} />
            <Table caption={L('Largest product groups', 'सबसे बड़े उत्पाद समूह')} rows={F.sectors.slice(0, 12).map((x) => ({ ...x, key: x.hs2 }))} cols={[
              { k: 'name', label: L('Product group', 'उत्पाद समूह'), render: (r) => <a href={`#/${flow}/chapter/${r.hs2}`}>{r.name}</a> },
              { k: 'cur', label: 'US$ bn', num: true, render: (r) => bn(r.cur) },
              { k: 'growth', label: L('Change', 'बदलाव'), num: true, render: (r) => <Pill g={r.growth} neutral={neutral} /> },
              { k: 'share', label: L('Share', 'हिस्सा'), num: true, render: (r) => `${formatValue(r.share, 1)}%` },
            ]} />
          </section>
        </div>
      </section>

      <section className="eb-section" aria-labelledby="eb-tw-par">
        <h2 id="eb-tw-par">{flow === 'exports' ? L('Markets', 'बाज़ार') : L('Suppliers', 'आपूर्तिकर्ता')}</h2>
        <div className="eb-an-grid2">
          <section className="eb-mc eb-an-card">
            <h3 className="eb-mc-title">{flow === 'exports' ? L('Largest markets', 'सबसे बड़े बाज़ार') : L('Largest suppliers', 'सबसे बड़े आपूर्तिकर्ता')}</h3>
            <CsvButton name={`trade-watch-${q.id}-${flow}-partners`} head={['country', `${q.label} (US$ mn)`, 'a year earlier (US$ mn)', 'growth %', 'share %']}
              rows={F.partners.map((x) => [x.name, x.cur, x.prev, x.growth, x.share])} />
            <Table caption="Partners" rows={F.partners.slice(0, 15).map((x) => ({ ...x, key: x.dgcis }))} cols={[
              { k: 'name', label: L('Country', 'देश'), render: pname },
              { k: 'cur', label: 'US$ bn', num: true, render: (r) => bn(r.cur) },
              { k: 'growth', label: L('Change', 'बदलाव'), num: true, render: (r) => <Pill g={r.growth} neutral={neutral} /> },
              { k: 'share', label: L('Share', 'हिस्सा'), num: true, render: (r) => `${formatValue(r.share, 1)}%` },
            ]} />
          </section>
          <section className="eb-mc eb-an-card">
            <h3 className="eb-mc-title">{L('Biggest changes on a year earlier', 'एक वर्ष पहले से सबसे बड़े बदलाव')}</h3>
            <Movers gains={F.partner_gains} falls={F.partner_falls} hi={hi} neutral={neutral} nameOf={pname} />
          </section>
        </div>
      </section>

      {Object.keys(F.by_partner || {}).length ? (
        <section className="eb-section" aria-labelledby="eb-tw-pxs">
          <h2 id="eb-tw-pxs">{flow === 'exports' ? L('What each large market buys', 'हर बड़ा बाज़ार क्या खरीदता है') : L('What each large supplier sends', 'हर बड़ा आपूर्तिकर्ता क्या भेजता है')}</h2>
          <ul className="eb-tw-pcards">
            {Object.entries(F.by_partner).slice(0, 9).map(([name, p]) => (
              <li key={name} className="eb-mc eb-tw-pcard">
                <h3 className="eb-mc-title">{p.id ? <a href={`#/${flow}/country/${p.id}`}>{name}</a> : name}</h3>
                <ol>
                  {p.rows.map((r) => (
                    <li key={r.hs2}><span>{r.name}</span><b>{bn(r.cur)}</b><Pill g={r.growth} neutral={neutral} /></li>
                  ))}
                </ol>
              </li>
            ))}
          </ul>
          <p className="eb-chartnote">{L('US$ bn in the quarter and change on a year earlier, for the largest product groups with each partner.', 'तिमाही में US$ अरब और एक वर्ष पहले से बदलाव।')}</p>
        </section>
      ) : null}

      <section className="eb-section" aria-labelledby="eb-tw-prod">
        <h2 id="eb-tw-prod">{L('Products (HS 8-digit)', 'उत्पाद (HS 8-अंकीय)')}</h2>
        <div className="eb-an-grid2">
          <section className="eb-mc eb-an-card">
            <h3 className="eb-mc-title">{L('Largest products', 'सबसे बड़े उत्पाद')}</h3>
            <CsvButton name={`trade-watch-${q.id}-${flow}-products`} head={['HS 8-digit', 'product', `${q.label} (US$ mn)`, 'a year earlier (US$ mn)', 'growth %']}
              rows={F.products.map((x) => [x.hs8, x.name, x.cur, x.prev, x.growth])} />
            <Table caption="Products" rows={F.products.slice(0, 15).map((x) => ({ ...x, key: x.hs8 }))} cols={[
              { k: 'name', label: L('Product', 'उत्पाद'), render: (r) => <>{prodName(r)}<span className="eb-rowmeta">HS {r.hs8}</span></> },
              { k: 'cur', label: 'US$ bn', num: true, render: (r) => bn(r.cur) },
              { k: 'growth', label: L('Change', 'बदलाव'), num: true, render: (r) => <Pill g={r.growth} neutral={neutral} /> },
            ]} />
          </section>
          <section className="eb-mc eb-an-card">
            <h3 className="eb-mc-title">{L('Biggest movers', 'सबसे बड़े बदलाव')}</h3>
            <p className="eb-mc-note">{L(`Among all ${F.lines.toLocaleString('en-IN')} HS 8-digit lines traded in the quarter.`, `तिमाही में व्यापार हुई सभी ${F.lines} HS 8-अंकीय पंक्तियों में से।`)}</p>
            <Movers gains={F.product_gains} falls={F.product_falls} hi={hi} neutral={neutral} nameOf={prodName} />
          </section>
        </div>
      </section>

      {q.theme && d.theme ? <Theme q={q} d={d} hi={hi} linked={linked} /> : null}

      <section className="eb-section eb-ds-method" aria-labelledby="eb-tw-how">
        <h2 id="eb-tw-how">{L('How these figures are made', 'ये आंकड़े कैसे बनते हैं')}</h2>
        <ul className="eb-ds-rules">
          {(hi ? [
            'स्रोत: वाणिज्य मंत्रालय का निर्यात-आयात डेटा बैंक (tradestat.commerce.gov.in), HS कोड और देश के अनुसार मासिक आंकड़े; सेवाएँ: RBI। हर दिन अपने आप डाउनलोड।',
            'तिमाही = तिमाही के अंतिम महीने तक अप्रैल से कुल, घटा पिछली तिमाही के अंत तक का कुल। एक वर्ष पहले की तिमाही उन्हीं फ़ाइलों के संशोधित पिछले वर्ष के कॉलम से।',
            'नवीनतम महीने अनंतिम होते हैं और बाद में संशोधित होते हैं; अनंतिम तिमाहियाँ ऊपर चिह्नित हैं और संशोधन आने पर अपने आप अद्यतन होती हैं।',
            'देश का अर्थ माल भेजने वाला (या गंतव्य) देश है, जो हमेशा बनाने वाला देश नहीं होता।',
            'एक HS 8-अंकीय पंक्ति में बहुत बड़ा प्रतिशत बदलाव व्यापार के बजाय टैरिफ कोड बदलने से भी हो सकता है।',
          ] : [
            "Source: the Commerce Ministry's Export Import Data Bank (tradestat.commerce.gov.in), monthly data by HS code and country, downloaded automatically every day; services from RBI.",
            'A quarter is the April-to-date total at its last month minus the April-to-date total at the previous quarter-end. The same quarter a year earlier comes from the revised previous-year columns of the same files.',
            'The latest months are provisional and revised later. Provisional quarters are marked at the top and update by themselves when revisions arrive.',
            'Country means the country of consignment (or destination), which is not always where goods were made.',
            'Very large percentage changes in single HS 8-digit lines can come from changes in tariff codes rather than in trade.',
          ]).map((t) => <li key={t}>{t}</li>)}
        </ul>
        <p className="eb-tr-source">{L('Updated', 'अद्यतन')} {formatDateTime(d.generated_at)}. {d.source}.</p>
      </section>
    </>
  );
}
