---
name: personal-cfo-orchestrator
description: Personal CFO master orchestrator that coordinates 6 specialized skills (gmail-wealth-investment-analysis, gmail-credit-card-bill-summary, market-intelligence, investment-advisor, retirement-planner, trading-review). Handles single-prompt password confirmation, deduplicated Gmail fetching, deterministic Python math with data-freshness timestamps, 3-state evidence/conflict tracking, cross-statement reconciliation (true savings rate, net deployable cash, emergency runway, net-worth attribution), conflict resolution, severity-tiered daily alerts, and generates a unified 6-tab reactive HTML dashboard (personal-cfo-dashboard-YYYYMM.html). Use when holding a Personal CFO meeting, running daily or monthly holistic wealth reviews, or generating the unified 6-tab CFO dashboard.
allowed-tools: gmail google_finance google execute_bash write_to_file
---
# personal-cfo-orchestrator

Coordinate all 6 specialized Personal CFO modules (`gmail-wealth-investment-analysis`, `gmail-credit-card-bill-summary`, `market-intelligence`, `investment-advisor`, `retirement-planner`, and `trading-review`) to deliver a unified cross-reconciled financial review and a reactive 6-tab HTML dashboard.

## When to Use

- User asks to convene a Personal CFO meeting (daily, monthly, or ad-hoc).
- User asks for an integrated review combining assets, spending, market intelligence, rebalancing, FIRE retirement countdown, and trading review.
- A scheduled action triggers the daily 15:00 Personal CFO briefing and dashboard email.

## Steps

### 1. Single-Prompt Password Confirmation & Deduplicated Gmail Fetching

- Ask for domestic PDF passwords at most once per interactive session. Never store, echo, or log passwords, National IDs, or full unmasked account numbers.
- Download and decrypt bank consolidated statements (`綜合對帳單`) only once, sharing parsed records across both `gmail-wealth-investment-analysis` and `gmail-credit-card-bill-summary`.
- **Scheduled / Passwordless Mode**: When running in an automated schedule or without a user-provided password, do not block on encrypted PDFs. Update from the latest verified baseline snapshot + live closing prices and USD/TWD FX from Google Finance + unencrypted Gmail alerts (daily bank alerts, dividend notices, credit card summaries, travel/auto-debit notifications).
- **3-State Evidence Tracking & Data Freshness**: Tag every channel and KPI with its exact last-synced/snapshot date and one of three states: `已核對基準` (verified against decrypted statements/screenshots), `基準估計值` (projected from baseline + live prices/alerts), or `待核對衝突` (when two sources disagree—e.g., bank PDF vs. brokerage snapshot vs. Gmail alert). Never silently overwrite conflicting balances; preserve both figures and highlight the discrepancy for verification.

### 2. Enforce Core Financial Guardrails

- **Deterministic Python Math Only**: Execute all net-worth totals, USD/TWD conversions, savings rates, drawdown percentages, rebalancing drifts, and FIRE projections via Python (`execute_bash`) before populating the HTML dashboard or summary—never rely on LLM mental arithmetic for financial figures.
- **Vested-Only Principle**: Exclude Unvested RSU from headline net worth, drawdown calculations, rebalancing weights, and FIRE investable assets so paper swings on unvested future equity never distort decisions or trigger anxiety. Isolate Unvested RSU strictly as an optional reference toggle.
- **Dual-Currency Cash Stratification**: Strictly separate Domestic TWD Bank Cash (`國內台幣銀行現金`) from Overseas USD Brokerage Cash (`海外券商美元現金`, Firstrade + Morgan Stanley). Never lump them into a single unlabeled cash figure.

### 3. Cross-Statement Reconciliation, Conflict Arbitration & Tiered Daily Alerts

Compute and reconcile the following cross-module KPIs:

