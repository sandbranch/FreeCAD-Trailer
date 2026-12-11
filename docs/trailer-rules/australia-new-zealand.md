# Trailer rules: Australia and New Zealand

Research notes for the FreeCAD-Trailer rule checker. Compiled 2026-12-11.

Status key:

- **checked**: the official page or legislation text was fetched and read, and it says this.
- **search summary**: taken only from search-engine snippets or a secondary site; the
  official text was not read (many Australian and NZ government sites refused automated
  fetching: nhvr.gov.au, infrastructure.gov.au, transport.nsw.gov.au, legislation.nsw.gov.au,
  vicroads, nzta.govt.nz, legislation.govt.nz). Verify these before the checker treats them
  as hard limits.
- **not found**: no source found for a number.

Masses: Australian law uses ATM (aggregate trailer mass: total laden trailer mass including
the part resting on the tow vehicle) and GTM (gross trailer mass: mass carried by the trailer
axles when coupled). Several thresholds below are on GTM, not ATM. NZ uses GVM / gross laden
weight of the trailer.

## Comparison (headline numbers)

| Rule | Australia | New Zealand |
|---|---|---|
| Max width | 2.5 m (checked) | 2.55 m (search summary) |
| Max height | 4.3 m (checked) | 4.3 m (search summary; not 4.25 m) |
| Max single trailer length (one axle group, drawbar trailer) | 8.5 m coupling pivot to axle centre (checked); 12.5 m total for motor vehicles, no separate total length for this trailer type found in ALVSR | 12.5 m incl. drawbar and load (search summary) |
| Max car + trailer combination length | 19 m (checked) | 22 m towing vehicle + simple trailer (search summary) |
| Rear overhang (single axle group trailer) | lesser of load space ahead of overhang line, or 3.7 m (checked) | load max 4 m behind rear axle (search summary) |
| Heavy threshold | trailer ATM over 4.5 t = heavy vehicle under HVNL (checked) | trailer GVM over 3500 kg = heavy, needs CoF (search summary) |
| Trailer brakes required | GTM over 750 kg (checked) | over 2000 kg (search summary) |
| Brakes on all wheels | GTM over 2 t (checked) | not found (rule: service brake on each wheel of at least one axle) |
| Breakaway brake | GTM over 2 t, hold 15 min (checked) | over 2500 kg mandatory; 2001-2500 kg unless two safety chains (search summary) |
| Car licence towing | class C: tow vehicle GVM up to 4.5 t; no trailer cap found (checked) | class 1 full: combined 6000 kg (search summary) |
| Towing speed | posted limit, except NSW 100 km/h if GCM over 4.5 t, WA 100 km/h for any towing (checked) | 90 km/h (search summary) |
| Tow ball load | guidance only: NSW 5-10 %, WA 8-10 % of ATM (checked) | guidance only: about 10 % (search summary) |

## Australia

### Table

