# EV charging prices

Pay-as-you-go prices (no membership or subscription) at public EV chargers in a
fixed local search area, checked weekly.

- `prices/latest.csv` – this week's prices, cheapest first
- `prices/history/` – one CSV per check, for tracking changes
- `data/sites.csv` – the master list the tables are built from
- `update.py` – rebuilds the CSVs and the table below from `data/sites.csv`

**How prices are found.** Each week the site list is checked against Zapmap's public
site pages and each operator's own price page. Where an operator publishes only a range
(Be.EV, for example), the top of the range is shown and the notes say so. A blank price
means the operator doesn't publish one. Always check the charger or app before plugging in.

<!-- TABLE:START -->
_Last checked: 2026-11-29. 57 sites._

| Site | Postcode | Price (p/kWh) | Operator | Speed | How to pay | Notes |
|---|---|---|---|---|---|---|
| The AA Cheadle | SK8 2BP | 0p | ChargePoint | Fast | ChargePoint app | Zapmap: free to use |
| Brook Street Car Park | SK11 7AW | 42p | Qwello | Fast | Web pay | Zapmap PAYG 42p/kWh plus £1.20/hour |
| Churchill Way Car Park | SK11 6AY | 42p | Qwello | Fast | Web pay | Zapmap PAYG 42p/kWh plus £1.20/hour |
| The Carrs Car Park | SK9 4AA | 42p | Qwello | Fast | Web pay | Zapmap PAYG 42p/kWh plus £1.20/hour |
| Whalley Hayes Car Park | SK10 1BS | 42p | Qwello | Fast | Web pay | Zapmap PAYG 42p/kWh plus £1.20/hour |
| Tesco Extra Wilmslow Handforth | SK9 3PA | 44p | Pod Point (Tesco) | Fast 7kW | Pod Point app (free account) | Tesco 7kW rate; Zapmap says check app |
| Tesco Superstore Macclesfield | SK10 2AB | 44p | Pod Point (Tesco) | Fast 7kW | Pod Point app (free account) | Tesco 7kW rate |
| Mereside Multi-Storey, Alderley Park | SK10 4TG | 45p | Pod Point | Fast | Pod Point app | Open Charge Map (may be out of date) |
| Quarry Bank (National Trust) | SK9 4LA | 48p | RAW Charging | Fast / rapid | Web pay / contactless | Zapmap PAYG 48p and 60p (two tariffs) |
| Pure Offices Brooks Drive | SK8 3TD | 50p | Evolt | Fast | Web pay | Zapmap PAYG 50p |
| The Tytherington Club | SK10 2JP | 54p | Roam / EVC | Fast | Web pay | Zapmap PAYG 54p (25 Nov) |
| Hollin House Hotel | SK10 5BG | 55p | Pair Recharge | Fast | App | Zapmap (20 Nov) |
| Macclesfield Leisure Centre | SK10 4AF | 55p | GeniePoint | Fast | Contactless / web pay | Zapmap PAYG 55p (28 Nov) |
| Shrigley Hall Hotel & Spa | SK10 5SB | 55p | Pair Recharge | Fast | App | Zapmap (22 Nov) |
| Lady Barn House School | SK8 1JE | 57p | Tap Electric | Fast | Tap Electric app / web pay | Zapmap PAYG 57p |
| Positive Energy - DoubleTree Manchester Airport | M90 4HL | 57p | Positive Energy | Fast 11kW | App / web pay | Open Charge Map (may be out of date) |
| National Trust Alderley Edge | SK10 4UB | 58p | RAW Charging | Fast / rapid | Web pay / contactless | Zapmap PAYG 58p and 72p (two tariffs) |
| Lidl Hempshaw Lane | SK1 4LG | 62p | Lidl | Rapid 50kW | Web pay / contactless | Lidl network rate as at Wilmslow (Lidl Plus app 59p) |
| Lidl Wilmslow | SK9 2TA | 62p | Lidl | Rapid 50kW + 7kW | Web pay / contactless | Zapmap PAYG 62p (Zap-Pay 74p). Lidl Plus app 59p |
| Caroline Street | SK3 9DJ | 65p | Be.EV | Fast | Be.EV app / web pay | Be.EV fast 25-65p, varies by site; max shown |
| Cheadle Royal Business Park | SK8 3GY | 65p | Be.EV | Fast 7kW | Be.EV app / web pay | Be.EV fast 25-65p, varies by site; max shown |
| Churchgate Car Park | SK1 1YG | 65p | Be.EV | Fast 7kW | Be.EV app / web pay | Be.EV fast 25-65p, varies by site; max shown |
| Greenpark Road | M22 4DN | 65p | Be.EV (ex-GMEV) | Fast 7kW | Be.EV app / web pay | Former GMEV site; Be.EV fast max shown |
| Heaton Lane Multi Storey | SK4 1AQ | 65p | Be.EV | Fast 7kW | Be.EV app / web pay | Be.EV fast 25-65p, varies by site; max shown |
| Meadway West Car Park | SK7 1JZ | 65p | Be.EV | Fast 7kW | Be.EV app / web pay | Be.EV fast 25-65p, varies by site; max shown |
| Mellor Road Car Park | SK8 5AU | 65p | Be.EV | Fast | Be.EV app / web pay | Be.EV fast 25-65p, varies by site; max shown |
| Simonsway | M22 5RX | 65p | Be.EV (ex-GMEV) | Fast 7kW | Be.EV app / web pay | Former GMEV site; Be.EV fast max shown |
| St Petersgate | SK1 1HL | 65p | Be.EV | Fast 7kW | Be.EV app / web pay | Be.EV fast 25-65p, varies by site; max shown |
| Woods Lane Car Park | SK8 7JU | 65p | Be.EV | Fast | Be.EV app / web pay | Be.EV fast 25-65p, varies by site; max shown |
| Wythenshawe Forum | M22 5RX | 65p | Be.EV (ex-GMEV) | Fast 7kW | Be.EV app / web pay | Former Charge Your Car/GMEV site; Be.EV fast max shown |
| Stockport Exchange | SK1 3BP | 67p | PLUG Charging | Fast | Web pay | Zapmap PAYG 67p |
| West Way Nissan Stockport | SK1 4AA | 68p | Nissan dealer | Fast | - | Zapmap (Jun 2026) |
| Brocklehurst Arms | SK10 2HA | 75p | Evyve | Rapid | Contactless or Evyve app | Evyve network rapid rate; Zapmap says check app |
| Bulls Head Handforth | SK9 3EW | 75p | Evyve | Rapid | Contactless or Evyve app | Evyve network rapid rate; Zapmap says check app |
| Bulls Head Hazel Grove | SK7 4PS | 75p | Evyve | Rapid | Contactless or Evyve app | Evyve network rapid rate; Zapmap says check app |
| De Trafford Arms | SK9 7AA | 75p | Evyve | Rapid | Contactless or Evyve app | Evyve network rapid rate; Zapmap says check app |
| AG Wilmslow Ltd | SK9 3LF | 79p | Project EV | Slow | Project EV app or RFID | Zapmap (7 Oct) |
| MFG Civic Centre | M22 5RG | 79p | MFG EV Power | Ultra-rapid 150kW | Contactless | MFG contactless 79p (59p in MFG app) |
| Massie Street Car Park | SK8 1BW | 79p | Be.EV | Rapid 50kW + 7kW | Contactless or Be.EV app | Be.EV rapid 59-79p, varies by site; max shown |
| New Bridge Lane | SK1 2NR | 79p | Be.EV | Rapid 43kW+ | Contactless or Be.EV app | Be.EV rapid 59-79p, varies by site; max shown |
| M&S Handforth | SK9 3PB | 85p | BP Pulse | Ultra-rapid 150kW + rapid | Contactless | bp pulse contactless: 85p ultra-rapid, 79p rapid (bp pricing page). Zapmap lists 89p/85p for this site |
| Stanley Green Retail Park | SK8 6PT | 85p | Gridserve | Rapid | Contactless | Zapmap (24 Nov) |
| Sainsbury's / South Drive Car Park | SK9 1NW | 89p | Osprey | Rapid 50kW | Contactless | Zapmap PAYG 89p (24 Nov) |
| Shell Tytherington | SK10 2JP | 89p | Shell Recharge | Rapid | Contactless | Zapmap (25 Nov) |
| The Wilmslow Lodge | SK9 1PA | 89p | Be.EV | Ultra-rapid | Contactless or Be.EV app | Be.EV ultra-rapid 59-89p, varies by site; max shown |
| Co-op Heald Green | SK8 3QD | 92p | InstaVolt | Rapid | Contactless | Zapmap PAYG 92p (19 Nov) |
| McDonald's Stockport | SK1 3SS | 92p | InstaVolt | Rapid 120kW | Contactless | InstaVolt contactless 92p |
| Alderley Park Multi-Storey | SK10 4TG | not published | Pod Point | Fast | Pod Point app | Price not published; check app |
| Best Western Plus Pinewood | SK9 3LF | not published | Zero Carbon World | Fast 7kW | Hotel guests | Destination charger, usually free for guests; ask hotel |
| BizSpace Cheadle Place | SK8 2JX | not published | Roam / EVC | Fast 22kW | - | Price not published |
| Handforth Dean Retail Park | SK9 3RW | not published | Pod Point | Fast 7kW | Pod Point app | Price not published; check app |
| Hazel Grove Park and Ride | SK7 6AD | not published | Unknown | Fast | - | Old Open Charge Map record says free with bus ride; unverified |
| MIOC, Styal Road | M22 5WB | not published | Unknown | Fast 22kW | - | Price not published |
| Pool Bank Car Park | SK10 5PW | not published | Connected Kerb | Slow | Connected Kerb app | Price not published; check app |
| SureStore Self Storage Wilmslow | SK9 1NT | not published | Pod Point | Fast 7kW | Pod Point app | Price not published; check app |
| The Alexandra Hospital | SK8 2PX | not published | Other | Fast | - | Price not published |
| West Park Macclesfield | SK10 3BJ | not published | GeniePoint | Fast | GeniePoint app / web pay | Price not published; GeniePoint fast at Macclesfield Leisure is 55p |
<!-- TABLE:END -->

See [CHANGELOG.md](CHANGELOG.md) for what changed each week.
