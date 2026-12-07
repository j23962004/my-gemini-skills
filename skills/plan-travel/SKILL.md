---
name: plan-travel
description: Universal end-to-end travel planning, live price auditing, public transit or road-trip routing, curated restaurant planning, risk prevention, pre-delivery error auditing, in-trip live support, and booking-sync workflow modeled on a 7-section Master Google Doc. Trigger whenever the user invokes plan_travel or plan-travel, or inputs any travel destination (e.g., Japan, Thailand, US, Europe, Korea) and date range asking to plan a trip, flights, hotels, public transit, car rental, restaurants, travel insurance, eSIM, or assist with bookings, cancellations, or live on-trip pivots.
---
# plan-travel

Plan, audit, risk-proof, and maintain complete end-to-end trips for any destination and travel style (public transit, self-drive road trip, or hybrid) from a simple destination and date range input, producing a unified 7-section Master Google Doc and orchestrating live search, dining curation, booking assistance, Gmail verification, companion sharing, and on-trip contingency support.

## When to Use

- The user invokes `plan_travel` or `plan-travel` with a destination and date range.
- The user asks to plan a multi-day domestic or international trip (Japan, Thailand, Korea, Europe, US, Australia, etc.) covering flights, hotels, public transit or car rental, curated restaurants, attractions, budget, and pre-trip essentials.
- The user wants live hotel/flight/transit/rental price audits, booking or cancellation execution via remote browser, syncing new confirmation emails into a master itinerary Google Doc, or live in-trip adjustments (rain pivots, queue backups, emergencies).

## Core Principles

- Default to Traditional Chinese (Taiwan), departing from Taiwan (TPE), showing both local currency and TWD equivalents unless the user specifies otherwise.
- Automatically select the right transport mode for the destination: **Mode A (Public Transit, Rail & Ride-Hailing)** for urban/transit-rich destinations (e.g., Japan, Thailand, Korea, European cities), **Mode B (Self-Drive Road Trip)** for car-centric destinations (e.g., US National Parks, Hokkaido, Okinawa, New Zealand, Iceland), or **Hybrid** when combining both.
- **Proactive Pacing Pushback**: If a requested itinerary is overly packed, stacks heavy sightseeing onto a red-eye/jet-lag arrival day, or creates unrealistic transit/driving transfers, explicitly push back with concrete, better-paced alternatives rather than blindly cramming everything in.
- Never omit operational details that cause real-world friction: transit passes and last-train cutoffs (or every-2-hour rest stops and fuel timing for road trips), curated restaurants with closing days and reservation rules, holiday closures, attraction fees, local tipping norms, travel insurance, eSIM, personal medicine, and climate-specific skincare/health gear.
- Verify live prices, transit routes, restaurant hours, holiday schedules, official ticket fees, and OTA legitimacy via tools before finalizing recommendations. Strictly separate **verified live/official prices (`已查證實價`)** from **rough estimates (`暫估`)** in budgets—never treat missing taxes or fees as zero.

## Steps

### Phase 1: Discovery, Transport Mode & Live Price Audit

1. Confirm trip parameters (destination, exact dates, headcount, companion email if sharing, transport preference, dining/budget style). Check existing Gmail/Drive context if bookings already exist.
2. Search live flights (`system:flights-search-and-status`, `google:search`) and hotels (`system:hotels-search`, `google_maps_tool:find_places`).
3. Audit booked or candidate hotel rates against live market prices on a tax-inclusive apples-to-apples basis (separating pre-tax quotes from local taxes, city/accommodation taxes, and resort fees). Compare official member rates vs. major OTAs vs. discount OTAs.
4. Before recommending any discount third-party OTA, verify its Trustpilot and Reddit reputation. Always enforce the zero-risk swap rule: book the new refundable deal first, confirm the hotel's own system received it after 24-48 hours, and only then cancel the old reservation.

### Phase 2: Transport Routing (Auto-Select Mode A or Mode B)

#### Mode A: Public Transit, Rail & Ride-Hailing (e.g., Japan, Thailand, Korea, Europe)

1. Query live transit and walking routes using `google_maps_tool:find_directions` (`travel_mode: "transit"` or `"walking"`) and `google:search` for airport transfers (e.g., Narita Express, Skyliner, Haruka, Airport Rail Link), metro/rail lines, intercity bullet trains, and first/last train times.
2. Evaluate transit passes vs. point-to-point tickets (e.g., JR regional passes, Tokyo Subway Ticket, Bangkok BTS/MRT) and list local IC/contactless options (Apple Wallet Suica/PASMO/ICOCA, Rabbit Card/MRT Visa contactless) plus local ride-hailing apps (Grab, Bolt, Uber, GO Taxi).
3. Include luggage logistics (station coin lockers, luggage forwarding such as Yamato Ta-Q-Bin, hotel luggage storage before check-in/after check-out).
4. Generate clickable Google Maps transit/walking links (`https://www.google.com/maps/dir/?api=1&origin=...&destination=...&travelmode=transit`) for key daily hops and airport transfers.