| Rule | Value | Status | Source |
|---|---|---|---|
| Max width, any trailer (new build, ADR) | 2,500 mm | checked | ADR 43/04 cl. 6.2.6.1, https://www.legislation.gov.au/F2006L01430/2023-10-01/2023-10-01/text/original/pdf |
| Max height, any trailer except livestock (ADR) | 4.3 m | checked | ADR 43/04 cl. 6.2.4.1, same URL |
| Max width, in use | 2.5 m | checked | Australian Light Vehicle Standards Rules 2015 (ALVSR) r 66, https://pcc.gov.au/uniform/2019/Australian-Light-Vehicle-Standards-Rules-2015-22-November-2019 |
| Max height, in use | 4.3 m | checked | ALVSR r 67, same URL |
| Max length, motor vehicle | 12.5 m | checked | ALVSR r 61 |
| Max length, combination | 19 m | checked | ALVSR r 63; also NSW towing page and SA towing page |
| Drawbar length, trailer with one axle group (coupling pivot to axle group centre) | max 8.5 m | checked | ALVSR r 65(2) |
| Rear overhang, trailer with one axle group or single axle | lesser of load-carrying length ahead of overhang line, or 3.7 m | checked | ALVSR r 64(2) |
| Ground clearance | at least 100 mm within 1 m of an axle; 1/30 of axle spacing at midpoint | checked | ALVSR r 68 |
| Load side projection on trailer | max 150 mm each side, overall max 2.5 m | checked | NSW towing page, https://www.nsw.gov.au/driving-boating-and-transport/driving-nsw/roads-safety-and-rules/vehicle-safety-and-compliance/towing-a-caravan |
| Trailer category TA (very light) | single axle, GTM not over 0.75 t | checked | ADR Definitions and Vehicle Categories 2005, https://www.legislation.gov.au/F2005L03850/2025-12-06/2025-12-06/text/original/epub/OEBPS/document_1/document_1.html |
| Trailer category TB (light) | GTM not over 3.5 t (other than TA) | checked | same |
| Trailer category TC (medium) | GTM over 3.5 t, not over 10 t | checked | same |
| Trailer category TD (heavy) | GTM over 10 t | checked | same |
| "Light vehicle" (trailer) | ATM 4.5 t or less | checked | ALVSR r 3 definitions |
| Heavy vehicle (HVNL s 6) | GVM or ATM more than 4.5 t; a combination including such a vehicle is also heavy | checked | HVNL (Qld) s 6, https://www.legislation.qld.gov.au/view/whole/html/inforce/2026-09-30/act-2012-hvnlq |
| Brakes required (in use) | GTM over 750 kg: brakes on at least 1 wheel each end of 1 or more axles | checked | ALVSR r 126(1) |
| Brakes on all wheels (new build, up to 4.5 t ATM) | GTM over 2 t | checked | ADR 38/05 cl. 5.2, https://www.legislation.gov.au/F2018L00692/2025-01-30/2025-01-30/text/original/pdf |
| Over-run (override) brakes allowed | GTM up to 2 t only | checked | ADR 38/05 cl. 5.3; WA IB-129 |
| Breakaway brake | GTM over 2 t; must apply automatically and stay on at least 15 min | checked | ADR 38/05 cl. 5.4; ALVSR r 127(2) (also: hold on 12 % grade) |
| Brake control from driver's seat | GTM over 2 t | checked | ALVSR r 127(1) |
| Trailers over 4.5 t ATM | full ADR 38 requirements (service brake on all wheels, break-away, parking brake, and more) | checked | ADR 38/05 cl. 5.5, 6 |
| WA practical note on brakes | "Generally a trailer with a GTM of 2 tonnes must have brakes on 2 axles" | checked | WA IB-129, https://www.transport.wa.gov.au/mediaFiles/licensing/LBU_VS_IB_129.pdf |
| Towing mass, no manufacturer rating | braked: 1.5 x unladen mass of tow vehicle; unbraked: tow vehicle unladen mass | checked | NSW towing page; SA page adds unbraked cap of 750 kg GTM and over-run braked cap of tow vehicle unladen mass, https://www.sa.gov.au/topics/driving-and-transport/vehicles/vehicle-standards-and-modifications/loads-and-towing/light-vehicle-towing-regulations |
| Towbar / coupling | must not be loaded beyond manufacturer's rating | checked | ALVSR r 145(1) |
| 50 mm ball couplings | for ATM up to 3,500 kg; 3,500-4,500 kg needs a 75 mm ball or other coupling rated to ATM (WA); pintle for up to 4,500 kg (Qld) | checked | WA Safe Towing Guide, https://www.transport.wa.gov.au/mediaFiles/licensing/DVS_P_Safe_Towing_Guide.pdf ; Qld, https://qld.gov.au/transport/vehicle-safety/towing/towing-equipment |
| 50 mm ball height | towbar adjustable to 350-460 mm ground to ball centre | checked | WA Safe Towing Guide |
| Safety chains | ATM up to 2,500 kg: at least 1; 2,500-3,500 kg: 2 chains rated 3,500 kg; over 3,500 kg: 2 chains, 800 MPa steel, breaking load above ATM | checked | Qld towing equipment page; NSW page agrees on 1 vs 2 chains at 2,500 kg |
| Safety chain legal basis | required if the trailer has no breakaway brakes | checked | ALVSR r 146(2) |
| Tow ball download | no legal percentage found; guidance 5-10 % (NSW), 8-10 % of ATM (WA); download counts toward tow vehicle GVM (WA) | checked | NSW towing page; WA Safe Towing Guide |
| Licence class C | vehicles up to 4.5 t GVM, up to 12 seats; NSW page gives no trailer limit; SA: may tow a single trailer within combination mass limits | checked | https://www.nsw.gov.au/driving-boating-and-transport/driving-nsw/driver-and-rider-licences/licence-classes-and-conditions/classes ; https://www.sa.gov.au/topics/driving-and-transport/drivers-and-licences/drivers-licence/driver-s-licence-classes |
| Explicit trailer mass cap for class C | not found | not found | |
| LR / MR licence trailer limit | trailer up to 9 t GVM | search summary | Tas and NSW licence class pages (snippets) |
| NSW P1 provisional | may tow trailers up to 250 kg unladen; learners may not tow | checked | NSW towing page |
| Speed, NSW | 100 km/h max if tow vehicle over 4.5 t GVM or combination over 4.5 t GCM | checked | NSW towing page |
| Speed, WA | 100 km/h max for any vehicle towing a trailer or caravan | checked | https://www.wa.gov.au/organisation/road-safety-commission/towing ; WA Safe Towing Guide |
| Speed, Vic, SA, Qld, ACT, NT | no towing-specific limit found; posted limit applies | search summary | motoring media snippets (NRMA, carsguide) |
| Speed, Tas | towing-specific limit reported only for combinations over 12 t | search summary | motoring media snippets |
| Home-built trailer, 4.5 t ATM or less | build to VSB1 Revision 6 or higher; concessional RAV entry approval (for fewer than 4 low-ATM trailers per year); VIN requested with the RAV application; RAV entry required for trailers made on or after 1 July 2023; NSW: unregistered vehicle inspection before registration, VIN stamped at least 7 mm high | checked | NSW, https://www.nsw.gov.au/driving-boating-and-transport/vehicle-registration/how-to-register/trailers/new-concessional-trailers |
| ROVER (federal online system for RAV approvals) | applications go through ROVER | search summary | infrastructure.gov.au snippets (site refused fetch) |
| VSB1 latest | Revision 6, an August 2026 issue exists with sections under review | search summary | https://www.infrastructure.gov.au/sites/default/files/documents/vsb1-revision-6-trailers-with-an-aggregate-trailer-mass-of-4.5-tonnes-or-less-august-2026.pdf (not readable here) |
| Home-built trailer over 4.5 t ATM | VSB1 does not apply; must meet full ADRs for its category (TC/TD); heavy vehicle registration; details of the over-4.5 t RAV pathway | not found | |
| Oversize: Class 1 load-carrying vehicle notice | National Class 1 Load Carrying Vehicle Dimension Exemption Notice 2026 (No.1), 1 May 2026 to 30 April 2030, ACT/NSW/Qld/SA/Vic; e.g. NSW truck up to 5.0 m wide, 5.0 m high; truck and trailer 19.0 m | checked | https://www.legislation.gov.au/C2026G00261/asmade/2026-04-29/text/original/epub/OEBPS/document_1/document_1.html |
| Load restraint performance (light vehicle guide 2018) | forward 0.8 g, sideways 0.5 g, rearward 0.5 g, upward 0.2 g (if load not fully contained / friction relied on) | search summary | NTC Load Restraint Guide for Light Vehicles 2018, https://www.ntc.gov.au/load-restraint-guide (refused fetch) |

