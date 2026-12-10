# E&F-II Economic Monitor (React)

A React 19 dashboard of India's top economic indicators for the Economics and Finance II Division. GDP growth and CPI inflation are pulled from MoSPI's official API; the other indicators come from a sheet the team updates after each official release.

## What's inside

| Path | What it does |
|---|---|
| `src/board/` | The board as React components: `EconomicBoard` (page shell and routes), `Rail`, `Ledger`, `Lead`, `Chip`, `TrendChart`, `Sparkline`, the pages in `pages/` (overview, theme, indicator, sources), plus `board.css` |
| `scripts/build_indicators.py` | Pulls GDP and CPI from MoSPI, merges the manual sheet, writes `public/data/indicators.json` |
| `data/manual-indicators.csv` | The team's sheet, one row per release |
| `backend/indicators_router.py` | Optional FastAPI route serving the same JSON at `/api/indicators` |
| `.github/workflows/refresh-and-deploy.yml` | Optional daily refresh and GitHub Pages deployment |
| `fixtures/` | MoSPI responses saved on 4 Nov 2026, for testing without network access |

No chart library is used; charts are plain SVG, so the only runtime dependencies are React and React DOM.

## Run it locally

```bash
npm install
pip install -r requirements.txt
python3 scripts/build_indicators.py      # pulls MoSPI and writes public/data/indicators.json
npm run dev                              # opens the board at http://localhost:5173
```

The repository ships with an `indicators.json` built from today's MoSPI figures, so `npm run dev` works even before the first live pull.

## Updating the manual figures

Add a new row to `data/manual-indicators.csv` for each new release. Keep the older rows: the board shows the latest row per indicator and uses the rest for trend lines.

| Column | Example | Notes |
|---|---|---|
| `id` | `gst_gross` | Must match an id in `META` inside `build_indicators.py` |
| `period` | `Nov 2026` | As shown on the board |
| `date` | `2026-11-30` | End of the period, used for ordering |
| `value` | `2.18` | Number only |
| `compare_value`, `compare_period` | `1.70`, `Nov 2025` | The comparison stated in the release (year ago, previous month, and so on) |
| `source`, `source_url`, `released` | | Shown in the monitor table |
| `entered_by` | `Priya` | Who added the row |

Then rerun `python3 scripts/build_indicators.py` (or push the change if you use the GitHub workflow, which rebuilds automatically).

## Live MoSPI series

Pulled on every build from MoSPI's API (api.mospi.gov.in): real GDP growth (National Accounts, 2022-23 base), CPI inflation (2024 base; months before January 2026 use the published 2012-base figures from the RBI file), WPI inflation and WPI food inflation (2022-23 base, computed year on year from the index), and the PLFS monthly unemployment rate (age 15+, rural and urban, current weekly status). Each series falls back to its last good copy on its own if MoSPI fails.

## Downloading the data

Every build also writes `public/data/indicators.csv`: every reading behind the board, one row per indicator and period. The dashboard links to it as "Download all data (CSV)".

## Updating the RBI figures (one file)

Most money, rates and external-sector indicators come from RBI's Database on Indian Economy (DBIE), "Macro-economic Indicators" download, saved as `data/rbi/macro-indicators.xlsx`. To update them, download a fresh copy from https://data.rbi.org.in, replace that file on GitHub (Add file, Upload files, same name), and commit. The site rebuilds in about two minutes.

`scripts/rbi_dbie.py` finds each column by its header text, never by position. If RBI renames a column, that series is skipped and listed in the build log rather than filled with the wrong numbers.

Deliberately not used from that file: the IIP column (it splices the 2011-12 and 2022-23 bases without a marker), "Gross External Debt Position" (no unit, and it halves between Sep and Dec 2025), WPI and CPI on old bases, and the ready-made deposit ratios that stop in 2025.