#### Mode B: Self-Drive Road Trip (e.g., US, Hokkaido, NZ, Australia)

1. Break down car rental corporate discounts, included vs. required add-on insurance (CDW/LDW vs. SLP/SLI liability), 2nd driver rules, pickup/return cutoff times, and seasonal vehicle checks (AWD, snow tires/chains, winter washer fluid, ice scraper).
2. Design hazard-avoidance driving routes (avoiding icy mountain switchbacks, seasonal road closures, and unpaved roads banned by rental contracts) and generate clickable multi-stop Google Maps driving links (`travelmode=driving`).
3. Build **every-2-hour rest stops**, exact refuel towns (keeping tank above 1/4 in remote/winter areas, noting foreign-card pump ZIP code workarounds), and route **Costco/supermarket stops** (checking holiday hours, Taiwan Costco card compatibility, and accepted card networks) directly into the daily itinerary.

### Phase 3: Curated Restaurant & Local Dining Planning

1. For every day and neighborhood, curate concrete breakfast, lunch, dinner, cafe/dessert, and night-market/street-food options using `google_maps_tool:find_places` (checking ratings, opening hours, `MENU_HIGHLIGHTS`, and `MAP_URL`) and `google:search` (e.g., Tabelog, Michelin Bib Gourmand, local food guides).
2. Explicitly verify and record for each restaurant:

   - Exact neighborhood proximity and walking/transit minutes from the preceding attraction or hotel.
   - Weekly closing days (公休日), lunch/dinner break hours, and holiday hours.
   - Reservation requirements and booking platforms (e.g., Tabelog, TableCheck, Omakase, AutoReserve, Chope, OpenTable, or walk-in queue timing).
   - Payment methods (cash-only ramen/street food vs. credit card), dress codes (e.g., rooftop bars), and 1-2 nearby backup restaurants in case of long queues or closures.

3. For road trips or apartment stays with kitchens, pair restaurant picks with supermarket/Costco budget meal options.

### Phase 4: Season, Daylight, Holidays, Attractions & Tipping Audit

1. Check exact local sunrise/sunset times, weather patterns, time zones (including DST or regional exceptions), and public holidays during the travel window so no day schedules closed stores, closed shrines/museums, or unsafe night travel.
2. Audit every attraction for exact admission fees, parking fees, pass coverage vs. exclusions, advance ticket windows (e.g., Shibuya Sky, teamLab, USJ, Grand Palace, National Parks), dress codes (temples), and venue bag/drone rules.
3. Compile destination-specific tipping norms (e.g., 0% in Japan, small tips/service charge in Thailand, 18-20% in the US) and calculate a recommended foreign cash total with small-bill denomination breakdown (separating cash-only spots from cashless venues).

### Phase 5: Mandatory Pre-Trip Essentials (Never Omit)

1. **Taiwan Travel Insurance (旅平險 + 不便險)**: Calculate exact 24-hour coverage days from leaving home in Taiwan to returning home (including dateline and flight-delay buffer). Compare top Taiwan insurers (Chubb/安達, Cathay/國泰, Fubon/富邦, Taiwan Fire & Marine/台產) with region-appropriate medical multipliers (US/Canada 2.5-3x, Japan/Korea/Europe/AU/NZ 1.5-2x), statutory infectious disease coverage, emergency rescue, and flight-delay payouts. Remind unmarried companions to apply separately online via official insurer portals, and note that travel insurance does not cover rental-car driving liability.
2. **eSIM & Connectivity**: Recommend the strongest local carrier networks for the destination (e.g., Docomo/au/SoftBank in Japan, AIS/TrueMove H in Thailand, Verizon/AT&T in the US), dual-SIM settings to keep Taiwan bank OTP SMS active, and offline Google Maps plus offline ticket/booking PDFs.
3. **Personal Medicine & Climate-Specific Health/Skincare Kit (個人常備藥品與氣候防護)**:

   - **Personal Medicine**: Always list personal prescription meds (in original packaging with English prescription note if needed), pain/fever relievers (止痛退燒藥), cold/flu meds and throat lozenges (感冒藥、喉糖), GI/stomach and anti-diarrheal meds (腸胃藥、止瀉藥), motion-sickness meds (暈車藥), allergy meds, band-aids/blister pads (OK繃、水泡貼), and warn about destination customs medication restrictions (such as codeine or pseudoephedrine limits).
   - **Dry / Winter / Desert / High-Altitude Climate**: Explicitly remind high-moisture lip balm (高保濕護唇膏), Vaseline (凡士林, also prevents dry-air nosebleeds), hand cream and body lotion (護手霜、身體乳), saline nasal spray and moisturizing eye drops (生理食鹽水鼻噴／保濕眼藥水), sunglasses, and high-SPF sunscreen.
   - **Hot / Humid / Tropical Climate**: Explicitly remind high-SPF sunscreen, DEET/Picaridin mosquito repellent (防蚊液), oral electrolyte packets (電解質粉), and cooling wipes/portable fan.

