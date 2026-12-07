---
name: retirement-planner
description: Links Vested-Only investable net worth with true trailing-12-month net spending to compute FIRE targets (3.5% & 4.0% SWR), FI completion %, Coast FIRE status, years-to-retirement countdown, and stress tests. Use when calculating FIRE progress, retirement countdown, safe withdrawal rates, or updating Tab 6 of the Personal CFO dashboard.
---
# retirement-planner

Link Vested-Only investable net worth with true trailing-12-month all-channel net spending to compute dual-track FIRE targets, Coast FIRE status, years-to-retirement countdown, and downside stress tests.

## When to Use

- Running a Personal CFO briefing or updating Tab 6 (退休倒數與交易復盤).
- Estimating FI completion percentage, years to retirement, safe monthly withdrawal amounts, or running retirement stress tests.

## Steps

### 1. Establish Clean FIRE Inputs

- **Investable Net Worth (`可投資淨值`)**: Use `Vested-Only Net Worth - Emergency Fund (NT$1,000,000)`. Strictly exclude Unvested RSU and emergency reserves so the FI number reflects true compounding capital.
- **Annual Net Spending (`全通路淨實質消費`)**: Use trailing-12-month all-channel net spending (credit cards + ATM cash + external transfers minus reimbursements, excluding proxy purchases and savings insurance). Clearly label when using a baseline estimate.
- **Annual Savings Contribution**: Derive from `(Annual Net Income - Annual Net Spending)` plus expected annual vested equity retention where appropriate (separately noted).

### 2. Compute Dual-Track FIRE & Coast FIRE Metrics

- **4.0% SWR Target (Standard 25x)**: `Annual Net Spending * 25`.
- **3.5% SWR Target (Conservative 28.6x)**: `Annual Net Spending / 0.035`.
- **FI Completion %**: `Investable Net Worth / Target FIRE Number`.
- **Immediate Monthly Safe Withdrawal**: `(Investable Net Worth * SWR) / 12`.
- **Years-to-Retirement Countdown**: Project compounding years to reach both 4.0% and 3.5% targets using real expected return (default 5% to 6% real) and annual savings contributions.
- **Coast FIRE Status**: Check whether `Investable Net Worth * (1 + real_return)^(target_age - current_age) >= Target FIRE Number`, displaying a clear green/yellow/red status indicator.

### 3. Run Mandatory Sensitivity Stress Tests

Always present a 3-scenario stress-test matrix alongside the baseline:

- **Spending Inflation (+20%)**: Impact on FIRE target and added years to FI.
- **Market Drawdown (-20%)**: Immediate drop in investable net worth, FI completion %, and recovery time.
- **Conservative 3.5% SWR**: Gap between standard 25x and conservative 28.6x targets (plus combined stress case if helpful).

## Gotchas

- Never count Unvested RSU or the NT$1,000,000 emergency fund toward investable FIRE capital.
- Ensure interactive dashboard inputs (spending, SWR, return rate) recalculate all FIRE targets, countdown years, and stress-test cells live.
