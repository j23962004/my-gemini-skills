# 6-Tab Reactive HTML Dashboard Specification

Build a single self-contained HTML file (`personal-cfo-dashboard-YYYYMM.html` for monthly runs or `personal-cfo-dashboard-YYYYMMDD.html` for daily runs) using Tailwind CSS and Chart.js (no `alert()` or `confirm()` dialogs; use an inline toast banner for notifications) fed directly by the JSON output of `scripts/cfo_engine.py`.

## Required 6 Tabs

1. **Tab 1 | CFO 總覽與行動清單**
   - **Severity-Tiered Daily Alerts Panel** (`🔴 HIGH` / `🟡 MEDIUM` / `🟢 LOW`) generated directly from `cfo_engine.py`.
   - **5 Cross-Statement KPI Cards**: Vested-Only Net Worth (with daily delta), Net Deployable TWD Cash, Overseas USD Ammunition, True Savings Rate & Emergency Runway, and 4.0% FIRE Completion %. Every card must display its **data-freshness timestamp** and **3-state evidence badge** (`已核對基準` / `基準估計值` / `待核對衝突`).
   - **Conflict Preservation Panel (`待核對衝突專區`)**: Side-by-side table showing Source A vs. Source B for any unresolved discrepancy without silently overwriting either value.
   - **Arbitrated Top 3 Action List**, **Annual Net-Worth Growth Attribution Chart**, and **6-Skill Status Matrix** (clicking any row jumps to its tab).

2. **Tab 2 | 七大管道資產與模擬器**
   - Interactive **Single-Stock (`MU`) Price** and **`USD/TWD` FX** sliders with quick presets, plus an **Unvested RSU reference toggle** (strictly excluded from Vested-Only headline KPIs).
   - **Vested-Only Drawdown Notice**, **Asset Allocation Doughnut Chart** (keeping `國內台幣銀行現金` and `海外美元現金` as separate slices), and **Historical Net-Worth Curve**.
   - **Filterable Raw Data Table** showing Platform, Asset Name, Class, Evidence State badge, Snapshot Date, Qty, Unit Price, and TWD Value, plus one-click **CSV Export**.

3. **Tab 3 | 全通路消費與現金流**
   - Live editable numeric inputs for **Monthly Net Income**, **Monthly Net Spending**, and **Pending Credit Card Bills** (plus one-click preset buttons when a card-bill conflict exists).
   - **Unused Gift Voucher Reminder Banner** (when applicable), **Monthly Stacked Spending Chart**, and **Gmail Inflow / Scheduled Debit Radar**.

4. **Tab 4 | 持股市場情報雷達**
   - Live web-searched news tiered by risk weight (`Tier 1` to `Tier 3`), each with a `🔴`/`🟡`/`🟢` signal, clickable verified source URL, and concrete **"對你部位的真實意義"** commentary.
   - **Next-30-Day Catalyst Calendar** (earnings, FOMC, CPI/PCE, ex-dividend and payout dates).

5. **Tab 5 | 月度投資與再平衡**
   - **5-Asset-Class Target Drift Progress Bars** (Vested-Only), **Domestic TWD 3-Bucket Cash Defense**, **Overseas USD No-FX-Conversion Order Instructions**, and **Look-Through Semiconductor/Tech Concentration Audit**.

6. **Tab 6 | 退休倒數與交易復盤**
   - Interactive **FIRE Calculator**: `4.0%` & `3.5%` SWR targets, expected real return slider, current/target age inputs, **Coast FIRE badge**, optional **Taiwan Labor Insurance & Pension (`勞保勞退地板收入`) toggle + editable monthly amount**, and **3-Scenario Stress-Test Matrix** (+20% spending, -20% market drawdown, 3.5% SWR).
   - **4-Pillar Trading Review** with concrete **Keep Doing / Fix Next / Rule Patch** cards.

## Live Synchronization & Chart Hygiene

- Dragging Tab 2's stock/FX sliders or editing Tab 3/Tab 6 inputs must immediately recalculate and re-render all linked metrics and charts across Tab 1, Tab 5, and Tab 6.
- Reuse existing Chart.js instances (`chart.data = ...; chart.update()`) rather than creating duplicate canvases, and call `chart.resize()` whenever switching tabs.
