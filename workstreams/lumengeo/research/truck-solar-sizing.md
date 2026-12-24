# US truck & trailer solar: market sizing for LumenGeo

*Helper analysis for Dave Winkle (PGA). Drafted 2026-12-22. All sources read 2026-12-22 unless noted. "(?)" = not verified. "Est." = my estimate, math shown.*

## Bottom line

The US market for solar on refrigerated trucks and trailers is **small and real: about $5–30M/yr today (base ~$15M), growing to roughly $7–117M/yr by 2030 (base ~$34M, ~32,000 units/yr)**. That is about the size of the architectural BIPV core in Dave's GTM plan ($40–150M). Today almost all of it is **commodity 50–200 W "trickle" panels** that keep transport refrigeration unit (TRU) and liftgate batteries charged, at $400–1,000 per unit, sold through Carrier Transicold and Thermo King dealers. The upside is **1.5–5 kW solar roofs on hybrid and electric TRUs**. That segment is under $3M today and depends on electrification that California no longer mandates: CARB withdrew its zero-emission truck-TRU turnover rule in January 2025. **LumenGeo's realistic slice in year 3 is about $0–0.7M (base ~$0.3M), or ~$1–3M if it wins one OEM or integrator supply slot.** That is similar to or below the BIPV SOM ($0.5–4.5M). The sales cycle is not short: proven fleet adoption runs through a 6–24 month pilot and then a spec on the next trailer order. **Recommendation: pursue narrowly.** Use one integrator-led pilot of high-power flexible roofs for electric-TRU straight trucks or e-trailers, time-boxed to 90 days of qualification work. Don't make it the lead US lane, and don't chase the trickle-panel accessory market against Carrier, Thermo King and PowerFilm.

## 1. Installed base and new builds

