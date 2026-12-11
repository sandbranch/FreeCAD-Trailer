# Trailer rules: United Kingdom and Ireland

Researched 2026-12-11 for the FreeCAD-Trailer rule checker (teardrops, home-built
caravans, tiny houses on wheels).

Status column:

- **checked**: the official page or legislation text was fetched and read, and
  it says this.
- **search summary**: taken only from a search-result snippet or a secondary
  site; not read on an official page. Treat as provisional.
- **not found**: looked for, no source found. No number is given.

"GB" means England, Scotland and Wales. Northern Ireland (NI) differences are
noted where they matter. Irish government sites rsa.ie, ndls.ie and
citizensinformation.ie refused automated fetching (HTTP 403), so the Irish
rows rely on the Irish Statute Book (legislation as made, plus the amending
instruments named) and are marked accordingly.

## Quick comparison

| Rule | GB | Ireland |
|---|---|---|
| Max trailer width, car-towed | 2.55 m (any towing vehicle) | 2.50 m general; 2.55 m only for goods trailers over 3.5 t and some O3/O4 combinations |
| Max trailer length | 7 m (A-frame excluded); 12 m only for 4-wheel trailer behind a goods vehicle over 3,500 kg | 12 m, drawbar included |
| Max combination length | 18 m (gov.uk, towing vehicle over 3,500 kg) | 18.75 m |
| Height limit | none in law; signed bridges below 5.03 m; cab notice if over 3 m | no general limit found |
| Unbraked trailer | up to 750 kg loaded; towing vehicle kerb weight at least 2x trailer laden weight | brakes needed over 750 kg DGVW (search summary) |
| Licence B, trailer | since 16 Dec 2021: B gives BE, trailer up to 3,500 kg MAM (GB only) | trailer up to 750 kg, or heavier if combination up to 3,500 kg |
| Licence BE | trailer up to 3,500 kg MAM | trailer DGVW up to 3,500 kg |
| B96 | not in current GB leaflet (made redundant by the 2021 change) | code 96: combination 3,500-4,250 kg, trailer over 750 kg |
| Speed, car + trailer | 50 mph single, 60 mph dual and motorway | 80 km/h on all roads |
| Trailer over 3,500 kg | plating + annual test; living vans exempt only up to 3,500 kg | CVRT test applies to trailers for accommodation of persons over 3,500 kg DGVW |
| Planning: size limit of "caravan" | 20 m x 6.8 m, 3.05 m internal height (twin-unit) | no size definition found |

## United Kingdom

### Dimensions

| Rule | Value | Status | Source |
|---|---|---|---|
| Max trailer width, any towing vehicle | 2.55 m | checked | https://www.gov.uk/towing-with-car/weight-and-width-limits |
| Same in law: trailer drawn by motor vehicle other than motorcycle (C&U reg 8, Table item 4) | 2.55 m | checked | https://www.legislation.gov.uk/uksi/1986/1078/regulation/8 |
| Old 2.3 m limit for trailers behind light vehicles | Gone: Table items 5 to 7 omitted by amendment dated 20/04/2010 | checked | https://www.legislation.gov.uk/uksi/1986/1078/regulation/8 |
| Max trailer length, towing vehicle MAM up to 3,500 kg | 7 m | checked | https://www.gov.uk/towing-with-car/weight-and-width-limits |
| Same in law: "any other trailer" (C&U reg 7 Table item 9) | 7 m | checked | https://www.legislation.gov.uk/uksi/1986/1078/regulation/7 |
| Max trailer length, towing vehicle MAM over 3,500 kg | 12 m (law: trailer with at least 4 wheels drawn by a goods vehicle over 3,500 kg max gross weight, item 8) | checked | gov.uk page above; reg 7 above |
| Max vehicle + trailer, towing vehicle over 3,500 kg | 18 m | checked | https://www.gov.uk/towing-with-car/weight-and-width-limits |
| Max rear load overhang, towing vehicle over 3,500 kg | 3.05 m | checked | same |
| A-frame / drawbar in length | Excluded ("Maximum lengths do not include the A-frame"); in law, coupling parts excluded for reg 7 | checked | gov.uk page above; https://www.legislation.gov.uk/uksi/1986/1078/regulation/3 |
| Width measurement exclusions | Mirrors, lamps and reflectors, tyre bulge and others excluded from overall width | checked | https://www.legislation.gov.uk/uksi/1986/1078/regulation/3 |
| Legal height limit | None ("There is no legislation limiting the height of vehicles"), Network Rail bridge strike protocol, July 2014 | checked | https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/350114/network-rail-bridge-strike-protocol.pdf |
| Standard minimum bridge headroom before signing | 16 ft 6 in (5.03 m) | checked | same |
| Travelling height notice in cab | Required if overall travelling height of vehicle plus trailer exceeds 3 m; figures at least 40 mm tall | checked | https://www.legislation.gov.uk/uksi/1986/1078/regulation/10 |
| O1/O2 trailers longer than 7.0 m must have 2 axles (IVA requirement) | 2 axles over 7.0 m | checked | IVA 1T guidance notes, https://assets.publishing.service.gov.uk/media/6b0d84a1dd1c746a6c9dc12a/iva-trailers-guidance-notes.pdf |
| Rear marker boards (IVA, O1/O2) | Required over 8 m length | checked | https://www.gov.uk/government/publications/individual-vehicle-approval-iva-for-light-trailers-help-to-get-a-pass/individual-vehicle-approval-iva-for-light-trailers-help-to-get-a-pass |

