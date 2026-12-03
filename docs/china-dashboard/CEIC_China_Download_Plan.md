# China Economic Dashboard: what to download from CEIC, and how

Prepared 3 December 2026 for the E&F-II Division, NITI Aayog. Planning document only: no dashboard code has been written.

Companion file: [`CEIC_China_Master_Checklist.csv`](CEIC_China_Master_Checklist.csv) holds every indicator in this document, one row each, with blank columns for you to fill in as you download (CEIC series ID, first and last observation, date downloaded, checked against the official source). It opens directly in Excel.

## How to read this document

The brief asked me to keep three things apart, and every table below does:

| Label | What it means |
|---|---|
| **✔ CEIC table** | The table name appeared on CEIC's public catalogue (ceicdata.com, the public face of the same database) when I checked on 3 December 2026. The link to each page is in [Appendix A](#appendix-a-ceic-catalogue-pages-checked-on-3-december-2026). Series names in single quotes next to it were also seen on those pages. |
| **Keyword** | A search phrase I recommend typing into CEIC (CDMNext). I have **not** seen the exact table on CEIC's public site, so treat the wording as a starting point, not a series name. |
| **(derived)** | Do not download. We will calculate it from other series during the build, as the India board does for core CPI, the deflator and real rates. |

Three honest limits:

1. **I have no access to your CEIC account.** The public catalogue shows table and series names and recent values, but not CEIC's series codes (the IDs you see in CDMNext) or your subscription's exact coverage. Those come from your own export, which is why the checklist has a column for the series ID.
2. **Some public CEIC pages are stale or show discontinued series.** For example, the public page for the commercial bank NPL ratio ends in December 2018, a "Money Supply M2: sa" series stops in 2018, and one crude steel page says "update suspended". In each such case the table below tells you to choose the series that is still active. Always check the "Status" and "Last updated" fields in CEIC before you add a series.
3. **Coverage dates marked "(check)" are my expectation, not a verified fact.** Your export will show the true first observation; record it in the checklist.

---

# Part 1. Inventory of the India dashboard (E&F-II Economic Monitor)

I built this inventory from the repository behind the live site (`pulkitwork2901-creator/Pulkit-Tyagi-NITI-Aayog`, data file `public/data/indicators.json` as refreshed on 3 December 2026), so it reflects exactly what the site shows today.

## 1.1 Pages and navigation

The sidebar has six groups, in English and Hindi:

| Group | Pages | What each page does |
|---|---|---|
| **Overview** | Dashboard (`#/`) | Hero block with the headline reading, KPI tiles, "Found in the data today" (top three Discoveries), an "In depth" card row linking to deep-dive pages, then eight category sections with 23 chart panels, a "New on the board" list, a signal table, the full indicator table (folded) and "Download all data (CSV)". |
| | The economy at a glance (`#/glance`) | Heat map of 69 indicators: each tile shows where the latest reading sits within its own history (percentile), coloured better or worse than usual, with a sparkline; switch to show only extremes. |
| **Economy by theme** | Seven theme pages (`#/theme/<slug>`) plus Direct taxes (`#/direct-taxes`) | Each opens with a two-sentence data-driven summary, then the theme's indicators and charts. The Prices page carries "What is driving inflation" (CPI split into food, fuel and core contributions, and the 12 spending divisions). |
| | 78 indicator pages (`#/indicator/<id>`) | Trend chart with 1Y/3Y/5Y/All range buttons, RBI's 2 to 6% band on CPI charts, a "where today sits" gauge (highest, lowest, average, year-ago), a year-by-month heat grid for monthly series, release table (latest 12, button for the rest), related pages. |
| **Trade** | Exports, Imports, Trade balance, Import dependence | Calendar-year or financial-year switch; FY totals; treemap of 98 HS chapters coloured by change; rank chart of top-10 partners; country, product (HS 8-digit) and chapter (HS 2-digit) pages; import dependence with main-supplier share, Herfindahl index, supply-chain comparisons and a product explorer. |
| **States** | State profiles (`#/states`), one page per state | CPI inflation (combined, rural, urban), state inflation tile map, direct taxes by state, exports by state of origin with reconciliation notes. |
| **Analysis and outlook** | Discoveries; Forecasts and track record; How indicators move together; Taxes and growth | Daily mined findings (streaks, records, threshold crossings, supplier switches); ARIMA forecasts published only if they beat a simple rule in a 24-month backtest, with a live forecast log; lead/lag correlations for economically linked pairs; tax elasticity (log-log regression on nominal GDP) and an "is this year on track?" slider. |
| **Reports and data** | Sources and notes | Source, release and method notes for every series. |

A separate Reform Evidence Board (`reform.html`) lives in the same repository; it is out of scope here.

## 1.2 Every indicator on the board (78)

| Category | Indicators (board ID) | Frequency | History on board starts |
|---|---|---|---|
| Growth and jobs (8) | Real GDP growth (`gdp`), nominal GDP growth (`gdp_nominal`), IIP growth (`iip`), HSBC manufacturing PMI (`pmi_mfg`), HSBC services PMI (`pmi_services`), capacity utilisation (`capacity_util`), capacity utilisation SA (`capacity_util_sa`), unemployment rate (`unemployment`) | Q, M | 2018 to 2026 |
| Prices and inflation (12) | CPI inflation (`cpi`), core CPI (`cpi_core`), rural CPI (`cpi_rural`), urban CPI (`cpi_urban`), WPI (`wpi`), WPI food (`wpi_food`), GDP deflator (`gdp_deflator`), households' inflation expectations 1 year and 3 months ahead and current perception (`infl_exp_1y`, `infl_exp_3m`, `infl_perception`), Indian basket crude in US$ and in rupees (`crude_basket`, `crude_basket_inr`) | M, Q, bi-monthly | 2018 to 2024 |
| Interest rates and monetary policy (9) | Repo (`repo`), SDF (`sdf_rate`), MSF (`msf_rate`), CRR (`crr`), 91-day T-bill (`tbill_91`), 10-year G-sec (`gsec10`), real repo (`real_repo`), real 10-year yield (`real_gsec10`), M3 growth (`m3_growth`) | Weekly/M | Late 2021 |
| Banking and credit (8) | Non-food credit growth, credit to agriculture, industry, services, personal loans, deposit growth, credit-deposit ratio, digital payments value | M | 2021 |
| Government finances (6) | Centre's fiscal deficit and capital expenditure (% of BE), gross GST, GST domestic, GST imports, state government market borrowing | M | 2021 to 2026 |
| Direct taxes (12) | Net collections this year so far; net, corporate, non-corporate and gross collections; direct tax to GDP; share of total tax; buoyancy; cost of collection; ITR filers; returns filed; taxpayers | A (+ in-year) | 2000-01 |
| Trade and current account (13) | Merchandise exports, imports, balance; services exports, imports, net; remittances; current account % of GDP and US$; goods, services, primary income and transfers balances | M, Q | 2018 to 2021 |
| Capital flows, reserves and the rupee (10) | Net FDI, gross FDI, net FPI, NRI deposits, ECB registrations, forex reserves, rupee per US$, 3-month forward premium, external debt, NIIP | M, W, Q | 2020 to 2021 |

## 1.3 Chart types and visual components

