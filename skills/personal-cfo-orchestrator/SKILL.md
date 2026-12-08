---
name: personal-cfo-orchestrator
description: Personal CFO master orchestrator that coordinates 6 specialized skills (gmail-wealth-investment-analysis, gmail-credit-card-bill-summary, market-intelligence, investment-advisor, retirement-planner, trading-review). Modular multi-file architecture with deterministic Python financial engine (scripts/cfo_engine.py), config/snapshot schema (references/config.example.json), 6-tab reactive HTML dashboard spec (references/dashboard-spec.md), 3-state evidence/conflict tracking, Vested-Only guardrails, dual-currency cash stratification, severity-tiered daily alerts, and Taiwan labor insurance/pension FIRE offset. Use when holding a Personal CFO meeting, running daily or monthly holistic wealth reviews, or generating the unified 6-tab CFO dashboard.
allowed-tools: gmail google_finance google execute_bash write_to_file
---
# personal-cfo-orchestrator

Coordinate all 6 specialized Personal CFO modules (`gmail-wealth-investment-analysis`, `gmail-credit-card-bill-summary`, `market-intelligence`, `investment-advisor`, `retirement-planner`, and `trading-review`) using a **deterministic Python calculation engine**, **separated configuration/snapshot schema**, and **progressive-disclosure references**.

## Bundled Resources (Load on Demand)

- `references/config.example.json` — Standard schema for user parameters (target weights, 3-bucket cash floors, holdings snapshot, pending bills, and conflict records). Never hardcode credentials or unmasked account numbers.
- `references/dashboard-spec.md` — Exact specification for the 6-tab reactive HTML dashboard and cross-tab synchronization.
- `scripts/cfo_engine.py` — Deterministic Python engine that computes all KPIs, weights, look-through semi/tech exposure, dual-track FIRE (with optional Taiwan Labor Insurance/Pension offset), stress tests, and severity-tiered daily alerts.
- `scripts/test_cfo_engine.py` — Regression test suite verifying all calculations and conflict-preservation rules.

## Core Financial Guardrails (Non-Negotiable)

1. **Deterministic Python Math Only**: Always populate a clean JSON snapshot matching `references/config.example.json` and run `python3 scripts/cfo_engine.py --input <snapshot.json>` via `execute_bash`. Never compute net worth, FX conversions, savings rates, or FIRE targets with LLM mental arithmetic.
2. **Vested-Only Principle**: Strictly exclude Unvested RSU from headline net worth, drawdown calculations, rebalancing weights, and FIRE investable capital. Isolate Unvested RSU strictly as an optional reference toggle.
3. **Dual-Currency Cash Stratification**: Strictly separate Domestic TWD Bank Cash (`國內台幣銀行現金`) from Overseas USD Brokerage Cash (`海外券商美元現金`). Never lump them into a single unlabeled cash figure.
4. **3-State Evidence Tracking & Conflict Preservation**: Tag every channel and KPI with its exact last-synced/snapshot date and one of three states: `已核對基準`, `基準估計值`, or `待核對衝突`. When two sources disagree (e.g., baseline card bill vs. new Gmail authorization), preserve both figures and surface the discrepancy rather than silently overwriting one side.

## Workflow

### Step 1: Single-Prompt Password Confirmation & Deduplicated Fetching

- **Interactive Monthly Mode**: Ask for domestic PDF passwords at most once per session (never store, echo, or log passwords, National IDs, or full unmasked account numbers). Decrypt consolidated bank statements (`綜合對帳單`) once and share parsed records across both wealth and spending modules.
- **Scheduled / Passwordless Mode**: Never block on encrypted PDFs. Load the latest verified baseline snapshot, update with live closing/intraday prices and `USD/TWD` FX via Google Finance plus unencrypted Gmail alerts (bank alerts, dividend notices, credit card summaries, travel/auto-debit notices), and tag derived metrics as `基準估計值` or `待核對衝突`.

### Step 2: Run Deterministic Calculation Engine

- Write the current session's normalized snapshot JSON to `artifacts/file_generation/ttl=63d/intermediate/cfo_snapshot.json` (following `references/config.example.json`).
- Execute `scripts/cfo_engine.py` to compute:
  - Vested-Only Net Worth, Unvested RSU reference value, and daily/period deltas.
  - Net Deployable TWD Cash (`Domestic TWD Bank Cash - Pending Card Bills - Emergency Fund - Event Sinking Fund`), True Savings Rate, and Emergency Runway.
  - 5-asset-class target drift, look-through semiconductor/tech exposure, and severity-tiered daily alerts (`HIGH` / `MEDIUM` / `LOW`).
  - Dual-track FIRE (`4.0%` & `3.5%` SWR), Coast FIRE status, optional **Taiwan Labor Insurance & Pension (`勞保勞退地板收入`)** offset, and 3-scenario stress tests.
- Arbitrate conflicting module signals (cash safety vs. market buying vs. single-stock trimming) into a single prioritized **Top 3 Action List**.

### Step 3: Build Unified 6-Tab Reactive HTML Dashboard

- Load `references/dashboard-spec.md` and generate a single self-contained HTML file (`personal-cfo-dashboard-YYYYMM.html` for monthly runs or `personal-cfo-dashboard-YYYYMMDD.html` for daily runs) fed strictly by the Python engine's JSON output.
- Ensure zero `alert()`/`confirm()` dialogs, clean Chart.js resizing on tab switches without duplicate instances, and instant cross-tab recalculation when dragging MU/FX sliders or editing Tab 3/Tab 6 inputs.

### Step 4: Deliver & Archive Snapshot

- Save the HTML dashboard under `artifacts/file_generation/ttl=63d/output/` and present it via `google:show_file`.
- When requested (or in scheduled daily 15:00 runs), email the executive summary (Vested-Only net worth, daily change, data-freshness timestamp, severity-tiered alerts, Top 3 actions, weekly catalysts) with the HTML file attached.

## Gotchas

- Never leak passwords, National IDs, or full unmasked account numbers into HTML files, JSON snapshots, emails, or chat.
- Never silently promote `基準估計值` to `已核對基準` or overwrite conflicting balances.
- Always run `scripts/cfo_engine.py` rather than hand-computing totals in prose or inline JS.