### Licences

| Rule | Value | Status | Source |
|---|---|---|---|
| B licence (test passed from 1 Jan 1997), since 16 Dec 2021 | Automatically includes BE; trailer up to 3,500 kg MAM | checked | DVLA INF30 (6/25), https://assets.publishing.service.gov.uk/media/6876323a55c4bd0544dcae7d/inf30-requirements-for-towing-trailers-in-great-britain.pdf ; https://www.gov.uk/towing-with-car |
| Date of change and test stop | In force 16 Dec 2021; DVSA stopped car-and-trailer tests from 20 Sep (2021) | checked | DVSA bulletin, https://content.govdelivery.com/accounts/UKDVSA/bulletins/301309b |
| BE shown on licence | Added when a new photocard is issued | checked | same bulletin; gov.uk towing page |
| BE definition (test passed since 19 Jan 2013) | Category B vehicle + trailer, combination outside B, trailer MAM not over 3,500 kg | checked | INF30 |
| Licence before 1 Jan 1997 | Vehicle + trailer combined up to 8,250 kg MAM (C1E code 107) | checked | INF30; gov.uk towing page |
| C1+E | Combined up to 12,000 kg MAM; needed for heavier combinations | checked | https://www.gov.uk/towing-with-car |
| Zero-emission vehicle allowance | B holders may drive ZEV up to 4,250 kg; may tow if combination up to 7,000 kg and trailer MAM never over 3,500 kg | checked | INF30 notes 3 and 7 |
| B96 | Not mentioned in current INF30; made redundant by the 2021 change | not found (as a current GB code) | INF30 |
| Gross train weight | Must not be exceeded; if VIN plate lists no train weight, do not tow | checked | https://www.gov.uk/towing-with-car/weight-and-width-limits |
| **NI**: no 2021 change on nidirect | Post-1997 B: trailer over 750 kg only if combination up to 3,500 kg; B+E needs a test; post-19 Jan 2013 B+E: trailer up to 3,500 kg, combination up to 7,000 kg | checked (nidirect has no date; no mention of a 2021 change) | https://www.nidirect.gov.uk/articles/cars-towing-trailers-or-caravans ; https://www.nidirect.gov.uk/articles/driving-licence-you-need-tow-caravan-or-trailer |

### Braking, coupling, masses

| Rule | Value | Status | Source |
|---|---|---|---|
| Brakes required | Trailer over 750 kg when loaded must have working brakes | checked | https://www.gov.uk/towing-with-car/trailer-and-towing-equipment |
| Unbraked trailer, kerb weight rule (C&U reg 87(1)(b)) | Towing vehicle kerbside weight must be at least twice (trailer unladen weight + load), i.e. laden trailer at most 50% of kerb weight | checked | https://www.legislation.gov.uk/uksi/1986/1078/regulation/87 |
| Breakaway cable or secondary coupling | Must be used | checked | https://www.gov.uk/towing-with-car/trailer-and-towing-equipment |
| Breakaway cable (IVA, O2) | Trailers over 1,500 kg must have a breakaway cable | checked | IVA light trailers help page (above) |
| O1 brakes (IVA) | O1 trailers need not have a braking system | checked | same |
| Categories | O1 up to 750 kg; O2 750-3,500 kg; O3 3,500-10,000 kg; O4 over 10,000 kg (maximum mass) | checked | IVA 1T guidance notes |
| Max trailer mass on B/BE | 3,500 kg MAM | checked | INF30 |
| Tow bar | Must be type approved (cars first used from 1 Aug 1998) | checked | https://www.gov.uk/towing-with-car/trailer-and-towing-equipment |
| Number plate | Trailer must show same plate as towing car | checked | same |
| Towing mirrors | Required if trailer wider than rear of car; fine up to GBP 1,000 and 3 points | checked | https://www.gov.uk/towing-with-car/print |
| Plated weights | MAM on plate or sticker; trailers needing annual test also need ministry plates and plating certificate | checked | gov.uk towing page; https://www.gov.uk/government/publications/hgv-and-trailer-ministry-plates-and-plating-certificates/hgv-and-trailer-ministry-plates-and-plating-certificates |