| Segment | Installed base (US) | New units/yr | Already solar-equipped |
|---|---|---|---|
| Reefer trailers | **Est. 400–550k** (base 450k): ~35–40k/yr built × 10–14 yr service life. Cross-check: 189,338 trailer TRUs operate in California alone, 48,002 CA-based + 141,336 out-of-state ([CARB TRU Part 2 workshop, Jul 2026, slide 9](https://ww2.arb.ca.gov/sites/default/files/2026-07/Transport%20Refrigeration%20Units%20%28TRU%29%20Part%202%20Summer%202026%20Foundational%20Workshop%20English.pdf)). TMC projects 434,680 US reefer trailers by 2029 (?) (trucknews summary of TMC IR 2022-1, page would not load) | ~30,500 (2025), 29,000 (2026), 34,500 (2027), 38,500 (2030) ([Marqstats](https://marqstats.com/reports/us-refrigerated-truck-market/)); 43,000 in 2023 peak | **Unknown.** Est. 5–20% carry a TRU trickle panel (?). Evidence is anecdotal: one US fleet specced Thermo King panels on half its new trailers after a 2-yr, 5-trailer test ([HDT](https://www.truckinginfo.com/articles/how-fleets-are-using-solar-power), 2017) |
| Refrigerated straight trucks (Class 4–7) | **Est. 120–200k**: ~14k/yr × 9–14 yr. CA has 10,598 truck TRUs ([CARB workshop](https://ww2.arb.ca.gov/sites/default/files/2026-07/Transport%20Refrigeration%20Units%20%28TRU%29%20Part%202%20Summer%202026%20Foundational%20Workshop%20English.pdf)) | ~14,000 (2025) → 15,900 (2030) ([Marqstats](https://marqstats.com/reports/us-refrigerated-truck-market/)) | Unknown (?) |
| Dry vans (context) | Not verified (?). Latest national count found is all commercial trailers, 4.69M in 2000 (BTS, via search) | All trailers: 198k (2026), 262k (2027) forecast ([ACT via Transport Topics, Sep 2026](https://www.ttnews.com/articles/trailer-comeback-2026)) | Solar telematics trackers are common and built into the tracker (e.g., Spireon FleetLocate Solar, [HDT](https://www.truckinginfo.com/articles/how-fleets-are-using-solar-power)). That is not a module market |

Timing: the reefer fleet is "the oldest it has ever been" and ACT sees the "front end of the turn in reefer van demand". The replacement cycle runs 2026–2028 ([Transport Topics](https://www.ttnews.com/articles/trailer-comeback-2026)). That is the window to get onto new-trailer specs.

## 2. Use cases and unit economics

| Use case | Size | Installed $/unit | Value / payback | Source |
|---|---|---|---|---|
| TRU battery trickle charge | ~20–120 W | $400–500 (Thermo King ThermoLite, 13×26 in) | Avoided dead-battery road calls (one fleet: "two jump-starts a year, that's $600"), longer battery life, some fuel. NACFE puts TRU support in its "invest" zone with ~2-yr payback (?) and says fuel savings are "a very small part" of the benefit. Thermo King's European case: up to 1,000 L fuel/yr per trailer, $63k for 76 trailers (~$830 each) vs >$60k/yr saved (vendor claim, ~1-yr payback) | [HDT, Thermo King](https://www.truckinginfo.com/blogposts/thermo-king-solar-panels-keep-batteries-charged) (date n/a); [NACFE exec summary 2018](https://nacfe.org/wp-content/uploads/2018/02/NACFE-Solar-Exec-Summary-June-2018.pdf); [Trane/ECS case 2022](https://www.tranetechnologies.com/en/index/blog/customer-stories/leveraging-energy-from-sun-to-reduce-carbon-emissions.html) |
| Liftgate battery | ~100 W | <$1,000 per trailer | Keeps liftgates working; one fleet scaled from a test to 75 trailers | [HDT liftgate blog](https://www.truckinginfo.com/blogpost/179531/solar-panels-cure-problem-of-run-down-liftgate-batteries) (~2014) |
| Telematics | <10 W, built in | in tracker price | ~100% tracking availability | [Transport Topics on NACFE](https://ttnews.com/articles/nacfe-issues-confidence-report-solar-panels-trucks-trailers) |
| Hybrid/electric TRU roof | 1.5–5 kW | **Est. $5–9k** (3–4 kW × $1.5–2.5/W vehicle-grade, installed) | Diesel TRU burns ~0.8 gal/h × 2,500 h ≈ 2,000 gal/yr ([Transport Topics](https://www.ttnews.com/articles/reefer-diesel-double-whammy)). **Est.:** 3.5 kWp × ~1,000 kWh/kWp/yr (flat roof, derated for dirt, shade and indoor parking) ≈ 3,500 kWh, or 25–40% of an electric TRU's ~10,000 kWh/yr (4 kW avg × 2,500 h). That offsets ~500–800 gal ≈ $1.9–3.0k/yr at $3.75/gal (?) → **2–5 yr payback on the solar portion** | eNow 1,800 W system cooled a dairy truck through a CA summer ([search summary of HDT 2018](https://www.truckinginfo.com/news/solar-powered-reefer-successfully-tested-in-california)) (?) |

Caveat: NACFE found "limited evidence ... that the payback ... matches that claimed by the solar panel suppliers" ([Transport Topics](https://ttnews.com/articles/nacfe-issues-confidence-report-solar-panels-trucks-trailers)). Fleets buy battery uptime first and fuel savings second.

## 3. Market size

**Bottom-up, $/yr (units × attach × $/unit). Est.; assumptions below.**

| | 2026 (current) | 2030 low | 2030 base | 2030 high |
|---|---|---|---|---|
| A. Trickle panels: new reefer trailers | 29k × 30% | 30k × 20% | 38.5k × 35% | 38.5k × 50% |
| A. Trickle: new straight trucks | 13.7k × 20% | 14k × 10% | 15.9k × 20% | 15.9k × 30% |
| A. Trickle: retrofit of installed base | 450k × 2.5% | 400k × 1.5% | 450k × 3% | 550k × 5% |
| A. units / $ per unit | 22.7k / $600 | 13.4k / $400 | 30.2k / $600 | 51.5k / $1,000 |
| **A. $/yr** | **$13.6M** | **$5.4M** | **$18.1M** | **$51.5M** |
| B. High-power roofs: new refrigerated units × electrified share × solar attach | 42.7k × 4% × 15% | 50k × 5% × 15% | 54.4k × 14% × 30% | 58k × 25% × 50% |
| B. units / $ per unit | ~260 / $7k | ~380 / $5k | ~2,300 / $7k | ~7,250 / $9k |
| **B. $/yr** | **$1.8M** | **$1.9M** | **$16.0M** | **$65.3M** |
| **Total $/yr** | **~$15M (range $5–30M)** | **~$7M** | **~$34M** | **~$117M** |
| Total units/yr | ~23k | ~14k | ~32k | ~59k |
| **Module content only** (what LumenGeo would sell; Est. 30–50% of system $) | $5–8M | $2–4M | $10–17M | $35–58M |

**Top-down cross-check.** US refrigerated truck and trailer equipment (new units incl. TRU) is $4.27B in 2025, rising to $6.04B in 2030 ([Marqstats](https://marqstats.com/reports/us-refrigerated-truck-market/), a secondary commercial estimate). If solar is 0.2–0.8% of equipment value today, that is $9–34M. At 0.3–2.0% in 2030, it is $18–121M (base 0.6% ≈ $36M). This reconciles with bottom-up (current $5–30M, 2030 $7–117M, base $34M). Top-down excludes retrofits, so it slightly understates segment A. Marqstats also projects electrified TRUs at ~14% share by 2030 and uses that as the base electrified share in segment B.

**Assumptions**

| Assumption | Value | Basis |
|---|---|---|
| Reefer trailer service life | 10–14 yr | TMC: first owners keep 7–10 yr, then resale (?) (trucknews summary) |
| Trickle-panel attach, new trailers | 20–50% | Est. Both TRU makers offer factory/dealer panels ([Carrier](https://www.carrier.com/us/en/cold-chain/truck-trailer/parts/solar-charging-system.html)). No public attach data |
| Retrofit rate | 1.5–5%/yr of base | Est. |
| Electrified share of new units, 2030 | 5–25% (base 14%) | [Marqstats](https://marqstats.com/reports/us-refrigerated-truck-market/) base; low reflects no CA mandate |
| Solar attach on electrified units | 15–50% | Est. Nivalis/SolarEdge Gen-3 solar + e-axle trailer is due 2028 ([Electrek](https://electrek.co/2026/05/04/nivalis-buys-solaredge-paving-the-way-for-solar-powered-reefer-trailers-in-the-us/)) |
| Module share of system $ | 30–50% | Est. The rest is controller, install, OEM/dealer margin |

## 4. Drivers and policy

| Driver | Status (verified) |
|---|---|
| CARB zero-emission truck-TRU rule (15%/yr turnover from end-2023, all truck TRUs ZE by 2029) | **Not enforceable.** EPA authorized the rest of the 2022 TRU amendments on Jan 3, 2025, but did not act on the ZE rule. CARB withdrew the request on Jan 13, 2025 ([CARB letter](https://www.epa.gov/system/files/documents/2025-01/ca-tru-carb-withdrawal-ltr-2025-1-13.pdf)). CARB: "Truck TRU owners ... are not required to turnover their truck TRU fleet to zero-emission" ([CARB update, Jun 11 2025](https://ww2.arb.ca.gov/sites/default/files/2025-06/TRU%20Implementation%20Update_Authorization_June%202025.pdf)). The rule only ever covered trucks, not trailers ([FreightWaves, Dec 2023](https://www.freightwaves.com/news/court-kills-carbs-30-reefer-truck-fee-but-refrigeration-unit-rules-intact)) |
| CARB TRU "Part 2" (trailer TRUs, gensets, containers) | **Concept stage.** July 15, 2026 workshop; data requested by Aug 28, 2026 ([CARB](https://ww2.arb.ca.gov/our-work/programs/transport-refrigeration-unit/new-transport-refrigeration-unit-regulation)). No adoption date confirmed. Any new rule would likely also need EPA authorization (?) |
| Remaining CA rules | Low-GWP refrigerant (≤2,200) for new diesel truck TRUs ([CARB Jun 2025](https://ww2.arb.ca.gov/sites/default/files/2025-06/TRU%20Implementation%20Update_Authorization_June%202025.pdf)). This doesn't drive solar |
| Incentives | CA CORE vouchers listed at $65k (trailer eTRU) and $50k (truck eTRU) as of Jan 2024 (?) (Thermo King page via search, not confirmed). Nivalis says stacked incentives can cover "up to 100%" of electrified refrigeration ([Electrek](https://electrek.co/2026/05/04/nivalis-buys-solaredge-paving-the-way-for-solar-powered-reefer-trailers-in-the-us/), vendor claim). No NC or federal solar-on-vehicle incentive found |
| Economics | Old fleet plus a replacement cycle ([Transport Topics](https://www.ttnews.com/articles/trailer-comeback-2026)). Battery uptime and road-call avoidance. Shippers' and grocers' Scope 3 targets (?) |

## 5. Buyers and route to market

| Route | Who | Cycle / deal size |
|---|---|---|
| TRU OEM accessory (dominant today) | Carrier Transicold, Thermo King (duopoly per [Marqstats](https://marqstats.com/reports/us-refrigerated-truck-market/)) and their dealer networks | OEM supplier qualification likely 12–24 months (?). Supply deals are large but go to incumbents |
| Trailer and body OEM spec | Utility, Great Dane, Wabash, Hyundai Translead; truck-body builders (Morgan, Kidron and others (?)) | Spec is set in the order season (Sept onward). Fleet chooses options per order |
| Fleets direct | Reefer truckload carriers, lessors (e.g., Premier Trailer Leasing), food distributors (Sysco, US Foods, PFG (?)), grocers | Pattern: **pilot 4–5 units for 6 months–2 years → spec on next order**. The ECS pilot was 4 trailers for 6 months, then 76 ([Trane](https://www.tranetechnologies.com/en/index/blog/customer-stories/leveraging-energy-from-sun-to-reduce-carbon-emissions.html)). K&J tested 5 trailers for 2 years, then half its fleet ([HDT](https://www.truckinginfo.com/articles/how-fleets-are-using-solar-power)). **Est. deal: 50–500 units × $500–7,000 = $25k–$3.5M** |
| E-trailer / eTRU integrators | Nivalis (bought SolarEdge e-Mobility, closed Feb 11, 2026), Thermo King/Carrier electric units, Utility + Schmitz Cargobull hybrid units ([Marqstats](https://marqstats.com/reports/us-refrigerated-truck-market/)) | Best fit for high-power flexible roofs. Engineering-led and slower, but fewer, larger accounts |

## 6. Competitors already selling in the US

| Company | Offer | Traction (public) |
|---|---|---|
| Carrier Transicold | TRU-mount, trailer-roof and trailer-door solar charging; 5-yr output warranty | Factory/dealer option ([Carrier](https://www.carrier.com/us/en/cold-chain/truck-trailer/parts/solar-charging-system.html)) |
| Thermo King (Trane) | ThermoLite panels, TracKing telematics | US fleet adoption ([HDT](https://www.truckinginfo.com/articles/how-fleets-are-using-solar-power)); EU 76-trailer case |
| eNow (US) | Flexible panels for liftgates, APUs and TRUs; 1.8 kW solar-electric reefer with Wabash/Carrier (2018–21) | Several hundred Navistar trucks at one Texas fleet (2017). XL Fleet deal for 1,000 units (2021), delivery unconfirmed (?) |
| Nivalis Energy | TRU-POWER battery trailer; SolarEdge Gen-3 solar + e-axle trailer, commercial 2028 | Selling to North American fleets "for the past few years" ([Electrek](https://electrek.co/2026/05/04/nivalis-buys-solaredge-paving-the-way-for-solar-powered-reefer-trailers-in-the-us/)) |
| PowerFilm (US thin-film) | Flexible panels for Thermo King and Carrier reefers | Product blog only (?) |
| Spireon, Truck-Lite | Solar telematics | Premier Trailer Leasing switching to Spireon solar ([HDT](https://www.truckinginfo.com/articles/how-fleets-are-using-solar-power)) |
| Merlin Solar, Dometic Go Power! Fleet | Flexible fleet panels (?) | Not verified |
| Non-US reference points | Sono Motors (EU kits), Sunswap (AU), GreenChill/TIP (UK), CB Transport Refrigeration (UK, 1,500 panels) | [FleetPoint, May 2026](http://www.fleetpoint.org/logistics/refrigeration-units/solar-powered/cb-transport-refrigeration-passes-1500-solar-reefer-installations/) |

## 7. Fit for LumenGeo

- **Product match: partial.** Flexible CIGS/MonoFlex is the right form factor for roofs, where low weight, a low profile and no glass matter. LumenGeo's site lists MIPV ("solar solutions for vehicles") but **no truck reference and no published specs (weight, W/m², bend radius)** ([bipvlumengeo.com](https://bipvlumengeo.com/)). In the trickle segment, a single small panel is a commodity owned by Carrier, Thermo King and PowerFilm, so LumenGeo has no edge there. Its edge, if any, is **multi-kW full-roof arrays**.
- **Certifications needed (to verify):** module safety (UL 61730/IEC 61730 (?)), vibration, shock and thermal cycling for vehicles (e.g., SAE J1455 or ISO 16750 (?)), hail and road-debris impact, adhesive bond durability on aluminum or composite roofs at highway speeds, and fleet warranty terms (Carrier offers 5 years). **The new UL approval's scope is unconfirmed and likely covers building products, not vehicles (?).**
- **Origin and tariffs:** for China-origin modules, the new Section 232 duty of 15% (effective Dec 4, 2026) **stacks on top of** Section 301 and AD/CVD. Korea is capped at 15% combined with regular duty ([Norton Rose Fulbright](https://www.nortonrosefulbright.com/en/insights/publications/2026/08/us-imposes-tariffs-and-minimum-import-prices-on-polysilicon-and-derivative-solar-products)). Section 301 on Chinese cells and modules is 50% (?) (pv-tech via search). The $0.38/W minimum import price won't bind on specialty panels priced at $1.5+/W. **Supply from Korea, not China.** US final assembly would help with OEM buyers.
- **Regional angle:** in the Southeast and NC, high sun, a dense grocery and food-distribution base (Food Lion in Salisbury and Harris Teeter in Matthews are near Mooresville (?)) and short-haul straight-truck routes suit a solar-electric TRU pilot. In California, the mandate is gone but CORE incentives and Part 2 rulemaking keep it the electrification lead market.

**Recommendation: pursue narrowly.** Skip the trickle-panel accessory market. It is $5–18M/yr, a commodity, owned by the TRU duopoly, and a poor fit for tariffed imports. Target **high-power flexible roof arrays for electric/hybrid TRUs**, via one integrator (Nivalis, a trailer OEM's hybrid program, or an eTRU straight-truck upfitter) plus **one Southeast food-distribution pilot of 5–10 straight trucks**. Gate it on three answers from Leandre within 90 days: vehicle-grade test data (vibration, bonding, hail), Korean supply and US assembly, and a delivered price per watt. Expect about $0.3M/yr by year 3, or ~$1–3M if an integrator slot lands. That works as a credibility and cash-flow add-on to the BIPV plan, not a replacement. The "short sales cycle" holds only for accessory panels, where LumenGeo has no advantage. Real fleet and OEM adoption takes 6–24 months.

## 8. Could not verify

1. National reefer trailer and straight-truck installed base (TMC 434,680 by 2029 seen only in search summary; trucknews page failed twice). Installed-base figures above are estimates.
2. Share of reefer trailers already carrying solar; attach rates on new trailers.
3. Dry van installed base and current solar penetration.
4. Current US prices for Carrier or Thermo King panels (the $400–500 figure is undated) and for multi-kW vehicle roofs.
5. NACFE's exact refrigeration payback (chart value ~2 yr, read from the PDF layout).
6. Current CORE/HVIP eTRU voucher amounts; any NC or federal incentive.
7. Section 301 rate on Chinese modules today; the Korea Section 301 and AD/CVD position for LumenGeo's specific products.
8. LumenGeo flexible-module specs, vehicle test data, and the scope of its UL approval.
9. Traction of eNow/XL Fleet, Merlin Solar, Dometic and PowerFilm in US trucking.
10. Marqstats is a secondary commercial report. Its unit and share figures are used, but not independently confirmed.