### Notes, Australia

**Dimension sources.** ADR 43/04 sets the limits a new trailer must be built to; the ALVSR
(model law adopted by each state, sometimes with changes, e.g. NSW in Schedule 2 of the Road
Transport (Vehicle Registration) Regulation 2017) sets the in-use limits. The ALVSR copy read is
the PCC consolidation current at 22 November 2019; check the adopting state's version for later
changes. Neither ADR 43 nor the ALVSR has a separate total-length limit for a drawbar trailer with
one axle group; it is controlled by the 8.5 m coupling-to-axle limit, the 3.7 m rear overhang
limit and the 19 m combination limit. A 9 m THOW with a 2 m drawbar fits within these if the axle
group is placed so the rear overhang stays at or below 3.7 m and the load-space rule.

**Correction to the brief: TC and TD.** The ADR categories are TA up to 0.75 t, TB up to 3.5 t,
TC 3.5 to 10 t, TD over 10 t, all on GTM. The 4.5 t line is not a category boundary; it is
where VSB1 stops (VSB1 covers ATM 4.5 t or less), where ADR 38 switches to the full heavy-trailer
requirements, and where HVNL "heavy vehicle" starts. So a 5 t THOW is category TC and a heavy
vehicle.

**Brakes summary for the checker (Australia):** GTM up to 750 kg none; over 750 kg brakes on at
least one axle (both ends); over 2 t brakes on all wheels, operable from the driver's seat,
breakaway (15 min), no over-run brakes; over 4.5 t ATM full ADR 38 heavy trailer rules. Note
the 2 t thresholds are on GTM, so a trailer with 2.2 t ATM and 200 kg ball load has GTM 2.0 t.

