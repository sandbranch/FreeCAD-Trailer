# Trailer rules: EU framework, Germany, Netherlands, France

Research notes for the FreeCAD-Trailer rule checker (teardrops, home-built
caravans, tiny houses on wheels). Compiled 2026-12-11.

## How to read this file

Status column:

- **checked**: the official legal text or official page was fetched and read,
  and it says this.
- **checked (mirror)**: French Code de la route and Code de l'urbanisme only.
  Legifrance answers automated requests with a Cloudflare challenge (HTTP 403),
  so the text was read from the codes.droit.org PDF edition (a rebuild of the
  Legifrance consolidated text, "Edition 2026-11-26"). The wording is the
  official article text, but the copy was not fetched from legifrance.gouv.fr
  itself. Worth re-confirming on Legifrance in a browser.
- **search summary**: only from a search snippet or a secondary site.
- **not found**: looked for, no number found. No value is given.

How the sources were fetched (for reproducibility):

- EU acts: eur-lex.europa.eu blocks scripts (AWS WAF challenge), so the same
  documents were pulled from the EU Publications Office repository
  (`http://publications.europa.eu/resource/celex/<CELEX>`, which serves the
  EUR-Lex XHTML). The URLs below are the normal EUR-Lex ones.
- Germany: gesetze-im-internet.de and verwaltungsvorschriften-im-internet.de,
  fetched directly.
- Netherlands: wetten.overheid.nl blocks scripts (Anubis JS check), so the
  official BWB XML was fetched from
  `repository.officiele-overheidspublicaties.nl/bwb/<BWBR id>/` (version
  2026-07-01). Same text as wetten.overheid.nl.
- France: see "checked (mirror)" above; service-public pages were fetched
  directly.

## Quick comparison (passenger car + trailer, no permit)

| Rule | EU baseline | Germany | Netherlands | France |
|---|---|---|---|---|
| Max width | 2.55 m (O type approval) | 2.55 m | 2.55 m | 2.55 m |
| Max height | 4.00 m (O type approval; not binding nationally for traffic) | 4.00 m | 4.00 m | no general limit found in Code de la route |
| Max trailer length (incl. drawbar) | 12.00 m | 12.00 m | 12.00 m | 12 m incl. coupling |
| Max car + trailer length | (not covered by 96/53 for cars) | 18.00 m | 18.00 m | 18 m |
| Licence B | trailer <= 750 kg, or combination <= 3 500 kg | same | same | B text in R221-4 allows up to 4 250 kg sum of PTAC; B96 training needed above 3 500 kg |
| B96 (code 96) | combination 3 500-4 250 kg, training or test | training, min. 7 h | exam (theory + practical per RDW) | training, 7 h |
| BE | trailer <= 3 500 kg | same | same | same |
| Unbraked trailer max | 750 kg and <= half of tow car kerb mass (car type approval) | 750 kg and <= half of (kerb + 75 kg); single axle only | 750 kg and <= half of tow car running-order mass | 750 kg and <= half of tow car empty mass |
| Braked trailer max behind a car | 3 500 kg and <= car GVW (1.5x for off-road) | same (§ 42 StVZO) | same (art. 5.18.18a) | trailer actual mass <= 1.3x tow vehicle actual mass (R312-3) |
| Overrun (inertia) brake allowed | O2 centre-axle trailers only (UN R13) | up to 3.5 t at normal speeds (§ 41(10)) | not found separately (follows type approval) | not found separately |
| Nose load (Stützlast) minimum | car coupling rating >= 4 % of towable mass and >= 25 kg (type approval, not an in-use rule) | in use: >= 4 % of actual trailer mass, need not exceed 25 kg (trailers <= 3.5 t) | in use (only if not in register): >= 1.0 %, need not exceed 50 kg; max 10 % and 1 000 kg | not found |
| Speed, car + trailer | (national) | 80 km/h outside towns and on Autobahn; 100 km/h with Tempo-100 approval | 90 km/h (trailer <= 3 500 kg), but max 80 on ordinary rural roads | normal car limits (130/110/80) if PTRA <= 3.5 t; 90 motorway, 80 elsewhere if PTRA > 3.5 t |
| Home-built approval | national individual approval (Reg. 2018/858 art. 45) | Einzelbetriebserlaubnis § 21 StVZO (TÜV/DEKRA expert report) | RDW individuele goedkeuring (IGC) | DREAL réception à titre isolé (RTI), R321-15 |
| Oversize threshold | above the limits above | permit (§ 29(3) StVO + § 70 StVZO); no-consultation band up to 3 m wide, 4 m high | RDW ontheffing; annual permit up to 3.50 m wide, 4.25 m high, 27.50 m long | "convoi exceptionnel" above 2.55 m wide, 16.5 m long or 44 t |

Units: masses are maximum authorised masses (zGM / toegestane maximummassa /
PTAC) unless the row says "actual".

---

## 1. EU framework

### 1.1 Directive 96/53/EC (weights and dimensions)