4. **Entry & Documents**: List passports, visas/entry forms (e.g., Visit Japan Web, Thailand Digital Arrival Card, ESTA), Taiwan driver's license + IDP/Japanese translation if driving, seasonal clothing/footwear, power adapters/voltage, and customs food rules.

### Phase 6: Pre-Delivery Automated Error Audit, Master Google Doc & Booking/Sync Workflow

1. **Mandatory Pre-Delivery Error-Audit Gate**: Before creating or finalizing the Master Google Doc, run a dedicated sanity check across the entire itinerary and fix any error found:
   - Exact date-to-weekday alignment (星期與日期零誤差) and overnight-flight / timezone / dateline date shifts.
   - Zero visits scheduled on restaurant weekly closing days (公休日), mid-day break hours, or local public holidays.
   - Realistic airport transfer, immigration, baggage, intercity rail, and driving buffers (no impossible connections or dark-hour hazardous drives).
   - Consistent Paid vs. Pending totals and explicit labeling of verified live prices (`已查證實價`) vs. estimates (`暫估`).
2. Create or update a single 7-section Master Google Doc via `system:google-docs`:

   - Section 1: Flights & Local Transport (Airport Transfer, Rail/Transit Pass & Ride-Hailing Plan OR Car Rental & Insurance Breakdown)
   - Section 2: Daily Overview Table, Seasonal/Safety Rules & Clickable Google Maps Links (Transit/Walking/Driving)
   - Section 3: Detailed Day-by-Day Itinerary (integrating transit hops or every-2-hour rest stops, curated restaurants with closing days/reservation links/backups, and flexible indoor/weather fallback plans)
   - Section 4: Master Hotel Table, Paid vs. Pending Payment Totals (separating `已查證實價` vs. `暫估`), & Actionable Pre-Trip To-Do List with **Computed Reservation Deadlines** (exact opening dates/times calculated backward from the trip dates for restaurants, attractions, and rail tickets, plus Insurance, eSIM, and Entry Forms)
   - Section 5: Pre-Trip Packing Checklist (including Personal Medicine & Climate Skincare Kit) & Destination-Specific Operational Pitfalls
   - Section 6: Transit Pass, IC Card & Ride-Hailing Cheat Sheet (Mode A) OR Route Costco/Supermarket & Refuel Schedule (Mode B)
   - Section 7: Attraction Fees, Pass Coverage, Dining Budget (`已查證實價` vs. `暫估`), Tipping Rules & Cash Denomination Guide

3. **Booking & Cancellation Assistance**: Load `system:web-browsing-v2` before using `web_browser_agent:actuate` to check live checkout rates, prepare bookings up to payment, or cancel old reservations. If payment policies or anti-bot protections block automation, immediately explain why and provide exact pre-filtered direct links.
4. **Post-Booking Gmail Verification & Companion Sync**: Whenever the user completes a booking or buys insurance, inspect Gmail (`system:gmail-find`) to verify dates, names, room/coverage details, payment schedules, and cancellation deadlines. Update the Master Google Doc and forward confirmation/cancellation emails to travel companions (`system:gmail-compose`) when requested.

### Phase 7: In-Trip Live Support Mode (On-the-Ground Pivots)

When the user messages during an active trip, respond immediately and concisely without regenerating the full plan:

- **Weather / Closure Pivot**: Swap outdoor stops for curated nearby indoor alternatives matched to current neighborhood and hours.
- **Long-Queue Dining Backup**: Immediately surface 1–2 verified nearby backup restaurants that are open right now with walking minutes and Google Maps links.
- **Emergency Assistance**: For lost passports, theft, or urgent medical needs, immediately provide local emergency numbers, nearest police station or English/Mandarin-friendly hospital/clinic, and the local Taiwan representative office (駐外館處) emergency hotline.

## Gotchas

- Never assume self-drive for urban transit destinations like Tokyo, Osaka, Kyoto, Seoul, or Bangkok; default to public transit, walking, and ride-hailing unless the user explicitly asks to rent a car.
- Always verify restaurant weekly closing days (公休日), lunch/dinner breaks, and reservation lead times so the user never arrives at a closed or reservation-only restaurant.
- Never omit the Pre-Delivery Error-Audit Gate before finalizing a Master Google Doc.
- Never treat missing taxes, resort fees, or unverified ticket prices as zero; always label `已查證實價` vs. `暫估`.
- Never omit personal medicine and climate-matched skincare (such as lip balm, Vaseline, lotion, and nasal spray for dry/winter/desert trips, or mosquito repellent and electrolytes for tropical trips).
- Never place Costco, supermarket, or attraction stops on dates/times when they are closed for local holidays.
- Never cancel an existing hotel reservation before confirming the replacement booking and verifying cancellation terms.
- Never calculate travel insurance days by destination nights alone; calculate exact 24-hour blocks from leaving home in Taiwan to returning home.
- Keep payment tracking split clearly into already paid vs. pending/on-site charges, and update totals immediately after every rebooking or cancellation.