Where the team sheet has a newer figure from the same release (for example Commerce's trade data a month ahead of RBI's table, or RBI's published credit growth), the sheet's figure is used for that month and the RBI file supplies the history.

## Crude oil, GST, core inflation and real rates (automatic)

- `scripts/ppac_crude.py` reads PPAC's Indian basket crude price (US$ a barrel, monthly average) from the endpoint behind PPAC's price page. PPAC publishes no monthly figures for 2022-23, so that year is a gap. The board also shows the price in rupees (US$ price times the RBI reference rate).
- `scripts/gst_reports.py` reads the GST portal's news feed, downloads each new GSTN monthly revenue report (PDF) and takes gross, domestic and import GST with the year-ago figures.
- Bank credit by sector is read from RBI's monthly "Sectoral Deployment of Bank Credit" release by `scripts/rbi_releases.py`.
- Core CPI (excluding food and household fuel) is computed in `build_indicators.py` from MoSPI's component indices and MoSPI's basket weights (2024 base: food and beverages 36.75%, electricity, gas and other fuels 5.489%; 2012 base: 45.863% and 6.843%). Nominal GDP growth and the implied GDP deflator come from MoSPI's quarterly national accounts. Real interest rates are the repo rate and 10-year G-sec yield minus CPI inflation.

## Direct taxes (CBDT Time Series Data, updated once a year by hand)

`scripts/direct_taxes.py` reads CBDT's "Income Tax Department Time Series Data" PDF and writes `data/direct_taxes.json`. The board shows, by financial year from 2000-01: net collections (corporate, non-corporate and total), gross collections before refunds, direct tax to GDP, direct taxes' share of total tax revenue, buoyancy and the cost of collection; and from 2013-14: return filers, returns filed and taxpayers. They have their own section in the sidebar, Direct taxes (`#/direct-taxes`, `src/board/pages/DirectTaxPage.jsx`), which also shows collections by mode of payment, return filers and taxpayers by category, and the state and UT table for every year (table 1.2). The page reads the full tables from `public/data/direct-taxes.json`, which `build_indicators.py` copies from `data/direct_taxes.json`.

The script checks the PDF against itself before using it: the three parts of collections must add to the total, the totals in tables 1.1, 1.3, 1.4 and 1.6 must agree, the direct tax to GDP ratio must match its own numbers, and the states must add to the state sub-total. If a check fails, the board keeps the last good figures. One small inconsistency in CBDT's own table 1.5 (2017-18, Rs 257 crore) is recorded in the JSON rather than treated as an error.

**Updating it.** CBDT publishes a new edition each year at https://www.incometaxindia.gov.in/en/miscellaneous-communications?categoryId=13540090. That site refuses automated downloads, so:

1. Download the new PDF in your browser.
2. On GitHub, open `data/uploads/direct-taxes/`, choose Add file, Upload files, and commit. Any file name works; keep the old file.
3. The site rebuilds in about two minutes. The script picks the edition whose cover reads the latest "Financial Year 2000-01 to YYYY-YY".

**This year so far (CBDT's in-year releases).** CBDT also releases "Direct Tax Collections for F.Y. ... (as on DD.MM.YYYY)" several times a year (for example https://www.incometaxindia.gov.in/documents/d/guest/direct_tax_data_14_10_2026-pdf): gross collections, refunds and net collections by corporate tax, non-corporate tax, securities transaction tax and other taxes, against the same date a year earlier. Download each one in your browser and upload it to `data/uploads/direct-taxes/collections/` (any file name). The script reads every file there, keeps one snapshot per date, and checks that the parts add up, that net equals gross minus refunds, and that CBDT's printed growth rates match. The newest appears at the top of the Direct taxes page and as the indicator "Net direct tax collections, this year so far". In these releases securities transaction tax is shown on its own; the annual series counts it within non-corporate tax.

Things to know: the latest year is provisional; states are assigned by the taxpayer's address on record, so states with large head offices dominate; "non-corporate" tax is mainly personal income tax but also includes firms, trusts and securities transaction tax; taxpayers are counted by assessment year.

## How the board is arranged

The sidebar (`src/board/Rail.jsx`, labels in English and Hindi) has six groups:

- **Overview:** Dashboard (`#/`), with an "In depth" row of cards that lead to the pages below, each with one current figure (`src/board/DeepDives.jsx`); The economy at a glance (`#/glance`, the heat map).
- **Economy by theme:** the seven theme pages (`#/theme/<slug>`), with Direct taxes (`#/direct-taxes`) under Government finances. The Prices and inflation page also carries "What is driving inflation" (the CPI split and spending divisions).
- **Trade:** Exports, Imports, Trade balance, Import dependence.
- **States:** State profiles (`#/states`): a card for every state and union territory with CPI inflation, exports and direct taxes, the state inflation map, and links to exports by state (`#/states/exports`) and direct taxes by state. Each state's page (`#/states/<slug>`) opens with its inflation, rural and urban inflation, direct taxes and export rank, then its exports in detail. State names from MoSPI, CBDT and DGCI&S are matched with `src/board/stateKey.js`.
- **Analysis and outlook:** Discoveries (`#/discoveries`, below), a hub (`#/analysis`) and three pages: Forecasts and track record (`#/forecasts`), How indicators move together (`#/relationships`), Taxes and growth (`#/tax-growth`). They are views of one component (`AnalysisPage.jsx`, prop `view`), which also renders the inflation section embedded on the Prices page and the state map on the States hub.
- **Reports and data:** Sources and notes.

Every page ends with "Related pages" links (`src/board/Related.jsx`). On phones the sidebar becomes one row that scrolls sideways.

## Trade Watch (#/trade-watch), automatic quarterly trade data

India's trade by financial-year quarter, built every day without manual downloads:

1. `scripts/fetch_tradestat.py` downloads monthly data from the Commerce Ministry's Export Import Data Bank (tradestat.commerce.gov.in, "meidb" pages) for every quarter-end month (June, September, December, March) since June 2023: India's total, every HS 2-digit chapter, every HS 8-digit line (about 10,000 per flow), every partner country, and for the latest seven quarter-ends the 15 largest partners by chapter. Each file in `data/tradestat/<flow>/<YYYY-MM>.json` holds, per line, the month a year earlier, the month, and April-to-month of the previous and current financial year (US$ million). Product names are in `data/tradestat/names.json`.
   - Manners: identifies itself as "NITI-EF2-dashboard/1.0", waits 2.5 seconds between requests, fetches each month once, and fetches a provisional "(F)" month again after 20 days until the portal marks it revised "(R)". The portal's robots.txt allows all agents. Each query gets a fresh form token, as a browser does.
   - Safety: a month is saved only if its chapters and its countries each add up to its total (within 1%) and the total agrees with the board's own monthly figure (RBI/Commerce) within 2%; otherwise the last good file is kept and a warning printed. A month the portal has not published yet (it returns zeros) is skipped.
   - The portal's form field names are listed in `FORMS` at the top of the script; if the Ministry redesigns the pages, that is where to look.
2. `scripts/build_trade_watch.py` turns them into quarters (`public/data/tradewatch.json`): a quarter is the April-to-date total at its last month minus that at the previous quarter-end; the year-earlier quarter uses the revised previous-year columns. For each quarter: totals and balance, services (RBI, from the board's indicators), every chapter with its contribution to growth, partners and the biggest partner changes, the largest HS 8-digit products and the biggest movers among all lines, and the largest partners by chapter.
3. `scripts/build_trade_watch_doc.py` writes a draft report in Word for the latest two quarters (`public/data/tradewatch/Trade_Watch_<quarter>_draft.docx`: overview, key figures, charts, sector, partner and product tables, an empty thematic section, sources), offered for download on the page.

**Thematic sector.** `data/tradewatch_theme.json` names the quarter's theme: `quarter` (for example `fy27-q2`), `name` (and `name_hi`), the HS `chapters`, an optional `inputs` block (HS 4-digit headings of key imported inputs, shown with their main supplier from the import dependence data), and `why` (and `why_hi`), the reason it was chosen. The builder computes the theme for every quarter (chapters, markets among the 15 largest partners, HS 8-digit products and movers, inputs), the page shows it, and the Word draft writes its section for the named quarter, leaving global context, competitiveness and way forward for the team. Q2 FY27's theme, pharmaceuticals, was chosen from the data: exports +1.3% against +22.7% for all exports, the US (32% of the sector) buying less, and drug ingredients mostly from China.

The page (`src/board/pages/TradeWatchPage.jsx`) has a quarter selector, headline figures, a written summary in English and Hindi, exports and imports by quarter, what drove growth by product group, markets and suppliers, what each large partner buys or sends, products and movers, CSV downloads and print. All three scripts run in the daily workflow after the trade steps.

## Visual features added in November 2026

- **Indicator pages** (`#/indicator/<id>`): time-range buttons (1Y, 3Y, 5Y, All) on the trend chart; the RBI's 2 to 6% tolerance band on the CPI charts (`TrendChart` takes `band` and `controls`); a "where today sits" gauge with the highest, lowest, average and year-ago readings; a year-by-month heat grid for monthly series; the release table shows the latest 12 with a button for the rest.
- **Trade overview** (`#/exports`, `#/imports`): a treemap of all product groups, sized by value and coloured by change on the year before, each box linking to its group page; and a rank chart of the ten largest partners across the full years, with places gained or lost (`src/board/trade/TradeVisuals.jsx`, squarified layout written in the file, no chart library).

## Product groups (HS 2-digit chapters)

`scripts/build_chapters.py` (daily, after the trade files) writes `public/data/trade/{exports,imports}/chapter/<hs2>.json`, and the same under `fy/` for financial years. Each file has the chapter's value by year, India's total, the other direction's value (for the balance), every partner country (top 40 plus "All other", summed from the per-country files, so it covers every product), each state's exports in the chapter (calendar-year exports only), and the HS 4-digit headings and HS 8-digit lines that are among the 300 published products, with the share of the chapter they cover. Heading names are in `scripts/hs4_names.py`.

Pages: `#/exports/chapter` and `#/imports/chapter` list all 98 groups; `#/exports/chapter/71` (for example) shows one group: value by year, exports against imports and the balance, partners, states, headings and products. The "By product group" lists on the trade and country pages link to these pages, and every product page links to its group. Growth of more than 900% is shown as a multiple ("12×"), and from a near-zero base as "from near zero".

## Discoveries (#/discoveries)

`scripts/build_insights.py` runs every day after the other scripts and mines all the published data for findings: streaks (a monthly series moving the same way for 6 months or more), records (against at least two years of history, only for rates, growth and ratios), the CPI crossing the RBI's 6% upper tolerance limit, widening gaps (rural against urban CPI, credit against deposits), supplier switches in large imports, partner countries with the largest gains, lost export markets, the largest deficit and surplus, sectors (HS chapters) that flipped between surplus and deficit, products whose January to August 2026 trade already exceeds all of 2025, boom-and-bust products, products that all but stopped, states gaining or losing share of exports, the spread of state inflation and the concentration of direct taxes by state. Each finding is scored by how unusual and how large it is and written to `public/data/insights.json` as structured facts; `src/board/pages/discoveriesText.js` turns them into sentences in English and Hindi, so every number traces back to the file. The page (`DiscoveriesPage.jsx`) shows the six highest-scoring findings, then the rest with a theme filter; each card has a small chart, its source, a link to the full data and a Copy button that copies the sentence with its source. The dashboard shows the top three in a "Found in the data today" band (`src/board/Spotlight.jsx`).

Safeguards: products whose HS code changed inside the compared period are skipped (a recoding looks like a collapse in the old code); "All other" and "Unspecified" are never countries; a supplier switch needs the new supplier at least 5 points ahead; part years are never compared with full years except to say they have already passed them. Readable product names (English and Hindi) for messy DGCI&S descriptions are in `NICE` at the top of the script; others fall back to the official text.

## Import dependence (#/dependence)

`scripts/build_dependence.py` writes `public/data/trade/dependence.json`, shown on the **Import dependence** page (`src/board/pages/DependencePage.jsx`, sidebar under Merchandise trade). For every imported HS 8-digit product and year it works out the main supplier country's share, the Herfindahl index of concentration and the number of supplier countries, and summarises the imports of products where one country supplies more than half (by year, by main supplier and by sector). It also compares three chains of imported inputs and exported products (phone parts and smartphones; solar cells and modules; drug ingredients and medicines), lists products where the main supplier's share has risen by 10 points or more since 2022 (at least US$ 0.5 bn of imports, no code change in between, chapter 98 project imports left out), and has a filterable product explorer with each product's supplier mix by year. English and Hindi (country and sector names in `src/board/pages/dependenceText.js`; product descriptions stay in DGCI&S's English); CSV on every chart.

Coverage: run on its own (and in the daily workflow) it uses the 300 product files the trade pages publish, about three quarters of the import bill. When the full DGCI&S import files are processed (`trade_pipeline.py` or `build_trade.py imports.csv.gz imports`), `build_trade.py` rebuilds it from every product, and the smaller version never overwrites that (unless `--force`). Country is the country of consignment, not always where goods were made.

## Forecasts and relationships (Analysis page)

`scripts/build_models.py` runs daily after the data refresh and writes `public/data/models.json`, shown on the **Forecasts and relationships** page (`#/analysis`, `src/board/pages/AnalysisPage.jsx`, charts in `src/board/pages/analysisCharts.jsx`). The page opens with a strip of the main findings, each linking to its section.

The whole page is written in English and Hindi (the Hindi strings for labels that come from the data are in `src/board/pages/analysisText.js`; the sentences are in the components, because the board's phrase translator cannot handle sentences built from live numbers). Every chart has a **CSV** button that saves its numbers (UTF-8 with a byte order mark, so Excel shows ₹ and Hindi correctly).

- **The economy at a glance.** A heat map of 69 indicators: each tile shows where the latest reading sits among the indicator's own earlier readings on the board (a percentile), coloured worse or better than usual by the indicator's direction (purple, by how unusual, when it has none), with a sparkline. Series that grow with the economy (money values, counts, prices) are compared as growth on a year earlier. A switch shows only the indicators in their top or bottom 10% (the default on phones).
- **Live forecast record.** `data/forecast_log.json` keeps every forecast once, by series and the last month of data it used, with the simple rule's forecast made at the same time; each daily run scores saved forecasts against the actual figures as they appear (inside the 80% range or not, model or rule closer). The workflow commits the log.

- **Short-term outlook.** Small ARIMA models (seasonal ARIMA on logs for monthly values with a calendar pattern) for CPI and core inflation, credit, deposit and money growth, exports, imports, GST, the rupee and the 10-year yield. Each is tested first: re-fitted at each of the last 24 months and compared with a simple rule (no change for rates; the same month last year scaled by recent growth for seasonal values). A forecast is shown only if the model beats the rule one and three months ahead; every test result is shown either way. At present only GST collections pass. A track record chart shows the forecasts the model would have made during testing (1 or 3 months ahead) against what happened and against the simple rule.
- **What is driving inflation.** Headline CPI inflation split into the contributions (percentage points) of food and beverages, household fuel and everything else: weight × (component index now − a year ago) ÷ all-items index a year ago, using MoSPI's basket weights (2012 base to December 2025, 2024 base from January 2026). The indices come from `data/cpi_components.json`, which `build_indicators.py` writes during its core CPI fetch (last good copy kept if MoSPI fails), together with the latest two months of inflation in each of the 12 spending divisions of the 2024-base CPI. It also keeps CPI inflation by state and union territory (combined, rural and urban, latest two months), drawn as a tile map; food inflation by state is not fetched because MoSPI's API returns every food item with it (about 100 pages at 30 seconds each).
- **Relationships.** Each pair is drawn as two lines over time (own scales), with a switch that slides the leading series forward by its best lead so the lines can be seen to line up; the correlations at leads and lags of up to 12 months for pairs with an economic reason to be linked, on annual growth or change, with the 95% chance band, a plain-language verdict, and a flag when the clearest link runs opposite to what economics expects (a shared cycle, not cause and effect). Plus a correlation table of the main monthly series.
- **Tax elasticity.** Log-log regressions of CBDT's net, corporate and non-corporate collections on nominal GDP, 2000-01 onwards and 2014-15 onwards, with 95% ranges, drawn as a log-log chart with both fitted lines.
- **Is this year on track?** The latest CBDT in-year release (net, corporate, and non-corporate including STT, since CBDT's annual non-corporate figure includes STT) against elasticity × nominal GDP growth. The growth starts at the average of this financial year's quarters (MoSPI) and can be changed with a slider.

Data: the board's series plus RBI DBIE's full monthly history from 2017-18; CPI joins the 2012 and 2024 bases (two single missing months in RBI's 2012-base file are filled by interpolation for fitting). These are statistical summaries, not official projections. Requires `statsmodels`.

## The division's indicators workbook

`data/uploads/india-economic-indicators.xlsx` holds history compiled from official releases, each value cited on its Sources sheet: bank credit by sector, gross GST, the Centre's fiscal deficit and capital expenditure (% of budget estimate), IIP on the 2022-23 base, HSBC PMIs and the current account (% of GDP). `scripts/econ_workbook.py` reads it on every build. To update, replace the file with a newer version of the same layout and push; a reading typed into `data/manual-indicators.csv` that is newer than the workbook takes over the latest point.

## Services trade, remittances and the balance of payments (automatic)

`scripts/rbi_releases.py` reads three RBI press-release series from www.rbi.org.in: the monthly data on India's international trade in services, the quarterly "Developments in India's Balance of Payments" (with remittances from its text), and RBI's monthly balance of payments (from April 2026). Each release is parsed once and kept in `data/rbi_releases.json`; the daily workflow fetches only new ones, and later releases replace revised figures. Run it with `--full` to rebuild the whole history. RBI's document server (rbidocs) is not used: it answers scripts with a browser check.

## Household inflation expectations and capacity utilisation (automatic)

The same script reads RBI's "Forward Looking Surveys" bundle, released with each monetary policy statement, and follows its links to two surveys:

- **Inflation Expectations Survey of Households (IESH)**, bi-monthly, about 6,000 urban households in 19 cities. The board shows the median current inflation perception and the median expectation three months and one year ahead (Table 3), compared with the previous round, as RBI does. Households' numbers run well above measured CPI inflation, so read the direction, not the level.
- **Order Books, Inventories and Capacity Utilisation Survey (OBICUS)**, quarterly, about 1,000 manufacturing companies, published about three months after the quarter ends. The board shows capacity utilisation as reported (compared with the same quarter a year earlier, because it peaks every January to March) and RBI's seasonally adjusted figure (compared with the previous quarter; published from Q4 2022-23).

History goes back to December 2018 for IESH and July-September 2018 for OBICUS. Columns are found by their headings, because the OBICUS table layout changed in 2023.

## Calendar years and financial years in the trade pages

The partner, product and state detail on the trade pages is by **calendar year** (January to December), because the DGCI&S downloads give January-to-December totals and cannot be regrouped into April-to-March.

**India's total exports, imports and balance by financial year** (April to March, from 2018-19) appear on the exports, imports and trade balance pages. `scripts/build_indicators.py` sums them from the monthly series (RBI DBIE's full history, with the newest month from Commerce's release) into `public/data/trade/fy_totals.json`. The current year is shown as a part year (for example "2026-27 Apr-Sep") and compared with the same months a year earlier. The sums match Commerce's published annual totals (for example exports of US$ 437.07 bn in 2023-24).

**Exports, imports and the trade balance are available by calendar year and by financial year.** Each of the three trade pages opens with a choice, "Calendar year (January to December)" or "Financial year (April to March)"; the choice carries across the three pages for the visit. Financial-year files live in `public/data/trade/fy/`: 2021-22 to 2025-26 and 2026-27 April to August for both exports and imports. Full years match India's official financial-year totals exactly (exports US$ 422.00 to 441.45 bn; imports US$ 613.05 to 775.71 bn), and April to August 2026 matches the monthly figures to within 0.1%. Exports by state are calendar-year only.

To add or refresh financial-year data, put every .xls file of the April-to-March downloads for one flow in one folder and run:

```bash
python3 scripts/trade_combine.py path/to/fy_xls exports_fy.csv.gz "2026-27 Apr-Aug"
python3 scripts/build_trade.py exports_fy.csv.gz exports public/data/trade/fy
```

`trade_combine.py` reads both kinds of DGCI&S download: "data query" files with "April, YY To March, YY" headings (one year each), and "yearly time series" files, which can hold several years side by side ("2022-23 Value($)", "2023-24 Value($)", ...). The last argument names the part year; check it against the monthly totals, because the yearly time series heading does not say which months it covers. `build_trade.py` treats "2023-24" as a full year and anything with more text as a part year. Build calendar and financial years separately; the script refuses to mix them.

## Exports by state of origin (DGCI&S)

The page **Merchandise exports by state** (`#/states`, one page per state at `#/states/<state>`) is built from DGCI&S's "State of Origin" export data: HS 8-digit by state and country, calendar years 2021 to 2025 and 2026 Jan-Aug. The raw downloads (about 600 .xls files, 1.25 GB) stay in Google Drive (Archive.zip); only the summaries in `public/data/trade/states.json` and `public/data/trade/state/` are committed.

To rebuild after adding a year: download the year from the DGCI&S data bank (State of Origin, all commodities, all countries, cumulative January to December) into its own folder next to the others, then run

```bash
pip install xlrd
python3 scripts/build_state_trade.py path/to/folder-with-one-subfolder-per-year --partial "2026 Jan-Aug"
```

The `--partial` label is required for a year whose December column is empty; check it against Commerce or RBI cumulative exports (2026 Jan-Aug matched RBI to within 0.6%). The script refuses gaps in the file numbering and repeated rows, and prints how each year's state total compares with India's total from `public/data/trade/exports.json`.

Things to know when reading the page:

- **Why the state figures do not match India's total** is explained on the page itself, in a note with the evidence for each affected year (the new codes are zero in every state; the rest of each product group is close to India's figures; "State not specified" did not absorb the gap) and an estimate of which states the missing value belongs to. Each affected state's page carries its own note with its estimated missing amount. These estimates are shown as notes only; the figures themselves are DGCI&S's, unadjusted.
- **New tariff codes appear a year late.** DGCI&S's state database leaves out 8-digit codes in the year India creates them (smartphones in 2022, gold jewellery in 2023, rice in 2025), so those years fall US$ 9 to 12 bn short of India's total; other years agree within about 0.5%. The page lists the missing codes, marks affected growth rates "code revised", and names the states likely to be understated (for 2025: the rice-exporting states).
- **State of origin** is the state exporters declare on the shipping bill as where the goods were produced, not the port of export. About 1% of exports have no state declared ("State not specified").
- DGCI&S spells some states differently across years (for example "UTTARANCHAL", "CHATTISGARH", "DAMAN & DIU"); the script joins them under one name. Dadra and Nagar Haveli and Daman and Diu are combined throughout.

## Updating the trade data (DGCI&S, HS 8-digit by country)

Three pages are built from DGCI&S data bank downloads (commodity at HS 8-digit by country, US$): Exports (`#/exports`), Imports (`#/imports`) and Trade balance by partner (`#/balance`). The raw .xls files are large and stay in Google Drive ("Export Data" and "Import Data"); only the summarised JSON in `public/data/trade/` is committed.

1. Keep each release in a new dated folder under `data/trade/raw/`, with separate `exports/` and `imports/` subfolders. Preserve old folders when DGCI&S revises a figure. Add `metadata.json` with the exact covered period and official totals:

   ```json
   {
     "period": "2026 Jan-Aug",
     "official_totals": {
       "exports": {"2026 Jan-Aug": 278000000000},
       "imports": {"2026 Jan-Aug": 470000000000}
     }
   }
   ```

2. Download the slices from DGCI&S (each query is capped at 10,000 rows, so a year comes in many files) into those flow folders. The raw download itself is still manual until DGCI&S provides a stable unattended endpoint or approved credentials.
3. Run the validated pipeline. It checks nonempty files, headers, numeric columns, duplicate rows, and reconciliation against the official totals before replacing the published JSON:

   ```bash
   pip install -r requirements.txt
   python3 scripts/trade_pipeline.py --release-dir 2026-11-10
   ```

4. Commit the new raw snapshot and `public/data/trade/`. The workflow also runs this pipeline on a manual Actions run; enter the release folder and period label when needed. A failed validation leaves the previous published JSON untouched.

Check the printed totals against RBI's monthly exports and imports before committing: they match RBI to the decimal for every full year.

Things to know when reading the pages:

- Part years are shown but never compared with full years.
- A calendar year with no files is shown as "awaiting", never as zero, and the year after it shows no change on the year before. Upload the year's files and rerun steps 2 to 4 to fill it.
- India revises 8-digit tariff lines from time to time (smartphones got their own code in 2022, gold jewellery was recoded in 2023, rice in 2025). The build flags those lines and the page shows "code revised" instead of a growth rate that would not be like for like.
- Imports are by country of consignment, so goods shipped through hubs such as the UAE, Singapore or Hong Kong are credited to the hub.

## Option A: add it to your existing FastAPI and React app

1. Copy `src/board/` into your frontend and render `<EconomicBoard source="/api/indicators" />` on whichever route you want.
2. The board uses address fragments (`#/indicator/gdp`) for its pages, so it will not clash with your app's router unless that router also uses `#` addresses.
3. Copy `scripts/`, `data/` and `backend/indicators_router.py` into your backend, then add `app.include_router(indicators_router)`.
3. The route caches results for six hours. `POST /api/indicators/refresh` forces a fresh pull after someone edits the sheet.

The board reads the theme from `--eb-*` CSS variables, so you can match your app's colours by overriding them on `.eb`.

## Option B: host it free on GitHub Pages

Anyone can open the link in a browser with no login.

1. Push this folder to a GitHub repository.
2. In the repository settings, under Pages, set the source to GitHub Actions.
3. The workflow then runs daily at 18:00 IST and whenever the sheet changes: it pulls MoSPI, commits the refreshed JSON, builds the site and publishes it.

Note that a GitHub Pages site on a free account is public. Keep internal or pre-release figures out of the manual sheet if you use this option.

## Things to know

- The MoSPI fetch was written against MoSPI's published API specification and tested here against saved responses only, because this build environment cannot reach `api.mospi.gov.in`. Check the first live run's output.
- MoSPI's server needs an older TLS setting, which the script enables. Certificate checking stays on; set `MOSPI_INSECURE=1` only if your network breaks the certificate chain.
- If MoSPI is unreachable, the script keeps the last good GDP and CPI figures, marks them stale, and the board shows an amber status.
- IIP is manual because MoSPI's API still serves the old 2011-12 base while the official series moved to 2022-23 in June 2026.
- The rupee rate and 10-year G-sec yield in the sheet are market closes reported by Business Standard, not the FBIL reference rate.

## Reform Evidence Board (`reform.html`)

A second, separate board for the Governance and Reforms Division: outcome evidence for regulatory and governance reform. Once deployed it is at `<site>/reform.html`. It covers rule-making (regulator consultations), ease of living (public grievances), doing business (MSME registrations), governance scores, and justice and dispute resolution (courts, insolvency); the E&F-II Economic Monitor is unchanged. It complements the Samiksha portal (which tracks reform implementation) and does not duplicate it.

| Section | Source | How it updates |
|---|---|---|
| Governance scores | World Bank Worldwide Governance Indicators, API source 3 (`GOV_WGI_*.SC`, 0 to 100 scale from the 2025 methodology revision, with 90% intervals) | Automatic, daily check; the World Bank updates once a year |
| Courts | National Judicial Data Grid: district courts (`njdg_v3`) and High Courts (`hcnjdg_v2`) | Automatic, daily; each run adds a dated row to `data/reform/njdg-snapshots.csv`, so a pendency trend builds up |
| Insolvency | IBBI quarterly newsletter data annex (the `.xlsx` on ibbi.gov.in/publication), Tables 1, 2, 6 and 8 | Automatic; picks up each new quarter's file on its own |
| Jan Vishwas milestones | `data/reform/milestones.csv`, hand-kept, one official link per row (PRS, Gazette) | Add a row and push |
| Regulator consultations | The consultation and draft listing pages of SEBI, RBI, TRAI and IRDAI (latest 12 from each) | Automatic, daily; one regulator failing keeps its previous items |
| Public grievances | DARPG's CPGRAMS dashboard (`pgportal.gov.in/darpgdashboard`): received, disposed and pending by age, per ministry and per State/UT, year to date | Automatic, daily |
| MSME registrations | Ministry of MSME dashboard, state-wise Udyam registrations and Udyam Assist Platform enterprises | Automatic, daily; each run adds a row to `data/reform/msme-snapshots.csv` |

```bash
python3 scripts/build_reform.py              # all sources
python3 scripts/build_reform.py --only ibbi  # one source
npm run dev                                  # then open http://localhost:5173/reform.html
```

Things to know:

- **Text matching, not positions.** IBBI tables and NJDG figures are found by their labels. If a publisher changes a label, that source is marked stale on the page (with the last good figures kept) and the build log says what it could not find.
- **Checks built in.** NJDG civil plus criminal must equal the total; IBBI's printed recovery percentage must agree with its own amounts. A mismatch fails that source rather than showing a wrong figure.
- **IBBI percentages are IBBI's.** Recovery as a share of fair value is computed by IBBI over the cases where fair value was estimated (1,359 of them as on 30 June 2026), so the board shows IBBI's printed figures rather than dividing totals.
- **World Bank scores are perception-based.** The page says so, and marks a change as significant only when the 90% intervals do not overlap, as the World Bank recommends.
- **MSME dashboard certificate.** That server leaves out its intermediate certificate. The script fetches it from the issuer (GlobalSign) and verifies the full chain; certificate checking is never switched off.
- **Consultation status.** Only TRAI's list says whether a consultation is open, so only TRAI items carry an "Open for comments" tag. For SEBI, RBI and IRDAI the last date for comments is inside each paper.
- **Company incorporations (MCA)** are not included: MCA's website refuses automated reading, and the board respects that.
- **Not yet included:** Supreme Court pendency (its data grid is on a different host), the WJP Rule of Law Index (its site blocks automated reading; would need manual entry), and the Jan Vishwas decriminalisation register.
- **Network.** If you run the build in a restricted environment, it needs `api.worldbank.org`, `ibbi.gov.in`, `njdg.ecourts.gov.in`, `pgportal.gov.in`, `dashboard.msme.gov.in`, `secure.globalsign.com`, `www.sebi.gov.in`, `www.rbi.org.in`, `www.trai.gov.in` and `irdai.gov.in`. GitHub's runners are outside India; if NJDG ever refuses them, the board keeps the last good reading and shows it as stale.
