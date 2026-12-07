---
name: gmail-wealth-investment-analysis
description: Monthly and multi-year global wealth, live mark-to-market drawdown backtest (defaulting to Vested-Only drawdown excluding unvested RSU), portfolio rebalancing, and income-vs-spending analysis across 7 asset channels (Gmail bank, brokerage & insurance PDFs plus uploaded Firstrade, Morgan Stanley, and TDCC 集保e存摺 screenshots), delivered as a 4-tab interactive HTML dashboard with stratified TWD bank cash vs. overseas USD brokerage cash, filterable Raw Data, What-If price/FX simulator, CSV export, and 3-bucket cash planner. Use for monthly wealth updates, net worth tracking, drawdown backtests, interactive financial dashboards, or income-vs-spending analysis.
---
# Monthly Global Wealth, Drawdown Backtest & Interactive Dashboard Analysis

Consolidate all domestic bank deposits, Taiwan securities, paid-up savings insurance policies, overseas US brokerage holdings, and employee equity (RSU/ESPP) into a verified 7-channel global net-worth, live mark-to-market drawdown, and rebalancing **interactive HTML dashboard with filterable Raw Data and CSV export**, plus optional multi-year income, non-card cash spending, and proxy-reimbursement reconciliation.

## When to Use

- User runs a monthly or periodic global net-worth checkup across Taiwan and US accounts.
- User asks to analyze bank consolidated statements (台新、永豐銀行、玉山銀行 綜合對帳單), securities monthly statements (永豐金證券月對帳單), or Fubon Life savings insurance notices (富邦人壽保單狀況一覽表／增值回饋分享金通知).
- User uploads Firstrade, Morgan Stanley at Work PDFs, or **集保e存摺 (TDCC)** bank/securities screenshots to update or integrate with Gmail assets.
- User asks for a peak-to-now drawdown backtest, live mark-to-market valuation, hidden tech/semiconductor concentration check, rebalancing planner, or an interactive Raw Data dashboard.
- User asks for an annual or multi-year income vs. cash/card spending and proxy-reimbursement view (cross-referencing `gmail-credit-card-bill-summary`).

## Steps

### 1. Upfront Monthly Reminder & Password Check (Run First Every Month)

Before pulling Gmail statements for a monthly wealth checkup, **always remind the user** to prepare the two login-only overseas PDFs and confirm the domestic PDF password:

1. **Remind user to download & upload overseas PDFs** (if not already attached in the current turn):
   - **Firstrade** (`ft_download.pdf`): Log in → `Accounts` → `Statements` → download the latest monthly **Account Statement PDF** (Apex Clearing).
   - **Morgan Stanley at Work** (`mU_statement.pdf`): Log in → `Statements / Activity` → download the latest **Account Summary / Custom Statement PDF** (covering Vested Long Share Holdings, ESPP lots, and Unvested RSU schedule).
   - Optional mid-month fast refresh: user may also upload **集保e存摺** screenshots (銀行資產＋證券庫存分佈) to override month-end domestic bank cash and Taiwan stock share counts with real-time figures.
   - If the user has not uploaded overseas PDFs yet, ask whether they want to upload them now or run the domestic snapshot first.
2. **Confirm domestic PDF password**: Taiwan bank, securities, and Fubon Life PDFs are typically encrypted with the account holder's National ID (uppercase first letter + 9 digits). Ask if not already provided in the current conversation. Never hardcode, print, or save passwords, National IDs, home addresses, or full unmasked account numbers in reports, dashboards, chat, or memory.

### 2. Retrieve All 5 Domestic Gmail Asset Channels in Parallel (or Override via 集保e存摺)

Run targeted Gmail searches in parallel (excluding credit card bills `-信用卡` for deposit accounts) and download the latest statement PDFs:

- **Taishin Bank (台新銀行綜合對帳單)**: `from:taishinbank.com.tw subject:綜合對帳單 -信用卡` — covers main bank TWD, Richart TWD/FX deposits, loans/investments, and full salary/ATM/transfer transaction details.
- **SinoPac Securities (永豐金證券月對帳單)**: `from:sinotrade.com.tw subject:證券月對帳單` — covers TW stock/ETF holdings (`006208`, `0056`, `00878`), average cost, market value, cumulative dividends, and total return with dividends.
- **SinoPac Bank (永豐銀行電子綜合對帳單)**: `from:ebillservice@newebill.banksinopac.com.tw subject:綜合對帳單` — covers DAWHO (大戶) TWD & FX cash deposits, stock settlement transfers, and auto-debits.
- **E.SUN Bank (玉山銀行綜合對帳單 + Daily Alert Roll-Forward)**:
  - First search `from:estatement@esunbank.com subject:綜合對帳單 -信用卡`.
  - **Mandatory Roll-Forward Rule**: E.SUN may skip mailing monthly consolidated statements in months without FX/wealth activity. Whenever the latest E.SUN consolidated PDF is older than the target month, search `from:Service@info.esunbank.com "玉山網路銀行每日帳務訊息通知"` after the statement date, sum all subsequent inflows and outflows, and compute a reconciled estimate (explicitly labeled as an estimate excluding unnotified deposit interest).