Source: consolidated text 01996L0053, version 14.08.2019,
https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:01996L0053-20190814
(original: https://eur-lex.europa.eu/eli/dir/1996/53/oj)

| Rule | Value | Status | Source |
|---|---|---|---|
| Scope: dimensions of M2, M3, N2, N3 and their trailers O3, O4 | passenger cars (M1) and light trailers O1/O2 are **outside the scope** | checked | 96/53 Art. 1(1)(a) |
| Max length, trailer | 12.00 m | checked | Annex I 1.1 |
| Max length, road train | 18.75 m | checked | Annex I 1.1 |
| Max width, all vehicles | 2.55 m | checked | Annex I 1.2(a) (as amended by 2015/719) |
| Max width, conditioned (insulated) superstructures | 2.60 m | checked | Annex I 1.2(b) |
| Max height, any vehicle | 4.00 m | checked | Annex I 1.3 |
| Binding for national goods traffic | points 1.1 (length), 1.2 (width), 1.4-1.8, 4.2, 4.4 | checked | Art. 4(1) |
| Member States may deviate nationally | point 1.3 (height), 2, 3, 4.1, 4.3 | checked | Art. 4(2) |

So: **width 2.55 m and length are binding in national traffic** (for the goods
vehicles in scope); **height 4.00 m is not**: a Member State may allow higher
vehicles nationally. That is why some EU countries have no 4 m rule for
domestic traffic. For a car-towed caravan/THOW the directive does not apply
at all; the limits come from national law and from trailer type approval
(1.3 below).

A revision of 96/53 (procedure 2023/0265(COD)) was still in trilogue during
2026 according to Council documents; no adopted act was found
(search summary).

### 1.2 Driving licences: Directive 2006/126/EC, and the new 2025/2205

Source: https://eur-lex.europa.eu/eli/dir/2006/126/oj

| Rule | Value | Status | Source |
|---|---|---|---|
| Category B: tow car | MAM <= 3 500 kg, <= 8 passengers + driver | checked | 2006/126 Art. 4(4)(b) |
| B: trailer allowed | MAM <= 750 kg | checked | same |
| B: heavier trailer allowed | trailer > 750 kg if combination MAM <= 4 250 kg | checked | same |
| B: combination 3 500-4 250 kg | Member State must require training or a test (or both) per Annex V; marked with code 96 | checked | same, and Annex I code 96 |
| BE | tow car of category B + trailer MAM <= 3 500 kg | checked | Art. 4(4)(c) |
| C1E covers B + trailer > 3 500 kg | combination MAM <= 12 000 kg | checked | Art. 4(4) C1E second indent |

Directive (EU) 2025/2205 (https://eur-lex.europa.eu/eli/dir/2025/2205/oj)
replaces 2006/126. Checked:

- Category B keeps "O1 trailer, or O2 trailer if combination MAM <= 4 250 kg,
  with training/test above 3 500 kg" (Art. 6(1)(c)(ii)). Note it now names
  trailer categories O1/O2 instead of "750 kg".
- New with training/test: motor caravans 3 500-4 250 kg (combination up to
  5 000 kg); alternatively fuelled tow vehicles with combination 4 250-5 000 kg.
- Member States must transpose by **26 November 2028** and apply from
  **26 November 2029** (Art. on transposition, checked). Until then 2006/126
  as transposed nationally applies.

### 1.3 Vehicle categories and type approval: Regulation (EU) 2018/858 and (EU) 2021/535

Sources: https://eur-lex.europa.eu/eli/reg/2018/858/oj ,
https://eur-lex.europa.eu/eli/reg/2021/535/oj ,
https://eur-lex.europa.eu/eli/reg/2012/1230/oj

| Rule | Value | Status | Source |
|---|---|---|---|
| O1 | trailer max mass <= 0.75 t | checked | 2018/858 Art. 4(1)(c)(i) |
| O2 | > 0.75 t and <= 3.5 t | checked | Art. 4(1)(c)(ii) |
| O3 | > 3.5 t and <= 10 t | checked | Art. 4(1)(c)(iii) |
| O4 | > 10 t | checked | Art. 4(1)(c)(iv) |
| O type approval: max length, trailer | 12.00 m including drawbar | checked | 2021/535 Annex XIII, Part 2, Section D (category O) 1.1.1 |
| O type approval: max width | 2.55 m (2.60 m insulated walls >= 45 mm) | checked | same, 1.1.2 |
| O type approval: max height | 4.00 m | checked | same, 1.1.3 |
| Home-built / one-off vehicles | EU individual approval (Art. 44) or national individual approval (Art. 45): Member State may exempt from requirements "provided that those Member States have imposed relevant alternative requirements" | checked | 2018/858 Art. 44, 45 |

Towing vehicle (M1) type-approval rules, carried over unchanged from
1230/2012 into 2021/535 (1230/2012 repealed from 6 July 2022):

| Rule | Value | Status | Source |
|---|---|---|---|
| Braked trailer: max towable mass | lowest of: technical value, tow car GVW (1.5x for off-road vehicles), and never > 3 500 kg | checked | 2021/535 Annex XIII Part 2 Section A (M1/N1) point 3.1.1; 1230/2012 Annex I Part B 3.1.1 |
| Unbraked trailer: max towable mass | lowest of: technical value, half of tow car mass in running order, and never > 750 kg | checked | same, 3.1.2 |
| Coupling point rating (car) | "not less than 4 % of the maximum permissible towable mass and not less than 25 kg" | checked | same, 3.2 |

**Verified: the 4 % / 25 kg rule exists, but at EU level it is a design
requirement on the towing car** (its hitch must be rated for at least 4 % of
its towing capacity, min. 25 kg). It is **not** an EU in-use minimum nose load
for the trailer. Germany turns it into an in-use rule (2.4 below).

Consequence for THOWs: no M1/N1 car can be type-approved to tow more than
3 500 kg. A trailer above 3 500 kg (O3) needs a heavier tow vehicle (N2 etc.)
and a C1E/CE licence.

### 1.4 Braking and coupling: UN Regulations 13 and 55

Sources: UN R13 as published in OJ L 2026/746 (13.4.2026, incorporating up to
Supplement 1 to the 15 series),
https://eur-lex.europa.eu/eli/reg/2026/746/oj ; UN R55 as published in OJ
L 2026/275 (03 series), https://eur-lex.europa.eu/eli/reg/2026/275/oj

| Rule | Value | Status | Source |
|---|---|---|---|
| O1 service brake | not required; if fitted, must meet O2 requirements | checked | R13 5.2.2.1 |
| O2 service brake | required: continuous, semi-continuous, or inertia (overrun); **overrun only for centre-axle trailers**; electric brakes per Annex 14 allowed | checked | R13 5.2.2.2 |
| O3, O4 | continuous or semi-continuous only (no overrun) | checked | R13 5.2.2.3 |
| O3 ABS | required (Annex 13) | checked | R13 5.2.2.13 |
| Breakaway | "the trailer is stopped automatically if the coupling separates while the trailer is in motion" | checked | R13 5.2.2.9 |
| Parking brake | required on every trailer that must have a service brake, operable from the ground | checked | R13 5.2.2.10 |
| Exception: trailers <= 1.5 t with secondary coupling (chain/cable) instead of automatic stop | present in older R13 text; not in the 2026 consolidated 5.2.2.9 wording | search summary | 2008 UN working paper ECE/TRANS/WP.29/GRRF/2008/26, https://digitallibrary.un.org/record/642041 |
| Car tow bars for trailers up to 3.5 t | must have attachment points for a secondary coupling or breakaway cable | checked | R55 (requirement on towing brackets, para. 4.8) |
| Coupling heads for unbraked O1 | must have a secondary coupling or attachment point(s) for one | checked | R55 (para. 4.9) |
| Attachment point strength | 2D, max 15 kN (secondary coupling); D for a separate breakaway cable attachment | checked | R55 Annex 6 |

---

## 2. Germany

Main sources: StVZO https://www.gesetze-im-internet.de/stvzo_2012/ ,
StVO https://www.gesetze-im-internet.de/stvo_2013/ ,
FeV https://www.gesetze-im-internet.de/fev_2010/ ,
9. Ausnahmeverordnung zur StVO https://www.gesetze-im-internet.de/stvoausnv_9/

| # | Rule | Value | Status | Source URL |
|---|---|---|---|---|
| 1 | Max width (general) | 2.55 m | checked | https://www.gesetze-im-internet.de/stvzo_2012/__32.html (§ 32(1) Nr. 1) |
| 1 | Max width, vehicle + load (in traffic) | 2.55 m | checked | https://www.gesetze-im-internet.de/stvo_2013/__22.html (§ 22(2)) |
| 1 | Max height, vehicles and combinations | 4.00 m | checked | § 32(2) StVZO; § 22(2) StVO; § 18(1) StVO for Autobahn |
| 1 | Max length, trailer | 12.00 m | checked | § 32(3) Nr. 1 StVZO |
| 1 | Max length, train "Kraftfahrzeuge außer Zugmaschinen mit Anhängern" (car + trailer) | 18.00 m | checked | § 32(4) Nr. 3a StVZO |
| 1 | Measurement tolerances | none ("keine Toleranzen") | checked | § 32 StVZO |
| 1 | Load overhang to rear | 1.50 m (3 m for trips up to 100 km); vehicle or train incl. load max 20.75 m | checked | § 22(4) StVO |
| 2 | Class B | tow vehicle <= 3 500 kg; trailer <= 750 kg, or heavier trailer if combination <= 3 500 kg | checked | https://www.gesetze-im-internet.de/fev_2010/__6.html |
| 2 | B + code 96 | combination > 3 500 kg and <= 4 250 kg; trailer > 750 kg | checked | https://www.gesetze-im-internet.de/fev_2010/__6a.html |
| 2 | B96 requirement | driver training ("Fahrerschulung"), no test: min. 7 h total, of which min. 2.5 h theory, min. 3.5 h exercises, min. 1 h driving per participant | checked | https://www.gesetze-im-internet.de/fev_2010/anlage_7a.html |
| 2 | Class BE | class B tow vehicle + trailer <= 3 500 kg | checked | FeV § 6 |
| 2 | Class B + trailer > 3 500 kg | needs C1E (combination <= 12 000 kg) | checked | FeV § 6 (C1E) |
| 3 | Braked trailer behind a car (Anhängelast) | <= car's zGM (1.5x for off-road cars), <= manufacturer value; actual trailer mass never > 3 500 kg | checked | https://www.gesetze-im-internet.de/stvzo_2012/__42.html (§ 42(1)) |
| 3 | Unbraked trailer behind a car | only if car has all-wheel brakes and **trailer has only one axle**; max half of (car kerb weight + 75 kg), max 750 kg | checked | § 42(2) StVZO |
| 3 | Brake required | two or more axles (unless axle spacing < 1.0 m): yes; single axle: no own brake needed if axle load <= half the car's kerb weight and <= 0.75 t | checked | https://www.gesetze-im-internet.de/stvzo_2012/__41.html (§ 41(9), (11)) |
| 3 | Overrun brake (Auflaufbremse) allowed | trailers up to 3.50 t (brake on all wheels); up to 8.00 t only at <= 25 or <= 40 km/h design speed; not on semi-trailers; only one overrun-braked trailer per train | checked | § 41(10) StVZO |
| 3 | Wheel chocks | 1 for two-axle trailers > 750 kg (not centre-axle); 2 for centre-axle (Zentralachs) trailers > 750 kg | checked | § 41(14) StVZO |
| 3 | Trailers must be built for | >= 100 km/h, else speed plate per § 58 | checked | https://www.gesetze-im-internet.de/stvzo_2012/__30a.html (§ 30a(2)) |
| 4 | Nose load min, centre-axle trailers <= 3.5 t | >= 4 % of actual trailer mass, need not exceed 25 kg | checked | https://www.gesetze-im-internet.de/stvzo_2012/__44.html (§ 44(3)) |
| 4 | Nose load, centre-axle trailers > 3.5 t | min 4 % of actual mass (need not exceed 500 kg); max 15 % of actual mass and max 2.00 t | checked | § 44(3) StVZO |
| 4 | Nose load max | neither the coupling's nor the tow car maker's rated value may be exceeded; car rating >= 25 kg | checked | § 44(3) StVZO |
| 4 | Jockey wheel / prop | height-adjustable support needed if nose load > 50 kg at even loading | checked | § 44(2) StVZO |
| 5 | Speed, car + trailer outside built-up areas | 80 km/h | checked | https://www.gesetze-im-internet.de/stvo_2013/__3.html (§ 3(3) Nr. 2a bb) |
| 5 | Speed, car + trailer on Autobahn / Kraftfahrstraße | 80 km/h | checked | https://www.gesetze-im-internet.de/stvo_2013/__18.html (§ 18(5) Nr. 1b) |
| 5 | Tempo 100: where | Autobahn and Kraftfahrstraße only; tow vehicle car, or other vehicle <= 3.5 t zGM | checked | https://www.gesetze-im-internet.de/stvoausnv_9/BJNR317100998.html (§ 1) |
| 5 | Tempo 100: tow vehicle | must have ABS ("automatischer Blockierverhinderer") | checked | 9. AusnVO § 1 Nr. 1 |
| 5 | Tempo 100: ratio trailer zGM <= X times tow car empty mass (Leermasse) | X = 0.3: unbraked trailers, or braked without hydraulic dampers | checked | 9. AusnVO § 1 Nr. 1a |
| 5 | | X = 0.8: caravans (Wohnanhänger) with rigid body and hydraulic dampers | checked | § 1 Nr. 1b |
| 5 | | X = 1.1: other trailers with hydraulic dampers; cap: trailer zGM <= car zGM and <= car's permitted towing load | checked | § 1 Nr. 1c |
| 5 | | X raised to 1.0 (caravans) / 1.2 (others) if trailer meets § 30a(2) StVZO and has an ISO 11555-1 stabilising hitch, or another approved stabilising part, or the tow car has a trailer stability program confirmed by its maker and entered in the papers | checked | § 1 Nr. 1d and last sentence |
| 5 | Tempo 100: tyres | trailer tyres younger than 6 years (by DOT date) and speed category at least L (120 km/h) | checked | 9. AusnVO § 3 |
| 5 | Tempo 100: procedure | expert (TÜV/DEKRA etc.) confirmation on official form, entry in trailer papers by registration office, sealed Tempo-100 plate on trailer rear | checked | § 1 Nr. 2-4, § 5 |
| 5 | Tempo 100: nose load | orient on the largest possible nose load of car or trailer, the smaller value is the upper limit | checked | § 4 |
| 6 | Self-built trailer approval | Einzelbetriebserlaubnis: owner applies to the registration authority with the report of an officially recognised expert (aaS, e.g. TÜV/DEKRA) or designated technical service; report must contain the data for registration certificates I and II and list the rules it is based on | checked | https://www.gesetze-im-internet.de/stvzo_2012/__21.html (§ 21) |
| 6 | If a deviation (e.g. width) needs an exception | the expert must name and justify the § 70 exception in the report | checked | § 21(5) StVZO |
| 6 | EU route | EG-Einzelgenehmigung per § 13 EG-FGV (expert report with approval form) | checked (text still refers to Directive 2007/46/EC) | https://www.gesetze-im-internet.de/eg-fgv_2011/__13.html |
| 7 | Oversize traffic | needs permission (Erlaubnis) when dimensions, axle loads or masses actually exceed the general limits | checked | https://www.gesetze-im-internet.de/stvo_2013/__29.html (§ 29(3)) |
| 7 | Oversize vehicle itself | Ausnahmegenehmigung from §§ 32, 34 StVZO (§ 70) | checked (reference in VwV-StVO) | VwV-StVO zu § 29, Rn. on Dauererlaubnis |
| 7 | No-consultation band ("anhörfreier Bereich") | height 4 m, width 3 m, length single vehicle 15 m, articulated 20 m, trains 23 m | checked | https://www.verwaltungsvorschriften-im-internet.de/bsvwvbund_26012001_S3236420014.htm (VwV-StVO zu § 29, Rn. 109-110) |
| 7 | Escort vehicle with rear variable message sign required | width > 3.50 m off motorways; > 4.00 m on motorways without hard shoulder; > 4.50 m on motorways with hard shoulder | checked | VwV-StVO zu § 29, Rn. 133 |
| 8 | Load securing | load and securing gear stowed so it cannot slip, fall over, roll, fall off or make avoidable noise even under full braking or sudden swerving; "anerkannte Regeln der Technik" must be observed | checked | § 22(1) StVO |
| 8 | VDI 2700 series | the VDI guidelines on Ladungssicherung are the usual "anerkannte Regeln der Technik"; Blatt 1 (training) 2014-05 confirmed | search summary | https://www.vdi.de/mitgliedschaft/vdi-richtlinien/details/vdi-2700-blatt-1-ladungssicherung-auf-strassenfahrzeugen-ausbildung-und-ausbildungsinhalte |

### Germany notes

- **Tempo 100 is very hard for a THOW.** The ratio is against the tow car's
  *empty* mass. A 3 500 kg THOW counted as a rigid caravan (X = 0.8) needs a
  tow car with at least 4 375 kg empty mass, which no <= 3.5 t vehicle has.
  Even at the best case X = 1.2 the car needs 2 917 kg empty mass, and the
  trailer may not exceed the car's own zGM or its Anhängelast. In practice a
  heavy THOW stays at 80 km/h. Whether the registration office treats a THOW
  as "Wohnanhänger mit starrem Aufbau" (X = 0.8/1.0) or "anderer Anhänger"
  (X = 1.1/1.2) was **not found**; it depends on how it is registered.
- Unbraked German trailers must be **single-axle** (§ 42(2)); a tandem
  teardrop under 750 kg still needs a brake.
- 2.55 m is the hard width; a THOW at 2.60 m or more needs a § 70
  Ausnahmegenehmigung for the vehicle plus a § 29(3) Erlaubnis for travel.
- Building law (status when parked and lived in): German Länder building codes
  treat as a "bauliche Anlage" anything that is intended by its purpose to be
  used mainly in a fixed place, even without ground fixing. Example checked:
  BayBO Art. 2(1) sentence 3, "Als bauliche Anlagen gelten Anlagen, die nach
  ihrem Verwendungszweck dazu bestimmt sind, überwiegend ortsfest benutzt zu
  werden" (https://www.gesetze-bayern.de/Content/Document/BayBO-2). So a THOW
  used as a dwelling on a plot is a building and needs a building permit and
  planning-law admissibility (BauGB) like a house; the wheels do not change
  that. Other Länder: not checked one by one (they follow the
  Musterbauordnung; not verified here).

---

## 3. Netherlands

Main sources: Regeling voertuigen (BWBR0025798)
https://wetten.overheid.nl/BWBR0025798 , RVV 1990 (BWBR0004825)
https://wetten.overheid.nl/BWBR0004825 , RDW, Rijksoverheid.

| # | Rule | Value | Status | Source URL |
|---|---|---|---|---|
| 1 | Max trailer length (not semi-trailer) | 12.00 m | checked | https://wetten.overheid.nl/BWBR0025798 art. 5.12.6 lid 1 |
| 1 | Max trailer width | 2.55 m (2.60 m conditioned) | checked | art. 5.12.6 lid 6, 7 |
| 1 | Max trailer height | 4.00 m | checked | art. 5.12.6 lid 8 |
| 1 | Max height, car + trailer incl. load | 4.00 m | checked | art. 5.18.15 |
| 1 | Max width incl. load | the vehicle's permitted width; indivisible load up to 3.00 m | checked | art. 5.18.14 |
| 1 | Max length, passenger car + trailer | 18.00 m | checked | art. 5.18.11 lid 7 |
| 1 | Load overhang | max 1.00 m behind the vehicle, max 5.00 m behind rear axle centre; not in front | checked | art. 5.18.12 lid 1 |
| 2 | Rijbewijs B | trailer <= 750 kg, or heavier if car + trailer <= 3 500 kg | checked | https://www.rdw.nl/het-rijbewijs/over-het-rijbewijs/rijbewijscategorieen |
| 2 | B+ (code 96) | car + trailer total <= 4 250 kg | checked | same RDW page; also Rijksoverheid page below |
| 2 | How B+ is obtained | "theorie- en praktijkexamen" (exam, not a training course as in DE/FR) | checked (RDW wording); ANWB says the practical exam equals the BE exam | RDW page above; ANWB https://www.anwb.nl/juridisch-advies/in-het-verkeer/rijbewijs/rijbewijs-b-plus (search summary) |
| 2 | BE | trailer max 3 500 kg | checked | RDW page; https://www.rijksoverheid.nl/themas/verkeer-en-vervoer/auto/vraag-en-antwoord/rijbewijs/met-welk-rijbewijs-mag-ik-een-motorvoertuig-met-aanhangwagen-besturen |
| 2 | BE obtained before 19 Jan 2013 | no trailer mass limit (hitch rating still applies) | checked | RDW and Rijksoverheid pages |
| 3 | No brake needed | category O trailer <= 750 kg total mass, and not more than half the tow car's running-order mass | checked | art. 5.18.33 |
| 3 | Braked trailer behind a car | max 3 500 kg and not above the lowest of: register value, maker's technical values, car's technical max mass (1.5x with "G" off-road note) | checked | art. 5.18.18a lid 1 |
| 3 | Unbraked trailer behind a car | max 750 kg and not above register value, maker's value, half of car's running-order mass | checked | art. 5.18.18a lid 2 |
| 3 | Car with no towing mass in register | may not tow at all | checked | art. 5.18.18a lid 4 |
| 3 | Secondary coupling (hulpkoppeling) | trailers <= 1 500 kg without breakaway brake must have one; trailers with breakaway brake must not also have one | checked | art. 5.12.66 (APK requirement) |
| 3 | Breakaway cable | must be attached to a fixed part of the car or a dedicated device on the tow bar so it works only after the coupling separates | checked | art. 5.18.34 lid 2 |
| 3 | Combination braking | service brake deceleration at least 4.0 m/s2, laden and unladen | checked | art. 5.18.35 lid 1 |
| 3 | Trailer > 750 kg | needs its own kenteken (registration) | checked | RDW zelfbouw page below |
| 4 | Nose load | register value may not be exceeded | checked | art. 5.18.17f lid 1 |
| 4 | Nose load if not in register (centre-axle trailer) | downward only; <= technical max; <= 10.0 % of trailer technical max mass and <= 1 000 kg; >= 1.0 % of trailer technical max mass but need not exceed 50 kg | checked | art. 5.18.17f lid 2 |
| 5 | Speed: car (or van) + trailer with max mass <= 3 500 kg | 90 km/h | checked | https://wetten.overheid.nl/BWBR0004825 RVV 1990 art. 22 e |
| 5 | Other motor vehicles with trailer | 80 km/h | checked | RVV 1990 art. 22 f |
| 5 | General rural limits (apply on top) | motorway 130, autoweg 100, other roads 80 km/h | checked | RVV 1990 art. 21 a |
| 5 | Tempo-100 style approval | not found (no such scheme found in NL; limit is 90 by law) | not found | |
| 6 | Self-built trailer | RDW individuele goedkeuring at an RDW inspection station; result: Individueel Goedkeuringscertificaat (IGC) | checked | https://www.rdw.nl/zakelijke-partners/fabrikant/keuren-bij-afbouw-zelfbouw-of-wijziging/aanhangwagen |
| 6 | <= 750 kg | IGC is enough to use the road | checked | same |
| 6 | >= 751 kg | kenteken issued | checked | same |
| 6 | >= 3 501 kg | conformity document plus annual APK | checked | same |
| 6 | Needed | VIN, proof of approved coupling, brakes, steering, stootbalk; drawings and photos helpful | checked | same |
| 6 | Costs (examples) | identification <= 3 500 kg EUR 58.50; IGC EUR 72.50; kentekenbewijs EUR 50.00 | checked | same |
| 6 | Oversized or overweight trailer | ZZ plate and exemption (ontheffing), sometimes SERT document | checked | same |
| 7 | Exemption (ontheffing) needed | load indivisible and does not fit the legal limits, or vehicle itself exceeds legal dimensions | search summary | https://www.rdw.nl/zakelijke-partners/exceptioneel-transport/uw-klantgegevens-en-voertuigen/voertuig-laten-goedkeuren-dat-te-groot-of-te-zwaar-is |
| 7 | Jaarontheffing limits | length 27.50 m, width 3.50 m, height 4.25 m, mass 100 000 kg; 1 year; EUR 159.00 per kenteken; needs RDW customer number and Crosweb certificate | checked | https://www.rdw.nl/zakelijk/branches/exceptioneel-transport/ontheffing-aanvragen-voor-exceptioneel-transport/aanvragen-jaarontheffing |
| 7 | Larger, or route not green on DWO map | incidentele ontheffing (4 weeks per route per search snippet) | checked (trigger) / search summary (4 weeks) | same; https://www.rdw.nl/zakelijke-partners/exceptioneel-transport/ontheffing-aanvragen-voor-exceptioneel-transport/aanvragen-incidentele-ontheffing |
| 8 | Load securing | load must withstand at least 0.8 x load weight forward, 0.5 x sideways (0.6 x if it can tip), 0.5 x rearward; also secured against upward forces | checked | art. 5.18.6 lid 1 |

### Netherlands notes

- NL has a **numeric** load-securing rule (0.8 g / 0.5 g / 0.6 g / 0.5 g), which
  the rule checker can apply directly to furniture and tanks inside a THOW.
- NL minimum nose load (1 %, max 50 kg required) only applies when the trailer
  register has no value; registered trailers follow the registered value.
- Building law: under the Omgevingswet a "bouwwerk" is a "constructie van
  enige omvang ... die op de plaats van bestemming hetzij direct of indirect
  met de grond verbonden is, hetzij direct of indirect steun vindt in of op de
  grond, bedoeld om ter plaatse te functioneren" (checked, Omgevingswet
  bijlage, https://wetten.overheid.nl/BWBR0037885). A THOW parked to live in
  rests on the ground and is meant to function there, so it is a bouwwerk; whether a
  permit (omgevingsvergunning) is needed depends on the municipality's
  omgevingsplan. Municipal rules vary (example found: gemeente Schagen,
  minimum plot 75 m2, must stay movable, no foundation): search summary only.

---

## 4. France

Main sources: Code de la route and Code de l'urbanisme (Legifrance, read via
codes.droit.org PDF edition 2026-11-26, see "checked (mirror)"),
service-public.gouv.fr.

Legifrance entry points: Code de la route
https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006074228 ,
Code de l'urbanisme
https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006074075

| # | Rule | Value | Status | Source URL |
|---|---|---|---|---|
| 1 | Max width (vehicles other than special cases) | 2.55 m (2.60 m thick-walled temperature-controlled bodies) | checked (mirror) | Code de la route R312-10 |
| 1 | Max width of the load | 2.55 m | checked (mirror) | R312-20 |
| 1 | Max height | no general height limit in the Code de la route (only 2.50 m for motorcycles/quads); route must be checked for passages under 4.30 m when in convoi exceptionnel | checked (mirror, absence) and checked (service-public) | Code de la route; https://entreprendre.service-public.gouv.fr/vosdroits/F23661 |
| 1 | Max length, category O trailer incl. coupling | 12 m | checked (mirror) | R312-11 I 3a |
| 1 | Max length, "autres ensembles" (car + trailer) | 18 m | checked (mirror) | R312-11 I 11 |
| 1 | Coupling excluded from 12 m | for O trailers first registered before 1 Nov 2014 (EU approval) or before the 2022 decree (national approval) | checked (mirror) | R312-11 I quinquies |
| 1 | Car + trailer length, width (plain-language) | 18 m; 2.55 m | checked | https://www.service-public.gouv.fr/particuliers/vosdroits/F21754 |
| 2 | Permis B | trailer PTAC <= 750 kg; or > 750 kg if sum of PTACs <= 4 250 kg | checked (mirror) | R221-4 |
| 2 | B without extra | trailer > 750 kg allowed if sum of PTACs <= 3 500 kg | checked | https://www.service-public.gouv.fr/particuliers/vosdroits/F2827 |
| 2 | B96 | sum of PTACs > 3 500 kg and <= 4 250 kg; **7-hour training** at an approved school; the attestation alone is not enough, mention 96 must be on the licence | checked | F2827 |
| 2 | BE | B tow vehicle + trailer PTAC <= 3 500 kg when the set is not category B | checked (mirror) | R221-4 |
| 2 | B + trailer > 3 500 kg | C1E | checked (mirror) | R221-4 |
| 3 | Unbraked trailer | allowed if PTAC <= 750 kg **and** <= half the empty weight of the tow vehicle | checked (mirror) | R315-1 III 2 |
| 3 | Braked trailers | two independent braking devices required for every trailer outside the exemption | checked (mirror) | R315-1 I |
| 3 | Mass ratio | actual trailer weight may not exceed 1.3x the actual weight of the tow vehicle | checked (mirror) | R312-3 |
| 3 | Max towable behind a car | 3 500 kg via car type approval (EU, section 1.3); no separate French number found | not found (national) | |
| 4 | Nose load legal limit | no French rule found | not found | |
| 5 | Speed, set with PTRA <= 3.5 t | ordinary limits: 130 motorway, 110 dual carriageway, 80 other roads (90 on 2-lane-per-direction sections), 50 in towns | checked (mirror) | R413-2, R413-3 |
| 5 | Speed, set with PTRA > 3.5 t | 90 km/h motorway; 80 on priority roads (90 on dual carriageways if <= 12 t); 80 other roads; 50 in towns | checked (mirror) | R413-8 |
| 6 | Self-built trailer approval | without EU approval, every trailer needs a national reception, "à titre isolé à la demande du propriétaire" | checked (mirror) | R321-15 |
| 6 | Registration threshold | PTAC > 500 kg: own certificat d'immatriculation; <= 500 kg: carries the tow vehicle's plate | checked | https://www.service-public.gouv.fr/particuliers/vosdroits/F21112 |
| 6 | Self-built trailer <= 500 kg | must still be homologated; apply to the DREAL (DRIEE in Ile-de-France) | checked | F21112 |
| 6 | Fine for non-received vehicle | EUR 750 (DREAL Centre-Val de Loire leaflet) | search summary | https://www.centre-val-de-loire.developpement-durable.gouv.fr/IMG/pdf/v3_reception_a_titre_isole_plaquette-usagers-1.pdf |
| 7 | Convoi exceptionnel threshold | length > 16.5 m, or width > 2.55 m, or mass > 44 t | checked | https://entreprendre.service-public.gouv.fr/vosdroits/F23661 |
| 7 | 1st category | length 16.6-20 m, width 2.6-3 m, mass 44-48 t: online declaration (récépissé), valid up to 3 years | checked | F23661 |
| 7 | 2nd category | 20-25 m, 3-4 m, 48-72 t: authorisation (préfet) | checked | F23661 |
| 7 | 3rd category | above 25 m, 4 m, 72 t | checked | F23661 |
| 7 | Speed of convois exceptionnels | 80 km/h motorway, 60 other roads, 50 in towns | checked (mirror) | R413-9 |
| 8 | Load securing | "toutes précautions utiles" so the load cannot cause damage or danger; overhanging loads solidly lashed | checked (mirror) | R312-19 |

### France notes

- The **1.3x actual-weight rule** (R312-3) is French-specific and is often the
  binding one for a heavy THOW behind a light car: a 3 500 kg THOW needs a tow
  vehicle actually weighing at least about 2 692 kg on the day.
- France has **no general vehicle height limit**; the 4.00 m in 96/53 is not
  binding nationally (Art. 4(2)), and France did not adopt one in the Code
  de la route. Bridges and tunnels are signed individually.
- Building law (Code de l'urbanisme, checked (mirror)):
  - A "caravane" is a habitable land vehicle for temporary or seasonal leisure
    use that keeps its mobility permanently and that the Code de la route does
    not forbid on the road (R111-47). Installing one outside campsites etc.
    for more than three months per year needs a déclaration préalable
    (R421-23 d).
  - A "résidence mobile de loisirs" (RML) is the same but one the Code de la
    route forbids on the road (R111-41); only allowed in leisure parks,
    certain holiday villages and campsites (R111-42). A road-legal THOW is a
    caravane, not an RML.
  - "Résidences démontables constituant l'habitat permanent": installations
    without foundations, possibly off-grid, used as main residence at least
    8 months a year, quickly and easily dismountable (R111-51). Preparing land
    for them needs a permis d'aménager or déclaration préalable, in
    constructible zones or STECAL areas (L444-1). This is the route French
    tiny-house dwellers use for permanent living.

---

## 5. Open points and surprises

1. **The EU 4 % / 25 kg rule is a car design rule, not an in-use rule.** It
   requires the towing car's hitch rating to be at least 4 % of its towing
   capacity (min 25 kg). Germany (§ 44 StVZO) is the one that requires the
   trailer to actually put at least 4 % (capped at 25 kg) on the ball. NL
   has 1 % / 50 kg only as a fallback; France has none found.
2. **96/53/EC does not cover cars and O1/O2 trailers**, and its 4.00 m height
   is not binding nationally even for trucks. The 2.55 / 4.00 / 12 m limits
   for caravans and THOWs come from trailer type approval (2021/535) and
   national traffic law. France has no height limit.
3. **Overrun brakes:** UN R13 allows them only on O2 centre-axle trailers.
   Germany's § 41(10) caps them at 3.5 t for normal-speed trailers. A THOW
   above 3.5 t is O3, needs continuous/semi-continuous brakes and ABS, a
   non-car tow vehicle (cars max 3 500 kg towing) and a C1E licence.
4. **B96 differs:** training only (DE 7 h min, FR 7 h) versus exam (NL, per RDW).
5. **Germany Tempo 100** is effectively out of reach for heavy THOWs because of
   the trailer/empty-car mass ratio. Whether a THOW counts as
   "Wohnanhänger" (X = 0.8/1.0) is unresolved.
6. **Secondary coupling vs breakaway:** the older R13 exception (trailers up to
   1.5 t may use a secondary coupling instead of automatic stopping) is not in
   the 2026 consolidated 5.2.2.9 text; NL still codifies the 1 500 kg
   hulpkoppeling rule. Treat "breakaway brake on every braked trailer" as the
   safe default; not fully resolved.
7. **Legifrance could not be fetched by script.** French values were read from a
   faithful mirror; re-check R312-3, R312-10, R312-11, R315-1, R413-8 and
   R221-4 on Legifrance in a browser before shipping.
8. **New EU licence directive 2025/2205** applies from 26 November 2029; the
   checker should key licence rules by date.
9. **Is the house "load" or "vehicle"?** If the house is approved as the
   trailer's body (Aufbau), dimension and mass rules apply to the vehicle and
   load-securing rules apply to its contents. If it is carried as cargo on a
   flatbed, load-securing rules (and the NL 0.8/0.5 g numbers) apply to the
   whole house. No official text was found that settles this for THOWs.