**THOWs over 4.5 t.** A trailer with ATM over 4.5 t is a heavy vehicle (HVNL s 6), and so is
the whole combination, even behind a light tow vehicle. Consequences: HVNL mass, dimension,
loading and fatigue duties apply; VSB1 and the low-ATM concessional RAV pathway no longer apply;
the trailer must meet the full ADR set for category TC (ADR 38 heavy trailer brakes, etc.).
The Australian Tiny House Association trailer guide (secondary, read) says electric brakes are
fine up to 4,500 kg but a heavier trailer needs something else (e.g. air over hydraulic), and
that a THOW heavier than its trailer ATM is unroadworthy and cannot be moved on its own wheels:
https://fredstinyhouses.com.au/wp-content/uploads/2024/08/ATHA-Trailer-Guide.pdf . The guide
also says over-dimension THOWs that cannot be registered may move on an unregistered vehicle
permit if roadworthy (secondary). HVNL does not apply in WA and NT (they use their own laws);
this was not checked in this session.

**Licence.** Class C covers a tow vehicle up to 4.5 t GVM. No official page read states a
trailer mass cap for class C; limits come from the tow vehicle's rated towing capacity and GCM.
Whether a class C licence holder may legally tow a trailer with ATM over 4.5 t (making a heavy
combination) was not resolved.

**Speed.** NSW: 100 km/h if over 4.5 t GCM (most THOW combinations). WA: 100 km/h for all towing.
Other states: no towing limit found on an official page.

**Oversize.** A THOW wider than 2.5 m or taller than 4.3 m is oversize. If it is carried as a
load on a truck it is a large indivisible item on a Class 1 load-carrying vehicle (needs a notice
or permit); the 2026 national Class 1 dimension notice above sets up to 5.0 m wide and 5.0 m high
in NSW, ACT and Vic. How a light (4.5 t or less) THOW towed on its own wheels gets an oversize
permit is a state matter; not checked.

**Planning status of a parked THOW (Australia).** Varies by state and council (search summary
except where noted):

- NSW: clause 77 of the Local Government (Manufactured Home Estates, Caravan Parks, Camping
  Grounds and Moveable Dwellings) Regulation 2021 allows up to 2 caravans on private land without
  approval for stays of up to 2 consecutive days and up to 60 days in 12 months; longer residential
  use needs council approval, and councils warn that units sold as "caravans" that do not meet the
  caravan definition are not exempt. Sources: council pages, e.g.
  https://www.tweed.nsw.gov.au/CaravansOnPrivateProperty ,
  https://begavalley.nsw.gov.au/council/moveable-dwellings-do-they-need-approval .
- Victoria: no state exemption found. Yarra Ranges says tiny houses are not exempt from planning
  or building controls; Surf Coast Shire runs a THOW pilot (to December 2026) that requires the
  house to stay on its trailer.
  https://www.yarraranges.vic.gov.au/Our-services/Planning-building-and-development/Planning/Research-before-you-apply/Answers-to-common-application-questions/Tiny-Houses-in-the-Yarra-Ranges ,
  https://www.surfcoast.vic.gov.au/Community/Housing/Tiny-Houses-on-Wheels-Pilot .
- Tasmania: State Planning Office fact sheet (December 2024) says whether a permit is needed
  depends on zone, design and location; building and plumbing permits are separate.
  https://www.stateplanning.tas.gov.au/news-and-events/2024/tiny_fact_sheet .

## New Zealand

Almost every NZTA and legislation.govt.nz page refused automated fetching (bot protection), so
most NZ transport numbers below are search summaries from NZTA page snippets. The building law
part is checked from the court judgment.

### Table