- **Net Deployable TWD Cash**: `Domestic TWD Bank Cash - Pending Credit Card Bills - Emergency Fund (NT$1,000,000) - Event Sinking Fund (NT$500,000)`.
- **True Savings Rate**: `(Net Income - All-Channel Net Spending) / Net Income`.
- **Emergency Runway**: `Domestic TWD Bank Cash (net of pending bills) / Trailing-12-Month Monthly Net Spending`.
- **Net-Worth Growth Attribution**: Decompose net-worth change into Active Savings & Equity Vesting vs. Market Return & FX Tailwind/Headwind.
- **Conflict Arbitration**: Resolve conflicting recommendations across modules (e.g., cash safety vs. market buying vs. MU concentration trimming) into a single prioritized **Top 3 Action List**.
- **Severity-Tiered Daily Alerts**: In daily 15:00 briefings, keep normal market fluctuations calm and low-noise; escalate to a high-priority alert only when hard thresholds trigger (e.g., unusual large debit/charge, domestic cash approaching the emergency-fund floor, unresolved `待核對衝突` discrepancy, or single-stock weight breaching its target band).

### 4. Generate the Unified 6-Tab Reactive HTML Dashboard

Build a single self-contained HTML file (`personal-cfo-dashboard-YYYYMM.html` for monthly runs or `personal-cfo-dashboard-YYYYMMDD.html` for daily runs) using Tailwind CSS and Chart.js (no `alert()` or `confirm()` dialogs) with full cross-tab live reactivity:

- **Tab 1 | CFO 總覽與行動清單**: 5 cross-statement KPI cards (each showing its data-freshness timestamp and evidence badge), arbitrated Top 3 Action List, any flagged `待核對衝突` items, annual net-worth attribution chart, and 6-skill status matrix (click any row to jump to its tab).
- **Tab 2 | 七大管道資產與模擬器**: Interactive Micron (`MU`) share price and `USD/TWD` FX sliders, Vested-Only drawdown notice, asset allocation doughnut chart (with TWD and USD cash separated), historical net-worth curve, filterable Raw Data table (with per-channel snapshot date), and CSV export.
- **Tab 3 | 全通路消費與現金流**: Live editable inputs for monthly income, monthly net spending, and pending credit card bills, monthly stacked spending chart, and recent Gmail inflow/scheduled debit radar (clearly labeling baseline estimates when PDFs are not decrypted).
- **Tab 4 | 持股市場情報雷達**: Live web-searched news tiered by holding weight (Tier 1 to Tier 3) with red/yellow/green impact signals, concrete portfolio impact commentary, and a 30-day earnings/FOMC/ex-dividend catalyst calendar.
- **Tab 5 | 月度投資與再平衡**: Domestic TWD 3-bucket cash defense, overseas USD no-FX-conversion order instructions, 5-asset-class target drift progress bars, and look-through semiconductor/tech concentration audit.
- **Tab 6 | 退休倒數與交易復盤**: Interactive FIRE calculator (3.5% and 4.0% SWR, expected return slider, optional **Taiwan Labor Insurance & Pension / 勞保勞退地板收入抵扣** toggle, stress-test matrix, Coast FIRE indicator) plus 4-pillar trading review with Keep Doing / Fix Next / Rule Patch recommendations.
- **Cross-Tab Live Synchronization**: Dragging Tab 2's MU price or FX slider, or editing Tab 3's income/spending/card-bill inputs, must immediately recalculate and re-render all linked metrics and charts across Tab 1, Tab 5, and Tab 6.

### 5. Deliver Summary & Presentation

- Save the HTML file under `artifacts/file_generation/ttl=63d/output/` and present it via `google:show_file`.
- When requested (or in scheduled daily runs), email the executive summary (Vested-Only net worth, daily change, data-freshness timestamp, severity-tiered alerts, Top 3 actions, weekly events) with the HTML file attached.

## Gotchas

- Never leak passwords, National IDs, or full unmasked account numbers into HTML files, emails, or chat.
- Never silently promote an estimate (`基準估計值`) to a verified figure (`已核對基準`) or silently overwrite conflicting balances between sources.
- Never perform financial totals, FX conversions, or FIRE math with LLM mental arithmetic; always compute deterministically via Python.
- Always verify that Chart.js canvases resize cleanly when switching tabs and that cross-tab recalculation updates every chart without creating duplicate Chart instances.