### Nose weight

| Rule | Value | Status | Source |
|---|---|---|---|
| Legal nose weight limit | No legal percentage found; the binding limits are the towbar/vehicle rating and the caravan hitch rating | not found (as law) | |
| Caravan and Motorhome Club guidance | 5-7% of actual laden weight | search summary (club site down for maintenance when fetched) | https://www.caravanclub.co.uk/advice-and-training/technical-advice/noseweights/ |
| Camping and Caravanning Club guidance | Nose weight as heavy as possible within car towball limit and caravan hitch limit; typically 50-100 kg; tow at most 85% of car kerb weight (advisory) | checked | https://www.campingandcaravanningclub.co.uk/advice/equipment/matching-car-and-caravan/ |
| Towing vehicle coupling-point rating (retained EU Reg 1230/2012 Annex I Part A 3.2) | At least 4% of max towable mass and at least 25 kg | search summary | https://www.legislation.gov.uk/eur/2012/1230/annexes |

### Speed limits (car towing caravan or trailer)

| Road | Value | Status | Source |
|---|---|---|---|
| Built-up, England, Scotland, NI | 30 mph (48 km/h) | checked | https://www.gov.uk/speed-limits |
| Built-up, Wales | 20 mph (32 km/h) | checked | same |
| Single carriageway | 50 mph (80 km/h) | checked | same |
| Dual carriageway | 60 mph (96 km/h) | checked | same |
| Motorway | 60 mph (96 km/h) | checked | same |

### Approval, registration, testing

| Rule | Value | Status | Source |
|---|---|---|---|
| Annual test, trailers | Plating and Testing Regs apply to trailers with unladen weight over 1,020 kg and to category O3/O4 trailers | checked | https://www.legislation.gov.uk/uksi/1988/1478/regulation/4 |
| Living van exemption | Exempt only if design gross weight does not exceed 3,500 kg (Sch 2 para 13) | checked | https://www.legislation.gov.uk/uksi/1988/1478/schedule/2 |
| Consequence for a THOW over 3,500 kg | O3 living van, not exempt: ministry plating and annual test | checked (inference from the two rows above) | |
| IVA scope | IVA 1T covers O1-O4; DVSA says you must apply for approval if you built or imported a trailer; trailer caravans count as Special Purpose Vehicles | checked | IVA 1T guidance notes; IVA light trailers help page |
| Own-built O1/O2 used only by the builder | No GB rule found that explicitly forbids road use without IVA; Approval Regs 2020 reg 25 makes a person who "puts such a trailer into service on a road for personal use" keep records (incl. approval number) for 10 years | unresolved; reg 25 checked | https://www.legislation.gov.uk/uksi/2020/818/regulation/25 |
| "Large trailer" (consent-to-supply regime, reg 23) | Only trailers constructed or adapted for carriage of goods (semi-trailers, or over 1,020 kg unladen) and not in P&T Sch 2; a living van is not a goods trailer | checked | https://www.legislation.gov.uk/uksi/2020/818/regulation/26 |
| Selling a new small trailer | Seller must provide certificate of approval; records kept 10 years | checked | https://gov.uk/government/publications/selling-small-trailers/selling-small-trailers-certificates-and-record-keeping |
| Registration of non-commercial trailers | Needed only for international travel when over 3,500 kg (DVSA); DVLA for 3,500 kg and under | search summary | https://www.gov.uk/government/publications/trailer-registration-numbers-and-number-plates-inf291/trailer-registration-numbers-and-number-plates-inf291 |
| **NI**: approval for own-built small trailers | "small trailers built for a person for their own use must be made to the legal approval standards"; approval certificate needed before road use, via DVA IVA; all trailers need approval from 29 Oct 2014 | checked | https://www.nidirect.gov.uk/articles/trailers |
| **NI**: trailers over 3,500 kg | First annual test by end of month one year after manufacture, then yearly | checked | same |

