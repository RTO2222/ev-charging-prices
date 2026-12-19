# EV charging prices

Pay-as-you-go prices (no membership or subscription) at public EV chargers in a
fixed local search area, checked daily.

- `prices/latest.csv` – the latest prices, cheapest first
- `prices/history/` – one CSV per check, for tracking changes
- `data/sites.csv` – the master list the tables are built from
- `update.py` – rebuilds the CSVs and the table below from `data/sites.csv`

**How prices are found.** Every morning at about 07:23 (UK time) a Claude scheduled task checks the site list against Zapmap's public
site pages and each operator's own price page. Where an operator publishes only a range
(Be.EV, for example), the top of the range is shown and the notes say so. A blank price
means the operator doesn't publish one. Always check the charger or app before plugging in.

<!-- TABLE:START -->
_Last checked: 2026-12-19. 56 sites._

| Site | Postcode | Price (p/kWh) | Operator | Speed | How to pay | Notes |
|---|---|---|---|---|---|---|
| The Alexandra Hospital | SK8 2PX | 40p | Other | Fast | - | Zapmap 40p (older listing); current listing says consult the operator; not re-checked since 2026-12-13 |
| Brook Street Car Park | SK11 7AW | 42p | Qwello | Fast | Web pay | Zapmap PAYG 42p/kWh plus £1.20/hour |
| Churchill Way Car Park | SK11 6AY | 42p | Qwello | Fast | Web pay | Zapmap PAYG 42p/kWh plus £1.20/hour |
| The Carrs Car Park | SK9 4AA | 42p | Qwello | Fast | Web pay | Zapmap PAYG 42p/kWh plus £1.20/hour |
| Whalley Hayes Car Park | SK10 1BS | 42p | Qwello | Fast | Web pay | Zapmap PAYG 42p/kWh plus £1.20/hour |
| BizSpace Cheadle Place | SK8 2JX | 44p | Roam / EVC | Fast 22kW | - | Zapmap 44p plus 50p connection fee; listing last updated Dec 2024, may be out of date; not re-checked since 2026-12-13 |
| Tesco Extra Wilmslow Handforth | SK9 3PA | 44p | Pod Point (Tesco) | Fast 7kW | Pod Point app (free account) | Tesco 7kW rate; Zapmap says check Pod Point app; not re-checked since 2026-11-29 |
| Tesco Superstore Macclesfield | SK10 2AB | 44p | Pod Point (Tesco) | Fast 7kW | Pod Point app (free account) | Zapmap PAYG 44p |
| Mereside Multi-Storey, Alderley Park | SK10 4TG | 46p | Pod Point | Fast | Pod Point app | Zapmap PAYG 46p; not re-checked since 2026-12-13 |
| Quarry Bank (National Trust) | SK9 4LA | 48p | RAW Charging | Fast / rapid | Web pay / contactless | Zapmap PAYG 48p and 60p (two tariffs) |
| Pure Offices Brooks Drive | SK8 3TD | 50p | Evolt | Fast | Web pay | Zapmap PAYG 50p (last confirmed 2026-11-24); current Zapmap listing says check Evolt app; not re-checked since 2026-11-24 |
| Pool Bank Car Park | SK10 5PW | 53p | Connected Kerb | Slow | Connected Kerb app | Zapmap 53p |
| The Tytherington Club | SK10 2JP | 54p | Roam / EVC | Fast | Web pay | Zapmap PAYG 54p |
| Hollin House Hotel | SK10 5BG | 55p | Pair Recharge | Fast | App | Zapmap 55p |
| Macclesfield Leisure Centre | SK10 4AF | 55p | GeniePoint | Fast | Contactless / web pay | Zapmap PAYG 55p; a second Zapmap listing shows 79p |
| Shrigley Hall Hotel & Spa | SK10 5SB | 55p | Pair Recharge | Fast | App | Zapmap 55p |
| Lady Barn House School | SK8 1JE | 57p | Tap Electric | Fast | Tap Electric app / web pay | Zapmap PAYG 57p |
| Positive Energy - DoubleTree Manchester Airport | M90 4HL | 57p | Positive Energy | Fast 11kW | App / web pay | Zapmap 57p (network now shown as Pozitive Charge) |
| National Trust Alderley Edge | SK10 4UB | 58p | RAW Charging | Fast / rapid | Web pay / contactless | Zapmap PAYG 58p and 72p (two tariffs); Zapmap showed "Free to use" on 2026-12-19 but also "charges may apply", unconfirmed; not re-checked since 2026-12-18 |
| Caroline Street | SK3 9DJ | 59p | Be.EV | Fast | Be.EV app / web pay | Be.EV fast 25-59p, varies by site; max shown. Zapmap now lists 150kW chargers here (Be.EV ultra-rapid up to 91p); not re-checked since 2026-12-14 |
| Cheadle Royal Business Park | SK8 3GY | 59p | Be.EV | Fast 7kW | Be.EV app / web pay | Be.EV fast 25-59p, varies by site; max shown; not re-checked since 2026-12-14 |
| Churchgate Car Park | SK1 1YG | 59p | Be.EV | Fast 7kW | Be.EV app / web pay | Be.EV fast 25-59p, varies by site; max shown; not re-checked since 2026-12-14 |
| Greenpark Road | M22 4DN | 59p | Be.EV (ex-GMEV) | Fast 7kW | Be.EV app / web pay | Former GMEV site; Be.EV fast max shown; not re-checked since 2026-12-14 |
| Heaton Lane Multi Storey | SK4 1AQ | 59p | Be.EV | Fast 7kW | Be.EV app / web pay | Be.EV fast 25-59p, varies by site; max shown; not re-checked since 2026-12-14 |
| Meadway West Car Park | SK7 1JZ | 59p | Be.EV | Fast 7kW | Be.EV app / web pay | Be.EV fast 25-59p, varies by site; max shown; not re-checked since 2026-12-14 |
| Mellor Road Car Park | SK8 5AU | 59p | Be.EV | Fast | Be.EV app / web pay | Be.EV fast 25-59p, varies by site; max shown. Zapmap now lists 150kW chargers here (Be.EV ultra-rapid up to 91p); not re-checked since 2026-12-14 |
| Simonsway | M22 5RX | 59p | Be.EV (ex-GMEV) | Fast 7kW | Be.EV app / web pay | Former GMEV site; Be.EV fast max shown; not re-checked since 2026-12-14 |
| St Petersgate | SK1 1HL | 59p | Be.EV | Fast 7kW | Be.EV app / web pay | Be.EV fast 25-59p, varies by site; max shown; not re-checked since 2026-12-14 |
| Woods Lane Car Park | SK8 7JU | 59p | Be.EV | Fast | Be.EV app / web pay | Be.EV fast 25-59p, varies by site; max shown. Zapmap now lists 150kW+ chargers here (Be.EV ultra-rapid up to 91p); not re-checked since 2026-12-14 |
| Wythenshawe Forum | M22 5RX | 59p | Be.EV (ex-GMEV) | Fast 7kW | Be.EV app / web pay | Former Charge Your Car/GMEV site; Be.EV fast max shown; not re-checked since 2026-12-14 |
| Stockport Exchange | SK1 3BP | 67p | PLUG Charging | Fast | Web pay | Zapmap PAYG 67p |
| West Way Nissan Stockport | SK1 4AA | 68p | Nissan dealer | Fast | - | Zapmap 68p; an older (2024) E.ON Drive listing shows 48p |
| Lidl Hempshaw Lane | SK1 4LG | 74p | Lidl | Rapid 50kW | Web pay / contactless | Lidl's own page: rapid contactless/web 74p, Lidl Plus app 59p. Earlier Zapmap PAYG figure was 62p |
| Lidl Wilmslow | SK9 2TA | 74p | Lidl | Rapid 50kW + 7kW | Web pay / contactless | Lidl's own page: rapid contactless/web 74p, Lidl Plus app 59p. Earlier Zapmap PAYG figure was 62p |
| Brocklehurst Arms | SK10 2HA | 75p | Evyve | Rapid | Contactless or Evyve app | Evyve network rapid rate; Zapmap says check Evyve app; not re-checked since 2026-11-29 |
| Bulls Head Hazel Grove | SK7 4PS | 75p | Evyve | Rapid | Contactless or Evyve app | Zapmap 75p (older listing); current Zapmap listing says check Evyve app; not re-checked since 2026-11-29 |
| De Trafford Arms | SK9 7AA | 76p | Evyve | Rapid | Contactless or Evyve app | Zapmap PAYG 75-76p (older listing), max shown; current listing says check Evyve app; not re-checked since 2026-11-29 |
| AG Wilmslow Ltd | SK9 3LF | 79p | Project EV | Slow | Project EV app or RFID | Zapmap 79p |
| MFG Civic Centre | M22 5RG | 79p | MFG EV Power | Ultra-rapid 150kW | Contactless | Zapmap PAYG 79p; MFG standard rate 79p contactless (59p in MFG app); not re-checked since 2026-12-14 |
| Bulls Head Handforth | SK9 3EW | 80p | Evyve | Rapid | Contactless or Evyve app | Zapmap PAYG 80p (older listing); current listing says check Evyve app; not re-checked since 2026-11-29 |
| Massie Street Car Park | SK8 1BW | 84p | Be.EV | Rapid 50kW + 7kW | Contactless or Be.EV app | Be.EV rapid 59-84p, varies by site; max shown. A second Zapmap listing shows a 150kW hub (ultra-rapid up to 91p); not re-checked since 2026-12-14 |
| New Bridge Lane | SK1 2NR | 84p | Be.EV | Rapid 43kW+ | Contactless or Be.EV app | Be.EV rapid 59-84p, varies by site; max shown; not re-checked since 2026-12-14 |
| Stanley Green Retail Park | SK8 6PT | 85p | Gridserve | Rapid | Contactless | Zapmap 85p |
| M&S Handforth | SK9 3PB | 89p | BP Pulse | Ultra-rapid 150kW + rapid | Contactless | bp pulse contactless: 89p 150kW, 85p rapid (bppulse.co.uk pricing page); network.bppulse.co.uk shows 85p/79p |
| Sainsbury's / South Drive Car Park | SK9 1NW | 89p | Osprey | Rapid 50kW | Contactless | Zapmap PAYG 89p; Osprey's own page says rapid contactless 79p (some sites differ); not re-checked since 2026-12-13 |
| Shell Tytherington | SK10 2JP | 89p | Shell Recharge | Rapid | Contactless | Zapmap 89p |
| The Wilmslow Lodge | SK9 1PA | 91p | Be.EV | Ultra-rapid | Contactless or Be.EV app | Be.EV ultra-rapid 59-91p, varies by site; max shown |
| Co-op Heald Green | SK8 3QD | 92p | InstaVolt | Rapid | Contactless | Zapmap PAYG 92p |
| McDonald's Stockport | SK1 3SS | 92p | InstaVolt | Rapid 120kW | Contactless | Zapmap PAYG 92p |
| Best Western Plus Pinewood | SK9 3LF | 99p | Project EV | Fast 7kW | Project EV app or RFID | Zapmap 99p (listing last updated Dec 2024); now listed as Project EV |
| Alderley Park Multi-Storey | SK10 4TG | not published | Pod Point | Fast | Pod Point app | Price not published; only an old (2023) Zapmap listing shows 30p |
| Handforth Dean Retail Park | SK9 3RW | not published | Pod Point | Fast 7kW | Pod Point app | Price not published; check app |
| Hazel Grove Park and Ride | SK7 6AD | not published | Unknown | Fast | - | Open Charge Map marks it decommissioned; a 2023 comment says equipment removed; unverified |
| MIOC, Styal Road | M22 5WB | not published | Unknown | Fast 22kW | - | Price not published |
| SureStore Self Storage Wilmslow | SK9 1NT | not published | Pod Point | Fast 7kW | Pod Point app | Price not published; only an old (2024) Zapmap listing shows 30p |
| West Park Macclesfield | SK10 3BJ | not published | GeniePoint | Fast | GeniePoint app / web pay | Price not published for this site; GeniePoint network contactless up to 97p, but Macclesfield Leisure GeniePoint is 55p |
<!-- TABLE:END -->

See [CHANGELOG.md](CHANGELOG.md) for what changed each day.
