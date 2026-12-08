# Mode A: Public Transit, Rail & Ride-Hailing Reference

Load this reference for urban and transit-rich destinations (e.g., Japan, Thailand, Korea, European cities) or the public-transit leg of a Hybrid trip.

## Steps

1. **Live Transit & Walking Routes**:
   - Query `google_maps_tool:find_directions` (`travel_mode: "transit"` or `"walking"`) and `google:search` for airport transfers (e.g., Narita Express, Skyliner, Haruka, JR Rapid Airport, Bangkok Airport Rail Link / DMK Red Line), metro/rail lines, intercity bullet trains, and first/last train cutoffs.
   - When arrival and departure use different airports (e.g., DMK arrival vs. BKK departure), explicitly highlight the airport difference in bold so the traveler never goes to the wrong airport.
2. **Transit Passes & Contactless IC Cards**:
   - Compare regional/city passes against point-to-point fares (e.g., JR Hokkaido regional passes, Tokyo Subway Ticket, Bangkok BTS/MRT) and only recommend passes that mathematically pay off.
   - List contactless IC/payment options (Apple Wallet Suica/PASMO/ICOCA, Visa contactless on Sapporo Subway / Bangkok MRT, Rabbit Card) plus local ride-hailing apps (Grab, Bolt, Uber, GO Taxi).
3. **Luggage Logistics**:
   - Plan station coin lockers, luggage forwarding (e.g., Yamato Ta-Q-Bin), or hotel luggage storage before check-in / after check-out, especially on transfer days or red-eye arrivals.
4. **Clickable Navigation Links**:
   - Generate clickable Google Maps transit/walking links (`https://www.google.com/maps/dir/?api=1&origin=...&destination=...&travelmode=transit`) for key daily hops and airport transfers.
