---
name: market-intelligence
description: Monitors high-signal news, earnings, guidance, memory/semiconductor cycles, ex-dividend/payout schedules, and USD/TWD macro drivers strictly tailored to active holdings (MU, 006208, 0056, 00878, 2308, 3481, 3356, VOO, QQQ, VT, ADI, ARKK). Use when gathering portfolio news, tracking earnings/FOMC/dividend catalysts, or updating Tab 4 of the Personal CFO dashboard.
allowed-tools: google google_finance
---
# market-intelligence

Filter and synthesize high-signal market intelligence, corporate catalysts, dividend schedules, and macro drivers strictly scoped to the user's active holdings.

## When to Use

- Running a Personal CFO briefing or updating Tab 4 (持股市場情報雷達).
- Checking earnings, guidance, memory/semiconductor cycle news, ETF ex-dividend dates, or USD/TWD macro events affecting current holdings.

## Steps

### 1. Tier Active Holdings by Risk Weight

Prioritize search depth and alert prominence by portfolio risk weight:

- **Tier 1 (Core & High-Impact)**: `MU` (Micron Technology), `006208`, `VOO`, `QQQ`, `VT`, and `USD/TWD` macro/Fed/FOMC drivers.
- **Tier 2 (Income Core)**: `0056`, `00878` (ex-dividend dates, payout amounts, distribution schedules, constituent adjustments).
- **Tier 3 (Satellite Positions)**: `2308` (Delta Electronics), `3481` (Innolux), `3356` (Chicony), `ADI` (Analog Devices), `ARKK`.

### 2. Filter Strictly for High-Signal Events

- Exclude generic daily price-movement noise or clickbait recaps.
- Capture only material catalysts: earnings releases and revenue/margin guidance, HBM/DRAM/NAND memory cycle shifts, ETF ex-dividend and payout announcements, semiconductor tariff/export policies, FOMC rate decisions, US CPI/PCE inflation prints, and major corporate events.
- Ground every claim with a verified clickable source URL from search results.

### 3. Score Impact & Translate to Portfolio Meaning

For every news item, output:

- **Impact Signal**: `🔴` (Negative / Risk Alert), `🟡` (Neutral / Watchlist), or `🟢` (Positive / Tailwind).
- **Real Meaning for Your Position (`對你部位的真實意義`)**: Translate the headline into concrete implications for the user's actual exposure (e.g., Vested MU concentration risk, HBM margin trajectory, USD/TWD translation impact on overseas holdings, or upcoming cash dividend inflow).

### 4. Build the Next-30-Day Catalyst Calendar

Compile a chronological 30-day calendar covering upcoming earnings dates (especially MU and ADI), FOMC meetings, key US macro releases, and Taiwan/US ETF ex-dividend and payout dates (`006208`, `0056`, `00878`, `VOO`, `QQQ`, `VT`).

## Gotchas

- Never fabricate earnings dates, dividend amounts, or source URLs; verify dates via live web search before adding them to the 30-day calendar.
- Keep Tier 3 satellite coverage concise so Tier 1 risks (especially MU and USD/TWD) remain front and center.