- **Fubon Life Savings Insurance Policy (富邦人壽已繳清儲蓄險保單)**:
  - Search `from:service@enotice.fubonlife.com.tw ("保單狀況一覽表" OR "增值回饋分享金")` (issued annually in July; encrypted with National ID uppercase).
  - Verify policy status (`富邦人壽鑫鑽利利率變動型還本終身保險 IWO`, paid-up 6-year policy, 0 policy loan) and derive/update the policy value reserve from the annual feedback bonus notice (`回饋分享金 ÷ (宣告利率 − 預定利率)`, ~NT$730,000 as of July 2026) — always classify this under **Defensive Fixed-Income / Insurance Assets**.
- **TDCC 集保e存摺 Fast-Override Rule**: Whenever the user provides newer **集保e存摺** screenshots (bank balance total + account percentages and securities inventory list), override domestic bank balances and Taiwan equity share counts/market values with the TDCC figures (capturing any mid-month ETF purchases and individual TW stocks held across other brokerages), and display a Version Delta comparison table against the prior baseline.

### 3. Decrypt & Parse All PDFs + Live Mark-to-Market & FX Alignment

- Decrypt Taiwan PDFs in Python using `pypdf.PdfReader` (`reader.decrypt(password)`), verifying non-zero decrypt status and arithmetic reconciliation.
- Parse **Firstrade PDF**: extract Closing Balance (`Total Equity Holdings` = Equities + Cash), per-ticker shares/price/market value/est. annual income, DRIP enrollment, YTD taxable dividends & 30% non-resident withholding tax, and any Fully-Paid Securities Lending (FPSL) positions (flagging SIPC non-coverage while on loan).
- Parse **Morgan Stanley at Work PDF**: extract `MU` valuation date & closing price, **Vested / Available Now** (every individual `Long Share Holdings` RSU lot + `ESPP` lot with cost basis and unrealized gain), and **Unvested RSU** future vesting tranches by year (e.g., 2027/2028/2029+).
- **Live Mark-to-Market & FX Synchronization**:
  - Fetch live `USD` → `TWD` rate via `google_finance:get_currency_info(source_currency="USD", target_currency="TWD", amount="1")`.
  - Fetch current live closing prices and recent 52-week/period highs via `google_finance:get_finance_entity_info` for all holdings (`TPE:006208`, `TPE:0056`, `TPE:00878`, `TPE:3481`, `TPE:3356`, `TPE:2308`, `VOO`, `QQQ`, `VT`, `MU`, `ADI`, `ARKK`) so all statements are aligned to the current date.

### 4. Produce Global Wealth, Vested-Only Drawdown Backtest & Rebalancing Audits

- **Mandatory Cash Stratification (層別拆分原則)**: Always keep **國內台幣銀行現金 (`台幣銀行現金`)** and **海外券商美元現金 (`海外美元現金`, Firstrade + Morgan Stanley)** strictly separated across KPI subtitles, allocation charts, Raw Data asset-class filters, and rebalancing gap tables — never lump them into a single unlabeled "現金" total that mismatches the user's domestic bank balance.
- **Core Net Worth & Vested-Only Drawdown Psychology Discipline**:
  - Always lead with **Instant Vested / Liquid Net Worth** (including the paid-up Fubon Life savings insurance policy value) and **Vested-Only Drawdown (扣除未成權 RSU 的真實可動用耗損)** as the primary metrics.
  - **Behavioral Reminder**: Whenever analyzing market pullbacks or MU drawdowns, **explicitly remind the user not to stress over paper losses on Unvested RSU** — unvested shares are future compensation not yet earned or in hand, so swings on unvested tranches do not represent real principal loss. Isolate Unvested RSU strictly as an optional reference layer, and always show Vested MU's remaining net unrealized gain cushion alongside peak-to-now pullback figures.
- **Hidden Concentration & Target Rebalancing Guardrails**:
  - Audit look-through **Semiconductor / AI Tech Overlap** across `MU` + `006208` + `QQQ` and track progress toward the target balanced vested mix: **TW Equities ~30% / US Global Broad ETFs (`VOO`/`VT`) ~40% / MU Vested ≤10% / Defensive Fixed-Income (Fubon Life Savings Policy + Short/Intermediate US Bonds `SGOV`/`SHY`/`BND`) ~12% / Domestic TWD Liquid Cash ~8%**.
  - Track the **3-Bucket Cash Structure**: allocate Emergency Fund (`~NT$100萬`) and Annual Event Sinking Fund (`~NT$50萬` dedicated to CNY red envelopes, travel, and income taxes) against **國內台幣銀行現金**, while flagging **海外美元現金** separately as immediately deployable USD ammunition (no FX conversion needed) for `SGOV`/`BND` or `VT`.
  - Track **MU Mechanical Sell Rules**: maintain ESPP 15% cap for lookback discount; sell 70%–100% of newly vested RSU upon vesting (starting 2027) and ladder-trim existing vested MU on rebounds; remind user of Taiwan overseas income reporting thresholds before realizing large single-year gains.
