---
name: trading-review
description: Audits brokerage transactions and snapshot deltas across 4 pillars (plan adherence, sizing/concentration, cost/tax drag, benchmark comparison), detects behavioral biases (cash drag, disposition effect, endowment bias), and proposes rule patches. Use when reviewing recent trades, auditing investment discipline, or updating Tab 6 of the Personal CFO dashboard.
---
# trading-review

Audit brokerage transactions and period-over-period portfolio snapshot deltas across four discipline pillars, identify recurring behavioral biases, and convert findings into actionable rule patches.

## When to Use

- Running a Personal CFO briefing or updating Tab 6 (退休倒數與交易復盤).
- Auditing recent buy/sell activity, idle cash drag, concentration discipline, or benchmark-relative execution.

## Steps

### 1. Audit Transactions & Snapshot Deltas

Compare the latest brokerage statements or TDCC/Firstrade/Morgan Stanley snapshots against the prior baseline to identify:

- New purchases, trims, dividend reinvestments (DRIP), and FX conversions.
- Cash balance changes (both TWD bank cash and USD brokerage cash).
- Unintended position drift caused by price appreciation (especially `MU`).

### 2. Score Across 4 Discipline Pillars

Rate each pillar (e.g., 1 to 10 or A/B/C with brief evidence):

1. **Plan Adherence (`紀律一致性`)**: Did actual buys/sells match the target allocation and monthly rebalancing plan?
2. **Sizing & Concentration Control (`集中度控管`)**: Was single-stock risk (`MU` <= 10% Vested-Only) and look-through semiconductor overlap actively managed?
3. **Cost & Tax Drag (`成本稅務效率`)**: Were FX fees, 30% US dividend withholding tax drag, unnecessary turnover, and Taiwan overseas income tax thresholds minimized?
4. **Cash Drag & Benchmark Comparison (`閒置現金拖累與基準對照`)**: How much excess cash sat idle above the 3-bucket reserve, and how did portfolio execution compare against a simple VT/006208 benchmark?

### 3. Detect Behavioral Biases

Explicitly scan for and name any observed biases:

- **Cash Drag (`現金拖累`)**: Holding excess TWD or USD cash out of hesitation or market-timing inertia.
- **Disposition Effect (`處分效應`)**: Selling winners too early or clinging to lagging satellite stocks (`3481`, `ARKK`, etc.).
- **Endowment / Employer Bias (`稟賦效應／自家公司偏誤`)**: Over-holding vested employer stock (`MU`) beyond the 10% guardrail due to familiarity.

### 4. Output Keep / Fix / Rule Patch Coaching

Conclude every review with three concrete lists:

- **Keep Doing (`持續保持`)**: Disciplined habits working well (e.g., regular ETF accumulation, ESPP lookback capture, Vested-Only mindset).
- **Fix Next (`下期改進`)**: Specific execution gaps to correct in the upcoming month.
- **Rule Patch (`投資憲法規則微調`)**: Concrete, testable rule upgrades to incorporate into the next cycle's `investment-advisor` constitution.

## Gotchas

- When running in daily/passwordless mode without new monthly trade statements, base the audit on snapshot deltas and live weight drift, clearly noting that full transaction-level audit resumes on the next monthly statement upload.
- Keep coaching objective and constructive, anchored in numbers rather than hindsight price prediction.
