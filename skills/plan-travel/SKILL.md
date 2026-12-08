---
name: plan-travel
description: Universal end-to-end travel planning, live price auditing, public transit or road-trip routing, curated restaurant planning, risk prevention, deterministic Python pre-delivery error auditing (scripts/audit_itinerary.py), in-trip live support, and booking-sync workflow modeled on a 7-section Master Google Doc with progressive-disclosure references. Trigger whenever the user invokes plan_travel or plan-travel, or inputs any travel destination (e.g., Japan, Thailand, US, Europe, Korea) and date range asking to plan a trip, flights, hotels, public transit, car rental, restaurants, travel insurance, eSIM, or assist with bookings, cancellations, or live on-trip pivots.
---
# plan-travel

Plan, audit, risk-proof, and maintain complete end-to-end trips for any destination and travel style (public transit, self-drive road trip, or hybrid) using **progressive-disclosure references** and a **deterministic Python pre-delivery error-audit script**.

## Bundled Resources (Load Only What Applies)

- `references/mode-a-public-transit.md` — Load for urban/transit-rich trips (Japan, Thailand, Korea, Europe): airport transfers, rail passes, IC cards, ride-hailing, luggage forwarding, and transit links.
- `references/mode-b-self-drive.md` — Load for car-centric road trips (US National Parks, Hokkaido self-drive, Okinawa, NZ, Iceland): rental insurance (CDW vs. SLP), winter vehicle checks, hazard-avoidance routing, 2-hour rest stops, 1/4-tank refuel towns, and Costco/supermarket stops.
- `references/essentials-and-support.md` — Load when building dining, pre-trip essentials (Taiwan 24h travel insurance, eSIM, personal medicine & climate skincare), the 7-section Master Google Doc, or Phase 7 In-Trip Live Support.
- `scripts/audit_itinerary.py` — Mandatory deterministic Python error-audit gate (checks exact date-to-weekday alignment, leftover stale/cancelled terms, budget transparency tags, reservation deadlines, and emergency contacts).
- `scripts/test_audit_itinerary.py` — Automated regression tests for `audit_itinerary.py`.

## Core Principles

- Default to Traditional Chinese (Taiwan), departing from Taiwan (TPE), showing both local currency and TWD equivalents unless specified otherwise.
- Auto-select **Mode A (Public Transit)** for urban/transit destinations (Tokyo, Osaka, Kyoto, Seoul, Bangkok, European cities), **Mode B (Self-Drive)** for road-trip destinations, or **Hybrid** when combining both. Never assume self-drive for urban transit hubs.
- **Proactive Pacing Pushback**: Explicitly push back with concrete alternatives whenever a requested plan is overly packed, stacks heavy sightseeing onto a red-eye/jet-lag arrival day, or creates hazardous dark-hour driving.
- **Price & Payment Hygiene**: Audit hotels on a tax-inclusive apples-to-apples basis; verify discount OTAs on Trustpilot/Reddit and enforce the zero-risk swap rule (book new refundable deal → confirm hotel system received it after 24–48h → cancel old reservation). Strictly separate **Paid vs. Pending** AND **verified live/official prices (`已查證實價`) vs. rough estimates (`暫估`)**—never treat missing taxes or fees as zero.

## Workflow

### Phase 1: Discovery, Transport Mode & Live Price Audit

1. Confirm trip parameters (destination, dates, headcount, companion email, transport mode, dining/budget style) and check Gmail/Drive for existing bookings or Master Google Docs.
2. Search live flights (`system:flights-search-and-status`, `google:search`) and hotels (`system:hotels-search`, `google_maps_tool:find_places`), auditing tax-inclusive rates across official sites vs. major OTAs vs. discount OTAs.

### Phase 2: Transport Routing (Load `mode-a-public-transit.md` or `mode-b-self-drive.md`)

- Load **only** the matching mode reference file (or both for Hybrid trips) and execute its routing, pass/rental-insurance, luggage/refuel, and clickable Google Maps link steps.

### Phase 3–5: Curated Dining, Season/Holidays & Mandatory Pre-Trip Essentials

- Load `references/essentials-and-support.md` and execute:
  - **Dining**: Curate concrete daily restaurants with verified proximity, weekly closing days (`公休日`), lunch/dinner breaks, reservation platforms, payment norms, and 1–2 nearby backups.
  - **Season & Fees**: Verify sunrise/sunset, local public holidays, attraction fees, advance booking windows, tipping norms, and small-bill cash breakdown.
  - **Mandatory Essentials**: Taiwan 24-hour travel insurance (`旅平險＋不便險`, exact home-to-home blocks, unmarried companions apply separately), local-carrier eSIM + dual-SIM OTP setup, Personal Medicine + climate-matched skincare kit (dry/winter vs. hot/tropical), and entry forms (VJW, TDAC, ESTA).

### Phase 6: Deterministic Python Error Audit, Master Google Doc & Booking Sync

1. **Mandatory Pre-Delivery Audit Script**: Save the drafted/updated itinerary text to a temp file and run:
   ```bash
   python3 scripts/audit_itinerary.py --file <draft.txt> --year <YYYY> [--banned-terms "cancelled_city,old_mode"]
   ```
   Fix every reported weekday mismatch, leftover stale term, or missing mandatory section before writing to Google Docs.
2. Create or update the unified **Master Google Doc** (`system:google-docs`, 7 core sections + Section 8 In-Trip Live Support) following `references/essentials-and-support.md`, including **Computed Reservation Deadlines** calculated backward from the actual trip dates.
3. For live booking/cancellation checks via remote browser, consult `system:web-browsing-v2` first. After bookings complete, inspect Gmail (`system:gmail-find`) to verify confirmation details, update the Master Google Doc, and forward confirmations to companions (`system:gmail-compose`) when requested.

### Phase 7: In-Trip Live Support Mode

- During an active trip, respond concisely without regenerating the full plan: provide immediate weather/closure indoor pivots, open nearby restaurant backups with walking minutes, and local emergency numbers + verified Taiwan representative office (`駐外館處`) hotlines.

## Gotchas

- Never finalize or update a Master Google Doc without running `scripts/audit_itinerary.py` (passing `--banned-terms` whenever a city, hotel, or transport mode was changed).
- Never omit personal medicine, climate-matched skincare, or 24-hour home-to-home travel insurance calculations.
- Never cancel an existing hotel reservation before confirming the replacement booking with the hotel.