### Abnormal loads (brief)

| Rule | Value | Status | Source |
|---|---|---|---|
| Abnormal load definition (any of) | Over 44,000 kg; axle over 10,000 kg (non-driving) / 11,500 kg (driving); width over 2.9 m; rigid length over 18.65 m | checked | https://www.nationalhighways.co.uk/road-safety/abnormal-loads-and-the-esdal-system |
| Police notice | 2 clear working days for width over 2.9 m up to 3.5 m (Annex A) | checked | https://www.gov.uk/government/publications/special-types-enforcement-guide/special-types-enforcement-guide |
| Attendant | Width over 3.5 m | checked | same |
| VR1 permit | Width over 5 m (plus police notice and attendant) | checked | same |
| Special Order | Over 6.1 m wide, 30 m rigid length, 150,000 kg gross, or 16,500 kg per axle; 5 working days to highway/bridge authorities | checked | same |
| Applies to a towed THOW? | STGO covers abnormal indivisible loads and special vehicles; a caravan towed as a vehicle is not listed. A house carried on a low-loader would be the load | checked that it is not listed; applicability is our reading | same |

### Load securing (brief)

DVSA/HSE "Securing loads on HGVs and goods vehicles" (England, Scotland,
Wales) applies to trailers, vans and cars too. Performance standard: restraint
for the full load weight forward and half the load weight sideways and
rearward; stated as "not legal requirements" but used as reference standards.
Legal hooks: Road Traffic Act 1988 s.40A (dangerous condition) and C&U reg 100.
Status: checked.
https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ,
https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/1-responsibility-for-load-security

For a THOW this mostly concerns contents and any loose items carried inside;
the building itself is the vehicle body.

### Planning status of a parked THOW (GB)

