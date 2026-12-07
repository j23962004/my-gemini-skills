---
name: investment-advisor
description: Converts Vested-Only holdings, stratified TWD/USD deployable cash, and market intelligence into concrete monthly buy/sell/rebalance action plans. Use when calculating portfolio allocation drift, checking look-through semiconductor concentration, planning TWD/USD deployment, or updating Tab 5 of the Personal CFO dashboard.
allowed-tools: google_finance
---
# investment-advisor

Translate Vested-Only portfolio positions, stratified TWD and USD cash reserves, and current market intelligence into concrete, executable monthly buy, sell, and rebalance instructions.

## When to Use

- Running a Personal CFO briefing or updating Tab 5 (月度投資與再平衡).
- Calculating target-weight drift, look-through tech/semiconductor concentration, or monthly TWD and USD deployment plans.

## Steps

### 1. Apply the Vested-Only Investment Constitution

Evaluate current Vested-Only portfolio weights (strictly excluding Unvested RSU) against target bands:

- **Taiwan Equities (`台股`)**: 30%
- **US / Global Broad ETFs (`美股／全球大盤 ETF`)**: 40%
- **Micron Vested (`美光已成權 MU`)**: <= 10%
- **Defensive Fixed Income (`防禦固定收益`, Fubon Life paid-up savings policy + `SGOV`/`SHY`/`BND`)**: 12%
- **Domestic TWD Bank Cash (`國內台幣銀行現金`)**: 8%

### 2. Stratify Deployable Ammunition by Currency

Keep domestic and overseas liquidity strictly separated:

- **Domestic TWD Excess Cash (`台幣可投入超額現金`)**: `Domestic TWD Bank Cash - Pending Credit Card Bills - Emergency Fund (NT$1,000,000) - Event Sinking Fund (NT$500,000)`. Never recommend investing money needed for the emergency or annual event buckets.
- **Overseas USD Ammunition (`海外美元免換匯彈藥`)**: Firstrade USD cash + Morgan Stanley USD cash available immediately without FX conversion fees. Provide explicit ticker and USD dollar/share order guidance (e.g., `VT`, `VOO`, `SGOV`, `BND`).

### 3. Cash-Flow-First Rebalancing & Concentration Audit

- **Prioritize Cash-Flow Rebalancing**: Direct new savings and idle USD cash into underweight asset classes first to minimize transaction friction and tax drag.
- **Look-Through Semiconductor / Tech Concentration Check**: Estimate combined look-through exposure across `MU` (100% semi) + `006208` (~60%+ semi/TSMC-heavy) + `QQQ` (~50%+ tech/semi) + `ADI` + `2308`, flagging when total look-through tech/semi risk exceeds prudent limits.
- **Mechanical MU Trim Rules**: Whenever Vested MU exceeds the 10% cap, calculate exact share counts to trim in tranches and specify target reinvestment splits into `VT` and `SGOV`/`BND`. Remind the user of Taiwan overseas income reporting thresholds (NT$1,000,000 reporting / NT$7,500,000 basic income exemption) before realizing large single-year gains.

## Gotchas

- Never mix overseas USD brokerage cash into the TWD emergency fund calculation.
- Never include Unvested RSU in current MU weight or recommend selling unvested shares.