| Rule | Value | Status | Source |
|---|---|---|---|
| Max width | 2.55 m (excl. side marker lights, indicators, tyre bulge) | search summary | NZTA light trailers page, https://www.nzta.govt.nz/vehicles/vehicle-types/vehicle-classes-and-standards/vehicle-dimensions-and-mass/light-trailers |
| Max height | 4.3 m | search summary | same; also NZTA overdimension factsheet 53, https://www.nzta.govt.nz/assets/resources/factsheets/53/docs/53-overdimension.pdf |
| Max length, light simple trailer | 12.5 m incl. drawbar and load | search summary | NZTA light trailers page |
| Forward distance, simple trailer | 8.5 m | search summary | NZTA snippet citing VDAM 2016 |
| Max length, towing vehicle + simple trailer | 22 m (incl. load, excl. collapsible mirrors); 20 m for other combinations | search summary | NZTA light trailers page |
| Load rear projection (light vehicle guide) | max 4 m behind rear axle; max 1.275 m either side of trailer centre line; flag/light if more than 1 m behind trailer | search summary | NZTA Guide to safe loading and towing, https://www.nzta.govt.nz/resources/glovebox-guide-safe-loading-towing/guide-safe-loading-towing |
| Governing rule | Land Transport Rule: Vehicle Dimensions and Mass 2016 (Rule 41001/2016), consolidated as at 3 November 2025 | search summary | https://nzta.govt.nz/resources/rules/land-transport-rule-vehicle-dimensions-and-mass-2016-index |
| Trailer classes | TA up to 0.75 t; TB 0.75-3.5 t; TC over 3.5 t up to 10 t; TD over 10 t (GVM) | search summary | NZTA vehicle inspection portal snippets |
| Light trailer | GVM 3500 kg or less | search summary | NZTA |
| Heavy trailer, CoF | GVM over 3500 kg needs a certificate of fitness (CoF) | search summary | https://www.nzta.govt.nz/vehicles/warrants-and-certificates/certificate-of-fitness |
| Light trailer, WoF | must be registered, licensed and have WoF inspections; need not be continuously licensed | search summary | https://www.nzta.govt.nz/vehicles/vehicle-types/motorhomes-caravans-light-trailers |
| Brakes, 2000 kg or less | service brake not required; if fitted, on each wheel of at least one axle; breakaway unless coupling + safety chain | search summary | NZTA Guide to safe loading and towing; Light-vehicle Brakes Rule 2002 |
| Brakes, 2001-2500 kg | service brake (direct or indirect) required; breakaway required unless coupling + two safety chains | search summary | same |
| Brakes, 2501-3500 kg | service brake required (2019 amendment allows indirect or direct); breakaway required; class TB at 2500 kg or more needs parking brake (1 in 5 slope) | search summary | Light-vehicle Brakes Amendment 2019, https://www.nzta.govt.nz/assets/resources/rules/docs/light-vehicle-brakes-amendment-2019.pdf |
| Breakaway performance | applies automatically and stays applied at least 15 min | search summary | NZTA inspection portal |
| Heavy trailer brakes | Heavy-vehicle Brakes Rule 2006 applies over 3500 kg | search summary | https://nzta.govt.nz/assets/resources/rules/docs/heavy-vehicle-brakes-2006-as-at-3-november-2025.pdf |
| Class 1 licence, full | combined weight of vehicle, trailer and load max 6000 kg | search summary | NZTA Road Code, https://nzta.govt.nz/roadcode/general-road-code/about-your-vehicle/safe-loading-and-towing-for-light-vehicles/ |
| Class 1 licence, learner/restricted | combined max 4500 kg | search summary | same |
| Light vehicle towing a heavy trailer | trailer gross mass max 1.5 x towing vehicle gross mass, or manufacturer's max towed mass (not at 40 km/h or less) | search summary | NZTA snippet, VDAM rule text |
| Unbraked trailer guidance | laden trailer at most 3/4 of tow vehicle unladen weight (advice) | search summary | NZTA Guide to safe loading and towing |
| Tow ball load | about 10 % of trailer + load (advice) | search summary | same |
| Towing speed | 90 km/h for light vehicles towing (rigid connection); 50 km/h with non-rigid connection | search summary | NZTA speed limits / motorhomes pages |
| Overdimension Category 1 | width/forward-distance pairs 2.55 m/11.4 m, 3.1 m/10.5 m, 3.7 m/8.5 m; flags or panels | search summary | NZTA factsheet 53 |
| Overdimension Category 2 | over 3.1 m wide; OVERSIZE signs; amber beacon over 3.7 m | search summary | same |
| Overdimension permit needed | over 5 m high, over 25 m long, overhang over 7 m, or cannot meet category conditions; Cat 1 and 2 may run without a permit if they meet VDAM operating requirements | search summary | same |
| Load restraint (light vehicles) | load must be restrained so it cannot shift; no numeric g-values found for light vehicles | search summary | NZTA light vehicle guide |
| Load restraint (trucks, heavy trailers, loads over 500 kg) | Truck Loading Code: forward 1.0 g, rearward and sideways 0.5 g, vertical 0.2 g | search summary | https://www.nzta.govt.nz/assets/resources/roadcode/truck-loading-code/docs/tlc.pdf |
| Scratch-built trailer: LVV certification | not found for trailers specifically; NZTA says a locally built motorhome may need Low Volume Vehicle or Heavy Vehicle Specialist certification | search summary | NZTA motorhomes page |
| THOW as building (Dall) | a THOW with wheels, chassis, axles, brakes, lights, drawbar, hitch, valid registration and WoF, incapable of being fixed to the ground, is a vehicle and not "immovable", so not a building under Building Act 2004 s 8 | checked | Dall v Chief Executive of MBIE [2020] NZDC 2612, https://districtcourts.govt.nz/assets/secure/2020-07-22/2020-NZDC-2612_Dall-v-Chief-Executive-of-the-Ministry-of-Business-Innovation-and-Employment.pdf |
| Granny flat exemption | building consent exemption for single-storey standalone dwellings up to 70 m2, in force 15 January 2026 (Building Act Schedule 1A); setback 2 m; notify council before and after | search summary | https://www.building.govt.nz/about-building-performance/all-news-and-updates/new-update-page-5 ; https://www.building.govt.nz/assets/Uploads/projects-and-consents/granny-flats-exemption/fact-sheet-granny-flats-for-homeowners.pdf |