A "caravan" is any structure designed or adapted for human habitation that can
be moved by being towed or carried on a vehicle (Caravan Sites and Control of
Development Act 1960 s.29(1); checked,
https://www.legislation.gov.uk/ukpga/Eliz2/8-9/62/section/29). Caravan Sites
Act 1968 s.13 caps twin-unit caravans at 20 m length (excluding drawbar),
6.8 m width and 3.05 m overall internal height; same figures in England (from
1 Oct 2006), Wales (30 Nov 2007) and Scotland (15 Nov 2019) (checked,
https://www.legislation.gov.uk/ukpga/1968/52/section/13). A THOW within these
limits is legally a caravan rather than a building. Land where a caravan is
stationed for human habitation is a "caravan site" needing a site licence
(1960 Act s.1, checked), with exemptions in the First Schedule, e.g. use
incidental to a dwellinghouse within its curtilage, up to 2 nights, or land of
5 acres or more with limited caravan days (checked,
https://www.legislation.gov.uk/ukpga/Eliz2/8-9/62/schedule/FIRST). Planning
permission: a caravan used ancillary to the house in its garden generally
needs none; independent residential occupation is usually treated as a
material change of use needing permission (search summary: council reports,
appeal decisions, Planning Advisory Service forum; no gov.uk statement
found). NI uses separate caravan legislation; not researched.

### UK notes

- The brief expected 2.3 m for car-towed trailers. That limit was removed from
  the C&U Regulations in 2010; GB is now 2.55 m for any towing vehicle.
- The 7 m length limit is the binding one for a car-towed THOW. A 6-9 m THOW
  over 7 m body length is legal in GB only behind a goods vehicle over
  3,500 kg, which in turn needs C1+E (or pre-1997 entitlement) and puts the
  trailer into O3 plating and annual testing if it is over 3,500 kg.
- B/BE covers trailers up to 3,500 kg MAM. A THOW at 3.5-5 t is out of reach
  for a B licence holder regardless of the towing vehicle.
- Northern Ireland has not (per nidirect) adopted the 2021 B-includes-BE
  change, and it explicitly requires approval for own-built small trailers.

## Ireland

All legislation below is the Irish Statute Book text "as made". Ireland has no
consolidated revised versions of these statutory instruments; the amending
instruments named were also read, but later amendments may exist.

### Dimensions

| Rule | Value | Status | Source |
|---|---|---|---|
| General max width (S.I. 5/2003 reg 26(2), substituted by S.I. 354/2015) | 2.50 m | checked | https://www.irishstatutebook.ie/eli/2015/si/354/made/en/print |
| 2.55 m width | Only goods vehicles / goods trailers over 3.5 t DGVW, and (S.I. 320/2017) M2/M3 + O trailers and N2/N3 + O3/O4 trailers | checked | S.I. 354/2015; https://www.irishstatutebook.ie/eli/2017/si/320/made/en/print |
| Width of vehicle with load | Never over 2.9 m (reg 27) | checked | https://www.irishstatutebook.ie/eli/2003/si/5/made/en/print |
| Max trailer length (reg 28, as substituted by S.I. 99/2004) | 12 m | checked | https://www.irishstatutebook.ie/eli/2004/si/99/made/en/print |
| Drawbar in trailer length | Included (reg 24(3)) | checked | S.I. 5/2003 |
| Max combination length (reg 29(1)) | 18.75 m | checked | S.I. 5/2003 |
| Turning circle (reg 45) | Combination must turn within concentric circles of 12.50 m and 5.30 m radius | checked | S.I. 5/2003 |
| Height limit | No general limit in S.I. 5/2003; only double-deck buses (4.57 m) | checked (as made) | S.I. 5/2003 |
| Drawbar warning | If gap between units over 1.5 m, drawbar must be marked (e.g. white flag at least 300 mm square) | checked | S.I. 5/2003 reg 40 |

### Licences

| Rule | Value | Status | Source |
|---|---|---|---|
| Category B with trailer (licence from 19 Jan 2013) | Trailer DGVW up to 750 kg, or over 750 kg if combination DGVW up to 3,500 kg | checked | S.I. 6/2013, https://www.irishstatutebook.ie/eli/2013/si/6/made/en/print |
| Category B, entitlement before 19 Jan 2013 | Also: trailer DGVW not over unladen weight of the drawing vehicle and combination up to 3,500 kg | checked | same |
| BE | B vehicle + trailer, trailer DGVW not greater than 3,500 kg | checked | S.I. 483/2011, https://www.irishstatutebook.ie/eli/2011/si/483/made/en/print |
| Code 96 (B96) | B vehicle + trailer over 750 kg, combination over 3,500 kg up to 4,250 kg | checked | S.I. 6/2013 |
| Code 79.06 | BE where trailer MAM exceeds 3,500 kg (grandfathered) | checked | S.I. 6/2013 |
| BE test trailer | Real total mass 1,400-3,500 kg, presented with at least 800 kg | checked | S.I. 6/2013 |

### Braking and coupling

| Rule | Value | Status | Source |
|---|---|---|---|
| Brakes on light trailers | DGVW over 750 kg: service brake, handbrake and breakaway brake as specified by manufacturer | search summary (RSA site returns 403 to automated fetch) | https://www.rsa.ie/road-safety/road-users/professional-drivers/vehicle-safety-legislation/light-trailers/braking-requirements-for-light-trailers |
| Unbraked trailer limit vs towing vehicle weight | Secondary sources give "half the towing vehicle weight"; not confirmed in law | not found (in official text) | |
| Breakaway / secondary coupling, general trailers | Statutory text not found; RSA snippet only (row above). S.I. 248/2014 rules on breakaway brakes and secondary couplings found are for agricultural trailers only | not found (in statute for road trailers) | https://www.irishstatutebook.ie/eli/2014/si/248/made/en/print |
| Number of trailers | One (reg 38) | checked | S.I. 5/2003 |
| Drawbar strength | Must be fitted so the trailer cannot become detached (reg 40(1)) | checked | S.I. 5/2003 |

### Nose weight

| Rule | Value | Status | Source |
|---|---|---|---|
| Legal limit | None found; vehicle and hitch ratings apply (same EU type-approval rule as UK: coupling rating at least 4% of towable mass, at least 25 kg) | not found / search summary | |

### Speed limits

| Rule | Value | Status | Source |
|---|---|---|---|
| Combination of vehicle drawing another vehicle (car + caravan/trailer) | 80 km/h on all public roads (S.I. 546/2008 reg 4 as substituted by S.I. 255/2022) | checked | https://www.irishstatutebook.ie/eli/2022/si/255/made/en/print ; https://www.irishstatutebook.ie/eli/2008/si/546/made/en/print |
| N2/N3 drawing O3/O4 | 90 km/h motorway, 80 km/h other roads | checked | S.I. 255/2022 |
| Lower road limits | Apply where lower (S.I. 546/2008 reg 5); built-up 50 km/h, regional/local 80 km/h under Road Traffic Act 2004 as enacted (later default limit changes not checked) | checked (as enacted) | https://www.irishstatutebook.ie/eli/2004/act/44/enacted/en/print |

### Approval, registration, testing

| Rule | Value | Status | Source |
|---|---|---|---|
| CVRT roadworthiness testing scope | Trailers O3/O4, defined to include "trailers designed and constructed for the carriage of persons, as well as for the accommodation of persons" with DGVW over 3,500 kg | checked | S.I. 117/2018, https://www.irishstatutebook.ie/eli/2018/si/117/made/en/print |
| First CVRT test | First anniversary of first registration (general rule) | checked | S.I. 117/2018 |
| Test interval for trailers | Schedule 1 class not read | not found | |
| O1/O2 trailers | Exempt from annual roadworthiness testing | search summary (Oireachtas answer) | https://www.oireachtas.ie/en/debates/question/2016-10-25/550/ |
| Heavy trailer licensing | Trailers without EU type approval or Irish IVA cannot be licensed | search summary (RSA heavy trailers page) | https://rsa.ie/road-safety/road-users/professional-drivers/vehicle-safety-legislation/heavy-trailers/introduction-to-heavy-trailers |
| Registration of trailers over 3,500 kg | New or imported goods trailers over 3,500 kg DGVW register at Motor Tax Office (council guidance) | search summary | https://www.sligococo.ie/Services/MotorTaxation/MotorTaxationGuidelines/Trailers |
| Home-built light trailer approval | not found | not found | |

### Abnormal loads (brief)

Garda permits cover loads up to 27.4 m long and 4.3 m wide on designated
routes (S.I. 147/2009); anything else needs a local authority special permit
under Road Traffic Act 1961 s.13, with Garda notice (Galway: 4 clear working
days). Width thresholds for "abnormal" differ by council (Fingal 2.55 m,
Dublin City 2.90 m). Status: search summary.
https://www.garda.ie/en/Roads-Policing/Abnormal-Loads/ ,
https://www.gov.ie/en/galway-county-council/services/special-permit-for-abnormal-loads-galway-county-council/

### Load securing (brief)

No Irish load-securing guidance page could be read (rsa.ie blocked). Reg 27
caps width including load at 2.9 m, and a load projecting more than 1 m behind
needs a rear warning device (S.I. 5/2003 reg 35(2)); checked.

### Planning status of a parked THOW (Ireland)

"Development" includes land becoming used for "the placing or keeping of any
vans, tents or other objects, whether or not moveable ... for the purpose of
caravanning or camping or habitation" (Planning and Development Act 2000
s.3(2)(b)(i), as enacted; checked,
https://www.irishstatutebook.ie/eli/2000/act/30/section/3/enacted/en/html).
Exempted development: keeping one caravan within the curtilage of a house,
not for more than 9 months a year and not "occupied as a dwelling" (Planning
and Development Regulations 2001, Sch 2 Part 1 Class 8); rural temporary
camping up to 10 days (Part 3 Class 1) (checked as made,
https://www.irishstatutebook.ie/eli/2001/si/600/made/en/print). So living in
a THOW on a site needs planning permission. No Irish legal size definition of
a caravan was found. The Planning and Development Act 2024 is replacing the
2000 Act in stages; not checked.

### Ireland notes

- Width is the big trap: a car-towed caravan or THOW in Ireland is capped at
  2.50 m, not 2.55 m. The 2.55 m allowance is for goods trailers over 3.5 t and
  O3/O4 trailers behind N2/N3 trucks.
- Ireland counts the drawbar in trailer length (12 m), GB excludes it (7 m
  for car-towed).
- A THOW over 3,500 kg DGVW falls into CVRT testing explicitly (the 2018
  definition names trailers for accommodation of persons) and needs BE plus a
  heavier licence (C1E/CE; BE stops at a 3,500 kg trailer).

## Open questions

1. GB: does a one-off own-built O1/O2 trailer (teardrop, caravan) used only by
   its builder legally need IVA before road use? DVSA guidance says "apply if
   you built" it; no explicit statutory ban on use without it was found.
2. GB: route for an own-built O3 living van to get ministry plates (IVA 1T
   doubles as plating application per DVSA; confirm with DVSA).
3. Ireland: statutory basis and exact wording of the 750 kg brake rule,
   breakaway requirement, and any unbraked-mass ratio for road trailers
   (RSA pages blocked to automated fetch; read in a normal browser).
4. Ireland: approval requirement for home-built light trailers.
5. Caravan Club 5-7% nose weight page could not be loaded (site maintenance).