| Component | Where used | Needed for China? |
|---|---|---|
| KPI tile with value, change, period and sparkline | Dashboard, theme pages | Yes |
| Multi-series line chart with shared axis and optional shaded band | 23 dashboard panels, indicator pages | Yes (band = China's CPI target; PMI 50 line) |
| Bar chart (quarterly or annual) | GDP, current account, remittances, direct taxes | Yes |
| Trend chart with range buttons (1Y, 3Y, 5Y, All) | Indicator pages | Yes, and more useful with 25 years of history |
| "Where today sits" gauge (min, max, average, year-ago) | Indicator pages | Yes |
| Year-by-month heat grid | Monthly indicator pages | Yes; note January is often missing for China |
| Percentile heat map of all indicators | The economy at a glance | Yes |
| Treemap of product groups | Exports, imports | Yes (HS 2-digit from CEIC) |
| Partner rank chart | Exports, imports | Yes |
| Tile map (states) | States, inflation by state | Yes, as a province tile grid (see the boundary note in Part 6) |
| Paired time series with lead/lag slider; correlation bars with 95% band | Relationships | Yes |
| Forecast fan with backtest track record | Forecasts | Yes |
| Log-log regression chart with fitted lines; slider | Taxes and growth | Yes (CIT and IIT on nominal GDP) |
| Discovery cards with mini chart and Copy button | Discoveries, dashboard band | Yes |
| Tables with "show all", CSV button on every chart | Everywhere | Yes |

## 1.4 Interactive elements

Hash routes for every page; category navigation; 1Y/3Y/5Y/All range buttons; calendar-year vs financial-year switch on trade pages (China needs no FY switch: its fiscal year is the calendar year); theme filter on Discoveries; combined/rural/urban switch on the state inflation map; extremes-only switch on the heat map; GDP growth slider; four colour schemes (navy default, teal, saffron, dark); English/Hindi switch; CSV download per chart and for the whole board.

## 1.5 Statistical calculations and derived indicators

Core CPI computed from MoSPI component indices and weights; GDP deflator from nominal and real growth; real repo and real 10-year yield; crude price in rupees; financial-year sums of monthly trade; CPI contributions (weight x change in component index / all-items index a year ago); percentiles against own history; year-on-year growth for level series in the heat map; seasonal ARIMA with 24-origin backtests against a naive rule; cross-correlations at leads and lags up to 12 months with 1.96/sqrt(n) bands; log-log tax elasticity with 95% ranges; Herfindahl concentration and main-supplier shares; Discovery detectors (streaks of 6+ months, records against 2+ years, threshold crossings, widening gaps, share shifts).

## 1.6 Design

Source Serif 4 for headings and large numbers, Source Sans 3 for text; navy rail (`#0f2147`), data blue (`#1f3f8f`), saffron accent (`#e8761b`), India-flag green (`#138808`), good/bad colours (`#0f6b3a` / `#a8261b`); hand-drawn SVG charts with no chart library; responsive layout with a sideways-scrolling rail on phones. For China I suggest keeping the same structure and type, and swapping only the accent colours so the two boards are clearly siblings.

## 1.7 What this means for the China build

- **History will be much deeper.** Most India monthly series on the board start in 2019 to 2021; your China brief asks for 2000 onwards. The range buttons already handle that, but the heat-map percentiles and Discoveries "records" will mean something different over 25 years, so we should decide the comparison window (I suggest the last 10 years by default, with "since 2000" as an option).
- **China needs four features India does not:** handling of year-to-date cumulative data, the combined January-February release, "official comparable growth vs growth computed from levels", and two parallel policy-rate histories. Parts 4 and 7 deal with each.
- **Six India indicators have no Chinese counterpart** (listed in Part 6), and China has about a dozen indicators a China monitor must show that India's board lacks (property, total social financing, land revenue, youth unemployment, freight, electricity, NEVs and others).

---

# Part 2. China indicator checklist by category

## 2.1 National Accounts and GDP

Folder: `01_National_Accounts/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| NA01 | Nominal GDP, quarterly (single quarter) | GDP current price quarterly | GDP (current prices), single-quarter level; also the YTD cumulative version<br>**✔ CEIC table:** Gross Domestic Product: Quarterly | Q | RMB bn | 1992 Q1 (use 2000 Q1 on) | Essential | Hero KPI; nominal growth line; denominator for every % of GDP |
| NA02 | Real GDP growth, year on year | GDP Index YoY; GDP Index PY=100 | 'GDP Index' (same quarter of previous year = 100), national total. CEIC's 'Real GDP Growth' indicator is calculated from it<br>**✔ CEIC table:** Gross Domestic Product Index: Quarterly | Q | Index PY=100 (convert to %) | 1992 Q1 (use 2000 on) | Essential | Headline KPI and bar chart (India: 'Growth, real and nominal') |
| NA03 | Real GDP growth, quarter on quarter, seasonally adjusted | GDP Index QoQ SA | 'GDP Index: QoQ: SA' (previous quarter = 100), published by NBS<br>**✔ CEIC table:** Gross Domestic Product Index: Quarterly | Q | Index PQ=100 | 2010 Q4 / 2011 Q1 (NBS starts SA QoQ then) | Recommended | Momentum chart; annualised QoQ |
| NA04 | Real GDP growth, year to date | GDP Index YoY year to date | GDP Index, year to date (PY=100)<br>**✔ CEIC table:** Gross Domestic Product Index: Quarterly | Q | Index PY=100 | 1992 on | Recommended | Progress towards the annual growth target (China sets one each March) |
| NA05 | Annual GDP, nominal and real index | GDP annual; GDP index annual | Annual GDP (current prices) and annual GDP Index (PY=100), latest revised vintage<br>*Table to locate in CEIC (keyword only)* | A | RMB bn; index | 1952 on (use 2000 on) | Essential | Long-run charts; annual tables; ratios |
| NA06 | GDP deflator | (derived) | Derived: (1 + nominal YoY) / (1 + real YoY) - 1, from NA01 and NA02 | Q | % YoY | 2000 Q1 on | Essential | Prices page (India: 'GDP deflator inflation') |
| NA07 | GDP per capita | GDP per capita | Per capita GDP, current prices (NBS annual)<br>*Table to locate in CEIC (keyword only)* | A | RMB | 1952 on | Recommended | Annual profile; international comparison in RMB and USD |
| NA08 | GDP by expenditure: final consumption, gross capital formation, net exports (levels) | GDP expenditure approach final consumption expenditure gross capital formation | Annual expenditure-side GDP: household and government final consumption, gross fixed capital formation, change in inventories, net exports<br>*Table to locate in CEIC (keyword only)* | A | RMB bn | 1978 on | Essential | Stacked bars: what the economy spends on; consumption share of GDP |
| NA09 | Contribution to GDP growth: consumption, investment, net exports | Contribution to GDP growth final consumption gross capital formation net export | 'Contribution to GDP Growth: Final Consumption Expenditure', '...: Gross Capital Formation', '...: Net Export of Goods and Service' (annual and year-to-date)<br>**✔ CEIC table:** Gross Domestic Product: Contribution and Share to Growth | Q (YTD), A | percentage points; also 'Share to GDP Growth' in % | annual 1978 on; YTD quarterly in recent years (check start) | Essential | Waterfall / stacked bar of growth drivers (closest analogue to India's demand-side GDP) |
| NA10 | Household consumption share and gross saving rate | household consumption expenditure share GDP; gross saving rate | Household final consumption / GDP (derive from NA08); gross saving from flow of funds (annual, lagged)<br>*Table to locate in CEIC (keyword only)* | A | % of GDP | 1992 on (flow of funds) | Optional | Structural chart: China's low consumption share |

**Things to know:** China's official real GDP growth is published as a growth index (same period last year = 100). Treat that index as the original observation and avoid chaining it into home-made real levels. Quarterly expenditure-side levels are not published; only contributions to growth are. GDP is revised after each economic census.

## 2.2 Economic Growth and Sectoral Performance

Folder: `01_National_Accounts/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| GS01 | Value added by sector: primary, secondary, tertiary (nominal levels) | GDP primary industry secondary industry tertiary industry | 'GDP: Primary Industry', 'GDP: Secondary Industry(SI)', 'GDP: Tertiary Industry(TI)'<br>**✔ CEIC table:** Gross Domestic Product: Quarterly | Q | RMB bn | 1992 Q1 on | Essential | Sector shares of GDP (stacked area) |
| GS02 | Real growth by sector | GDP Index YoY primary secondary tertiary | 'GDP Index: YoY: Tertiary Industry(TI)', 'GDP Index: YoY: SI: Industry' and the primary and secondary equivalents<br>**✔ CEIC table:** Gross Domestic Product Index: Quarterly | Q | Index PY=100 | 1992 on | Essential | Sector growth bars (supply-side view of growth) |
| GS03 | Real growth by detailed industry (manufacturing, construction, wholesale and retail, finance, real estate, IT) | GDP Index YoY real estate; GDP Index YoY financial intermediation | 'GDP Index: YoY: TI: Financial Intermediation', real estate, wholesale and retail, IT, manufacturing<br>**✔ CEIC table:** Gross Domestic Product Index: Quarterly | Q | Index PY=100 | Mostly 1992 on; manufacturing and IT from 2015 Q1 | Recommended | Heat grid of industries; real estate drag |
| GS04 | Contribution to growth by sector | Contribution to GDP growth tertiary industry | 'Contribution to GDP Growth: Tertiary Industry' and primary/secondary, year to date<br>**✔ CEIC table:** Gross Domestic Product: Contribution and Share to Growth | Q (YTD), A | pp | 1990s on (check) | Recommended | Growth decomposition by sector |
| GS05 | Index of Services Production | index of services production YoY | NBS monthly Index of Services Production, real YoY [keyword, table not yet verified]<br>*Table to locate in CEIC (keyword only)* | M | % YoY | 2017 on (check) | Essential | Monthly services activity (no India equivalent on the board; sits beside IIP) |
| GS06 | Provincial GDP (31 provinces) | GDP by province; gross regional product | Gross regional product, nominal level and real YoY, by province (quarterly YTD and annual)<br>*Table to locate in CEIC (keyword only)* | Q (YTD), A | RMB bn; % YoY | 2000 on (quarterly coverage varies by province) | Recommended | Province profiles (India's state pages); province map as tile grid |

**Things to know:** Provincial GDP does not add up to national GDP. Show provinces as their own picture, never as shares of the national total.

## 2.3 Industrial Production and Manufacturing

Folder: `02_Industrial_Production/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| IP01 | Industrial value added, real growth | VAI YoY real; value added of industry | 'VAI: YoY(Real)' national total (above designated size enterprises)<br>**✔ CEIC table:** Value Added of Industry: Monthly (table CN.BE) | M | % YoY | 1990s on (January and February released combined in recent years) | Essential | Headline industrial KPI and bar chart (India: IIP growth) |
| IP02 | Industrial value added, month on month, seasonally adjusted | VAI MoM real SA | 'VAI: MoM(Real): SA'<br>**✔ CEIC table:** Value Added of Industry: Monthly (table CN.BE) | M | % MoM | Sep 2009 on (per CEIC page) | Recommended | Momentum line |
| IP03 | VAI by sector: mining, manufacturing, utilities; and by industry (autos, electronics, steel and so on) | VAI YoY manufacturing; VAI by industry | VAI YoY by sector and by 2-digit industry<br>**✔ CEIC table:** Value Added of Industry: by Industry | M | % YoY | 2000s on (industry list changed in 2012 and 2017) | Recommended | Industry heat grid; high-tech vs traditional |
| IP04 | VAI: high-technology manufacturing and equipment manufacturing | VAI high technology manufacturing YoY | VAI YoY: high-tech manufacturing; equipment manufacturing [keyword]<br>*Table to locate in CEIC (keyword only)* | M | % YoY | 2015-16 on (check) | Recommended | 'New economy' vs 'old economy' chart |
| IP05 | Output of major industrial products: crude steel, cement, electricity, autos, NEVs, ICs, robots, solar cells, mobile phones | Industrial production crude steel; industrial production cement; industrial production integrated circuit | 'Industrial Production' and 'Industrial Production: Year to Date' tables, product by product (physical units)<br>**✔ CEIC table:** Industrial Production | M | tonnes, units, pieces, kWh | 1990s on for older products; newer products from their first year | Essential | Product panels; physical-volume cross-check on VAI |
| IP06 | Official NBS Manufacturing PMI and sub-indices | PMI manufacturing; PMI new orders; PMI new export orders | 'Purchasing Managers' Index' headline plus 'PMI: Production', new orders, new export orders, employment, input and output prices<br>**✔ CEIC table:** Purchasing Managers' Index: Manufacturing | M | index (50 = no change) | Jan 2005 on | Essential | PMI panel (India: HSBC manufacturing PMI) |
| IP07 | Official NBS Non-Manufacturing PMI (business activity), with services and construction splits | PMI non manufacturing business activity; PMI services business activity; PMI construction | 'PMI: Non Mfg: ...' (CN.OP) and 'PMI: Service: Business Activity'<br>**✔ CEIC table:** Purchasing Managers' Index: Non Manufacturing (table CN.OP) | M | index | 2007 on; services/construction split from 2012 (check) | Essential | PMI panel (India: HSBC services PMI) |
| IP08 | Private-sector PMI: RatingDog China General Manufacturing and Services PMI (formerly Caixin), S&P Global | RatingDog PMI; Caixin PMI; S&P Global China PMI | Manufacturing PMI and services business activity<br>*Table to locate in CEIC (keyword only)* | M | index | 2004 (mfg) / 2005 (services) on | Recommended | Second opinion beside NBS PMI (closest to India's HSBC PMI, same compiler) |
| IP09 | Industrial capacity utilisation | Industrial Capacity Utilization Rate | 'Industrial Capacity Utilization Rate' (single quarter) and '...: Year to Date'; by industry<br>**✔ CEIC table:** Capacity Utilization Rate | Q | % | 2013 Q1 on (check: CEIC's single-quarter page looked stale; the YTD series is current) | Essential | Capacity in use (India: RBI OBICUS) |
| IP10 | Industrial enterprise profits | Industrial Enterprise total profit year to date | 'Industrial Enterprise: ... Total Profit: Year to Date' and its YoY; by ownership (state-owned, private, foreign)<br>**✔ CEIC table:** Industrial Financial Data | M (YTD) | RMB bn; % YoY | 1990s on; January and February combined | Recommended | Corporate health chart |
| IP11 | Industrial sales: export delivery value | export delivery value industrial enterprises | Export delivery value of industrial enterprises, YoY<br>*Table to locate in CEIC (keyword only)* | M | % YoY | 2000s on | Optional | Export demand cross-check |

**Things to know:** Monthly industrial value added exists only as real growth; there is no official monthly level. Coverage is firms above designated size (annual revenue of RMB 20 mn or more since 2011). Two PMIs exist and both are worth showing: NBS (large and state-linked firms weigh more) and RatingDog/S&P Global (private, smaller, export-oriented).

## 2.4 Inflation and Price Indices

Folder: `03_Inflation/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| PR01 | CPI inflation, headline, national | CPI same month previous year; consumer price index PY=100 | National CPI (same month of previous year = 100)<br>**✔ CEIC table:** Consumer Price Index: Same Month PY=100 | M | Index PY=100 -> % YoY | 1987 on | Essential | Headline inflation KPI and chart (India: CPI inflation) |
| PR02 | CPI, month on month | CPI previous month=100 | National CPI (previous month = 100)<br>*Table to locate in CEIC (keyword only)* | M | Index PM=100 | 1995 on (check) | Recommended | Momentum; seasonal pattern grid |
| PR03 | Core CPI (excluding food and energy) | CPI core excl food energy | 'CPI: Core (excl. Food & Energy)'<br>**✔ CEIC table:** Consumer Price Index: Same Month PY=100 | M | Index PY=100 | Jan 2006 on | Essential | Core vs headline chart (India computes core itself; China publishes it) |
| PR04 | CPI: food; pork; fresh vegetables; energy; services; consumer goods | CPI food tobacco liquor; CPI pork; CPI energy; CPI service | 'CPI: Food, Tobacco & Liquor', food sub-items, 'CPI: Energy', services, consumer goods<br>**✔ CEIC table:** Consumer Price Index: Same Month PY=100 | M | Index PY=100 | 2000s on (energy and services start later) | Essential | What is driving inflation (India: CPI split) |
| PR05 | CPI urban and CPI rural | CPI urban; CPI rural | 'Consumer Price Index: Urban: Same Month PY=100' and the rural table<br>**✔ CEIC table:** Consumer Price Index: Urban: Same Month PY=100 | M | Index PY=100 | 1990s on | Recommended | Rural vs urban inflation (India board has this) |
| PR06 | CPI by province | CPI by province PY=100 | Provincial CPI, PY=100<br>*Table to locate in CEIC (keyword only)* | M | Index PY=100 | 2000s on | Optional | Province inflation tile grid (India: state inflation map) |
| PR07 | PPI, headline (producer prices for industrial products) | PPI same month previous year; producer price index | National PPI (PY=100) and PM=100<br>**✔ CEIC table:** Producer Price Index: Same Month PY=100 | M | Index PY=100 | 1996 on (check) | Essential | Wholesale-type inflation chart (India: WPI) |
| PR08 | PPI by stage: producer goods (mining, raw materials, processing) and consumer goods (food, clothing, durables) | PPI producer goods; PPI consumer goods food | PPI sub-indices by stage of processing<br>**✔ CEIC table:** Producer Price Index: Same Month PY=100 | M | Index PY=100 | 1996 on (check) | Recommended | Pipeline chart; 'PPI food' is the nearest analogue of India's WPI food |
| PR09 | Purchasing price index of industrial producers (PPIRM) | purchasing price index industrial producers; PPIRM | Industrial producers' purchase prices, PY=100<br>*Table to locate in CEIC (keyword only)* | M | Index PY=100 | 1996 on (check) | Optional | Input-cost squeeze (PPIRM minus PPI) |
| PR10 | Households' price expectations (PBoC Urban Depositor Survey) | Urban depositor survey future price expectation | 'Diffusion Index of Urban Depositor Confidence: Future Price Expectation' and current price satisfaction<br>**✔ CEIC table:** Urban Depositor Survey: The People's Bank of China | Q | diffusion index (%) | Mar 2001 on | Recommended | 'What households expect' panel (India: RBI IESH). Different instrument: a diffusion index, not a median % rate |
| PR11 | Commodity prices relevant to China: Brent or Dubai crude, iron ore, thermal coal | Brent crude price; iron ore price import; coal price Qinhuangdao | Monthly average prices; also China's crude oil import unit value (customs value / volume)<br>*Table to locate in CEIC (keyword only)* | M | USD/barrel; USD or RMB/tonne | 2000 on | Recommended | Oil price panel (India: Indian basket crude) and crude in RMB |

**Things to know:** NBS publishes CPI and PPI as change indices (previous year = 100, previous month = 100). The 2025 base period took effect with January 2026 data. China's CPI target is an annual ceiling-type number in the Government Work Report; check the value for each year before drawing it as a band.

## 2.5 Monetary Policy and Banking

Folder: `04_Monetary_Banking/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| MB01 | Broad money M2: level and growth | Money Supply M2; M2 YoY | 'Money Supply M2' (level) and 'Money Supply M2: YoY' (PBoC's published growth)<br>**✔ CEIC table:** Money Supply | M | RMB bn; % YoY | 1990s on (use Jan 2000 on) | Essential | Money and credit chart (India: M3 growth) |
| MB02 | Narrow money M1 and M0 | Money Supply M1; Money Supply M0 | M1 and M0 levels and YoY<br>**✔ CEIC table:** Money Supply | M | RMB bn; % YoY | 1990s on | Recommended | M1-M2 gap (a liquidity signal widely used for China) |
| MB03 | Total social financing (aggregate financing to the real economy): stock and growth | Aggregate Financing stock; TSF stock YoY | 'Aggregate Financing' stock (outstanding) and its YoY<br>**✔ CEIC table:** Aggregate Financing | M | RMB bn; % YoY | Stock: Dec 2002 on (monthly stock in recent years; check) | Essential | China's broadest credit measure; credit impulse |
| MB04 | TSF monthly flow and its components (RMB loans, government bonds, corporate bonds, shadow credit) | Aggregate Financing New Increased; aggregate financing loan in local currency; net corporate bond financing; trust loan | 'Aggregate Financing: New Increased' and components such as '...: Loan in Local Currency', '...: Net Corporate Bond Financing', '...: Trust Loan'<br>**✔ CEIC table:** Aggregate Financing | M | RMB bn | 2002 on (components added over time) | Recommended | Credit composition stacked bars |
| MB05 | RMB loans: outstanding and growth | Loan outstanding RMB; loan YoY | Outstanding RMB loans of financial institutions and PBoC's YoY<br>**✔ CEIC table:** Loan | M | RMB bn; % YoY | 1990s on | Essential | Bank credit growth KPI (India: non-food credit growth) |
| MB06 | New RMB loans by borrower and term: household short and medium-long term; corporate short-term, medium-long term, bill financing | Loan New Increased household; Loan New Increased medium long term | 'Loan: New Increased', '...: Household: Short Term', '...: Year to Date: Medium & Long Term', non-bank FI<br>**✔ CEIC table:** Loan | M | RMB bn | 2007 on for the split (check) | Essential | Credit by borrower (India: credit by sector). Household medium-long term loans are a proxy for mortgages |
| MB07 | Loans by industry/use (PBoC quarterly credit direction report) | loans by industry; real estate loans outstanding; inclusive finance loans; green loans | PBoC 'Statistical report on credit direction' items: industrial medium-long term loans, real estate loans, personal mortgage loans, green loans, inclusive small and micro loans [keyword]<br>*Table to locate in CEIC (keyword only)* | Q | RMB bn; % YoY | 2010s on (varies by item) | Recommended | Credit to industry, property and priority sectors (India: sectoral deployment) |
| MB08 | Deposits: outstanding and growth (household, corporate) | Deposit YoY; household deposit | 'Deposit: YoY' and deposits by sector<br>**✔ CEIC table:** Deposit | M | RMB bn; % YoY | 1990s on | Essential | Deposit growth (India: deposit growth); household saving behaviour |
| MB09 | Loan-to-deposit ratio | (derived) | Derived: RMB loans / RMB deposits (MB05 / MB08) | M | % | 2000 on | Recommended | India's credit-deposit ratio analogue |
| MB10 | Reserve requirement ratio | Reserve Requirement Ratio large banks; RRR weighted average | RRR for large depository institutions (and PBoC's weighted average RRR if available)<br>**✔ CEIC table:** CEIC indicator page: China Reserve Requirement Ratio | Event/M | % of deposits | 1985 on | Essential | Policy panel (India: CRR) |
| MB11 | Commercial bank NPL ratio, capital adequacy, provision coverage | NPL Ratio Commercial Bank; capital adequacy ratio commercial bank | NPL ratio of commercial banks (NFRA, formerly CBIRC), quarterly; CAR; provision coverage<br>**✔ CEIC table:** Non Performing Loan (NPL) | Q | % | 2005 on (check which series is current: one CEIC page ends Dec 2018) | Recommended | Bank health panel (India board lists NPAs as a gap) |
| MB12 | PBoC balance sheet: total assets, foreign exchange (funds outstanding for forex), claims on banks | monetary authority balance sheet total assets; foreign exchange PBoC | Monetary authority balance sheet items<br>*Table to locate in CEIC (keyword only)* | M | RMB bn | 1999 on (check) | Optional | Liquidity management analysis |
| MB13 | Payments: non-bank online payments and interbank payment system values | payment system transactions value; online payment non bank | PBoC payment system statistics (quarterly) [keyword]<br>*Table to locate in CEIC (keyword only)* | Q | RMB tn | 2010s on | Optional | Digital payments (India: digital payments value) |

**Things to know:** Total social financing (TSF) is the broadest credit measure and the one Chinese policy discussions use; it has no exact Indian analogue. Monthly credit flows are very seasonal (large in January, March, June, September, small in October), so compare a month with the same month a year earlier.

## 2.6 Interest Rates and Financial Markets

Folder: `17_Financial_Markets/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| FM01 | Policy rate: PBoC 7-day reverse repo | Reverse Repurchase Rate Central Bank 7 Day | 'Reverse Repurchase Rate: Central Bank: 7 Day'<br>**✔ CEIC table:** Open Market Operation: Daily | D (event) | % pa | 2013 on as a regular tool; main policy rate since June 2024 | Essential | Policy rate KPI (India: repo) |
| FM02 | Loan Prime Rate, 1-year and 5-year | Loan Prime Rate LPR 1 Year; LPR 5 Year | 'Loan Prime Rate(LPR): 1 Year' and '...: 5 Year'<br>**✔ CEIC table:** Rediscount and Lending Rate | M (monthly fixing) | % pa | Reformed LPR from Aug 2019; old LPR 2013-2019 is a different series | Essential | Lending-rate chart; mortgage rate anchor |
| FM03 | Benchmark 1-year lending and deposit rates (pre-2019 history) | Central bank benchmark interest rate lending 1 year; benchmark deposit rate 1 year | PBoC benchmark lending rate (1 year) and deposit rate (1 year)<br>**✔ CEIC table:** Rediscount and Lending Rate | Event | % pa | 1990s to 2015 (deposit) and 2019 (lending) | Essential | Gives the policy-rate history from 2000 that the 7-day reverse repo lacks |
| FM04 | Interest rate corridor: standing lending facility (SLF) rates, excess reserves rate; MLF rate | SLF rate overnight 7 day; interest rate on excess reserves; MLF rate 1 year | PBoC SLF rates (ceiling), interest rate on excess reserves (floor), MLF rate<br>*Table to locate in CEIC (keyword only)* | Event | % pa | MLF 2014 on; SLF 2013 on | Recommended | Corridor chart (India: SDF and MSF) |
| FM05 | Interbank rates: DR007 and SHIBOR (overnight, 3-month) | DR007 depository institutions repo; Shanghai Interbank Offered Rate SHIBOR overnight; SHIBOR 3 month | 'Shanghai Interbank Offered Rate (SHIBOR): Overnight' and 3-month; DR007 [keyword]<br>**✔ CEIC table:** Shanghai Interbank Offered Rate (SHIBOR): Interbank Offered Rate | D/M | % pa | SHIBOR Oct 2006 on; DR007 from its launch (check) | Essential | Money market chart (India: 91-day T-bill) |
| FM06 | Weighted average lending rate (actual rate paid) | Lending Rate Weighted Average | 'Lending Rate: Weighted Average' (general loans, mortgages, bill financing)<br>**✔ CEIC table:** Rediscount and Lending Rate | Q | % pa | 2008 on (check) | Recommended | Transmission: policy rate to what borrowers pay |
| FM07 | Government bond yields: 10-year, 1-year, 30-year (ChinaBond) | Bond Yield Treasury Bond 10 Year | 'Bond Yield: Treasury Bond: 10 Year' and other tenors<br>**✔ CEIC table:** PBC & CCDC: Treasury Bond and Other Bond Yield: Daily | D | % pa | 2002 on (check) | Essential | Yield curve chart (India: 10-year G-sec) |
| FM08 | Real interest rates | (derived) | Derived: 7-day reverse repo, 1-year LPR and 10-year CGB yield minus CPI YoY (and minus PPI YoY) | M | % | 2000 on (benchmark rate before 2013) | Essential | Real rates chart (India board has this); China's real rate on PPI is a key debate |
| FM09 | Exchange rate: CNY per USD (central parity, onshore spot close, monthly average and end-period) | FX rate CFETS monthly average USD; central parity USD; spot exchange rate closing USD | Monthly average and month-end CNY/USD from 'Spot Exchange Rate'; daily central parity<br>**✔ CEIC table:** Spot Exchange Rate / Spot Exchange Rate: Daily | D/M | RMB per USD | 1994 on | Essential | Currency chart (India: rupee per dollar); conversion factor for all USD/RMB work |
| FM10 | Offshore CNH and 1-year forward | CNH; USD CNY forward 1 year | CNH spot (2010 on) and onshore 1-year forward points [keyword]<br>*Table to locate in CEIC (keyword only)* | D/M | RMB per USD | CNH 2010 on | Optional | Pressure gauge: CNH-CNY gap (India: forward premium) |
| FM11 | RMB trade-weighted indices: CFETS basket and BIS basket | RMB Exchange Rate Index CFETS Currency Basket | 'RMB Exchange Rate Index: CFETS Currency Basket' and '...: BIS Currency Basket'; BIS REER<br>**✔ CEIC table:** Exchange Rate Index | M (weekly) | index | CFETS Dec 2014 base | Recommended | Effective exchange rate chart |
| FM12 | Equity market: Shanghai Composite and CSI 300; market capitalisation | Shanghai Stock Exchange Index SSE Composite Index; CSI 300 | 'Shanghai Stock Exchange: Index: SSE Composite Index' and CSI 300<br>**✔ CEIC table:** Shanghai Stock Exchange: Monthly | M | index points | Daily 1990s on; monthly table from 2012 (use daily for earlier months) | Recommended | Market sentiment panel |
| FM13 | Bond market: foreign holdings of Chinese bonds (CCDC/Bond Connect) | foreign institutions holdings of bonds CCDC | Foreign institutions' holdings of CGBs and policy bank bonds [keyword]<br>*Table to locate in CEIC (keyword only)* | M | RMB bn | 2014 on (check) | Optional | Portfolio flows proxy (India: FPI) |

**Things to know:** China has two policy-rate histories: benchmark lending and deposit rates until 2015 to 2019, and market-based rates since (7-day reverse repo, LPR from August 2019). The dashboard should show them as separate, labelled lines.

## 2.7 Fiscal Indicators and Government Finances

Folder: `05_Fiscal/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| FS01 | General public budget revenue and expenditure (monthly, year to date) | Government Revenue Year to Date; Government Expenditure Year to Date; general public budget revenue | 'Government Expenditure: Year to Date' and revenue YTD; national, central and local<br>**✔ CEIC table:** Government Revenue and Expenditure: Monthly | M (YTD) | RMB bn | 2000s on (monthly YTD; check start) | Essential | Government finances chart (India: Centre's fiscal deficit % of BE) |
| FS02 | General public budget: annual budget targets and outturns | General public budget revenue expenditure budget national | 'Budget: General Public Budget Revenue & Expenditure: National' (budgeted) and annual outturns<br>**✔ CEIC table:** Budget: General Public Budget Revenue & Expenditure: National | A | RMB bn | 2000s on | Essential | '% of budget estimate' progress chart, exactly as India's board does |
| FS03 | Official deficit target and outturn (% of GDP) | budget deficit ratio GDP China | Central plus local deficit as announced at the NPC (budget ratio) and actual<br>*Table to locate in CEIC (keyword only)* | A | % of GDP; RMB bn | 2000 on | Essential | Deficit chart; note the official deficit excludes special bonds and the fund budget |
| FS04 | Tax revenue by type: domestic VAT, consumption tax, corporate income tax, individual income tax, import VAT and consumption tax, export rebates, securities stamp duty | tax revenue VAT year to date; corporate income tax year to date; individual income tax year to date | Tax revenue by type, monthly YTD<br>**✔ CEIC table:** Government Revenue and Expenditure: Monthly | M (YTD) | RMB bn | 2000s on (VAT expanded with the 2016 business-tax reform) | Essential | Tax page (India: GST + direct taxes). Domestic VAT is the nearest to GST; CIT and IIT to CBDT's corporate and non-corporate |
| FS05 | Government fund budget: revenue (incl. land-use rights sales) and expenditure | government fund revenue year to date; land transfer revenue | 'Government Revenue: Year to Date: Fund ...' and land-use right sale revenue<br>**✔ CEIC table:** Government Revenue and Expenditure: Monthly | M (YTD) | RMB bn | 2010s on (check) | Essential | Land revenue chart: core to local finances and to the property story |
| FS06 | Local government bonds: issuance (general, special, refinancing) and outstanding debt | Local Government Debt Outstanding special; local government bond issuance special | 'Government Debt: Local Government: Outstanding' (general and special); issuance by type<br>**✔ CEIC table:** Government Debt: Local Government: Outstanding | M | RMB bn | 2015 on (debt swap programme) | Essential | Borrowing chart (India: state government market borrowing) |
| FS07 | Central government debt outstanding | central government debt outstanding; treasury bonds outstanding | Central government debt balance (annual), CGB outstanding (monthly, CCDC)<br>*Table to locate in CEIC (keyword only)* | A/M | RMB bn | 2005 on (check) | Recommended | Debt-to-GDP chart |
| FS08 | Ultra-long special treasury bonds and other special issuance | ultra long term special treasury bonds | Special treasury bond issuance (2020, 2024 onward) [keyword]<br>*Table to locate in CEIC (keyword only)* | Event/A | RMB bn | 2020 on | Optional | Annotate fiscal stimulus on charts |
| FS09 | Social insurance fund revenue and expenditure | social insurance fund revenue expenditure | Social insurance fund budget (annual)<br>*Table to locate in CEIC (keyword only)* | A | RMB bn | 2010s on | Optional | Fourth fiscal 'book'; ageing pressure |

**Things to know:** China's fiscal year is the calendar year. Budget data come as year-to-date totals across 'four books': the general public budget (the official deficit), the government fund budget (land sales), the state capital operating budget and social insurance funds. The official deficit leaves out special bonds and fund-budget borrowing, so a 'broad deficit' line is worth adding.

## 2.8 International Trade and Exports/Imports

Folder: `06_Trade/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| TR01 | Merchandise exports, imports and balance (USD) | Total exports USD; total imports USD; trade balance | 'USD Trade Value': exports, imports, balance (GAC customs)<br>**✔ CEIC table:** USD Trade Value | M | USD mn | 1992 on monthly | Essential | Merchandise trade chart (India: exports, imports, balance) |
| TR02 | Merchandise trade in RMB | Export RMB; import RMB trade value | RMB-denominated trade value (customs)<br>*Table to locate in CEIC (keyword only)* | M | RMB mn | 2010s on (check) | Recommended | Shown when the RMB and USD growth rates diverge |
| TR03 | Trade by partner: US, EU, ASEAN, Japan, Korea, India, Russia, Africa, Latin America | USD Trade by Country export India; import from United States | 'USD Trade by Country': exports and imports by partner<br>**✔ CEIC table:** USD Trade by Country | M (also YTD) | USD mn | 2001 on | Essential | Partner ranking chart and partner pages (India: by partner); China-India bilateral trade |
| TR04 | Trade by product: HS 2-digit chapters | USD Trade by HS 2 Digits Classification | 'USD Trade by HS 2 Digits Classification': exports and imports by chapter<br>**✔ CEIC table:** USD Trade by HS 2 Digits Classification | M (YTD) | USD mn | 2001 on (check) | Essential | Treemap of product groups (India: HS chapter treemap) |
| TR05 | Key products: integrated circuits, mobile phones, autos/EVs, steel products, rare earths; crude oil, iron ore, soybeans, coal imports (value and volume) | export integrated circuit; import crude oil volume; import iron ore volume; import soybean | Customs 'major commodities' exports and imports, value and quantity<br>*Table to locate in CEIC (keyword only)* | M | USD mn; tonnes; units | 2000s on | Recommended | Product panels; China's dependence on commodity imports |
| TR06 | Trade by method (processing vs general trade) and by enterprise type (state, private, foreign-invested) | USD Trade by Method of Trade and Nature of Enterprise | 'USD Trade by Method of Trade and Nature of Enterprise: YTD'<br>**✔ CEIC table:** USD Trade by Method of Trade and Nature of Enterprise: YTD | M (YTD) | USD mn | 2000s on | Recommended | Structural shift away from processing trade |
| TR07 | Trade by province | exports by province; foreign trade by region | Exports and imports by province (location of importer/exporter)<br>*Table to locate in CEIC (keyword only)* | M | USD mn | 2000s on | Recommended | Province export ranking (India: exports by state) |
| TR08 | Export and import price and volume indices | export price index customs; export volume index | Customs trade price and volume indices (PY=100)<br>*Table to locate in CEIC (keyword only)* | M | Index PY=100 | 2005 on (check) | Optional | Price vs volume split of export growth |
| TR09 | Detailed HS 8-digit by country (for an 'import dependence' page) | (outside CEIC) | Not practical in CEIC. Use GAC's online database (stats.customs.gov.cn) or UN Comtrade (HS 6) for China's imports by origin<br>*Table to locate in CEIC (keyword only)* | A/M | USD | 2017 on (GAC online) | Optional | Import dependence page (India: HHI, main supplier share) |

**Things to know:** Customs data are released in USD and RMB; keep them separate. In recent years January and February are released together. Partner and product data in CEIC are available at HS 2-digit level; deeper detail needs GAC's own database.

## 2.9 Balance of Payments and Foreign Exchange Reserves

Folder: `07_Balance_of_Payments/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| BP01 | Current account balance and components (goods, services, primary income, secondary income) | BoP Current Account; BoP CA goods services primary income | 'BoP: Current Account (CA)' and components, BPM6 (SAFE)<br>**✔ CEIC table:** Balance of Payments: BPM6: Quarterly | Q | USD mn | 1998 Q1 on (quarterly); annual from earlier | Essential | Current account chart (India: CA balance and components) |
| BP02 | Current account as % of GDP | (derived) current account balance % of GDP | Derived: CA (USD) / GDP (USD, using quarterly average CNY/USD); check against SAFE's published annual ratio<br>*Table to locate in CEIC (keyword only)* | Q, A | % of GDP | 1998 on | Essential | India board shows CA % of GDP |
| BP03 | Financial account: direct investment, portfolio investment, other investment (assets and liabilities) | BoP FA Non-reserve Direct Investment Liability; portfolio investment; other investment | 'BoP: FA: Non-reserve: Direct Investment: Liability', portfolio, other investment<br>**✔ CEIC table:** Balance of Payments: BPM6: Quarterly | Q | USD mn | 1998 on | Essential | Capital flows chart (India: FDI, FPI net) |
| BP04 | Errors and omissions | BoP net errors and omissions | Net errors and omissions<br>**✔ CEIC table:** Balance of Payments: BPM6: Quarterly | Q | USD mn | 1998 on | Recommended | Capital flight proxy chart |
| BP05 | Monthly goods and services trade on a BoP basis (SAFE) | SAFE goods and services trade monthly BOP; services trade monthly | SAFE monthly trade in goods and services (BPM6 basis), including services exports and imports<br>*Table to locate in CEIC (keyword only)* | M | USD mn; RMB mn | 2014 on (check) | Essential | Services trade chart (India: services exports, imports, net) |
| BP06 | Foreign exchange reserves | Foreign Exchange Reserves; Official Reserve Asset Foreign Reserve | 'Official Reserve Asset: Foreign Reserve' and total official reserve assets; gold reserves (tonnes and USD)<br>**✔ CEIC table:** Official Reserve Asset and Other Foreign Currency Asset | M | USD bn | Jan 1989 on | Essential | Reserves chart (India: forex reserves) |
| BP07 | Gold reserves | gold reserves official ounces | Official gold holdings, quantity and value<br>**✔ CEIC table:** Official Reserve Asset and Other Foreign Currency Asset | M | million troy oz; USD bn | 2000s on (monthly reporting resumed 2015) | Recommended | Gold accumulation chart |
| BP08 | Gross external debt | gross external debt SAFE | SAFE gross external debt by maturity and sector<br>*Table to locate in CEIC (keyword only)* | Q | USD bn | 2001 on (BPM6 basis from 2015; check) | Essential | External debt chart (India: external debt) |
| BP09 | International investment position (net, assets, liabilities) | international investment position net | SAFE IIP<br>*Table to locate in CEIC (keyword only)* | Q | USD bn | 2011 on quarterly; annual 2004 on | Essential | NIIP chart (India: NIIP) |
| BP10 | Bank FX settlement and sales for clients | bank foreign exchange settlement sales clients | SAFE bank settlement and sales (net), monthly<br>*Table to locate in CEIC (keyword only)* | M | USD bn | 2010 on (check) | Optional | Monthly capital flow pressure |

**Things to know:** SAFE publishes the balance of payments in BPM6 format quarterly, plus a monthly goods-and-services table. Reserves move with valuation (exchange rates and bond prices), not only with intervention.

## 2.10 Foreign Direct Investment (FDI)

Folder: `08_FDI/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| FD01 | Inward FDI actually utilised (MOFCOM), RMB, year to date | FDI RMB utilized year to date; actual use of foreign capital | '(FDI) Foreign Direct Investment: RMB: Utilized: Year to Date (annual data included all finance)'<br>**✔ CEIC table:** Foreign Direct Investment: Capital Utilized: by Enterprise | M (YTD) | RMB mn | RMB series from 2010s (check); USD series 1983 on | Essential | Gross FDI chart (India: gross FDI into India) |
| FD02 | Inward FDI utilised, USD (long history) | FDI Utilized USD year to date | 'Foreign Direct Investment: Utilized: Year to Date (not yet included all finance)' (USD)<br>**✔ CEIC table:** Foreign Direct Investment: Capital Utilized: by Enterprise | M (YTD), A | USD mn | 1983 on (annual); monthly 1990s on | Essential | Long-run FDI chart from 2000 |
| FD03 | FDI by source economy and by industry | FDI utilized by country; FDI utilized services manufacturing | FDI utilised by source (Hong Kong dominates) and by industry ('...: Year to Date: Service' and manufacturing)<br>**✔ CEIC table:** Foreign Direct Investment: Capital Utilized: by Industry | M (YTD), A | USD mn / RMB mn | 2000s on | Recommended | FDI composition charts |
| FD04 | FDI by province | FDI utilized by region | 'Foreign Direct Investment: Utilized: Year to Date: [province]'<br>**✔ CEIC table:** Foreign Direct Investment: Capital Utilized: by Region | M (YTD), A | USD mn | 2000s on (varies) | Optional | Province profiles |
| FD05 | Direct investment on a BoP basis (inward liabilities, net) | BoP direct investment liability net | SAFE BoP direct investment liabilities (see BP03)<br>**✔ CEIC table:** Balance of Payments: BPM6: Quarterly | Q | USD mn | 1998 on | Essential | Net FDI chart (India: net FDI); shows the post-2022 collapse in net inflows that MOFCOM data understate |
| FD06 | Outward direct investment (non-financial ODI, MOFCOM) | outward direct investment non financial | MOFCOM non-financial outward direct investment, YTD<br>*Table to locate in CEIC (keyword only)* | M (YTD) | USD mn | 2000s on | Recommended | China's investment abroad; Belt and Road |
| FD07 | Number of newly established foreign-invested enterprises | newly established foreign invested enterprises number | MOFCOM count of new FIEs<br>*Table to locate in CEIC (keyword only)* | M (YTD) | units | 2000s on | Optional | Business sentiment of foreign firms |

**Things to know:** MOFCOM's 'actually utilised FDI' (gross inflows, now headlined in RMB) and SAFE's balance-of-payments direct investment (net, including reinvested earnings and intra-company debt) tell different stories. Since 2022 the SAFE measure fell much more sharply. Show both.

## 2.11 Employment and Labour Market

Folder: `09_Labour_Market/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| LB01 | Surveyed urban unemployment rate | Surveyed Unemployment Rate Urban | 'Surveyed Unemployment Rate: Urban'<br>**✔ CEIC table:** Surveyed Unemployment | M | % | 2018 on (some 2016-17 back data) | Essential | Jobs chart (India: PLFS unemployment) |
| LB02 | Registered urban unemployment rate (historical) | registered unemployment rate urban | Registered urban unemployment rate (quarterly/annual; discontinued after 2021, check)<br>*Table to locate in CEIC (keyword only)* | Q/A | % | 2000 to about 2021 | Recommended | Pre-2018 history; widely seen as unrepresentative |
| LB03 | Youth unemployment rate (16-24, excluding students) and 25-29 | Surveyed Unemployment Rate Urban Excluding Students Age 16 to 24; age 25 to 29 | 'Surveyed Unemployment Rate: Urban: (Excluding Students) Age 16 to 24' and the 25-29 series; old 16-24 series to Jun 2023<br>**✔ CEIC table:** Surveyed Unemployment | M | % | Old method 2018 to Jun 2023; publication paused Jul-Nov 2023; new method from Dec 2023 | Essential | Youth jobs chart (a defining China issue) |
| LB04 | Unemployment: 31 major cities; local vs migrant household registration; age 25-59 | Unemployment Rate 31-City Survey; Surveyed Unemployment Rate Urban Local Household Registration | 'Unemployment Rate: 31-City Survey', '...: Urban: Local Household Registration', 'Unemployment Rate: Age 25 to 59'<br>**✔ CEIC table:** Surveyed Unemployment | M | % | 31-city Jun 2013 on; hukou split Jan 2021 on | Recommended | Breakdown panel |
| LB05 | New urban jobs created | new urban employment year to date | New urban employment, YTD (MOHRSS)<br>*Table to locate in CEIC (keyword only)* | M (YTD) | 10,000 persons | 2000s on | Recommended | Against the annual target (about 12 million) |
| LB06 | Average weekly working hours | average weekly working hours enterprises | Average weekly hours of enterprise employees (NBS survey)<br>*Table to locate in CEIC (keyword only)* | M | hours | 2018 on (check) | Optional | Labour intensity |
| LB07 | Rural migrant workers: number and average monthly income | migrant workers number; migrant worker monthly income | Rural migrant workers (quarterly/annual)<br>*Table to locate in CEIC (keyword only)* | Q/A | million persons; RMB | 2008 on | Recommended | The migrant workforce story (no India equivalent on the board) |
| LB08 | Average wage: urban non-private and private units | average wage urban non private units | Average annual wage (NBS)<br>*Table to locate in CEIC (keyword only)* | A | RMB per year | 2000 on (private units from 2009) | Recommended | Wage growth vs productivity |
| LB09 | Employment by sector (primary, secondary, tertiary) | employed persons primary secondary tertiary industry | Employed persons by three sectors (annual)<br>*Table to locate in CEIC (keyword only)* | A | million persons | 1952 on | Recommended | Structural transformation chart (compare with India) |
| LB10 | PMI employment sub-indices | PMI employment; PMI non mfg employment | 'PMI: Non Mfg: Employment' and manufacturing employment<br>**✔ CEIC table:** Purchasing Managers' Index: Non Manufacturing (table CN.OP) | M | index | 2005/2007 on | Optional | Timely labour signal |

**Things to know:** The surveyed urban unemployment rate exists only from 2018. Rural unemployment is not measured; migrant workers move between the two. The youth series was redefined in December 2023.

## 2.12 Population and Demographics

Folder: `16_Demographics/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| DM01 | Year-end total population | population year end total | Total population, year end (NBS)<br>*Table to locate in CEIC (keyword only)* | A | million persons | 1949 on | Essential | Population KPI; per-capita denominators |
| DM02 | Births, deaths, birth rate, death rate, natural growth rate | birth rate; death rate; natural growth rate population; number of births | Births and deaths (number and per 1,000)<br>*Table to locate in CEIC (keyword only)* | A | per 1,000; million | 1949 on | Recommended | Shrinking-population chart (population fell from 2022) |
| DM03 | Population by age group: 0-14, 15-64, 65+; dependency ratios | population age 65 and above; old age dependency ratio | Population by broad age group and dependency ratios (sample survey/census)<br>*Table to locate in CEIC (keyword only)* | A | million; % | 1990 on | Recommended | Ageing chart (India vs China demographic dividend) |
| DM04 | Urbanisation rate (usual residence and household registration) | Population Urbanization Rate Usual Residence; urbanization rate household registration | 'Population: Urbanization Rate: Usual Residence' and '...: Household Registration'<br>**✔ CEIC table:** Population: Urbanization Rate | A | % | 1949 on (usual residence); hukou basis selected years | Essential | Urbanisation chart; the hukou gap |
| DM05 | Working-age population (16-59) and labour force | working age population 16 59; labour force | Working-age population and economically active population<br>*Table to locate in CEIC (keyword only)* | A | million | 2011 on (16-59 definition) | Recommended | Labour supply chart |
| DM06 | Census population, by province | Population Census population urban; population by province | 'Population: National Population Census' and provincial population, year end<br>**✔ CEIC table:** Population: National Population Census | Decennial, A | million | 2000, 2010, 2020 censuses; provinces annual | Optional | Province profiles |

**Things to know:** China's population has been falling since 2022. Household registration (hukou) and usual residence give different urbanisation rates; the gap is itself a policy indicator.

## 2.13 Consumption and Retail Sales

Folder: `10_Consumption/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| CN01 | Retail sales of consumer goods: monthly level and official YoY | Retail Sales of Consumer Goods; retail sales YoY | Retail sales of consumer goods, total (single month and YTD) and NBS YoY; also 'Retail Sales of Consumer Goods: Commodity Retail' and catering<br>**✔ CEIC table:** Retail Sales of Consumer Goods: National Statistical Bureau | M | RMB bn; % YoY | 1990s on (January and February released combined in recent years) | Essential | Consumption KPI (no India equivalent on the board) |
| CN02 | Retail sales by product (above designated size): autos, appliances, telecom equipment, gold and jewellery, petroleum, catering | Retail Sales of Consumer Goods Above Designated Size Enterprise automobile; household appliance | 'Retail Sales of Consumer Goods: Above Designated Size Enterprise' by commodity<br>**✔ CEIC table:** Retail Sales of Consumer Goods: Above Designated Size Enterprise: by Commodity | M | RMB bn; % YoY | 2000s on | Recommended | Category heat grid (trade-in subsidy effects since 2024) |
| CN03 | Retail sales, urban vs rural; goods vs catering | Retail Sales of Consumer Goods Year to Date Urban; rural; catering | 'Retail Sales of Consumer Goods: Year to Date: Urban' and rural<br>**✔ CEIC table:** Retail Sales of Consumer Goods: National Statistical Bureau | M (YTD) | RMB bn | 2010 on | Optional | Urban-rural consumption gap |
| CN04 | Online retail sales of physical goods | Online Retail Sales Year to Date Goods | 'Online Retail Sales: Year to Date: Goods' and '...: YoY: Year to Date: Goods'<br>**✔ CEIC table:** Online Retail Sales | M (YTD) | RMB bn; % YoY | 2014-15 on | Recommended | E-commerce share of retail |
| CN05 | Per capita disposable income (nominal and real growth), mean and median, urban and rural | Disposable Income per Capita Year to Date; Disposable Income per Capita YoY Real; median | 'Disposable Income per Capita: Year to Date', '...: Median', '...: YoY: Year to Date(Real)', rural and urban<br>**✔ CEIC table:** Income per Capita | Q (YTD) | RMB; % YoY | 2013 on (integrated survey; separate urban and rural surveys before) | Essential | Household income vs GDP growth |
| CN06 | Per capita consumption expenditure, total and by category | Consumption Expenditure per Capita; YoY Year to Date Real | 'Consumption Expenditure per Capita' and '...: YoY: Year to Date(Real)', by category and urban/rural<br>**✔ CEIC table:** Expenditure per Capita | Q (YTD) | RMB; % YoY | 2013 on | Recommended | Household spending mix |
| CN07 | Passenger car and NEV sales | Automobile Sales New Energy Vehicle; passenger car sales CAAM; CPCA retail | 'Automobile: Sales: New Energy Vehicle' and total vehicle sales (CAAM); CPCA retail sales<br>**✔ CEIC table:** Automobile Sales: New Energy Vehicle | M | units | Total vehicles 2000s on; NEV 2017 on (per CEIC page) | Recommended | Autos panel (India board lists passenger vehicles as a gap); NEV penetration |
| CN08 | Consumer confidence index | consumer confidence index China | NBS consumer confidence index (check whether still updated)<br>*Table to locate in CEIC (keyword only)* | M | index | 1990s on (check end date) | Optional | Sentiment panel |
| CN09 | Household savings: new household deposits | household deposits new increased | New household RMB deposits (see MB08)<br>**✔ CEIC table:** Deposit | M | RMB bn | 2000s on | Optional | Precautionary saving chart |

**Things to know:** Retail sales of consumer goods include sales to institutions and exclude most services, so they are not household consumption. The NBS household survey (income and expenditure per capita) is the better measure of households, but only quarterly and from 2013.

## 2.14 Fixed Asset Investment

Folder: `11_Investment/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| FA01 | Fixed asset investment (excluding rural households), YTD level and official YTD growth | Fixed Asset Investment Year to Date; FAI YoY year to date | National FAI YTD level and NBS 'YoY: Year to Date'<br>**✔ CEIC table:** Fixed Asset Investment | M (YTD) | RMB bn; % YoY | 1990s on; January and February combined | Essential | Investment KPI (India has no monthly equivalent) |
| FA02 | FAI by sector: manufacturing, infrastructure, real estate; primary/secondary/tertiary | FAI YoY Year to Date manufacturing; infrastructure investment; FAI tertiary industry | 'Fixed Asset Investment: Industry: Period on Period Change' series (e.g. 'FAI: YoY: Year to Date: High-tech Industry: Service')<br>**✔ CEIC table:** Fixed Asset Investment: Industry: Period on Period Change | M (YTD) | % YoY | 2004 on (industry detail; check) | Essential | Three-engine chart: manufacturing vs infrastructure vs property |
| FA03 | FAI by ownership: state-owned and holding vs private | Fixed Asset Inv YoY Year to Date State Owned & Holding Enterprise; private investment | 'Fixed Asset Inv: YoY: Year to Date: State Owned & Holding Enterprise' and private FAI<br>**✔ CEIC table:** Fixed Asset Investment: Enterprise and Work Type (and its Period on Period Change table) | M (YTD) | % YoY | 2012 on for private (check) | Essential | State vs private investment chart |
| FA04 | FAI source of funds | FAI Source of Fund YoY Year to Date | 'FAI: Source of Fund: YoY: Year to Date' and components (budget, loans, self-raised)<br>**✔ CEIC table:** Fixed Asset Investment: Source and Use of Fund | M (YTD) | % YoY; RMB bn | 2000s on | Optional | Financing of investment |
| FA05 | FAI by province | Fixed Asset Investment YoY Year to Date province | Provincial FAI YoY YTD<br>**✔ CEIC table:** Fixed Asset Investment | M (YTD) | % YoY | 2000s on | Optional | Province profiles |
| FA06 | High-tech industry investment | FAI high tech industry YoY year to date | High-tech manufacturing and high-tech services FAI YoY<br>**✔ CEIC table:** Fixed Asset Investment: Industry: Period on Period Change | M (YTD) | % YoY | 2016-17 on (check) | Recommended | New-economy investment |

**Things to know:** Use NBS's official year-to-date growth rates. FAI levels were revised heavily, so growth computed from levels is unreliable. NBS publishes FAI only as cumulative year-to-date figures.

## 2.15 Real Estate and Housing

Folder: `12_Real_Estate/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| RE01 | Real estate development investment: total and residential | Real Estate Investment Year to Date; Real Estate Inv YoY Year to Date Residential Building | Real estate investment YTD level and '...: YoY: Year to Date: Residential Building'<br>**✔ CEIC table:** Real Estate Investment: Monthly Summary | M (YTD) | RMB bn; % YoY | 1990s on | Essential | Property investment chart |
| RE02 | Commodity building floor space sold and sales value | Floor Space Sold commodity building year to date; sales of commodity building | 'Commodity Building: Floor Space Sold: Monthly' and sales value, residential and total<br>**✔ CEIC table:** Commodity Building: Floor Space Sold: Monthly | M (YTD) | 10k sq m; RMB bn | 1990s on | Essential | Housing sales chart |
| RE03 | Floor space started, under construction, completed | floor space newly started; floor space completed; floor space under construction | Real estate starts, under construction, completions (YTD)<br>**✔ CEIC table:** Real Estate Investment: Monthly Summary | M (YTD) | 10k sq m | 1990s on | Essential | Construction pipeline chart (starts collapsed after 2021) |
| RE04 | Land purchased and land transaction value (developers) | land area purchased real estate developers | Land area purchased and land transaction value<br>**✔ CEIC table:** Real Estate Investment: Monthly Summary | M (YTD) | 10k sq m; RMB bn | 1990s on (check) | Recommended | Land market chart (links to FS05 land revenue) |
| RE05 | Developers' source of funds (incl. deposits and advance payments, mortgages) | Real Estate Inv Source of Fund Year to Date | 'Real Estate Inv: Source of Fund: Year to Date' and components<br>**✔ CEIC table:** Real Estate Investment: Monthly Summary | M (YTD) | RMB bn | 1990s on | Recommended | Developer liquidity chart |
| RE06 | Floor space of commodity buildings for sale (inventory) | floor space for sale commodity building | Unsold inventory, end-month<br>**✔ CEIC table:** Real Estate Investment: Monthly Summary | M | 10k sq m | 2000s on | Recommended | Inventory overhang chart |
| RE07 | 70-city new home prices: YoY and MoM; averages by city tier; second-hand prices | 70 city property price index new constructed commodity residential; second hand residential price index | '70 Medium & Large-Sized City Property Price Index: PY=100: New Constructed Commodity Residential', '...: Previous Month=100...', '...: Average: by City Tier', second-hand equivalents<br>**✔ CEIC table:** 70 Medium & Large-Sized City Property Price Index: PY=100: New Constructed Commodity Residential | M | Index PY=100 / PM=100 | 2011 on (current method); 2005-2010 older method | Essential | House price chart; tier comparison; count of cities with falling prices |
| RE08 | Mortgage proxies: household medium and long-term loans; personal housing loan rate | personal housing loans outstanding; mortgage rate | See MB06/MB07; weighted average mortgage rate<br>**✔ CEIC table:** Loan | M/Q | RMB bn; % pa | 2000s on | Recommended | Housing finance chart |

**Things to know:** Property is the single biggest swing factor in China's economy since 2021. The 70-city index is a constant-quality index of new homes in 70 cities; it understates falls compared with private surveys, so note that it is the official measure.

## 2.16 Infrastructure and Construction

Folder: `13_Infrastructure/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| IF01 | Infrastructure investment (official YTD YoY) | infrastructure investment YoY year to date excluding utilities | NBS infrastructure FAI YoY (with and without electricity, heat, gas and water)<br>**✔ CEIC table:** Fixed Asset Investment: Industry: Period on Period Change | M (YTD) | % YoY | 2014 on (check) | Essential | Infrastructure chart |
| IF02 | Railway FAI | Railway Fixed Asset Investment Year to Date | 'Railway: Fixed Asset Investment: Year to Date' (China State Railway Group)<br>**✔ CEIC table:** Railway Industry Financial Data | M (YTD) | RMB mn | 2000s on | Recommended | Infrastructure detail |
| IF03 | Highway and waterway FAI (Ministry of Transport) | highway waterway fixed asset investment | Transport FAI by mode<br>*Table to locate in CEIC (keyword only)* | M (YTD) | RMB bn | 2000s on | Optional | Infrastructure detail |
| IF04 | Construction output: total output value of construction industry; new contracts | construction industry total output value; construction contracts newly signed | Construction industry output value (quarterly YTD)<br>*Table to locate in CEIC (keyword only)* | Q (YTD) | RMB bn | 2000s on | Recommended | Construction activity chart |
| IF05 | Cement, crude steel, steel products and excavator sales (activity proxies) | Industrial Production cement; Steel Production crude steel; excavator sales | Physical output (see IP05) and CCMA excavator sales<br>**✔ CEIC table:** Steel Production: Monthly | M | tonnes; units | 2000s on | Recommended | Construction proxies panel |
| IF06 | PMI: construction business activity | PMI construction business activity | Non-manufacturing PMI construction sub-index<br>**✔ CEIC table:** Purchasing Managers' Index: Non Manufacturing (table CN.OP) | M | index | 2012 on (check) | Optional | Timely construction signal |

**Things to know:** Infrastructure investment is not a single official total: NBS publishes growth with and without utilities. Special local government bonds finance much of it (see Fiscal).

## 2.17 Energy and Electricity

Folder: `14_Energy/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| EN01 | Electricity consumption, total and by sector (primary, secondary, tertiary, residential) | Electricity Consumption; Electricity Consumption Secondary Industry; residential | 'Electricity Consumption' and by-industry series (NEA/China Electricity Council)<br>**✔ CEIC table:** Electricity Consumption: by Industry | M (YTD and single month) | kWh bn | YTD Feb 2006 on; single month 2009 on (per CEIC) | Essential | Power demand chart (India board lists peak demand as a gap) |
| EN02 | Power generation by source: thermal, hydro, nuclear, wind, solar | Energy Production Electricity; Electricity Production Thermal; Electricity Production Solar | 'Energy Production' table: electricity total and by source (NBS, above designated size)<br>**✔ CEIC table:** Energy Production | M | kWh bn | 2000s on (wind and solar later) | Essential | Energy transition stacked area |
| EN03 | Installed generating capacity by source | installed capacity solar wind thermal NEA | NEA installed capacity (cumulative), by source<br>*Table to locate in CEIC (keyword only)* | M | GW (10k kW) | 2010s on monthly; annual 2000 on | Recommended | Capacity build-out chart |
| EN04 | Production of coal, crude oil, natural gas; crude processing | Energy Production coal; crude oil output; natural gas output; crude oil processing | 'Energy Production' series for coal, crude, gas, refinery throughput<br>**✔ CEIC table:** Energy Production | M | tonnes; cubic metres | 2000s on | Recommended | Energy supply panel |
| EN05 | Energy imports: crude oil, coal, LNG/natural gas (volume and value) | import crude oil volume; import coal; import natural gas | Customs import quantity and value (see TR05)<br>*Table to locate in CEIC (keyword only)* | M | tonnes; USD mn | 2000s on | Recommended | Import dependence for energy (India: crude oil) |
| EN06 | Total energy consumption and energy intensity (per unit GDP) | total energy consumption standard coal; energy consumption per unit of GDP | Annual energy consumption and change in energy intensity<br>*Table to locate in CEIC (keyword only)* | A | million tce; % change | 2000 on | Recommended | Climate and efficiency targets |
| EN07 | Fuel prices: retail gasoline and diesel guidance prices | gasoline retail price NDRC | NDRC benchmark fuel price changes<br>*Table to locate in CEIC (keyword only)* | Event | RMB/tonne | 2000s on | Optional | Fuel price policy |

**Things to know:** NBS power generation covers plants above designated size and leaves out most distributed (rooftop) solar; NEA/CEC consumption data are national.

## 2.18 Transportation and Logistics

Folder: `15_Transportation/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| TL01 | Freight traffic by mode: railway, highway, waterway, air | Railway Freight Traffic; Highway Freight Traffic; Waterway Freight Traffic | 'Railway: Freight Traffic', 'Highway: Freight Traffic' and waterway; 'Freight Carried' (total)<br>**✔ CEIC table:** Railway Freight Traffic | M | million tonnes | 2000s on (highway method changed around 2013 and 2019; check) | Recommended | Freight chart (India board has no freight series yet) |
| TL02 | Freight turnover (tonne-km) | freight ton kilometres railway | Freight ton-km by mode<br>**✔ CEIC table:** Freight Carried | M | bn tonne-km | 2000s on | Optional | Distance-weighted freight |
| TL03 | Port cargo throughput and container throughput | port cargo throughput; container throughput TEU | Ministry of Transport port statistics<br>*Table to locate in CEIC (keyword only)* | M | million tonnes; 10k TEU | 2000s on | Recommended | Trade logistics chart |
| TL04 | Passenger traffic: railway, civil aviation | railway passenger traffic; civil aviation passenger | Passenger traffic by mode<br>*Table to locate in CEIC (keyword only)* | M | million persons | 2000s on | Recommended | Mobility and tourism (pandemic recovery) |
| TL05 | Express delivery volume | express delivery business volume | State Post Bureau express parcels<br>*Table to locate in CEIC (keyword only)* | M | million parcels | 2010s on | Recommended | E-commerce logistics |
| TL06 | Logistics prosperity index (CFLP) | logistics prosperity index LPI CFLP | China logistics prosperity index<br>*Table to locate in CEIC (keyword only)* | M | index | 2013 on (check) | Optional | Logistics sentiment |

**Things to know:** Highway freight statistics changed method more than once (around 2013 and 2019); read the CEIC remarks before plotting long history.

## 2.19 Technology and Digital Economy

Folder: `19_Technology_Digital/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| TD01 | R&D expenditure: total and % of GDP | R&D expenditure total; R&D intensity GDP | 'Research and Development Expenditure' (national total) and R&D/GDP<br>**✔ CEIC table:** Research and Development Expenditure | A | RMB bn; % of GDP | 1995 on | Recommended | Innovation chart; China vs India R&D intensity |
| TD02 | R&D by performer and high-tech industry | R & D Expenditure High Technology Industry | 'R & D: Expenditure: High Technology Industry', higher education institutions, enterprises<br>**✔ CEIC table:** Research and Development Expenditure | A | RMB mn | 1995 on | Optional | R&D composition |
| TD03 | Output of high-tech products: integrated circuits, industrial robots, NEVs, solar cells, 3D printers, servers | Industrial Production integrated circuit; industrial robot; Industrial Production Year to Date Server | 'Industrial Production' series for each product (see IP05)<br>**✔ CEIC table:** Industrial Production | M | pieces; sets; units | Product-specific start years | Recommended | Tech output panel |
| TD04 | Value added of core industries of the digital economy | Value Added of Core Industries of Digital Economy | 'Value Added of Core Industries of Digital Economy' and components<br>**✔ CEIC table:** Value Added of Core Industries of Digital Economy | A | RMB bn | 2020s on (new statistic) | Recommended | Digital economy share of GDP |
| TD05 | Telecom: 5G base stations, mobile phone users, broadband users, internet users | 5G base stations; mobile phone users; internet users CNNIC | MIIT telecom statistics; CNNIC internet users (semi-annual)<br>*Table to locate in CEIC (keyword only)* | M/Semi-A | 10k units; million | 2000s on (5G from 2019) | Recommended | Connectivity panel |
| TD06 | Patents granted (invention patents) | invention patents granted CNIPA | Invention patents granted (CNIPA)<br>*Table to locate in CEIC (keyword only)* | M/A | units | 2000s on | Optional | Innovation output |
| TD07 | E-commerce transaction value | E-commerce Business Turnover | 'E-commerce: Market Size of Transaction' series (MOFCOM, annual)<br>**✔ CEIC table:** E-commerce: Market Size of Transaction | A | RMB bn | 2010s on | Optional | Digital trade context |
| TD08 | Software and IT services revenue | software and information technology service revenue | MIIT software industry revenue, YTD<br>*Table to locate in CEIC (keyword only)* | M (YTD) | RMB bn | 2010s on | Optional | Services side of tech |

**Things to know:** Several digital-economy statistics are new (from about 2020) and annual. Product output (ICs, robots, NEVs, solar cells) is the most timely monthly technology signal.

## 2.20 International Economic Comparisons

Folder: `18_International_Comparisons/`

| ID | Indicator | CEIC search keyword | Preferred series | Frequency | Unit | Historical coverage | Importance | Dashboard application |
|---|---|---|---|---|---|---|---|---|
| IC01 | Real GDP growth: China, India, US, euro area, Japan, world | real GDP growth IMF WEO; World Trend Plus GDP growth | IMF World Economic Outlook series in CEIC (World Trend Plus or Global Database) for each economy<br>**✔ CEIC table:** CEIC indicator page: China Real GDP Growth | A (Q where available) | % YoY | 1980 on (WEO) | Essential | China vs India growth chart |
| IC02 | Nominal GDP in USD and share of world GDP (market rates and PPP) | GDP current prices USD IMF; share of world GDP PPP | WEO nominal GDP USD and PPP share<br>*Table to locate in CEIC (keyword only)* | A | USD bn; % | 1980 on | Essential | Size of economy chart |
| IC03 | GDP per capita, PPP (constant international dollars) | GDP per Capita PPP 2021 Price | 'GDP per Capita: PPP: 2021 Price' (World Bank WDI) in 'Gross Domestic Product: Purchasing Power Parity'<br>**✔ CEIC table:** Gross Domestic Product: Purchasing Power Parity (World Bank WDI, in CEIC Global Database) | A | Intl $ (2021 prices) | 1990 on | Essential | Living standards: China vs India vs others |
| IC04 | CPI inflation, current account % GDP, general government gross debt % GDP: China, India, US, euro area, Japan | inflation IMF WEO; current account % GDP WEO; general government gross debt % GDP | WEO series for each economy<br>**✔ CEIC table:** CEIC indicator page: China Current Account Balance | A | % | 1980s on | Recommended | Comparison table |
| IC05 | Share of world merchandise exports and of manufacturing value added | share of world merchandise exports WTO; manufacturing value added share world | WTO trade shares; World Bank WDI manufacturing value added (current USD)<br>*Table to locate in CEIC (keyword only)* | A | % | 2000 on | Recommended | China's weight in world trade and industry |
| IC06 | FDI inflows comparison (UNCTAD) | FDI inflows UNCTAD China India | UNCTAD FDI inflows by economy (or WDI net FDI inflows)<br>*Table to locate in CEIC (keyword only)* | A | USD bn | 2000 on | Recommended | Where foreign capital goes |
| IC07 | Policy rates and 10-year yields: China vs US vs India | US 10 year treasury yield; Fed funds rate; India repo | US 10-year Treasury, Fed funds; India repo and 10-year from CEIC India or your existing board<br>*Table to locate in CEIC (keyword only)* | M | % pa | 2000 on | Recommended | Yield gap chart (CGB minus UST drives RMB pressure) |
| IC08 | China-India bilateral trade from both sides | India imports from China; China exports to India | China's customs (TR03, partner India) and India's DGCI&S/Commerce (your existing data)<br>**✔ CEIC table:** USD Trade by Country | M/A | USD mn | 2001 on | Essential | Mirror-statistics chart: the two sides never match exactly |
| IC09 | Population and age structure comparison | UN World Population Prospects population age 65 | UN WPP or World Bank WDI<br>*Table to locate in CEIC (keyword only)* | A | million; % | 1950 on | Recommended | Demographic dividend comparison |

**Things to know:** Use one source and one vintage per comparison (for example IMF WEO October 2026 for every country). For India, the existing board's data can supply the India side.


---

# Part 3. Prioritised download list

The three groups follow your definitions. **A (Essential)** means either the India board has this indicator and the China board needs its counterpart, or no serious China monitor can do without it (property, total social financing, PPI). **B (Recommended)** adds real analytical depth. **C (Advanced)** is for research pages and deeper policy work, and can wait.

## A. Essential datasets (70 indicators)

| ID | Indicator | Category | Folder | Frequency |
|---|---|---|---|---|
| NA01 | Nominal GDP, quarterly (single quarter) | National Accounts and GDP | 01_National_Accounts | Q |
| NA02 | Real GDP growth, year on year | National Accounts and GDP | 01_National_Accounts | Q |
| NA05 | Annual GDP, nominal and real index | National Accounts and GDP | 01_National_Accounts | A |
| NA06 | GDP deflator | National Accounts and GDP | 01_National_Accounts | Q |
| NA08 | GDP by expenditure: final consumption, gross capital formation, net exports (levels) | National Accounts and GDP | 01_National_Accounts | A |
| NA09 | Contribution to GDP growth: consumption, investment, net exports | National Accounts and GDP | 01_National_Accounts | Q (YTD), A |
| GS01 | Value added by sector: primary, secondary, tertiary (nominal levels) | Economic Growth and Sectoral Performance | 01_National_Accounts | Q |
| GS02 | Real growth by sector | Economic Growth and Sectoral Performance | 01_National_Accounts | Q |
| GS05 | Index of Services Production | Economic Growth and Sectoral Performance | 01_National_Accounts | M |
| IP01 | Industrial value added, real growth | Industrial Production and Manufacturing | 02_Industrial_Production | M |
| IP05 | Output of major industrial products: crude steel, cement, electricity, autos, NEVs, ICs, robots, solar cells, mobile phones | Industrial Production and Manufacturing | 02_Industrial_Production | M |
| IP06 | Official NBS Manufacturing PMI and sub-indices | Industrial Production and Manufacturing | 02_Industrial_Production | M |
| IP07 | Official NBS Non-Manufacturing PMI (business activity), with services and construction splits | Industrial Production and Manufacturing | 02_Industrial_Production | M |
| IP09 | Industrial capacity utilisation | Industrial Production and Manufacturing | 02_Industrial_Production | Q |
| PR01 | CPI inflation, headline, national | Inflation and Price Indices | 03_Inflation | M |
| PR03 | Core CPI (excluding food and energy) | Inflation and Price Indices | 03_Inflation | M |
| PR04 | CPI: food; pork; fresh vegetables; energy; services; consumer goods | Inflation and Price Indices | 03_Inflation | M |
| PR07 | PPI, headline (producer prices for industrial products) | Inflation and Price Indices | 03_Inflation | M |
| MB01 | Broad money M2: level and growth | Monetary Policy and Banking | 04_Monetary_Banking | M |
| MB03 | Total social financing (aggregate financing to the real economy): stock and growth | Monetary Policy and Banking | 04_Monetary_Banking | M |
| MB05 | RMB loans: outstanding and growth | Monetary Policy and Banking | 04_Monetary_Banking | M |
| MB06 | New RMB loans by borrower and term: household short and medium-long term; corporate short-term, medium-long term, bill financing | Monetary Policy and Banking | 04_Monetary_Banking | M |
| MB08 | Deposits: outstanding and growth (household, corporate) | Monetary Policy and Banking | 04_Monetary_Banking | M |
| MB10 | Reserve requirement ratio | Monetary Policy and Banking | 04_Monetary_Banking | Event/M |
| FM01 | Policy rate: PBoC 7-day reverse repo | Interest Rates and Financial Markets | 17_Financial_Markets | D (event) |
| FM02 | Loan Prime Rate, 1-year and 5-year | Interest Rates and Financial Markets | 17_Financial_Markets | M (monthly fixing) |
| FM03 | Benchmark 1-year lending and deposit rates (pre-2019 history) | Interest Rates and Financial Markets | 17_Financial_Markets | Event |
| FM05 | Interbank rates: DR007 and SHIBOR (overnight, 3-month) | Interest Rates and Financial Markets | 17_Financial_Markets | D/M |
| FM07 | Government bond yields: 10-year, 1-year, 30-year (ChinaBond) | Interest Rates and Financial Markets | 17_Financial_Markets | D |
| FM08 | Real interest rates | Interest Rates and Financial Markets | 17_Financial_Markets | M |
| FM09 | Exchange rate: CNY per USD (central parity, onshore spot close, monthly average and end-period) | Interest Rates and Financial Markets | 17_Financial_Markets | D/M |
| FS01 | General public budget revenue and expenditure (monthly, year to date) | Fiscal Indicators and Government Finances | 05_Fiscal | M (YTD) |
| FS02 | General public budget: annual budget targets and outturns | Fiscal Indicators and Government Finances | 05_Fiscal | A |
| FS03 | Official deficit target and outturn (% of GDP) | Fiscal Indicators and Government Finances | 05_Fiscal | A |
| FS04 | Tax revenue by type: domestic VAT, consumption tax, corporate income tax, individual income tax, import VAT and consumption tax, export rebates, securities stamp duty | Fiscal Indicators and Government Finances | 05_Fiscal | M (YTD) |
| FS05 | Government fund budget: revenue (incl. land-use rights sales) and expenditure | Fiscal Indicators and Government Finances | 05_Fiscal | M (YTD) |
| FS06 | Local government bonds: issuance (general, special, refinancing) and outstanding debt | Fiscal Indicators and Government Finances | 05_Fiscal | M |
| TR01 | Merchandise exports, imports and balance (USD) | International Trade and Exports/Imports | 06_Trade | M |
| TR03 | Trade by partner: US, EU, ASEAN, Japan, Korea, India, Russia, Africa, Latin America | International Trade and Exports/Imports | 06_Trade | M (also YTD) |
| TR04 | Trade by product: HS 2-digit chapters | International Trade and Exports/Imports | 06_Trade | M (YTD) |
| BP01 | Current account balance and components (goods, services, primary income, secondary income) | Balance of Payments and Foreign Exchange Reserves | 07_Balance_of_Payments | Q |
| BP02 | Current account as % of GDP | Balance of Payments and Foreign Exchange Reserves | 07_Balance_of_Payments | Q, A |
| BP03 | Financial account: direct investment, portfolio investment, other investment (assets and liabilities) | Balance of Payments and Foreign Exchange Reserves | 07_Balance_of_Payments | Q |
| BP05 | Monthly goods and services trade on a BoP basis (SAFE) | Balance of Payments and Foreign Exchange Reserves | 07_Balance_of_Payments | M |
| BP06 | Foreign exchange reserves | Balance of Payments and Foreign Exchange Reserves | 07_Balance_of_Payments | M |
| BP08 | Gross external debt | Balance of Payments and Foreign Exchange Reserves | 07_Balance_of_Payments | Q |
| BP09 | International investment position (net, assets, liabilities) | Balance of Payments and Foreign Exchange Reserves | 07_Balance_of_Payments | Q |
| FD01 | Inward FDI actually utilised (MOFCOM), RMB, year to date | Foreign Direct Investment (FDI) | 08_FDI | M (YTD) |
| FD02 | Inward FDI utilised, USD (long history) | Foreign Direct Investment (FDI) | 08_FDI | M (YTD), A |
| FD05 | Direct investment on a BoP basis (inward liabilities, net) | Foreign Direct Investment (FDI) | 08_FDI | Q |
| LB01 | Surveyed urban unemployment rate | Employment and Labour Market | 09_Labour_Market | M |
| LB03 | Youth unemployment rate (16-24, excluding students) and 25-29 | Employment and Labour Market | 09_Labour_Market | M |
| DM01 | Year-end total population | Population and Demographics | 16_Demographics | A |
| DM04 | Urbanisation rate (usual residence and household registration) | Population and Demographics | 16_Demographics | A |
| CN01 | Retail sales of consumer goods: monthly level and official YoY | Consumption and Retail Sales | 10_Consumption | M |
| CN05 | Per capita disposable income (nominal and real growth), mean and median, urban and rural | Consumption and Retail Sales | 10_Consumption | Q (YTD) |
| FA01 | Fixed asset investment (excluding rural households), YTD level and official YTD growth | Fixed Asset Investment | 11_Investment | M (YTD) |
| FA02 | FAI by sector: manufacturing, infrastructure, real estate; primary/secondary/tertiary | Fixed Asset Investment | 11_Investment | M (YTD) |
| FA03 | FAI by ownership: state-owned and holding vs private | Fixed Asset Investment | 11_Investment | M (YTD) |
| RE01 | Real estate development investment: total and residential | Real Estate and Housing | 12_Real_Estate | M (YTD) |
| RE02 | Commodity building floor space sold and sales value | Real Estate and Housing | 12_Real_Estate | M (YTD) |
| RE03 | Floor space started, under construction, completed | Real Estate and Housing | 12_Real_Estate | M (YTD) |
| RE07 | 70-city new home prices: YoY and MoM; averages by city tier; second-hand prices | Real Estate and Housing | 12_Real_Estate | M |
| IF01 | Infrastructure investment (official YTD YoY) | Infrastructure and Construction | 13_Infrastructure | M (YTD) |
| EN01 | Electricity consumption, total and by sector (primary, secondary, tertiary, residential) | Energy and Electricity | 14_Energy | M (YTD and single month) |
| EN02 | Power generation by source: thermal, hydro, nuclear, wind, solar | Energy and Electricity | 14_Energy | M |
| IC01 | Real GDP growth: China, India, US, euro area, Japan, world | International Economic Comparisons | 18_International_Comparisons | A (Q where available) |
| IC02 | Nominal GDP in USD and share of world GDP (market rates and PPP) | International Economic Comparisons | 18_International_Comparisons | A |
| IC03 | GDP per capita, PPP (constant international dollars) | International Economic Comparisons | 18_International_Comparisons | A |
| IC08 | China-India bilateral trade from both sides | International Economic Comparisons | 18_International_Comparisons | M/A |

## B. Recommended datasets (72 indicators)

| ID | Indicator | Category | Folder | Frequency |
|---|---|---|---|---|
| NA03 | Real GDP growth, quarter on quarter, seasonally adjusted | National Accounts and GDP | 01_National_Accounts | Q |
| NA04 | Real GDP growth, year to date | National Accounts and GDP | 01_National_Accounts | Q |
| NA07 | GDP per capita | National Accounts and GDP | 01_National_Accounts | A |
| GS03 | Real growth by detailed industry (manufacturing, construction, wholesale and retail, finance, real estate, IT) | Economic Growth and Sectoral Performance | 01_National_Accounts | Q |
| GS04 | Contribution to growth by sector | Economic Growth and Sectoral Performance | 01_National_Accounts | Q (YTD), A |
| GS06 | Provincial GDP (31 provinces) | Economic Growth and Sectoral Performance | 01_National_Accounts | Q (YTD), A |
| IP02 | Industrial value added, month on month, seasonally adjusted | Industrial Production and Manufacturing | 02_Industrial_Production | M |
| IP03 | VAI by sector: mining, manufacturing, utilities; and by industry (autos, electronics, steel and so on) | Industrial Production and Manufacturing | 02_Industrial_Production | M |
| IP04 | VAI: high-technology manufacturing and equipment manufacturing | Industrial Production and Manufacturing | 02_Industrial_Production | M |
| IP08 | Private-sector PMI: RatingDog China General Manufacturing and Services PMI (formerly Caixin), S&P Global | Industrial Production and Manufacturing | 02_Industrial_Production | M |
| IP10 | Industrial enterprise profits | Industrial Production and Manufacturing | 02_Industrial_Production | M (YTD) |
| PR02 | CPI, month on month | Inflation and Price Indices | 03_Inflation | M |
| PR05 | CPI urban and CPI rural | Inflation and Price Indices | 03_Inflation | M |
| PR08 | PPI by stage: producer goods (mining, raw materials, processing) and consumer goods (food, clothing, durables) | Inflation and Price Indices | 03_Inflation | M |
| PR10 | Households' price expectations (PBoC Urban Depositor Survey) | Inflation and Price Indices | 03_Inflation | Q |
| PR11 | Commodity prices relevant to China: Brent or Dubai crude, iron ore, thermal coal | Inflation and Price Indices | 03_Inflation | M |
| MB02 | Narrow money M1 and M0 | Monetary Policy and Banking | 04_Monetary_Banking | M |
| MB04 | TSF monthly flow and its components (RMB loans, government bonds, corporate bonds, shadow credit) | Monetary Policy and Banking | 04_Monetary_Banking | M |
| MB07 | Loans by industry/use (PBoC quarterly credit direction report) | Monetary Policy and Banking | 04_Monetary_Banking | Q |
| MB09 | Loan-to-deposit ratio | Monetary Policy and Banking | 04_Monetary_Banking | M |
| MB11 | Commercial bank NPL ratio, capital adequacy, provision coverage | Monetary Policy and Banking | 04_Monetary_Banking | Q |
| FM04 | Interest rate corridor: standing lending facility (SLF) rates, excess reserves rate; MLF rate | Interest Rates and Financial Markets | 17_Financial_Markets | Event |
| FM06 | Weighted average lending rate (actual rate paid) | Interest Rates and Financial Markets | 17_Financial_Markets | Q |
| FM11 | RMB trade-weighted indices: CFETS basket and BIS basket | Interest Rates and Financial Markets | 17_Financial_Markets | M (weekly) |
| FM12 | Equity market: Shanghai Composite and CSI 300; market capitalisation | Interest Rates and Financial Markets | 17_Financial_Markets | M |
| FS07 | Central government debt outstanding | Fiscal Indicators and Government Finances | 05_Fiscal | A/M |
| TR02 | Merchandise trade in RMB | International Trade and Exports/Imports | 06_Trade | M |
| TR05 | Key products: integrated circuits, mobile phones, autos/EVs, steel products, rare earths; crude oil, iron ore, soybeans, coal imports (value and volume) | International Trade and Exports/Imports | 06_Trade | M |
| TR06 | Trade by method (processing vs general trade) and by enterprise type (state, private, foreign-invested) | International Trade and Exports/Imports | 06_Trade | M (YTD) |
| TR07 | Trade by province | International Trade and Exports/Imports | 06_Trade | M |
| BP04 | Errors and omissions | Balance of Payments and Foreign Exchange Reserves | 07_Balance_of_Payments | Q |
| BP07 | Gold reserves | Balance of Payments and Foreign Exchange Reserves | 07_Balance_of_Payments | M |
| FD03 | FDI by source economy and by industry | Foreign Direct Investment (FDI) | 08_FDI | M (YTD), A |
| FD06 | Outward direct investment (non-financial ODI, MOFCOM) | Foreign Direct Investment (FDI) | 08_FDI | M (YTD) |
| LB02 | Registered urban unemployment rate (historical) | Employment and Labour Market | 09_Labour_Market | Q/A |
| LB04 | Unemployment: 31 major cities; local vs migrant household registration; age 25-59 | Employment and Labour Market | 09_Labour_Market | M |
| LB05 | New urban jobs created | Employment and Labour Market | 09_Labour_Market | M (YTD) |
| LB07 | Rural migrant workers: number and average monthly income | Employment and Labour Market | 09_Labour_Market | Q/A |
| LB08 | Average wage: urban non-private and private units | Employment and Labour Market | 09_Labour_Market | A |
| LB09 | Employment by sector (primary, secondary, tertiary) | Employment and Labour Market | 09_Labour_Market | A |
| DM02 | Births, deaths, birth rate, death rate, natural growth rate | Population and Demographics | 16_Demographics | A |
| DM03 | Population by age group: 0-14, 15-64, 65+; dependency ratios | Population and Demographics | 16_Demographics | A |
| DM05 | Working-age population (16-59) and labour force | Population and Demographics | 16_Demographics | A |
| CN02 | Retail sales by product (above designated size): autos, appliances, telecom equipment, gold and jewellery, petroleum, catering | Consumption and Retail Sales | 10_Consumption | M |
| CN04 | Online retail sales of physical goods | Consumption and Retail Sales | 10_Consumption | M (YTD) |
| CN06 | Per capita consumption expenditure, total and by category | Consumption and Retail Sales | 10_Consumption | Q (YTD) |
| CN07 | Passenger car and NEV sales | Consumption and Retail Sales | 10_Consumption | M |
| FA06 | High-tech industry investment | Fixed Asset Investment | 11_Investment | M (YTD) |
| RE04 | Land purchased and land transaction value (developers) | Real Estate and Housing | 12_Real_Estate | M (YTD) |
| RE05 | Developers' source of funds (incl. deposits and advance payments, mortgages) | Real Estate and Housing | 12_Real_Estate | M (YTD) |
| RE06 | Floor space of commodity buildings for sale (inventory) | Real Estate and Housing | 12_Real_Estate | M |
| RE08 | Mortgage proxies: household medium and long-term loans; personal housing loan rate | Real Estate and Housing | 12_Real_Estate | M/Q |
| IF02 | Railway FAI | Infrastructure and Construction | 13_Infrastructure | M (YTD) |
| IF04 | Construction output: total output value of construction industry; new contracts | Infrastructure and Construction | 13_Infrastructure | Q (YTD) |
| IF05 | Cement, crude steel, steel products and excavator sales (activity proxies) | Infrastructure and Construction | 13_Infrastructure | M |
| EN03 | Installed generating capacity by source | Energy and Electricity | 14_Energy | M |
| EN04 | Production of coal, crude oil, natural gas; crude processing | Energy and Electricity | 14_Energy | M |
| EN05 | Energy imports: crude oil, coal, LNG/natural gas (volume and value) | Energy and Electricity | 14_Energy | M |
| EN06 | Total energy consumption and energy intensity (per unit GDP) | Energy and Electricity | 14_Energy | A |
| TL01 | Freight traffic by mode: railway, highway, waterway, air | Transportation and Logistics | 15_Transportation | M |
| TL03 | Port cargo throughput and container throughput | Transportation and Logistics | 15_Transportation | M |
| TL04 | Passenger traffic: railway, civil aviation | Transportation and Logistics | 15_Transportation | M |
| TL05 | Express delivery volume | Transportation and Logistics | 15_Transportation | M |
| TD01 | R&D expenditure: total and % of GDP | Technology and Digital Economy | 19_Technology_Digital | A |
| TD03 | Output of high-tech products: integrated circuits, industrial robots, NEVs, solar cells, 3D printers, servers | Technology and Digital Economy | 19_Technology_Digital | M |
| TD04 | Value added of core industries of the digital economy | Technology and Digital Economy | 19_Technology_Digital | A |
| TD05 | Telecom: 5G base stations, mobile phone users, broadband users, internet users | Technology and Digital Economy | 19_Technology_Digital | M/Semi-A |
| IC04 | CPI inflation, current account % GDP, general government gross debt % GDP: China, India, US, euro area, Japan | International Economic Comparisons | 18_International_Comparisons | A |
| IC05 | Share of world merchandise exports and of manufacturing value added | International Economic Comparisons | 18_International_Comparisons | A |
| IC06 | FDI inflows comparison (UNCTAD) | International Economic Comparisons | 18_International_Comparisons | A |
| IC07 | Policy rates and 10-year yields: China vs US vs India | International Economic Comparisons | 18_International_Comparisons | M |
| IC09 | Population and age structure comparison | International Economic Comparisons | 18_International_Comparisons | A |

## C. Advanced datasets (32 indicators)

| ID | Indicator | Category | Folder | Frequency |
|---|---|---|---|---|
| NA10 | Household consumption share and gross saving rate | National Accounts and GDP | 01_National_Accounts | A |
| IP11 | Industrial sales: export delivery value | Industrial Production and Manufacturing | 02_Industrial_Production | M |
| PR06 | CPI by province | Inflation and Price Indices | 03_Inflation | M |
| PR09 | Purchasing price index of industrial producers (PPIRM) | Inflation and Price Indices | 03_Inflation | M |
| MB12 | PBoC balance sheet: total assets, foreign exchange (funds outstanding for forex), claims on banks | Monetary Policy and Banking | 04_Monetary_Banking | M |
| MB13 | Payments: non-bank online payments and interbank payment system values | Monetary Policy and Banking | 04_Monetary_Banking | Q |
| FM10 | Offshore CNH and 1-year forward | Interest Rates and Financial Markets | 17_Financial_Markets | D/M |
| FM13 | Bond market: foreign holdings of Chinese bonds (CCDC/Bond Connect) | Interest Rates and Financial Markets | 17_Financial_Markets | M |
| FS08 | Ultra-long special treasury bonds and other special issuance | Fiscal Indicators and Government Finances | 05_Fiscal | Event/A |
| FS09 | Social insurance fund revenue and expenditure | Fiscal Indicators and Government Finances | 05_Fiscal | A |
| TR08 | Export and import price and volume indices | International Trade and Exports/Imports | 06_Trade | M |
| TR09 | Detailed HS 8-digit by country (for an 'import dependence' page) | International Trade and Exports/Imports | 06_Trade | A/M |
| BP10 | Bank FX settlement and sales for clients | Balance of Payments and Foreign Exchange Reserves | 07_Balance_of_Payments | M |
| FD04 | FDI by province | Foreign Direct Investment (FDI) | 08_FDI | M (YTD), A |
| FD07 | Number of newly established foreign-invested enterprises | Foreign Direct Investment (FDI) | 08_FDI | M (YTD) |
| LB06 | Average weekly working hours | Employment and Labour Market | 09_Labour_Market | M |
| LB10 | PMI employment sub-indices | Employment and Labour Market | 09_Labour_Market | M |
| DM06 | Census population, by province | Population and Demographics | 16_Demographics | Decennial, A |
| CN03 | Retail sales, urban vs rural; goods vs catering | Consumption and Retail Sales | 10_Consumption | M (YTD) |
| CN08 | Consumer confidence index | Consumption and Retail Sales | 10_Consumption | M |
| CN09 | Household savings: new household deposits | Consumption and Retail Sales | 10_Consumption | M |
| FA04 | FAI source of funds | Fixed Asset Investment | 11_Investment | M (YTD) |
| FA05 | FAI by province | Fixed Asset Investment | 11_Investment | M (YTD) |
| IF03 | Highway and waterway FAI (Ministry of Transport) | Infrastructure and Construction | 13_Infrastructure | M (YTD) |
| IF06 | PMI: construction business activity | Infrastructure and Construction | 13_Infrastructure | M |
| EN07 | Fuel prices: retail gasoline and diesel guidance prices | Energy and Electricity | 14_Energy | Event |
| TL02 | Freight turnover (tonne-km) | Transportation and Logistics | 15_Transportation | M |
| TL06 | Logistics prosperity index (CFLP) | Transportation and Logistics | 15_Transportation | M |
| TD02 | R&D by performer and high-tech industry | Technology and Digital Economy | 19_Technology_Digital | A |
| TD06 | Patents granted (invention patents) | Technology and Digital Economy | 19_Technology_Digital | M/A |
| TD07 | E-commerce transaction value | Technology and Digital Economy | 19_Technology_Digital | A |
| TD08 | Software and IT services revenue | Technology and Digital Economy | 19_Technology_Digital | M (YTD) |


**Suggested order of work:** download all of Group A first, folder by folder, run the validation in Part 7 on it, and only then move to B and C. Group A alone is enough to build every page the India board has.

---

# Part 4. CEIC download specifications

## 4.1 General rules (apply to every series)

| Question | Rule | Why |
|---|---|---|
| **Frequency** | Download each series at its native frequency up to monthly. Market data (rates, yields, exchange rates, stock index): monthly average **and** month-end, plus daily only where noted. National accounts: quarterly. Structural data (population, R&D, wages): annual. | The board is monthly at its finest. Daily data inflates files and gains nothing on a policy board. |
| **Seasonally adjusted or not** | Always download the **unadjusted (NSA)** original. Add a seasonally adjusted series **only where the Chinese authority publishes one** (GDP QoQ SA, VAI MoM SA; PMIs are already adjusted). Do not use CEIC-computed "sa" series on the public board, and do not run your own seasonal adjustment. | Chinese New Year moves between January and February every year and several series combine those months, which defeats standard X-13 adjustment. The official convention for China is year-on-year growth, which avoids the problem. |
| **Nominal or real** | China publishes real figures almost only as **growth rates or indices** (GDP index, real VAI growth, real income growth). Download nominal levels **and** the official real growth. Never deflate a Chinese nominal series yourself for the public board. | There is no official deflator for most series; a home-made one would be a fabricated official statistic. |
| **Growth rates alongside levels** | **Yes, for every NBS and PBoC series.** For NBS enterprise-survey data (industrial VAI, FAI, retail sales, industrial profits, real estate) **the official growth rate takes precedence** over growth computed from levels. For customs trade, exchange rates and market data, compute growth from levels. | NBS computes growth on a "comparable basis": it restates last year's base when the sample of reporting firms changes. Growth computed from published levels can differ by several points (FAI levels were revised down sharply around 2018 to 2019 while official growth stayed positive). |
| **Index and growth separately** | For CPI and PPI, the "same month previous year = 100" index **is** the official year-on-year rate (index minus 100). Download the PY=100 table and, separately, the previous month = 100 table. Do not try to chain a fixed-base index unless a series explicitly says NBS published it. | NBS publishes CPI as change indices. A chained index is a derived number, and small rounding errors accumulate over 25 years. |
| **RMB and USD** | Trade: both, in **separate files**. FDI: RMB (MOFCOM's current headline) and USD (long history), shown as two lines, never spliced. Balance of payments, reserves, external debt: USD as published by SAFE. Fiscal, monetary, GDP: RMB. Convert only on the board, using the **monthly average** CNY/USD for flows and the **end-period** rate for stocks. | Mixing currencies inside one series is the most common silent error in China datasets. |
| **Original and revised** | Download the **latest revised** values (CEIC's default) and record the download date. Keep every download file (do not overwrite). If your subscription offers vintages, take first releases only for GDP and VAI, and only if we want to score forecasts against first releases. | NBS revises GDP after each economic census (most recently after the 2023 census). We need to know which vintage a chart used. |
| **Year to date (YTD)** | Many Chinese series are published **only as cumulative year-to-date totals** (FAI, fiscal, profits, real estate, some trade detail). Download the YTD series as published and keep it in its own column. We derive single months on the board: month value = YTD this month minus YTD last month; January stays as published (or missing). | Storing derived months as if they were published would break the "no fabricated observations" rule. |
| **January and February** | NBS (industry, FAI, retail, profits, property) and, in recent years, Customs release **January and February combined**. Store the combined figure dated end-February with a flag `jan_feb_combined`; leave January empty. **Never split it.** | Splitting 50:50 or by last year's pattern invents data. |
| **Units and multipliers** | Record the unit exactly as CEIC states it, including the multiplier (RMB mn, RMB bn, RMB 100 mn, 10,000 persons, 10,000 sq m, kWh bn). Convert once, in the build, never by hand in Excel. | Chinese sources use 万 (10,000) and 亿 (100 million). A wrong multiplier gives figures off by 10x or 100x that still look plausible. |

## 4.2 Methodology breaks to record (and not paper over)

| Date | What changed | Affects | Source of this fact | How the board should handle it |
|---|---|---|---|---|
| Jan 2026 | CPI and PPI moved to a 2025 base period (five-yearly rotation). NBS estimated the effect on year-on-year CPI at about 0.06 points | PR01 to PR09 | NBS release, Feb 2026 ([link](https://www.stats.gov.cn/sj/sjjd/202602/t20260211_1962589.html)) | Note on chart; YoY series continue |
| Jan 2025 | M1 widened to include personal demand deposits and non-bank payment institutions' client funds; 2024 restated | MB02 | PBoC Announcement No. 17 [2024] ([link](https://camlmac.pbc.gov.cn/en/3688253/3689009/4180845/2025112115005188775/index.html)) | Two series; vertical line at Jan 2024/2025 |
| Aug 2025 | Caixin PMI renamed RatingDog China PMI (still compiled by S&P Global) | IP08 | S&P Global releases; [Wikipedia summary](https://en.wikipedia.org/wiki/RatingDog) | One series, renamed label |
| Jul to Nov 2023 | Youth unemployment publication paused; from Dec 2023 a new series excluding students | LB03 | Widely reported NBS announcement (Jan 2024) | Two separate lines with a gap |
| Jun 2024 | 7-day reverse repo declared the main policy rate | FM01 | PBoC governor's speech (Lujiazui Forum) | Annotation |
| Aug 2019 | LPR reformed (quoted as a spread over MLF); old LPR discontinued | FM02 | PBoC | Never splice |
| 2018 to 2019 | Total social financing widened (ABS, loan write-offs, local special bonds, then all government bonds) | MB03, MB04 | PBoC releases | Use PBoC's published stock growth |
| around 2018 to 2019 | FAI levels revised down after data-quality checks; official growth kept on a comparable basis | FA01 to FA06, IF01 | Widely documented; visible in the data | Plot official growth only |
| 2018 | Surveyed urban unemployment becomes the headline; registered rate earlier | LB01, LB02 | NBS | Two lines |
| May 2016 | Business tax replaced by VAT in all sectors | FS04 | MOF | Break marker on VAT |
| 2013 | Integrated urban-rural household survey replaces separate surveys | CN05, CN06 | NBS | Start income series in 2013 |
| Jan 2011 | 70-city price index method changed; "above designated size" industry threshold raised to RMB 20 mn revenue; FAI project threshold raised to RMB 5 mn | RE07, IP01, IP10, FA01 | NBS (confirm in CEIC series remarks) | Break markers |
| Each economic census (2004, 2008, 2013, 2018, 2023) | GDP levels revised | NA01, NA05, GS01 | NBS | Use latest vintage; note the revision |
| 2023 | CBIRC replaced by the National Financial Regulatory Administration | MB11 | State Council | Check which NPL series is active |

Items without a link above are standard knowledge of Chinese statistics, but I have not pulled the primary document in this session; the series remarks in CEIC usually state them, and you should copy those remarks into the register when you download.

## 4.3 What to download for each indicator

Group letter in brackets after the ID. 'Official YoY' means the growth rate as published by the Chinese authority, downloaded as its own series.

**1. National Accounts and GDP**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| NA01 (A) | Nominal GDP, quarterly (single quarter) | Q | Level, NSA. Also download NBS's published nominal YoY if offered; otherwise compute YoY from levels |
| NA02 (A) | Real GDP growth, year on year | Q | This index IS the official original observation of real growth. Do not rebuild it from levels |
| NA03 (B) | Real GDP growth, quarter on quarter, seasonally adjusted | Q | NBS's own SA figure; do not seasonally adjust yourself |
| NA04 (B) | Real GDP growth, year to date | Q | Download as published |
| NA05 (A) | Annual GDP, nominal and real index | A | Take the latest census-revised vintage only; record the vintage date |
| NA06 (A) | GDP deflator | Q | Do not download; compute. Flag quarters where NBS revised one side only |
| NA07 (B) | GDP per capita | A | Level; convert to USD with annual average CNY per USD (FM09) |
| NA08 (A) | GDP by expenditure: final consumption, gross capital formation, net exports (levels) | A | Annual only for levels (China publishes no quarterly expenditure levels) |
| NA09 (A) | Contribution to GDP growth: consumption, investment, net exports | Q (YTD), A | Download both 'Contribution' (pp) and 'Share' (%) and label them clearly; they are different measures |
| NA10 (C) | Household consumption share and gross saving rate | A | Derive share; flow-of-funds saving is published with about a 2-year lag |

**2. Economic Growth and Sectoral Performance**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| GS01 (A) | Value added by sector: primary, secondary, tertiary (nominal levels) | Q | Single-quarter levels, NSA |
| GS02 (A) | Real growth by sector | Q | Official index; do not rebuild |
| GS03 (B) | Real growth by detailed industry (manufacturing, construction, wholesale and retail, finance, real estate, IT) | Q | Note the 2015 start for manufacturing and IT; never back-fill |
| GS04 (B) | Contribution to growth by sector | Q (YTD), A | As published |
| GS05 (A) | Index of Services Production | M | Official YoY; Jan-Feb combined |
| GS06 (B) | Provincial GDP (31 provinces) | Q (YTD), A | Download nominal level and real YoY. Province totals do not add to national GDP: never force them to |

**3. Industrial Production and Manufacturing**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| IP01 (A) | Industrial value added, real growth | M | Official real YoY is the original observation: NBS publishes no monthly VAI level. Never derive it |
| IP02 (B) | Industrial value added, month on month, seasonally adjusted | M | NBS's own SA series |
| IP03 (B) | VAI by sector: mining, manufacturing, utilities; and by industry (autos, electronics, steel and so on) | M | Expect breaks when the industry classification changed |
| IP04 (B) | VAI: high-technology manufacturing and equipment manufacturing | M | As published |
| IP05 (A) | Output of major industrial products: crude steel, cement, electricity, autos, NEVs, ICs, robots, solar cells, mobile phones | M | Single-month and YTD levels plus official YoY. Physical units: keep unit and multiplier per series |
| IP06 (A) | Official NBS Manufacturing PMI and sub-indices | M | As published, SA by NBS |
| IP07 (A) | Official NBS Non-Manufacturing PMI (business activity), with services and construction splits | M | As published |
| IP08 (B) | Private-sector PMI: RatingDog China General Manufacturing and Services PMI (formerly Caixin), S&P Global | M | Check that your CEIC subscription carries S&P Global PMI data; if not, mark as not available rather than substitute |
| IP09 (A) | Industrial capacity utilisation | Q | Prefer the single-quarter series if current; else YTD and say so on the chart |
| IP10 (B) | Industrial enterprise profits | M (YTD) | YTD level and NBS's comparable-basis YoY. Never compute YoY from levels (sample changes every year) |
| IP11 (C) | Industrial sales: export delivery value | M | Official YoY |

**4. Inflation and Price Indices**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| PR01 (A) | CPI inflation, headline, national | M | The PY=100 index is NBS's original observation of YoY. Also download the PM=100 (month on month) table |
| PR02 (B) | CPI, month on month | M | As published |
| PR03 (A) | Core CPI (excluding food and energy) | M | Use NBS's published core; do not recompute |
| PR04 (A) | CPI: food; pork; fresh vegetables; energy; services; consumer goods | M | Download the PY=100 indices; contributions need NBS weights, which NBS does not publish in full, so show components side by side rather than compute contributions |
| PR05 (B) | CPI urban and CPI rural | M | As published |
| PR06 (C) | CPI by province | M | As published |
| PR07 (A) | PPI, headline (producer prices for industrial products) | M | The PY=100 index is the original observation |
| PR08 (B) | PPI by stage: producer goods (mining, raw materials, processing) and consumer goods (food, clothing, durables) | M | As published |
| PR09 (C) | Purchasing price index of industrial producers (PPIRM) | M | As published |
| PR10 (B) | Households' price expectations (PBoC Urban Depositor Survey) | Q | Label as a diffusion index; never plot it on the same axis as CPI % |
| PR11 (B) | Commodity prices relevant to China: Brent or Dubai crude, iron ore, thermal coal | M | Download USD price; convert to RMB with monthly average rate. Customs unit value is derived |

**5. Monetary Policy and Banking**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| MB01 (A) | Broad money M2: level and growth | M | Download level AND PBoC YoY. PBoC's YoY is on a comparable basis and will not always equal growth from levels (definition changes) |
| MB02 (B) | Narrow money M1 and M0 | M | Mark the January 2025 break: PBoC widened M1 (adds personal demand deposits and payment institutions' client funds) and restated 2024 only |
| MB03 (A) | Total social financing (aggregate financing to the real economy): stock and growth | M | Use PBoC's published stock YoY. Definition widened several times in 2018-19 (ABS, write-offs, local government special bonds, then all government bonds) |
| MB04 (B) | TSF monthly flow and its components (RMB loans, government bonds, corporate bonds, shadow credit) | M | Monthly flows, NSA, with strong seasonality (January peaks). Compare like months, never month to month |
| MB05 (A) | RMB loans: outstanding and growth | M | Level plus PBoC YoY |
| MB06 (A) | New RMB loans by borrower and term: household short and medium-long term; corporate short-term, medium-long term, bill financing | M | Monthly flows and YTD. Keep flows and stocks in separate files |
| MB07 (B) | Loans by industry/use (PBoC quarterly credit direction report) | Q | Manual selection in CEIC; coverage differs by item |
| MB08 (A) | Deposits: outstanding and growth (household, corporate) | M | Level plus PBoC YoY |
| MB09 (B) | Loan-to-deposit ratio | M | Compute; China removed the 75% legal cap in 2015, note it on the chart |
| MB10 (A) | Reserve requirement ratio | Event/M | Event-dated changes: store effective date and convert to month-end step series |
| MB11 (B) | Commercial bank NPL ratio, capital adequacy, provision coverage | Q | Manual selection: pick the series still active after the CBIRC to NFRA change (2023) |
| MB12 (C) | PBoC balance sheet: total assets, foreign exchange (funds outstanding for forex), claims on banks | M | Level, NSA |
| MB13 (C) | Payments: non-bank online payments and interbank payment system values | Q | Quarterly only; label clearly |

**6. Interest Rates and Financial Markets**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| FM01 (A) | Policy rate: PBoC 7-day reverse repo | D (event) | Store operation dates; build month-end step series |
| FM02 (A) | Loan Prime Rate, 1-year and 5-year | M (monthly fixing) | Do not splice the pre-2019 LPR onto the new one |
| FM03 (A) | Benchmark 1-year lending and deposit rates (pre-2019 history) | Event | Show as a separate line, labelled 'benchmark (discontinued)' |
| FM04 (B) | Interest rate corridor: standing lending facility (SLF) rates, excess reserves rate; MLF rate | Event | Event-dated |
| FM05 (A) | Interbank rates: DR007 and SHIBOR (overnight, 3-month) | D/M | Monthly average from CEIC; daily only if you need event studies |
| FM06 (B) | Weighted average lending rate (actual rate paid) | Q | As published |
| FM07 (A) | Government bond yields: 10-year, 1-year, 30-year (ChinaBond) | D | Download month-end and monthly average; label which |
| FM08 (A) | Real interest rates | M | Compute; never download |
| FM09 (A) | Exchange rate: CNY per USD (central parity, onshore spot close, monthly average and end-period) | D/M | Download both monthly average (for flows) and end-period (for stocks). Note the 2005 and 2015 regime changes |
| FM10 (C) | Offshore CNH and 1-year forward | D/M | Month-end |
| FM11 (B) | RMB trade-weighted indices: CFETS basket and BIS basket | M (weekly) | As published |
| FM12 (B) | Equity market: Shanghai Composite and CSI 300; market capitalisation | M | Month-end close |
| FM13 (C) | Bond market: foreign holdings of Chinese bonds (CCDC/Bond Connect) | M | Level; monthly change as flow |

**7. Fiscal Indicators and Government Finances**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| FS01 (A) | General public budget revenue and expenditure (monthly, year to date) | M (YTD) | YTD levels. Derive single months by differencing (except January and Jan-Feb). MOF publishes no single-month February for some years |
| FS02 (A) | General public budget: annual budget targets and outturns | A | Store budget figure with its NPC approval date |
| FS03 (A) | Official deficit target and outturn (% of GDP) | A | Manual entry may be needed; cite the MOF budget report |
| FS04 (A) | Tax revenue by type: domestic VAT, consumption tax, corporate income tax, individual income tax, import VAT and consumption tax, export rebates, securities stamp duty | M (YTD) | YTD levels; mark the 2016 business-tax-to-VAT switch as a break |
| FS05 (A) | Government fund budget: revenue (incl. land-use rights sales) and expenditure | M (YTD) | YTD levels |
| FS06 (A) | Local government bonds: issuance (general, special, refinancing) and outstanding debt | M | Outstanding and issuance in separate files; special bonds fund infrastructure |
| FS07 (B) | Central government debt outstanding | A/M | Level |
| FS08 (C) | Ultra-long special treasury bonds and other special issuance | Event/A | Manual; cite MOF |
| FS09 (C) | Social insurance fund revenue and expenditure | A | Annual |

**8. International Trade and Exports/Imports**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| TR01 (A) | Merchandise exports, imports and balance (USD) | M | Level NSA plus customs YoY. In recent years GAC releases January and February combined |
| TR02 (B) | Merchandise trade in RMB | M | Separate file from USD; never mix |
| TR03 (A) | Trade by partner: US, EU, ASEAN, Japan, Korea, India, Russia, Africa, Latin America | M (also YTD) | Monthly and YTD; partner is country of origin/destination as GAC defines it |
| TR04 (A) | Trade by product: HS 2-digit chapters | M (YTD) | YTD levels; derive months by differencing |
| TR05 (B) | Key products: integrated circuits, mobile phones, autos/EVs, steel products, rare earths; crude oil, iron ore, soybeans, coal imports (value and volume) | M | Value and quantity in separate columns; derive unit values |
| TR06 (B) | Trade by method (processing vs general trade) and by enterprise type (state, private, foreign-invested) | M (YTD) | YTD |
| TR07 (B) | Trade by province | M | YTD; GAC classifies by location of the trading firm, not production |
| TR08 (C) | Export and import price and volume indices | M | As published |
| TR09 (C) | Detailed HS 8-digit by country (for an 'import dependence' page) | A/M | Manual, outside CEIC; plan separately |

**9. Balance of Payments and Foreign Exchange Reserves**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| BP01 (A) | Current account balance and components (goods, services, primary income, secondary income) | Q | Single-quarter flows. Also take annual table for long history |
| BP02 (A) | Current account as % of GDP | Q, A | Compute on a rolling 4-quarter basis to avoid seasonality |
| BP03 (A) | Financial account: direct investment, portfolio investment, other investment (assets and liabilities) | Q | Keep asset and liability sides; net = assets minus liabilities in BPM6 sign convention |
| BP04 (B) | Errors and omissions | Q | As published |
| BP05 (A) | Monthly goods and services trade on a BoP basis (SAFE) | M | Monthly; services are where China runs a deficit (tourism) |
| BP06 (A) | Foreign exchange reserves | M | End-month level. Valuation effects are large: show the change alongside USD index moves |
| BP07 (B) | Gold reserves | M | Quantity and value separately |
| BP08 (A) | Gross external debt | Q | Mark the 2015 data standard change |
| BP09 (A) | International investment position (net, assets, liabilities) | Q | End-quarter stock |
| BP10 (C) | Bank FX settlement and sales for clients | M | As published |

**10. Foreign Direct Investment (FDI)**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| FD01 (A) | Inward FDI actually utilised (MOFCOM), RMB, year to date | M (YTD) | YTD level; MOFCOM switched its headline to RMB. Note 'included all finance' vs 'not yet included all finance' are different series: pick one and stay with it |
| FD02 (A) | Inward FDI utilised, USD (long history) | M (YTD), A | Use for history; check where it stops before splicing with RMB series (do not splice: show both) |
| FD03 (B) | FDI by source economy and by industry | M (YTD), A | Hong Kong as source reflects round-tripping: say so |
| FD04 (C) | FDI by province | M (YTD), A | YTD |
| FD05 (A) | Direct investment on a BoP basis (inward liabilities, net) | Q | Use beside MOFCOM gross; explain the difference on the chart |
| FD06 (B) | Outward direct investment (non-financial ODI, MOFCOM) | M (YTD) | YTD |
| FD07 (C) | Number of newly established foreign-invested enterprises | M (YTD) | YTD |

**11. Employment and Labour Market**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| LB01 (A) | Surveyed urban unemployment rate | M | As published. Before 2018 only the registered rate exists (LB02); show it as a separate, labelled line |
| LB02 (B) | Registered urban unemployment rate (historical) | Q/A | Never splice with LB01 |
| LB03 (A) | Youth unemployment rate (16-24, excluding students) and 25-29 | M | Two separate series with a visible gap; never join them |
| LB04 (B) | Unemployment: 31 major cities; local vs migrant household registration; age 25-59 | M | As published |
| LB05 (B) | New urban jobs created | M (YTD) | YTD |
| LB06 (C) | Average weekly working hours | M | As published |
| LB07 (B) | Rural migrant workers: number and average monthly income | Q/A | Annual survey report figures are the reference |
| LB08 (B) | Average wage: urban non-private and private units | A | Level; compute real wages with CPI |
| LB09 (B) | Employment by sector (primary, secondary, tertiary) | A | Annual |
| LB10 (C) | PMI employment sub-indices | M | As published |

**12. Population and Demographics**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| DM01 (A) | Year-end total population | A | Annual; census years revised |
| DM02 (B) | Births, deaths, birth rate, death rate, natural growth rate | A | Annual |
| DM03 (B) | Population by age group: 0-14, 15-64, 65+; dependency ratios | A | Annual sample survey; census years 2000, 2010, 2020 are benchmarks |
| DM04 (A) | Urbanisation rate (usual residence and household registration) | A | Show both lines; the gap is the analysis |
| DM05 (B) | Working-age population (16-59) and labour force | A | Annual |
| DM06 (C) | Census population, by province | Decennial, A | Census years only for census tables |

**13. Consumption and Retail Sales**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| CN01 (A) | Retail sales of consumer goods: monthly level and official YoY | M | Download level AND NBS YoY. NBS's YoY is on a comparable basis; growth computed from levels will differ (sample revisions) |
| CN02 (B) | Retail sales by product (above designated size): autos, appliances, telecom equipment, gold and jewellery, petroleum, catering | M | Level plus YoY |
| CN03 (C) | Retail sales, urban vs rural; goods vs catering | M (YTD) | YTD |
| CN04 (B) | Online retail sales of physical goods | M (YTD) | YTD level and YoY |
| CN05 (A) | Per capita disposable income (nominal and real growth), mean and median, urban and rural | Q (YTD) | YTD; do not splice pre-2013 urban/rural surveys |
| CN06 (B) | Per capita consumption expenditure, total and by category | Q (YTD) | YTD |
| CN07 (B) | Passenger car and NEV sales | M | Wholesale (CAAM) vs retail (CPCA) are different: label |
| CN08 (C) | Consumer confidence index | M | If discontinued, show as historical only |
| CN09 (C) | Household savings: new household deposits | M | Flow |

**14. Fixed Asset Investment**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| FA01 (A) | Fixed asset investment (excluding rural households), YTD level and official YTD growth | M (YTD) | Download BOTH. NBS revised FAI levels down sharply around 2018-19 while keeping comparable-basis growth, so growth computed from published levels is wrong. Use official YoY; show levels only as levels |
| FA02 (A) | FAI by sector: manufacturing, infrastructure, real estate; primary/secondary/tertiary | M (YTD) | Official YoY. Infrastructure has two NBS definitions (with/without utilities): pick one, record which |
| FA03 (A) | FAI by ownership: state-owned and holding vs private | M (YTD) | Official YoY |
| FA04 (C) | FAI source of funds | M (YTD) | Official YoY |
| FA05 (C) | FAI by province | M (YTD) | Official YoY |
| FA06 (B) | High-tech industry investment | M (YTD) | Official YoY |

**15. Real Estate and Housing**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| RE01 (A) | Real estate development investment: total and residential | M (YTD) | Level plus official YoY (same comparable-basis issue as FAI) |
| RE02 (A) | Commodity building floor space sold and sales value | M (YTD) | YTD; derive months |
| RE03 (A) | Floor space started, under construction, completed | M (YTD) | YTD |
| RE04 (B) | Land purchased and land transaction value (developers) | M (YTD) | YTD |
| RE05 (B) | Developers' source of funds (incl. deposits and advance payments, mortgages) | M (YTD) | YTD |
| RE06 (B) | Floor space of commodity buildings for sale (inventory) | M | Stock, end-month |
| RE07 (A) | 70-city new home prices: YoY and MoM; averages by city tier; second-hand prices | M | Download national average plus tier averages; city detail only for the 4 first-tier cities. Never splice 2010/2011 |
| RE08 (B) | Mortgage proxies: household medium and long-term loans; personal housing loan rate | M/Q | As published |

**16. Infrastructure and Construction**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| IF01 (A) | Infrastructure investment (official YTD YoY) | M (YTD) | Choose one definition; record which |
| IF02 (B) | Railway FAI | M (YTD) | YTD |
| IF03 (C) | Highway and waterway FAI (Ministry of Transport) | M (YTD) | YTD |
| IF04 (B) | Construction output: total output value of construction industry; new contracts | Q (YTD) | YTD |
| IF05 (B) | Cement, crude steel, steel products and excavator sales (activity proxies) | M | Use the NBS 'Industrial Production' series for crude steel; one CEIC crude steel page is marked 'update suspended' (Dec 2022): avoid it |
| IF06 (C) | PMI: construction business activity | M | As published |

**17. Energy and Electricity**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| EN01 (A) | Electricity consumption, total and by sector (primary, secondary, tertiary, residential) | M (YTD and single month) | Single month and YTD in separate columns |
| EN02 (A) | Power generation by source: thermal, hydro, nuclear, wind, solar | M | NBS 'above designated size' generation excludes small (rooftop) solar: say so |
| EN03 (B) | Installed generating capacity by source | M | End-period stock |
| EN04 (B) | Production of coal, crude oil, natural gas; crude processing | M | Single month and YoY |
| EN05 (B) | Energy imports: crude oil, coal, LNG/natural gas (volume and value) | M | Volume and value |
| EN06 (B) | Total energy consumption and energy intensity (per unit GDP) | A | Annual |
| EN07 (C) | Fuel prices: retail gasoline and diesel guidance prices | Event | Event-dated |

**18. Transportation and Logistics**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| TL01 (B) | Freight traffic by mode: railway, highway, waterway, air | M | Single month; the waterway page found was older (check it is current) |
| TL02 (C) | Freight turnover (tonne-km) | M | As published |
| TL03 (B) | Port cargo throughput and container throughput | M | Single month |
| TL04 (B) | Passenger traffic: railway, civil aviation | M | Single month |
| TL05 (B) | Express delivery volume | M | Single month and YTD |
| TL06 (C) | Logistics prosperity index (CFLP) | M | As published |

**19. Technology and Digital Economy**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| TD01 (B) | R&D expenditure: total and % of GDP | A | Annual |
| TD02 (C) | R&D by performer and high-tech industry | A | Annual |
| TD03 (B) | Output of high-tech products: integrated circuits, industrial robots, NEVs, solar cells, 3D printers, servers | M | Single month, YTD and official YoY |
| TD04 (B) | Value added of core industries of the digital economy | A | Annual |
| TD05 (B) | Telecom: 5G base stations, mobile phone users, broadband users, internet users | M/Semi-A | Stock, end-period |
| TD06 (C) | Patents granted (invention patents) | M/A | As published |
| TD07 (C) | E-commerce transaction value | A | Annual |
| TD08 (C) | Software and IT services revenue | M (YTD) | YTD |

**20. International Economic Comparisons**

| ID | Indicator | Frequency | What exactly to download |
|---|---|---|---|
| IC01 (A) | Real GDP growth: China, India, US, euro area, Japan, world | A (Q where available) | Same source (WEO) for every country; record WEO vintage (April/October) |
| IC02 (A) | Nominal GDP in USD and share of world GDP (market rates and PPP) | A | Same vintage |
| IC03 (A) | GDP per capita, PPP (constant international dollars) | A | One base year for all countries (2021 prices) |
| IC04 (B) | CPI inflation, current account % GDP, general government gross debt % GDP: China, India, US, euro area, Japan | A | Same vintage |
| IC05 (B) | Share of world merchandise exports and of manufacturing value added | A | Annual |
| IC06 (B) | FDI inflows comparison (UNCTAD) | A | Annual |
| IC07 (B) | Policy rates and 10-year yields: China vs US vs India | M | Month-end |
| IC08 (A) | China-India bilateral trade from both sides | M/A | Keep both; explain CIF/FOB and timing differences |
| IC09 (B) | Population and age structure comparison | A | Annual |


---

# Part 5. Data organisation and file structure

## 5.1 Folder structure

Your proposed structure works with two additions: a folder for Technology and Digital Economy (your category 19 had no folder) and three admin folders.

```
China_Dashboard/
├── 00_Admin/
│   ├── series_register.xlsx          one row per series (the master list, see 5.3)
│   ├── validation_log.csv            one row per check (see Part 7)
│   └── download_log.csv              what was downloaded, when, by whom
├── 01_National_Accounts/             categories 1 and 2
├── 02_Industrial_Production/         category 3
├── 03_Inflation/                     category 4
├── 04_Monetary_Banking/              category 5
├── 05_Fiscal/                        category 7
├── 06_Trade/                         category 8
├── 07_Balance_of_Payments/           category 9 (with reserves, external debt; CNY/USD lives in 17)
├── 08_FDI/                           category 10
├── 09_Labour_Market/                 category 11
├── 10_Consumption/                   category 13
├── 11_Investment/                    category 14
├── 12_Real_Estate/                   category 15
├── 13_Infrastructure/                category 16
├── 14_Energy/                        category 17
├── 15_Transportation/                category 18
├── 16_Demographics/                  category 12
├── 17_Financial_Markets/             category 6
├── 18_International_Comparisons/     category 20
├── 19_Technology_Digital/            category 19 (new)
├── 90_Raw_CEIC_Exports/              untouched CEIC files, never edited, dated subfolders
└── 91_Official_Crosschecks/          PDFs or screenshots of NBS/PBoC/SAFE releases used for spot checks
```

Inside each topic folder, keep **one workbook per frequency** so monthly, quarterly and annual data can never sit in the same sheet:

```
06_Trade/
├── CN_06_Trade_M_20261210.xlsx      monthly series only
├── CN_06_Trade_A_20261210.xlsx      annual series only
└── README.txt                        what is in the folder and any oddities
```

File name pattern: `CN_<folder number>_<topic>_<frequency M|Q|A|D>_<download date YYYYMMDD>.xlsx`. Never overwrite: a new download is a new file.

## 5.2 Standard layout of each data file

Keep CEIC's own export layout in `90_Raw_CEIC_Exports/` untouched. For the clean files in each topic folder, use **long format**, one observation per row. This is the layout the build scripts will read, and it is the layout that makes the validation checks possible.

| Column | Example (illustrative only, not real data) | Notes |
|---|---|---|
| `series_key` | `TR01_exports_usd` | Our own stable name: checklist ID + short name |
| `indicator_name` | Merchandise exports | Plain English, as shown on the board |
| `ceic_series_name` | (as shown in CEIC) | Copy exactly from CEIC |
| `ceic_series_id` | (from your export) | CEIC's series code; never typed from memory |
| `ceic_table` | USD Trade Value | Table name in CEIC |
| `date` | 2026-09-30 | ISO format, **last day of the period** (month, quarter or year) |
| `period_label` | Sep 2026 / Jan-Feb 2026 / 2026 Q3 / Jan-Sep 2026 | What the source calls the period |
| `value` | (number) | Number only; empty if missing, never 0 for missing |
| `unit` | USD | Currency or physical unit |
| `multiplier` | mn | mn, bn, 10k, 100mn, none |
| `frequency` | M | D, W, M, Q, S (semi-annual), A |
| `measure` | level | level, ytd_level, yoy_pct, ytd_yoy_pct, mom_pct, index_py100, index_pm100, index_base, rate, ratio_pct, diffusion |
| `price_basis` | nominal | nominal, real, not_applicable |
| `sa_status` | NSA | NSA, SA_official, SA_ceic (avoid) |
| `source_institution` | General Administration of Customs | As stated by CEIC |
| `flags` | jan_feb_combined | Semicolon list: jan_feb_combined, provisional, break, suspended, revised |
| `ceic_last_updated` | (from CEIC) | The series' last-update date in CEIC |
| `download_date` | 2026-12-10 | When you exported |
| `note` | | Anything unusual |

Two rules make this safe: a file holds **one frequency**, and a `series_key` holds **one measure, one unit, one price basis and one SA status**. If a series exists as level and growth, that is two series keys.

## 5.3 The series register (one row per series)

`00_Admin/series_register.xlsx` is the master list. The checklist CSV that comes with this document is already laid out for it: ID, category, folder, priority, indicator, keyword, verified CEIC table, preferred series, frequency, unit, expected coverage, download instruction, then blank columns to fill: `ceic_series_name`, `ceic_series_id`, `source_institution`, `first_obs`, `last_obs`, `status (active/discontinued)`, `ceic_last_updated`, `downloaded_on`, `file`, `crosschecked_against`, `crosscheck_result`, `notes`.

## 5.4 Settings when exporting from CEIC

Exact menu labels differ between CEIC versions, so these are the settings to look for rather than button names:

- Export to Excel with **series attributes / metadata** included: series name, series ID (code), unit, frequency, source, status, first and last observation dates, last update date, and the series remarks.
- **Dates as full dates** (not text like "Mar-2026"), and the full history from January 2000 (or "all").
- **No frequency conversion and no calculation** applied inside CEIC for the files you save as originals. If you use CEIC's conversion to get monthly averages of daily data, save that file separately and mark `measure` accordingly.
- One export per topic folder and frequency. Save the untouched file into `90_Raw_CEIC_Exports/<date>/` before making the clean long-format copy.

---

# Part 6. Mapping the India dashboard to China

## 6.1 Indicator by indicator (all 78 India indicators)

Match quality: **Exact** = same concept; **Close** = same purpose, different definition; **Proxy** = the nearest meaningful substitute; **None** = no Chinese counterpart, so drop it or replace it with something better for China.

| India indicator | China counterpart | Checklist ID | Chart | Freq | Derived calculations | Match |
|---|---|---|---|---|---|---|
| Real GDP growth | Real GDP growth (GDP index, PY=100) | NA02, NA03 | Bars + QoQ SA line | Q | Annualised QoQ; YTD vs annual target | Exact |
| Nominal GDP growth | Nominal GDP growth | NA01 | Bars | Q | YoY from single-quarter levels | Exact |
| IIP growth | Industrial value added, real YoY | IP01 | Bars | M | 3-month average | Close: value added (not an output index), firms above designated size only |
| Manufacturing PMI (HSBC) | NBS manufacturing PMI; RatingDog manufacturing PMI | IP06, IP08 | Lines with 50 line | M | Gap between the two | Close (RatingDog is compiled by S&P Global, as HSBC India's is) |
| Services PMI (HSBC) | NBS non-manufacturing business activity; RatingDog services | IP07, IP08 | Lines | M | | Close |
| Capacity utilisation | NBS industrial capacity utilisation | IP09 | Line | Q | Change on year | Close: survey of all industrial firms vs RBI's ~1,000 companies |
| Capacity utilisation, SA | (not published SA) | IP09 | Line | Q | Four-quarter average | Proxy |
| Unemployment rate | Surveyed urban unemployment | LB01 | Line | M | | Close: urban only; India's PLFS covers rural and urban |
| CPI inflation | CPI YoY | PR01 | Line with target band | M | | Exact concept. Band = the year's CPI target from the Government Work Report |
| Core CPI | NBS core CPI (excl. food and energy) | PR03 | Line | M | None needed (published) | Exact concept, different exclusions |
| CPI rural / urban | CPI rural / urban | PR05 | Two lines | M | Gap | Exact |
| WPI inflation | PPI | PR07 | Line | M | PPI minus CPI wedge | Close: PPI is industrial ex-factory prices; WPI includes primary articles |
| WPI food | PPI consumer goods: food; CPI food | PR08, PR04 | Line | M | | Proxy |
| GDP deflator | GDP deflator | NA06 | Line | Q | (1+nominal)/(1+real)-1 | Exact (derived) |
| Households' inflation expectations (1y, 3m), current perception | PBoC Urban Depositor Survey: future price expectation; current price satisfaction | PR10 | Line, own axis | Q | | Proxy: a diffusion index, not a median rate |
| Indian basket crude (US$) | Brent or Dubai crude; China crude import unit value | PR11 | Line | M | Unit value = value / volume | Close |
| Crude in rupees | Crude in RMB | PR11, FM09 | Line | M | USD price x monthly average CNY/USD | Exact (derived) |
| Repo rate | 7-day reverse repo; benchmark 1-year lending rate before 2013 to 2019 | FM01, FM03 | Step line | M | | Close |
| SDF rate | Interest rate on excess reserves (corridor floor) | FM04 | Step line | Event | | Close |
| MSF rate | SLF overnight/7-day (corridor ceiling) | FM04 | Step line | Event | | Close |
| CRR | Reserve requirement ratio | MB10 | Step line | Event | | Exact concept |
| 91-day T-bill | DR007, SHIBOR 3M or 3-month CGB yield | FM05, FM07 | Line | M | | Close |
| 10-year G-sec yield | 10-year CGB yield (ChinaBond) | FM07 | Line | M | CGB minus US 10-year | Exact |
| Real repo / real 10-year | Real 7-day repo, real 10-year (CPI and PPI deflated) | FM08 | Lines | M | Rate minus CPI YoY; minus PPI YoY | Exact (derived) |
| M3 growth | M2 growth | MB01 | Line | M | M1 minus M2 gap | Close: China's M2 is similar in breadth to India's M3 |
| Non-food credit growth | RMB loan growth; TSF stock growth | MB05, MB03 | Lines | M | Credit impulse | Close |
| Credit to agriculture, industry, services; personal loans | Household and corporate loans by term; PBoC credit-direction report (industry, property, inclusive) | MB06, MB07 | Lines/bars | M, Q | | Proxy: no monthly India-style sector table |
| Deposit growth | Deposit growth | MB08 | Line | M | | Exact |
| Credit-deposit ratio | Loan-to-deposit ratio | MB09 | Line | M | Loans / deposits | Exact (derived) |
| Digital payments value | Non-bank online payments; payment system values | MB13 | Bars | Q | | Proxy (quarterly) |
| Centre's fiscal deficit (% of BE) | General public budget balance YTD vs budget; broad deficit | FS01, FS02, FS03 | Line, resets each January | M | YTD / full-year budget | Close: China's official deficit excludes special bonds and the fund budget |
| Centre's capex (% of BE) | Government fund expenditure (% of budget); special bond issuance (% of quota) | FS05, FS06 | Line | M | YTD / budget | Proxy |
| Gross GST | Domestic VAT + import VAT and consumption tax | FS04 | Bars | M | Months from YTD | Proxy |
| GST domestic / imports | Domestic VAT / import VAT and consumption tax | FS04 | Bars | M | | Close |
| State government market borrowing | Local government bond issuance (new and refinancing) | FS06 | Bars | M | | Close |
| Net direct tax this year so far | CIT + IIT, YTD | FS04 | Bars | M | | Close |
| Net direct taxes; corporate; non-corporate | CIT + IIT; CIT; IIT | FS04 | Stacked bars | A | | Close |
| Gross direct taxes (before refunds) | not published as gross | none | | | | None: drop |
| Direct tax to GDP; share of total tax; buoyancy | (CIT+IIT)/GDP; share of tax revenue; buoyancy | FS04, NA05 | Lines | A | Ratios and growth ratios | Exact (derived) |
| Cost of collection | not published | none | | | | None: drop |
| ITR filers; returns filed; taxpayers | no regular official series found | none | | | | None: drop |
| Merchandise exports, imports, balance | Customs exports, imports, balance (USD) | TR01 | Lines/bars | M | YoY; Jan-Feb handling | Exact |
| Services exports, imports, net | SAFE monthly services trade (BoP basis) | BP05 | Lines | M | | Exact concept |
| Remittances | Secondary income / personal transfers | BP01 | Bars | Q | | Proxy: small for China; better replaced by the travel (tourism) deficit |
| Current account % of GDP; US$; goods, services, primary, transfers | Same, BPM6 (SAFE) | BP01, BP02 | Bars | Q | Rolling 4-quarter % of GDP | Exact |
| Net FDI | BoP direct investment, net and liabilities | FD05, BP03 | Bars | Q | | Close (quarterly, not monthly) |
| Gross FDI | MOFCOM FDI actually utilised (RMB and USD) | FD01, FD02 | Bars | M | Months from YTD | Close |
| Net FPI | BoP portfolio investment; foreign holdings of Chinese bonds | BP03, FM13 | Bars | Q, M | Monthly change in holdings | Close |
| NRI deposits | no diaspora deposit scheme | none | | | | None: drop |
| ECB registrations | no registration series; external debt by sector | BP08 | Bars | Q | | Proxy |
| Forex reserves | Foreign exchange reserves | BP06 | Line | M | Change; valuation note | Exact |
| Rupee per US$ | CNY per US$ | FM09 | Line | M | | Exact |
| 3-month forward premium | CNY forward points; CNH-CNY spread | FM10 | Line | M | | Proxy |
| External debt | Gross external debt (SAFE) | BP08 | Bars | Q | | Exact |
| NIIP | International investment position (SAFE) | BP09 | Line | Q | | Exact |

In total: **57 Exact or Close, 15 Proxy, and 6 None** (gross direct taxes, cost of collection, ITR filers, returns filed, taxpayers, NRI deposits). The space freed by the "None" rows should go to China-specific indicators that matter more there: property (RE01 to RE07), total social financing (MB03, MB04), land revenue (FS05), youth unemployment (LB03), electricity and freight (EN01, TL01), NEVs (CN07), retail sales (CN01), FAI (FA01 to FA03).

## 6.2 Page by page

| India page | China version | Data | Notes |
|---|---|---|---|
| Dashboard, Glance, Themes, Indicator pages | Same structure, eight China categories: Growth and industry; Prices; Policy rates and markets; Money and credit; Government finances (incl. taxes); Property and investment; Trade and current account; Capital flows, reserves and the RMB | Group A | Add "Property and investment" as a category: it is the centre of China's current story |
| Direct taxes page | **Tax revenue** page: VAT, CIT, IIT, consumption tax, land-related taxes; tax to GDP; land sale revenue alongside | FS04, FS05 | Annual and YTD |
| Exports, Imports (HS 8-digit by country, DGCI&S) | Exports and imports by partner and HS 2-digit chapter from CEIC; treemap and rank chart work unchanged | TR01, TR03, TR04, TR05 | HS 8-digit detail needs GAC's own database or UN Comtrade (TR09): plan separately |
| Trade balance by partner | Same | TR03 | China's surplus with the US/EU vs deficits with commodity exporters |
| Import dependence | Feasible only with HS 6/8-digit imports by origin | TR09 (outside CEIC) | Advanced; not needed for the first version |
| State profiles | **Province profiles**: GDP, CPI, exports, FAI, FDI, population by province | GS06, PR06, TR07, FA05, FD04, DM06 | Show as a tile grid or table. The India board deliberately avoids open-source map geometries because of boundary depiction; the same caution applies with even more force to China's borders, so I recommend no choropleth map |
| Discoveries | Same detectors on China series | All | Add a detector for "official growth vs growth from levels diverges" as a data-quality flag (internal only) |
| Forecasts | Same ARIMA-vs-naive method; candidates: CPI, PPI, exports, M2, TSF, CNY | Group A | Use YoY to sidestep Chinese New Year |
| How indicators move together | Pairs with an economic reason: PPI leads CPI; TSF impulse leads FAI and VAI; LPR changes lead house sales; PMI new export orders lead exports; CNY vs exports; oil vs PPI | Group A and B | |
| Taxes and growth | CIT and IIT elasticity to nominal GDP | FS04, NA05 | China's fiscal year is the calendar year, which simplifies this |
| Sources and notes | Same, with the break register from Part 4.2 | | |
| (new) China vs India | Growth, GDP per capita PPP, inflation, debt, current account, trade shares, demographics, bilateral trade from both sides | IC01 to IC09 | Very relevant for NITI Aayog; the India board's own data supplies the India side |

---

# Part 7. Data quality and validation framework

## 7.1 Principles

1. **CEIC is the primary source; the Chinese authority is the reference.** Each series is spot-checked against the original publisher (table in 7.4) before it goes on the board.
2. **Every number on the board traces to a row in a download file**, and every row to a CEIC series ID and a download date. Derived numbers carry the formula in the series register.
3. **Missing means missing.** An empty cell is shown as a gap in charts and "not published" in tables. Never zero, never interpolated on display. (Interpolation is allowed only inside a statistical model, flagged, as the India board already does for two CPI months.)
4. **Official beats computed** wherever the two disagree for NBS and PBoC survey-based data, and the board says which one it shows.

## 7.2 Automated checks to run on every download (to be built into the pipeline later)

| # | Check | Rule | Action on failure |
|---|---|---|---|
| 1 | Metadata complete | Every series has name, ID, unit, multiplier, frequency, measure, price basis, SA status, source, last updated | Do not load |
| 2 | One frequency per file and series | Dates match the stated frequency: monthly dates are month-ends, quarterly dates are Mar/Jun/Sep/Dec ends, annual dates are 31 Dec | Do not load |
| 3 | No duplicate dates | One value per series per date | Do not load |
| 4 | Expected start | First observation is Jan 2000 (or the documented later start); gaps inside the series are listed | Warn, record in register |
| 5 | January-February | If `jan_feb_combined` is flagged, January must be empty | Do not load |
| 6 | YTD integrity | Within each year, YTD values of non-negative flows never fall; months derived from YTD are flagged `derived` | Warn |
| 7 | Accounting identities | Exports minus imports equals the balance (within 0.1 of the unit); BoP components sum to the current account; GDP by sector sums to GDP (within 0.5%) | Warn; check source |
| 8 | Growth reproducibility | For customs trade, money, deposits, reserves, exchange rates: YoY computed from levels vs published YoY within 0.3 points; for NBS survey series the gap is recorded but expected | Flag for review |
| 9 | Plausible ranges | PY=100 indices between 70 and 140; PMIs between 20 and 70; rates between -1% and 20%; month-on-month level jumps above 50% flagged | Flag for review |
| 10 | No nominal-real mixing | A chart may combine series only if `price_basis` matches, unless the chart is explicitly a nominal-vs-real comparison | Build fails |
| 11 | Currency and conversion | USD/RMB conversions use the monthly average rate for flows and end-period rate for stocks; the rate series and date are stored with the result | Build fails |
| 12 | Freshness | Latest observation is not older than the release lag allows (for example, monthly NBS data within about 45 days) | Mark stale on the board, as the India board does |
| 13 | Breaks respected | No series crosses a break in the register without a marker | Build fails |
| 14 | Source attribution | Every chart note names the original publisher (NBS, PBoC, SAFE, GAC, MOF, MOFCOM, NEA...) **and** "via CEIC" | Build fails |

## 7.3 Manual spot checks (once per series, then at each refresh for Group A)

For each series, compare **the three latest observations and one historical one (for example December 2010)** with the original release, and record the result in `validation_log.csv`:

`date_checked, series_key, period, ceic_value, official_value, official_source_url, match (Y/N), difference, explanation, checked_by`

A mismatch is not automatically an error: revisions, unit differences and comparable-basis growth explain most. It is an error if nobody can explain it.

## 7.4 Official sources for cross-validation

| Publisher | Covers | Where |
|---|---|---|
| National Bureau of Statistics (NBS) | GDP, industry, prices, retail, FAI, property, labour, population, energy output | stats.gov.cn/english (press releases); data.stats.gov.cn/english (database) |
| People's Bank of China (PBoC) | Money, credit, TSF, deposits, interest rates, depositor survey, payments | pbc.gov.cn/en (Statistics) |
| State Administration of Foreign Exchange (SAFE) | Balance of payments, reserves, external debt, IIP, FX settlement | safe.gov.cn/en |
| General Administration of Customs (GAC) | Trade by partner, product, province | english.customs.gov.cn; stats.customs.gov.cn |
| Ministry of Finance (MOF) | Budget revenue and expenditure, taxes, fund budget, local government debt | mof.gov.cn (monthly releases are in Chinese) |
| Ministry of Commerce (MOFCOM) | FDI utilised, ODI, online retail | english.mofcom.gov.cn |
| ChinaBond (CCDC), CFETS / China Money | Bond yields, SHIBOR, DR007, exchange rates, CFETS index | chinabond.com.cn; chinamoney.com.cn/english |
| National Energy Administration, China Electricity Council | Electricity consumption, installed capacity | nea.gov.cn; cec.org.cn |
| Ministry of Transport, State Post Bureau | Freight, ports, express delivery | mot.gov.cn; spb.gov.cn |
| MIIT, CAAM | Telecom, software; vehicle and NEV sales | miit.gov.cn; caam.org.cn |
| National Financial Regulatory Administration | Bank NPLs, capital adequacy | nfra.gov.cn |
| IMF (WEO, IFS), World Bank (WDI), BIS, WTO, UNCTAD, UN WPP | International comparisons | imf.org; data.worldbank.org; data.bis.org; wto.org; unctad.org; population.un.org |

All of these are official publishers. I have deliberately not listed market commentary, forums or aggregator sites as validation sources.

---

# Part 8. Final deliverables and the master checklist

The eight deliverables you asked for are in this document:

1. Inventory of the India dashboard: **Part 1**
2. Comprehensive China indicator checklist: **Part 2** (174 indicators in 20 categories)
3. Prioritised CEIC download list: **Part 3** (A: 70, B: 72, C: 32)
4. CEIC search keywords for every indicator: **Part 2**, "CEIC search keyword" column, and the CSV
5. Excel/CSV download format: **Part 5.2 and 5.3**
6. Folder structure: **Part 5.1**
7. India-to-China mapping: **Part 6**
8. Master checklist: below, and `CEIC_China_Master_Checklist.csv`

## 8.1 Datasets that need manual selection in CEIC

These are the series where a simple keyword search will return several candidates and you will need to choose by reading the series remarks:

- **IP09 capacity utilisation:** the single-quarter national series on CEIC's public page looked stale; the year-to-date series is current. Pick the single-quarter series only if it is still updated.
- **IP08 RatingDog (formerly Caixin) PMI:** S&P Global data may need a separate CEIC entitlement. If it is not in your subscription, mark it "not available" rather than substituting another index.
- **MB07 loans by industry and use:** these come from PBoC's quarterly credit-direction report; items were added over time, so each needs its own start date.
- **MB10 reserve requirement ratio:** choose between the large-bank RRR and PBoC's weighted average RRR, and record which.
- **MB11 NPL ratio:** one public CEIC page ends in December 2018; pick the series still active after the 2023 change of regulator.
- **FM02 and FM03 lending rates:** the pre-2019 LPR, the reformed LPR (from August 2019) and the benchmark lending rate are three different series. Download all three, never splice.
- **FM09 exchange rate:** central parity, onshore spot close and monthly average are different numbers; the register should say which is used where.
- **FS03 deficit target:** the budgeted deficit ratio may need manual entry from the MOF budget report each March.
- **FD01 and FD02 FDI:** CEIC carries 'included all finance' and 'not yet included all finance' versions, in RMB and USD. Choose one definition per currency and keep it.
- **FA02 and IF01 infrastructure:** NBS has two definitions (with and without utilities).
- **IF05 crude steel:** one CEIC crude steel page says "update suspended" (December 2022); use the NBS Industrial Production series instead.
- **RE07 70-city prices:** download the national average and city-tier averages, not 70 separate city series, plus the four first-tier cities if wanted.
- **LB02 and LB03 unemployment:** the registered rate, the old youth rate and the new youth rate are separate series with gaps.
- **CN07 vehicle sales:** CAAM (wholesale, including exports) and CPCA (domestic retail) differ; label whichever you take.
- **CN08 consumer confidence:** check whether the series is still being updated before adding it.
- **TL01 freight:** the waterway freight page found on CEIC's site was older than the others; confirm it is current.
- **GS06, PR06, FA05, FD04 provincial data:** 31 provinces x several measures; download as whole tables.
- **TR09 HS 8-digit trade by country:** outside CEIC (GAC database or UN Comtrade); a separate, later exercise.

## 8.2 Master checklist to follow while downloading

**Before you start**

- [ ] Create the folder tree in Part 5.1.
- [ ] Open `CEIC_China_Master_Checklist.csv` in Excel and save it as `00_Admin/series_register.xlsx`.
- [ ] Filter the register to priority **A**, sorted by folder.

**For each series (the same seven steps every time)**

- [ ] 1. Search CEIC with the keyword in the register; if a ✔ table is named, open that table first.
- [ ] 2. Confirm the **source institution** is the official publisher named in the register (NBS, PBoC, SAFE, GAC, MOF, MOFCOM...).
- [ ] 3. Confirm **frequency, unit, multiplier, SA status and measure** (level, YTD, YoY, index PY=100) match the register's instruction.
- [ ] 4. Confirm **status is active** and the last update is recent. If it is discontinued, look for the successor series and note both.
- [ ] 5. Check the **first observation** reaches January 2000 (or the documented later start); if not, look for an older companion series, but do not splice it: record it as a separate series.
- [ ] 6. Add it to your CEIC series list, and copy the **CEIC series ID, exact series name, first and last observation, last update** into the register.
- [ ] 7. Read the series **remarks** for breaks and copy anything important into the `notes` column.

**Per folder**

- [ ] Export the folder's series, one file per frequency, with metadata, into `90_Raw_CEIC_Exports/<date>/`.
- [ ] Make the clean long-format copy in the topic folder (Part 5.2); or send me the raw export and I will write the converter when we start development.
- [ ] Spot-check three recent values and one 2010 value per series against the official source; log the result.

**Before development starts**

- [ ] Group A complete and validated (all register rows filled, all spot checks logged).
- [ ] Break register (Part 4.2) reviewed against what CEIC's remarks say.
- [ ] Decide the comparison window for percentiles and records (Part 1.7).
- [ ] Decide which India indicators marked "None" in Part 6 are dropped and which China-specific panels replace them.
- [ ] Then Groups B and C.

## 8.3 A realistic note on effort

Group A is 70 rows, but many rows contain two to six series (for example levels plus official growth, or a headline plus components), so expect roughly 200 to 250 individual CEIC series for Group A and around 450 to 550 for everything. At a careful pace of one to two minutes per series for search and metadata checks, Group A is two to three working days for one person, including spot checks. Trade by partner and by HS chapter are the bulkiest and are best downloaded as whole CEIC tables rather than series by series.

---

# Appendix A. CEIC catalogue pages checked on 3 December 2026

These are the public CEIC pages on which the "✔ CEIC table" names in this document were seen. The figures on these pages are cached at different dates, which is why this document quotes no data values from them: values must come from your own CEIC download.

- Gross Domestic Product: Quarterly: <https://www.ceicdata.com/en/china/gross-domestic-product-quarterly>
- Gross Domestic Product Index: Quarterly: <https://www.ceicdata.com/en/china/gross-domestic-product-index-quarterly>
- Gross Domestic Product: Contribution and Share to Growth: <https://www.ceicdata.com/en/china/gross-domestic-product-contribution-and-share-to-growth>
- Value Added of Industry: Monthly (table CN.BE): <https://www.ceicdata.com/en/china/value-added-of-industry-monthly>
- Value Added of Industry: by Industry: <https://www.ceicdata.com/zh-hans/china/value-added-of-industry-by-industry>
- Industrial Production: <https://www.ceicdata.com/en/china/industrial-production>
- Industrial Production: Year to Date: <https://www.ceicdata.com/en/china/industrial-production-yeartodate>
- Steel Production: Monthly: <https://www.ceicdata.com/en/china/steel-production-monthly>
- Capacity Utilization Rate: <https://www.ceicdata.com/en/china/capacity-utilization-rate>
- Industrial Financial Data: <https://www.ceicdata.com/en/china/industrial-financial-data>
- Purchasing Managers' Index: Manufacturing: <https://www.ceicdata.com/en/china/purchasing-managers-index-manufacturing>
- Purchasing Managers' Index: Non Manufacturing (table CN.OP): <https://www.ceicdata.com/en/china/purchasing-managers-index-non-manufacturing>
- Consumer Price Index: Same Month PY=100: <https://www.ceicdata.com/en/china/consumer-price-index-same-month-py100>
- Consumer Price Index: Urban: Same Month PY=100: <https://www.ceicdata.com/en/china/consumer-price-index-urban-same-month-py100>
- Producer Price Index: Same Month PY=100: <https://www.ceicdata.com/en/china/producer-price-index-same-month-py100>
- Urban Depositor Survey: The People's Bank of China: <https://www.ceicdata.com/en/china/urban-depositor-survey-the-peoples-bank-of-china>
- Money Supply: <https://ceicdata.com/zh-hans/china/money-supply/money-supply-m2-yoy>
- Aggregate Financing: <https://www.ceicdata.com/zh-hans/china/aggregate-financing>
- Loan: <https://www.ceicdata.com/en/china/loan>
- Deposit: <https://www.ceicdata.com/en/china/deposit>
- Non Performing Loan (NPL): <https://www.ceicdata.com/en/china/non-performing-loan-npl/cn-npl-ratio-commercial-bank>
- Rediscount and Lending Rate: <https://www.ceicdata.com/en/china/rediscount-and-lending-rate/loan-prime-ratelpr-5-year>
- Open Market Operation: Daily: <https://www.ceicdata.com/en/china/open-market-operation-daily>
- Shanghai Interbank Offered Rate (SHIBOR): Interbank Offered Rate: <https://www.ceicdata.com/en/china/shanghai-interbank-offered-rate-shibor-interbank-offered-rate/cn-shanghai-interbank-offered-rate-shibor-overnight>
- PBC & CCDC: Treasury Bond and Other Bond Yield: Daily: <https://www.ceicdata.com/en/china/pbc--ccdc-treasury-bond-and-other-bond-yield-daily>
- Spot Exchange Rate / Spot Exchange Rate: Daily: <https://www.ceicdata.com/en/china/spot-exchange-rate-daily>
- Exchange Rate Index: <https://www.ceicdata.com/en/china/exchange-rate-index>
- Shanghai Stock Exchange: Monthly: <https://www.ceicdata.com/en/china/shanghai-stock-exchange-monthly>
- Government Revenue and Expenditure: Monthly: <https://www.ceicdata.com/en/china/government-revenue-and-expenditure-monthly>
- Government Revenue and Expenditure: <https://www.ceicdata.com/en/china/government-revenue-and-expenditure>
- Budget: General Public Budget Revenue & Expenditure: National: <https://www.ceicdata.com/en/china/budget-general-public-budget-revenue--expenditure-national>
- Government Debt: Local Government: Outstanding: <https://www.ceicdata.com/en/china/government-debt-local-government-outstanding>
- USD Trade Value: <https://www.ceicdata.com/en/china/usd-trade-value>
- USD Trade by Country: <https://www.ceicdata.com/en/china/usd-trade-by-country>
- USD Trade by HS 2 Digits Classification: <https://www.ceicdata.com/en/china/usd-trade-by-hs-2-digits-classification/export-hs-ta-silk>
- USD Trade by Method of Trade and Nature of Enterprise: YTD: <https://www.ceicdata.com/en/china/usd-trade-by-method-of-trade-and-nature-of-enterprise-ytd>
- Balance of Payments: BPM6: Quarterly: <https://www.ceicdata.com/en/china/balance-of-payments-bpm6-quarterly>
- Balance of Payments: BPM6: <https://www.ceicdata.com/en/china/balance-of-payments-bpm6>
- Official Reserve Asset and Other Foreign Currency Asset: <https://www.ceicdata.com/en/china/official-reserve-asset-and-other-foreign-currency-asset>
- Foreign Direct Investment: Capital Utilized: by Enterprise: <https://www.ceicdata.com/en/china/foreign-direct-investment-capital-utilized-by-enterprise/cn-fdi-utilized-ytd-not-yet-included-all-finance>
- Foreign Direct Investment: Capital Utilized: by Industry: <https://www.ceicdata.com/en/china/foreign-direct-investment-capital-utilized-by-industry/cn-fdi-utilized-ytd-service>
- Foreign Direct Investment: Capital Utilized: by Region: <https://www.ceicdata.com/en/china/foreign-direct-investment-capital-utilized-by-region/cn-foreign-direct-investment-utilized-shanghai>
- Surveyed Unemployment: <https://www.ceicdata.com/en/china/surveyed-unemployment/surveyed-unemployment-rate-urban>
- Population: Urbanization Rate: <https://www.ceicdata.com/en/china/population-urbanization-rate/cn-population-urbanization-rate-usual-residence>
- Population: National Population Census: <https://www.ceicdata.com/en/china/population-national-population-census>
- Income per Capita: <https://www.ceicdata.com/en/china/income-per-capita/disposable-income-per-capita-ytd>
- Expenditure per Capita: <https://www.ceicdata.com/en/china/expenditure-per-capita>
- Retail Sales of Consumer Goods: National Statistical Bureau: <https://www.ceicdata.com/en/china/retail-sales-of-consumer-goods-national-statistical-bureau>
- Retail Sales of Consumer Goods: Above Designated Size Enterprise: by Commodity: <https://www.ceicdata.com/en/china/retail-sales-of-consumer-goods-above-designated-size-enterprise-by-commodity/retail-sales-of-consumer-goods-above-designated-size-enterprise>
- Online Retail Sales: <https://www.ceicdata.com/en/china/online-retail-sales>
- Automobile Sales: New Energy Vehicle: <https://www.ceicdata.com/en/china/automobile-sales-new-energy-vehicle>
- Fixed Asset Investment: <https://www.ceicdata.com/en/china/fixed-asset-investment>
- Fixed Asset Investment: Enterprise and Work Type (and its Period on Period Change table): <https://www.ceicdata.com/en/china/fixed-asset-investment-enterprise-and-work-type/fixed-asset-investment-ytd>
- Fixed Asset Investment: Industry: Period on Period Change: <https://www.ceicdata.com/zh-hans/china/fixed-asset-investment-industry-period-on-period-change/cn-fai-yoy-ytd-hightech-industry-service>
- Fixed Asset Investment: Source and Use of Fund: <https://www.ceicdata.com/en/china/fixed-asset-investment-source-and-use-of-fund/fai-source-of-fund-yoy-ytd>
- Railway Industry Financial Data: <https://www.ceicdata.com/en/china/railway-industry-financial-data/cn-railway-fixed-asset-investment-ytd>
- Real Estate Investment: Monthly Summary: <https://www.ceicdata.com/en/china/real-estate-investment-monthly-summary>
- Commodity Building: Floor Space Sold: Monthly: <https://www.ceicdata.com/en/china/commodity-building-floor-space-sold-monthly>
- 70 Medium & Large-Sized City Property Price Index: PY=100: New Constructed Commodity Residential: <https://www.ceicdata.com/en/china/70-medium--largesized-city-property-price-index-py100-new-constructed-commodity-residential>
- 70 Medium & Large-Sized City Property Price Index: Previous Month=100: New Constructed Commodity Residential: <https://www.ceicdata.com/en/china/70-medium--largesized-city-property-price-index-previous-month100-new-constructed-commodity-residential>
- 70 Medium & Large-Sized City Property Price Index: Average: by City Tier: <https://www.ceicdata.com/en/china/70-medium--largesized-city-property-price-index-average-by-city-tier>
- Electricity Consumption: by Industry: <https://www.ceicdata.com/en/china/electricity-consumption-by-industry/cn-electricity-consumption>
- Energy Production: <https://www.ceicdata.com/en/china/energy-production>
- Railway Freight Traffic: <https://www.ceicdata.com/en/china/railway-freight-traffic>
- Highway Freight Traffic / Highway Industry Overview: <https://www.ceicdata.com/en/china/highway-freight-traffic>
- Waterway Freight Traffic: <https://www.ceicdata.com/en/china/waterway-freight-traffic>
- Freight Carried: <https://www.ceicdata.com/en/china/freight-carried>
- Research and Development Expenditure: <https://www.ceicdata.com/en/china/research-and-development-expenditure>
- Value Added of Core Industries of Digital Economy: <https://www.ceicdata.com/en/china/value-added-of-core-industries-of-digital-economy/cn-value-added-of-core-industries-of-digital-economy>
- E-commerce: Market Size of Transaction: <https://www.ceicdata.com/en/china/ecommerce-market-size-of-transaction>
- Gross Domestic Product: Purchasing Power Parity (World Bank WDI, in CEIC Global Database): <https://www.ceicdata.com/en/china/gross-domestic-product-purchasing-power-parity>
- CEIC indicator page: China Real GDP Growth: <https://www.ceicdata.com/en/indicator/china/real-gdp-growth>
- CEIC indicator page: China Reserve Requirement Ratio: <https://www.ceicdata.com/en/indicator/china/reserve-requirement-ratio>
- CEIC indicator page: China Current Account Balance: <https://www.ceicdata.com/en/indicator/china/current-account-balance>