### Notes, New Zealand

**Correction to the brief: height.** NZTA snippets consistently give 4.3 m maximum height, the same
as Australia. The 4.25 m figure appears only on some tiny-house sites (4.27 m is a Lyttelton
Tunnel route limit). Treat 4.3 m as the likely limit but check the VDAM rule text.

**Correction to the brief: CoF threshold and classes.** NZ uses the same class letters as
Australia (TA to 0.75 t, TB to 3.5 t, TC to 10 t, TD above), and the heavy/CoF line is 3500 kg
GVM, so a TC trailer (e.g. a 4 t THOW) needs a CoF, not only TD.

**Brakes summary for the checker (NZ):** up to 2000 kg no service brake needed; 2001-2500 kg
service brake, breakaway unless two chains; over 2500 kg service brake plus breakaway; over
3500 kg heavy-vehicle brake rule. All search summary.

**Licence.** A full class 1 licence covers combined vehicle + trailer + load up to 6000 kg. A
typical 2.5 t tow vehicle limits the THOW to about 3.5 t; heavier THOWs need a class 2 licence
(search summary for the class 2 point).

**Width.** NZ allows 2.55 m, 50 mm more than Australia. A THOW designed at 2.55 m is legal in NZ
and oversize in Australia.

**Building status of a parked THOW.** Dall (District Court, Christchurch, Judge Callaghan, hearing
and judgment 19 February 2020, published July 2020) set aside MBIE Determination 2019/017. Key
reasons (checked): the unit had wheels, chassis, axles, brakes, lights, drawbar and hitch; a valid
registration and WoF; it was incapable of being removed from the trailer and fixed to the land;
it was self-contained for services; it had been moved; and it was "indistinguishable in any
material way from a caravan". The court said its finding would differ if the unit were designed
to be moved off the wheels and fixed to the land. Later MBIE determinations and appeals apply the
same test case by case (search summary). Design implication for the workbench: a THOW meant to
stay a vehicle in NZ should be built so the house cannot be detached and fixed down, keep
road-legal running gear, and stay registered and warranted. Resource consent (district plans)
is a separate question and was not researched.

The granny flat exemption (from 15 January 2026) is for built dwellings up to 70 m2 and is not a
THOW pathway; it is an alternative for people who would otherwise fix a tiny house to the ground.

## Unresolved

- VSB1 Revision 6 text itself could not be read (infrastructure.gov.au refused fetches); the
  brake thresholds were instead checked in ADR 38/05 and the ALVSR, which VSB1 follows.
- Australian heavy (over 4.5 t) home-built trailer approval pathway: not found.
- Whether a class C licence may tow a trailer over 4.5 t ATM: not found.
- NZ figures: all transport numbers are search summaries; the VDAM 2016 and Light-vehicle Brakes
  2002 consolidated PDFs on nzta.govt.nz are the documents to read.
- NZ LVV certification requirement for scratch-built trailers and THOWs: not found.
- Light THOW oversize permits on own wheels (both countries): not found.