- **Multi-Year Income, Cash Spending & Proxy View**: Cross-reference `gmail-credit-card-bill-summary` (2021–2025+ unified-category consecutive YoY deltas) with Taishin 9-year income/ATM/transfer/proxy-reimbursement data (splitting 3+ years across parallel subagents when parsing full historical PDFs). Separate one-off insurance claim payouts from recurring domestic income.

### 5. Deliver a 4-Tab Interactive HTML Dashboard with Raw Data & CSV Export

- By default (unless the user explicitly asks for a static editorial report or text-only), generate a single self-contained **interactive HTML dashboard** (`Tailwind CSS 3.4.17` + `Chart.js 4.4.1` via query-free CDN URLs) in `artifacts/file_generation/ttl=63d/output/` and present it in Canvas via `google:show_file`:
  1. **總資產與模擬 (Overview & What-If Simulator)**: Dynamic KPI cards (explicitly breaking out `台幣現金` + `海外美元現金` + `儲蓄險`), interactive **MU Price** slider + historical peak presets, interactive **USD/TWD FX** slider, **Unvested RSU** toggle (while keeping headline drawdown framed around Vested-Only), live Allocation Doughnut chart (with `台幣銀行現金` and `海外美元現金` as separate slices), Peak vs. Current Drawdown bar chart, and (when updating from prior baseline) a **Version Delta comparison table**.
  2. **持倉 Raw Data (7-Channel Holdings & Individual MS Lots)**: Complete itemized raw table across all 7 channels (including every individual vested RSU/ESPP lot and unvested tranche) with Platform, Asset Class (`台股 ETF`, `台股個股`, `美股大盤 ETF`, `美光單一個股`, `美股衛星個股`, `防禦儲蓄險`, `台幣銀行現金`, `海外美元現金`), Currency (`TWD/USD`), Status (`Vested/Unvested`), Sort, Keyword search, live USD+TWD filtered subtotals, clickable Gmail/Google Finance source links, and **CSV export**.
  3. **九年收支與信用卡 (Multi-Year P&L & Credit Card YoY)**: Year switcher pills (`全部年度` + individual years), dynamic KPIs, Income vs. Investment vs. Credit Card vs. ATM chart, interactive **Credit Card Category YoY Delta** chart with period pills, Annual P&L Raw Table (+ CSV export), and searchable Proxy Reimbursement Raw Table.
  4. **三桶現金與再平衡 (3-Bucket Cash & Target Rebalance Planner)**: Interactive sliders for Emergency Fund, Annual Event Sinking Fund, and Target Bond %, live deployable excess cash split (separating `海外美元現金` vs. `台幣超額現金`), live crash stress-test comparison, and Target vs. Current allocation gap table with separate rows for `國內台幣銀行現金` and `海外券商美元現金`.
- Always run syntax/static checks and privacy checks (zero National IDs, zero full unmasked account/policy numbers) before showing the file.

## Gotchas

- **Never inflate perceived drawdown with Unvested RSU**: Default all drawdown attribution and loss commentary to **Vested-Only (扣除未成權 RSU)**, and explicitly remind the user not to get anxious over paper swings on unvested future equity.
- **Never lump domestic TWD cash and overseas USD brokerage cash into one unlabeled "現金" figure**: Always stratify `台幣銀行現金` vs. `海外美元現金` so domestic bank balances match the user's Taiwan bank / TDCC view at a glance.
- **Never forget the paid-up Fubon Life savings insurance policy**: Always pull the latest July annual notice from `service@enotice.fubonlife.com.tw` (approx. NT$730,000 policy value reserve) and include it in defensive fixed-income assets.
- **Never mix credit card bills with deposit statements**: Filter `-信用卡` when searching bank consolidated statements; inspect transfer memos (`股票`, `美金` vs. `信用卡`) before classifying outflows.
- **Do not assume E.SUN has no balance just because no recent consolidated PDF exists**: Always check the latest historical E.SUN consolidated PDF and roll forward using `玉山網路銀行每日帳務訊息通知`.
- **Always align valuation dates when markets move sharply**: Run live mark-to-market across all tickers (`TPE:006208`, `TPE:0056`, `TPE:00878`, `TPE:3481`, `TPE:3356`, `TPE:2308`, `VOO`, `QQQ`, `VT`, `MU`, `ADI`, `ARKK`) rather than mixing stale month-end prices with mid/late-month overseas statements.
- **Protect sensitive credentials**: Never write the user's National ID, PDF password, address, or full account/policy numbers into `SKILL.md`, HTML dashboards, chat responses, or persistent memory.
