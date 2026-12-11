# Nordic road and vehicle rules for trailer-borne dwellings

Sweden, Norway, Finland and Denmark. Collected 2026-12-11 for the FreeCAD-Trailer design checker (teardrops, home-built caravans, tiny houses on wheels).

Status column:

- **checked**: the official text (law, regulation or authority page) was fetched and read, and it says this.
- **search summary**: taken only from a search-result snippet or a secondary site; verify before coding it as a hard rule.
- **not found**: looked for and not found; no number is given.

Several rules change on 2027-01-01 (Danish height and detail rules, Norwegian bruksforskriften chapter 5, Danish Tempo 100 order, Swedish PBL definitions). Re-check those rows in January 2027.

## Comparison (car + trailer, no permit)

| Rule | Sweden | Norway | Finland | Denmark |
|---|---|---|---|---|
| Max width incl. load | 2.60 m | 2.55 m | 2.60 m; O3/O4 centre-axle or full trailer max 0.15 m wider than the towing vehicle | 2.55 m, and max 0.35 m wider than the car on each side |
| Max height | No general limit (signs where free height under 4.5 m) | No general limit (signs, road lists); Tempo 100 needs 4.0 m or less | 4.40 m; route check duty above 4.20 m | 4.00 m |
| Max trailer length | No separate limit; 24.0 m combination applies | 12.00 m | 12.50 m (drawbar excluded) | 12.00 m |
| Max combination length | 24.0 m | 19.50 / 15.00 / 12.40 m by road class | 18.75 m | 18.75 m |
| B licence | Trailer max 750 kg, or combination max 3 500 kg | same | same | same |
| B96 / code 96 | Combination max 4 250 kg, driving test | Combination max 4 250 kg | Combination max 4 250 kg, driving test | Combination max 4 250 kg, course and test |
| BE | Trailer max 3 500 kg | Trailer max 3 500 kg | Trailer max 3 500 kg | Trailer max 3 500 kg |
| Trailer over 3 500 kg behind a car-sized vehicle | not checked (EU licence rules suggest C1E) | not researched (C1E/CE) | C1E | C1E; O3 needs two-line air brakes, no overrun brake |
| Brakes required | Total weight over 750 kg | Total weight over 750 kg | not found in national text (EU O2 rules apply) | O2 (over 750 kg) |
| Breakaway braking | Required for overrun brakes, except single axle up to 1 500 kg with secondary coupling | not found (refers to UN R13) | not found | Required, except single axle up to 1 500 kg with secondary chain/cable |
| Unbraked trailer vs car | 80 km/h only if max half car kerb weight and max 750 kg | Combination actual weight max car's permitted total weight | Max half the car's own mass, max 750 kg | Max 50 % of car's kerb weight |
| Speed car + trailer | 80 km/h (40 or 30 km/h in other cases) | 80 km/h | 80 km/h; 60 km/h unbraked over 750 kg (partly checked) | 80 km/h |
| 100 km/h | No | Tempo 100 (approval, trailer max 4 m high) | Yes for trailer max 750 kg (O1) | Tempo 100 on motorways (approval) |
| Coupling (nose) load in law | No number; vehicle ratings bind | No number; vognkort ratings bind | Centre-axle trailer: max 10 % of trailer axle mass or 1 000 kg; must press down | No number; Tempo 100 asks for "as high as practically possible" |
| Parked THOW | Long-term placement makes it a byggnad; bygglov can be needed | Application needed if it stays over 2 months (temporary building) | Case by case; temporary building = up to 10 years | Building permit if placed over 6 weeks (BR18) |

### What this means for a typical THOW (2.5 m wide, 4 m tall, 6-9 m long, 2.5-5 t)

- **Width**: 2.5 m fits everywhere, but the margin is only 5 cm (Norway, Denmark) or 10 cm (Sweden, Finland) for eaves, trim and lights. In Denmark the car must also be at least about 1.80 m wide (2.50 - 2 x 0.35). In Finland, a trailer over 3.5 t may be only 0.15 m wider than its towing vehicle.
- **Height**: 4.0 m is legal in Sweden and Norway (no general limit), legal in Finland (4.40 m), and exactly at the limit in Denmark (4.00 m, no margin). In Norway a 4 m trailer just meets Tempo 100's 4 m limit.
- **Mass**: up to 3 500 kg works with BE (or B96 for light cars) and an overrun brake in all four countries. Over 3 500 kg it is an O3 trailer: no overrun brake in Denmark, coupling-mass limits in Finland, outside BE everywhere. In practice a car-towed THOW should be designed to 3 500 kg total weight or less.


## Sweden

Main legal texts: Trafikförordningen (1998:1276) (TrF), Transportstyrelsen regulation TSFS 2013:63 on cars and trailers towed by cars (consolidated through TSFS 2025:6), TSFS 2017:25 on load securing, Plan- och bygglagen (2010:900) (PBL).

| Rule | Value | Status | Source |
|---|---|---|---|
| Max width, vehicle incl. load | 260 cm; load may not stick out more than 20 cm on either side. Wider: private roads only (TrF 4 kap. 15 §) | checked | https://data.riksdagen.se/dokument/sfs-1998-1276.text |
| Width measurement | Measured over the parts of vehicle or load that stick out furthest (TrF 4 kap. 16 §) | checked | https://data.riksdagen.se/dokument/sfs-1998-1276.text |
| Max length, vehicle or combination incl. load | 24.0 m (25.25 m only for special heavy combinations meeting listed conditions) (TrF 4 kap. 17 §) | checked | https://data.riksdagen.se/dokument/sfs-1998-1276.text |
| Max length, trailer alone | No separate traffic-rule limit found; only the 24.0 m combination limit. TSFS 2013:63 35 kap. 8 § says the directive maximums for length, width and height "får dock överskridas" (may be exceeded) for trucks and trailers | checked | https://transportstyrelsen.se/TSFS/TSFS%202013_63k.pdf |
| Max height | No general height limit. The full TrF text contains no vehicle height rule (searched the whole text for "höjd"). Construction rules (TSFS 2013:63 35 kap.) allow the EU directive height maximum to be exceeded. Limits are local: sign C17 "Begränsad fordonshöjd" is used where free height is under 4.5 m | checked | https://data.riksdagen.se/dokument/sfs-1998-1276.text ; https://transportstyrelsen.se/TSFS/TSFS%202013_63k.pdf ; https://www.transportstyrelsen.se/sv/vagtrafik/trafikregler-och-vagmarken/vagmarken/forbudsmarken/begransad-fordonshojd/ |
| Licence B | Trailer total weight up to 750 kg; or trailer over 750 kg if car + trailer total weights together are max 3 500 kg | checked | https://www.transportstyrelsen.se/sv/vagtrafik/fordon/fordonsregler/regler-for-olika-fordonsslag/slap/slapvagn-husvagn/ |
| Licence B96 (utökad B) | Car + trailer total weights together max 4 250 kg. Requires a passed driving test (körprov); no theory test if you already hold B | checked | https://www.transportstyrelsen.se/sv/vagtrafik/korkort/ta-korkort/valj-behorighet/personbil-och-latt-lastbil/b-utokad-personbil/ |
| Licence BE | Trailer(s) total weight max 3 500 kg (car max 3 500 kg) | checked | https://www.transportstyrelsen.se/sv/vagtrafik/fordon/fordonsregler/regler-for-olika-fordonsslag/slap/slapvagn-husvagn/ |
| "Lätt släp" definition | Total weight max 750 kg, or over 750 kg but with car + trailer max 3 500 kg; "tungt släpfordon" is over 750 kg and over 3 500 kg together with the towing vehicle | checked | https://www.transportstyrelsen.se/sv/vagtrafik/fordon/fordonsregler/regler-for-olika-fordonsslag/slap/olika-typer-av-slapfordon/ |
| Service brake required | Trailer with total weight over 750 kg, or intended for carrying people, must have a service brake (TSFS 2013:63 12 kap. 57 §) | checked | https://transportstyrelsen.se/TSFS/TSFS%202013_63k.pdf |
| Parking brake required | Trailer with kerb weight (tjänstevikt) over 400 kg must have a parking brake (12 kap. 58 §) | checked | https://transportstyrelsen.se/TSFS/TSFS%202013_63.pdf |
| Overrun brake breakaway | Overrun brake must brake the trailer automatically if the coupling breaks, except a single-axle trailer max 1 500 kg with a secondary coupling (chain, cable) (12 kap. 100 §). Overrun brake must be type approved or meet directive 71/320/EEG (98 §) | checked | https://transportstyrelsen.se/TSFS/TSFS%202013_63k.pdf |
| Unbraked trailer vs car mass | 80 km/h allowed with unbraked trailer only if its total weight (unloaded: kerb weight) is max half the towing car's kerb weight and max 750 kg (TrF 4 kap. 20 §) | checked | https://data.riksdagen.se/dokument/sfs-1998-1276.text |
| Max trailer mass for a given car | Registration certificate: O.1 max braked trailer, O.2 max unbraked trailer, F.3 max train weight, field (34) max trailer total weight for B / B96. Empty fields = car not approved for towing | checked | https://www.transportstyrelsen.se/sv/vagtrafik/fordon/fordonsregler/regler-for-olika-fordonsslag/slap/vikter/ |
| O1 / O2 / O3 categories | Not used on the Swedish pages read; Sweden uses lätt/tungt släp and the 750 kg brake threshold. EU categories apply via type approval | not found (on Swedish official pages) | |
| Coupling (nose) load, law | No Swedish legal minimum or maximum found. Transportstyrelsen checklist only says to place the load "så att kultrycket är rätt". The car's coupling rating (and the trailer's) is the binding limit | checked (absence on pages read) | https://www.transportstyrelsen.se/sv/vagtrafik/fordon/fordonsregler/regler-for-olika-fordonsslag/slap/slapvagn-husvagn/ |
| Coupling load, EU car design rule | Car's technically permissible coupling-point mass must be at least 4 % of its max towable mass and at least 25 kg (Reg. (EU) 1230/2012 Annex I). This is a design rule for the car, not a driving rule | search summary | https://legislation.gov.uk/eur/2012/1230/annex/I/part/A/data.pdf |
| Speed, braked trailer | 80 km/h: trailer with brakes operated from the car's service brake, or rigid drawbar trailer max 3.5 t with overrun brake (TrF 4 kap. 20 §) | checked | https://data.riksdagen.se/dokument/sfs-1998-1276.text |
| Speed, other trailers | 40 km/h if trailer gross weight does not exceed the towing vehicle's gross weight; otherwise 30 km/h (TrF 4 kap. 20 §) | checked | https://data.riksdagen.se/dokument/sfs-1998-1276.text |
| 100 km/h scheme | None. TrF 4 kap. 20 § caps car + trailer at 80 km/h | checked | https://data.riksdagen.se/dokument/sfs-1998-1276.text |
| Self-built trailer | Apply for ursprungskontroll ("egen tillverkning") on paper (no e-service, no VIN yet), plus application for an identification number; attach build description, purchase documents for frame material, axles and overrun brake, photos front-diagonal and rear-diagonal. Then registration inspection | checked (procedure page); inspection step: search summary | https://www.transportstyrelsen.se/sv/vagtrafik/fordon/aga-kopa-eller-salja-fordon/import-och-export-av-fordon/fordonsimport-och-ursprungskontroll/egentillverkat-slapfordon/ |
| Enskilt godkännande | Route for new vehicles without type approval, incl. registration-liable trailers; apply to Transportstyrelsen before testing at a besiktningsföretag | search summary | https://www.transportstyrelsen.se/sv/vagtrafik/fordon/for-fordonsbranschen/enskilt-godkannande/ |
| House on trailer: cargo or husvagn body? | not found | not found | |
| Oversize: wide indivisible load | Up to 350 cm wide (width excess only) allowed without dispens under TSFS 2023:36; over 350 cm always needs dispens; over 260 cm combined with length or weight excess needs dispens. Load must be indivisible | checked | https://www.transportstyrelsen.se/sv/vagtrafik/yrkestrafik/gods-och-buss/matt-och-vikt/odelbar-last-och-fordon-som-overskrider-vikt--och-dimensionsbestammelser/ |
| Oversize: long indivisible load | Up to 30.0 m (length excess only) under TSFS 2023:37; over 30.0 m always dispens | checked | same as above |
| Who grants dispens | The kommun if the trip is within one municipality; otherwise Trafikverket in the region where the trip starts; must be granted before the trip | checked | same as above |
| Load securing | Must withstand 0.8 x load weight forward, 0.5 x sideways, 0.5 x backwards (TSFS 2017:25 7 §) and prevent load shifting (8 §); applies to all motor vehicles and their trailers. The detailed standards part (11-16 §§, EN 12195-1) applies only to heavy trucks, heavy buses and trailers over 3.5 t towed by them | checked | https://www.transportstyrelsen.se/TSFS/TSFS%202017_25.pdf |
| Parked THOW: building law | A caravan placed long-term ("varaktigt placerad") is a byggnad under PBL and can need bygglov; wheels do not exempt it. Boverket: a villavagn is in most cases a byggnad | checked | https://www.boverket.se/sv/PBL-kunskapsbanken/lov--byggande/anmalningsplikt/vad-ar-en-byggnad/ |
| Lov-free komplementbostadshus (replaced attefallshus 2025-12-01) | Max 30.0 m2 inside detaljplan / 50.0 m2 outside; ridge height max 4.0 m inside / 4.5 m outside; only next to an en- or tvåbostadshus, on its tomt, smaller than the main house | checked (conditions); 2025-12-01 date: search summary | https://www.boverket.se/sv/PBL-kunskapsbanken/lov--byggande/anmalningsplikt/byggnader/nybyggnad/komplementbostadshus/ |

### Notes

- Height: Sweden really has no general height limit for road vehicles. The design constraint is the route: bridges, tunnels, power lines and signed C17 restrictions. Signs are used where free height is under 4.5 m, so 4.5 m is a practical upper bound on unsigned roads, not a legal vehicle limit. A 4 m THOW is legal on height alone.
- Width is the binding dimension for a THOW in Sweden: 2.60 m including the house and anything sticking out (eaves, trim, lights). A 2.55 m house on a trailer fits; 2.6 m is the absolute edge.
- The 80/40/30 km/h rule depends on gross weights: with an overrun-braked trailer over 3.5 t total weight, alternative b does not apply; only alternative a (brakes operated from the car's service brake) gives 80 km/h. Our reading (not checked with Transportstyrelsen): ordinary cars cannot operate trailer brakes from their own service brake, so a car-towed THOW should stay at or under 3.5 t total weight to keep 80 km/h; B96 and BE cap the trailer at 3.5 t anyway. Note: the Transportstyrelsen guide page simplifies this to "40 km/h unbraked, 80 km/h braked".
- Transportstyrelsen's guide page interprets the half-kerb-weight rule for unbraked trailers: 80 km/h if trailer total weight is at most half the car's kerb weight, otherwise 40 km/h.
- TSFS 2013:63 applies to vehicles not covered by EU type approval, which is the case for a self-built trailer going through Swedish individual inspection. A design checker can use: brake required over 750 kg, parking brake over 400 kg kerb weight, breakaway braking (or secondary coupling up to 1 500 kg single axle).
- Whether a house fixed to a flatbed is "last" (cargo) or a husvagn body was not settled by any official page found. If it is cargo, the indivisible-load width exemption up to 3.5 m might be argued, but a house built onto a trailer is unlikely to be accepted as indivisible load without asking Transportstyrelsen; treat as unresolved.
- PBL 1 kap. 4 § is marked "Upphör att gälla U:2027-01-01" on the Boverket page, so the building-law definitions are changing on 2027-01-01. Re-check before relying on them.
- Parked THOW: Boverket says a caravan standing in one place longer than a normal camping holiday can be a permanent placement and need bygglov; there is no case law defining the period under current PBL. A THOW used as a permanent dwelling also has to meet the normal building rules for dwellings (SVT summary of Boverket info: search summary).

## Norway

Main legal texts: Forskrift om bruk av kjøretøy (bruksforskriften, FOR-1990-01-25-92), bilforskriften (FOR-2022-06-28-1233), førerkortforskriften (FOR-2004-01-19-298), trafikkreglene (FOR-1986-03-21-747), plan- og bygningsloven and byggesaksforskriften.

| Rule | Value | Status | Source |
|---|---|---|---|
| Max width, any vehicle or trailer, public road | 2.55 m, unless a sign or road list (vegliste) sets less (bruksforskriften § 5-4 nr. 5 a). 2.60 m only for insulated temperature-controlled bodies and for motorhomes (bobil), not for trailers or caravans (§ 5-4 nr. 5 b, c) | checked | https://lovdata.no/dokument/SF/forskrift/1990-01-25-92 |
| Protruding load | No more than 15 cm beyond the vehicle's sides without permission from Statens vegvesen (transports up to 2.55 m wide incl. load). Load 15 cm or more past the side must be marked. Rear overhang over 1.00 m needs red/white end marking and a red light in the dark (§ 3-4) | checked | https://lovdata.no/dokument/SF/forskrift/1990-01-25-92 |
| Max height, general | No general height limit in bruksforskriften; only signed clearances and road lists apply. Height limits appear only in special cases: 4.5 m trailer in combinations over 42 t (§ 4-3), timber trailers 4.00/4.20 m (§ 5-5) | checked | https://lovdata.no/dokument/SF/forskrift/1990-01-25-92 |
| Max height, approval (O1/O2) | "Det er ingen begrensning til maksimal tillatt høyde for kjøretøy i gruppe M2, M3, N1, O1 og O2" (bilforskriften § 10-1) | checked | https://lovdata.no/dokument/SF/forskrift/2022-06-28-1233 |
| Max height, Tempo 100 trailer | 4 m including load (bruksforskriften § 4-4); above this the trailer is limited to 80 km/h | checked | https://lovdata.no/dokument/SF/forskrift/1990-01-25-92 ; https://www.vegvesen.no/kjoretoy/eie-og-vedlikeholde/tilhenger/tempo100/internasjonale-tempo-100-ordninger/krav-tempo100-kjoring/?lang=nb |
| Max length, trailer alone | 12.00 m (§ 5-4 nr. 4 a, table 4) | checked | https://lovdata.no/dokument/SF/forskrift/1990-01-25-92 |
| Max length, car + trailer (påhengsvogn) | 19.50 m / 15.00 m / 12.40 m, depending on the road's length class in the vegliste (§ 5-4 nr. 4 a) | checked | https://lovdata.no/dokument/SF/forskrift/1990-01-25-92 |
| Licence B | Car with permitted total weight up to 3500 kg. Trailer up to 750 kg permitted total weight, or a heavier trailer if the combination's permitted total weight is 3500 kg or less (førerkortforskriften § 3-5 nr. 1-3) | checked | https://lovdata.no/dokument/SF/forskrift/2004-01-19-298/§3-2 (contains § 3-5) |
| Licence B code 96 | Combination permitted total weight up to 4250 kg (§ 3-5 nr. 4). NAF: needs extra training at a driving school, no new test | checked (law); search summary (training detail, NAF) | same lovdata URL ; https://www.naf.no/trafikksikkerhet/lover-regler/sjekk-forerkort-og-vognkort-for-du-kjorer-med-tilhenger |
| Licence BE | Class B car plus trailer up to 3500 kg permitted total weight (§ 3-11) | checked | same lovdata URL |
| BE national twist | BE issued before 19 Jan 2013 allows a trailer of any weight (code 79.06) | search summary (NAF) | https://www.naf.no/trafikksikkerhet/lover-regler/sjekk-forerkort-og-vognkort-for-du-kjorer-med-tilhenger |
| Trailer categories | Bilforskriften § 1-5(3) groups O1-O2 as trailers up to 3500 kg. Exact EU limits (O1 750 kg, O3 10000 kg) not read in Norwegian text | checked (O1-O2 up to 3500 kg) / not found (exact O1, O3 limits) | https://lovdata.no/dokument/SF/forskrift/2022-06-28-1233 |
| Brakes required | A trailer with permitted total weight over 750 kg must have brakes on all axles (bilforskriften § 11-3) | checked | https://lovdata.no/dokument/SF/forskrift/2022-06-28-1233 |
| Unbraked trailer, use | A car built for over 30 km/h may not tow an unbraked trailer if the combination's actual total weight exceeds the car's permitted total weight (bruksforskriften § 4-2 nr. 4 b) | checked | https://lovdata.no/dokument/SF/forskrift/1990-01-25-92 |
| Unbraked trailer max, car's approval | EU 1230/2012 (cited by bilforskriften): never more than 750 kg, and not more than half the car's mass in running order. The car's vognkort value is what counts | search summary | https://legislation.gov.uk/eur/2012/1230/annex/I/data.pdf ; https://www.vegvesen.no/om-oss/presse/aktuelt/nasjonalt/bruk-badevekta-pa-tilhengeren/ |
| Max towable mass | Actual trailer total weight may not exceed the trailer weight limit set for the towing vehicle (vognkort) (§ 4-2) | checked | https://lovdata.no/dokument/SF/forskrift/1990-01-25-92 |
| Overrun brake, breakaway cable | not found (bilforskriften points brakes to UN R13 / R13-H) | not found | https://lovdata.no/dokument/SF/forskrift/2022-06-28-1233 |
| Nose (coupling) load, law | No fixed national figure. Permitted coupling load is in the car's vognkort, and the trailer's load capacity is in the trailer's vognkort. From 1 Jan 2027, new § 1-9 bans exceeding the registered trailer hitch load | checked | https://www.vegvesen.no/om-oss/presse/aktuelt/nasjonalt/bruk-badevekta-pa-tilhengeren/ ; https://lovdata.no/dokument/LTI/forskrift/2026-11-30-2637 |
| Nose load, Tempo 100 | Load centre of gravity in front of the axle; vertical load "nært det maksimale" permitted, never above it (§ 4-4 nr. 6) | checked | https://lovdata.no/dokument/SF/forskrift/1990-01-25-92 |
| Nose load, recommendation | About 50-75 kg for smaller trailers (dealer guide, not law) | search summary | https://www.bos.no/aktuelt/bil-og-henger-trygg-kjoring-med-tilhenger |
| Speed, car + any trailer | 80 km/h, braked or unbraked (trafikkreglene § 13 nr. 4) | checked | https://lovdata.no/dokument/SF/forskrift/1986-03-21-747/§13 |
| Speed, old 60 km/h rule | The 60 km/h limit for unbraked trailers of 300 kg or more no longer applies (since March 2022) | checked | https://www.vegvesen.no/om-oss/presse/aktuelt/2022/03/nye-fartsgrenser-for-tilhengere/ |
| Speed, Tempo 100 | Up to 100 km/h (§ 13 nr. 4 d). Trailer: approved EU periodic inspection (EU-kontroll), tyres under 6 years and rated 120 km/h or more, height 4 m or less, certificate carried. Car: permitted total weight 3500 kg or less, ABS, kerb weight at least the value in the certificate, ESC switched on if fitted (bruksforskriften §§ 4-4, 4-5) | checked | https://lovdata.no/dokument/SF/forskrift/1990-01-25-92 ; https://www.vegvesen.no/kjoretoy/eie-og-vedlikeholde/tilhenger/tempo100/ |
| Home-built trailer approval | A vehicle built from new or used parts ("oppbygd") must be presented to the approval authority before use (bilforskriften § 7-3 g, § 7-6(1)). No enkeltgodkjenning for a partly built vehicle (§ 4-2(2)). Documentation of work and parts origin is required (§ 2-3(3)). Vegvesen approval type: "Nytt kjøretøy oppbygd i Norge" | checked | https://lovdata.no/dokument/SF/forskrift/2022-06-28-1233 ; https://www.vegvesen.no/kjoretoy/kjop-og-salg/import/kravveileder/godkjenningstyper/nytt-kjoretoy-oppbygd-i-norge/ |
| House on trailer: cargo or campingvogn body | not found (no official ruling found) | not found | |
| Oversize permit (dispensasjon) | Needed above the § 5-4 limits (e.g. width over 2.55 m). Under dispensation: an amber warning light above 2.60 m width (§ 5-11 nr. 1 d), an escort above 3.00 m width (§ 5-11 nr. 2 b). Road group IKKE needs a dispensation per transport; groups A and B can get time-limited ones | checked (§ 5-11); search summary (road groups) | https://lovdata.no/dokument/SF/forskrift/1990-01-25-92 ; https://www.vegvesen.no/kjoretoy/yrkestransport/veglister-og-dispensasjoner/ |
| House modules without dispensation | Two house modules up to 22.00 m long and 3.25 m wide may go without dispensation, but only on a truck combination (N2/N3 with O3/O4 trailer) on 19.50 m roads not in road group IKKE (§ 5-6). Not available for car + trailer | checked | https://lovdata.no/dokument/SF/forskrift/1990-01-25-92 |
| Load securing, light vehicles (incl. O1/O2 trailers) | Must withstand 1.0 x load weight forward, 0.5 x sideways and backwards, and prevent tipping (§ 3-3 nr. 3). Heavy vehicles (M2, M3, N2, N3, O3, O4): 0.8 forward, 0.5 sideways and backwards, calculated per EN 12195-1 (§ 3-3 nr. 2). General duty: load secured so it is no threat to health, property or environment (§ 3-2) | checked | https://lovdata.no/dokument/SF/forskrift/1990-01-25-92 |
| Parking: placement without application | Campingvogn on a built residential or leisure property, and on a campsite, needs no application (byggesaksforskriften § 4-2 b, c) | checked | https://lovdata.no/dokument/SF/forskrift/2010-03-26-488/§4-2 |
| Parking: temporary building | Application is required for temporary buildings (pbl § 20-1 første ledd bokstav j), except if they stand no longer than two months (§ 20-5 siste ledd) | checked | https://lovdata.no/dokument/NL/lov/2008-06-27-71/§20-5 |

### Notes

- **Rule change on 1 Jan 2027:** Lovdata marks bruksforskriften chapter 5 provisions (at least §§ 5-6 to 5-16) "Oppheves ved forskrift 30 nov 2026 nr. 2637 (i kraft 1 jan 2027)". A new weight and dimensions regulation went to consultation 19 June 2026; Vegvesen describes it as a restructured chapter 5 with mainly language and structure changes, plus new marking and escort rules. The adopted text was not found, so re-check the values above against Lovdata in January 2027. Consultation: https://www.vegvesen.no/fag/publikasjoner/hoeringer/horing-om-ny-forskrift-om-vekter-og-dimensjoner-ved-kjoring-pa-offentlig-veg-26-183316/
- **Height:** no general legal maximum. A 4 m tiny house is legal by dimension and just meets Tempo 100's 4 m, but bridges, tunnels and wires on the route set the real limit. No official minimum clearance figure was found, so treat 4 m as a warning threshold, not a legal rule.
- **Width:** 2.55 m is the hard limit for trailers (2.60 m is only for motorhomes and insulated bodies). A 2.5 m house plus eaves, trim or lights must stay within 2.55 m, or it needs dispensation and marking.
- **Load securing is stricter for light trailers** than for heavy ones: 1.0 x load weight forward on an O1/O2 trailer, 0.8 x on O3/O4.
- **Mass versus licence:** a 2.5-3.5 t trailer needs BE. Over 3.5 t it is O3, beyond BE and beyond normal cars (permitted total weight 3500 kg or less). Truck classes (C1E/CE) were not researched here.
- **Coupling load:** no fixed national figure; vognkort values (car and trailer) govern. Tempo 100 additionally wants the load "near the maximum".
- **Plan and building law:** Oslo kommune says a mikrohus may be "forankret i bakken, stå på tilhenger eller på hjul". Up to two months needs no application. Self-application (selvbygger) is possible for up to two years within listed size and design limits; longer needs professional help (ansvarlig foretak). A parked campingvogn not used as a dwelling needs no application, but a campingvogn used as a permanent home must apply like a mikrohus (checked: https://www.oslo.kommune.no/plan-bygg-og-eiendom/skal-du-bygge-rive-eller-endre/ma-du-sende-byggesoknad/enebolig-rekkehus-eller-mikrohus/).
  - DiBK defines a mikrohus as up to 30 m2 BRA, one storey and at most 4.5 m above ground (TEK17 § 1-2) (search summary).
  - A ministry letter says villavogner are not covered by the campingvogn exemption in byggesaksforskriften § 4-2 b (search summary; regjeringen.no refused the fetch): https://www.regjeringen.no/no/dokumenter/departementets-tolking-av-begrepet-husvogn-og-om-plassering-pa-egen-tomt-er-et-soknadspliktig-tiltak/id2590233/
  - Kommune area plans can override any of this.
- **Not found:** an official ruling on whether a house on a trailer is cargo or a campingvogn body, a Norwegian legal nose-load percentage, and a Norwegian breakaway-cable rule.

## Finland

Main legal texts (current consolidated Finlex versions): Valtioneuvoston asetus ajoneuvojen käytöstä tiellä 1257/1992 (use regulation), tieliikennelaki 729/2018, ajokorttilaki 386/2011, ajoneuvolaki 82/2021, rakentamislaki 751/2023. Section numbers in 1257/1992: 24 § length, 25 § other dimensions, 26 § turning, 31 § general coupling rules, 32 a § coupling mass, 46 § load placement and nose load, 47 § load securing, 48 § lashing.

| Rule | Value | Status | Source |
|---|---|---|---|
| Max height, car and trailer | 4.40 m, measured unladen (or with the axle lift raised). Above 4.20 m the haulier and the driver must check that the route is clear of overhead structures (25 §) | checked | https://finlex.fi/fi/lainsaadanto/1992/1257 |
| Max width, general | 2.60 m (2.55 m for buses and for non-insulated vehicles in combinations over 22 m) (25 §) | checked | https://finlex.fi/fi/lainsaadanto/1992/1257 |
| Max width, passenger car (M1) | 2.55 m (25 §) | checked | https://finlex.fi/fi/lainsaadanto/1992/1257 |
| Width of a centre-axle or full trailer over 3.5 t (O3/O4) relative to the towing vehicle | Max 0.15 m wider than the towing vehicle (25 §) | checked | https://finlex.fi/fi/lainsaadanto/1992/1257 |
| Width of an O1/O2 trailer relative to the towing car | No separate figure found. General 2.60 m applies, plus the general rule that the vehicles must suit each other in width and length (31 § 5) | checked (no specific limit found) | https://finlex.fi/fi/lainsaadanto/1992/1257 |
| Max length, trailer other than a semitrailer | 12.50 m, drawbar excluded (24 §) | checked | https://finlex.fi/fi/lainsaadanto/1992/1257 |
| Max length, M car or N1 van with a trailer other than a semitrailer | 18.75 m (24 §) | checked | https://finlex.fi/fi/lainsaadanto/1992/1257 |
| Max length, M1/N1 (or N2) with a semitrailer | 16.50 m (24 §) | checked | https://finlex.fi/fi/lainsaadanto/1992/1257 |
| Max length, car alone (other than a bus) | 13.00 m (24 §) | checked | https://finlex.fi/fi/lainsaadanto/1992/1257 |
| Turning circle, car with a full or centre-axle trailer up to 18.75 m | Within a 12.50 m outer radius and a 5.30 m inner radius (26 §) | checked | https://finlex.fi/fi/lainsaadanto/1992/1257 |
| Licence B | Trailer total mass up to 750 kg; or a trailer over 750 kg if the combination total mass is up to 3,500 kg | checked | https://finlex.fi/fi/lainsaadanto/2011/386 ; https://traficom.fi/en/drivers-and-vehicles/tips-traffic/towing-trailer-car |
| Licence B code 96 | Trailer over 750 kg and combination over 3,500 kg but not over 4,250 kg; the driving test must be entered on the licence | checked | 386/2011; Traficom page above |
| Licence BE | B-category car plus a trailer up to 3,500 kg total mass (Traficom: 3,500 + 3,500 = 7,000 kg) | checked | 386/2011 4 §; Traficom page above |
| Licence C1E (relevant to a 5 t house) | B-category car plus a trailer over 3,500 kg, combination up to 12,000 kg | checked | https://finlex.fi/fi/lainsaadanto/2011/386 |
| Mass basis for licence rules | The registered total mass (rekisteriin merkitty kokonaismassa); actual total mass only for unregistered vehicles | checked | https://finlex.fi/fi/lainsaadanto/2011/386 |
| Trailer categories | O1: total mass up to 750 kg; O2: over 750 kg; O3/O4: over 3.5 t | checked (O1, O2 from Traficom; O3/O4 from 1257/1992 25 §) | Traficom page above; https://finlex.fi/fi/lainsaadanto/1992/1257 |
| Coupling mass (kytkentämassa) | The lowest of the limits below applies (32 a §) | checked | https://finlex.fi/fi/lainsaadanto/1992/1257 |
| Coupling mass, unbraked trailer | Half of the towing car's own mass (omamassa), at most 0.75 t | checked | 1257/1992 32 a §; https://finlex.fi/fi/lainsaadanto/2018/729 |
| Coupling mass, overrun brake (työntöjarru), car with total mass up to 3.5 t | Up to the towing car's maximum registered total mass (1.5x for MG/NG off-road classes), never over 3.5 t | checked | 1257/1992 32 a § |
| Coupling mass, overrun brake, car over 3.5 t | 3.5 t | checked | 1257/1992 32 a § |
| Coupling mass, continuous brake system (not a semitrailer) | 1.7 x the towing car's maximum registered total mass | checked | 1257/1992 32 a § |
| Coupling mass, technical limit | Also capped by the car's technically permitted towable mass and the coupling's strength (registration certificate) | checked | 1257/1992 32 a §; Traficom page above |
| Breakaway cable / breakaway brake | not found | not found | (not in 1257/1992, 729/2018 or the Traficom pages fetched) |
| Nose (coupling) load, centre-axle trailer | Legal rule: must press down on the coupling; max 10 % of the trailer's permitted axle mass or 1,000 kg, whichever is smaller; must not exceed vehicle or coupling ratings. No legal minimum figure found (46 §) | checked | https://finlex.fi/fi/lainsaadanto/1992/1257 |
| Speed, car or van with a trailer of classification mass up to 750 kg (O1) | 100 km/h, also when the trailer is empty | checked (Traficom); 729/2018 annex 5.2 row checked but its figure did not render | https://traficom.fi/en/drivers-and-vehicles/tips-traffic/towing-trailer-car ; https://finlex.fi/fi/lainsaadanto/2018/729 |
| Speed, car with any other trailer | 80 km/h | checked | Traficom page above; 729/2018 annex 5.2 |
| Speed, unbraked trailer over 750 kg classification mass, or unsprung trailer | 60 km/h | partly checked (row exists in 729/2018 annex 5.2 but the number did not render; 60 km/h appears in the speed list text on the 1257/1992 page) | https://finlex.fi/fi/lainsaadanto/2018/729 ; https://finlex.fi/fi/lainsaadanto/1992/1257 |
| Speed cap from the vehicle | Combination must not exceed the structural or manufacturer speed of any of its vehicles | checked | https://finlex.fi/fi/lainsaadanto/2018/729 |
| Home-built trailer approval | A first-use M, N or O vehicle that is built ("rakennettu ajoneuvo") must have individual approval (yksittäishyväksyntä) and gets a new VIN | checked | https://finlex.fi/fi/lainsaadanto/2021/82 |
| Who performs individual approval, fee | A-Katsastus, K1 Katsastajat, Testmill, Suomen Yksittäishyväksyntä Palvelu; national fee EUR 225-380; certificate valid 3 months | checked | https://traficom.fi/en/drivers-and-vehicles/vehicle-inspection/individual-approval |
| Registration duty | All car-towed trailers and towed devices are registered (towed devices since 1.1.2015) | checked | https://www.traficom.fi/sites/default/files/media/file/Hinattavan%20laitteen%20rekisterointikatsastus%20ja%20yksittaishyvaksynta.pdf |
| House on trailer: towed device or trailer? | A "hinattava laite" (towed device) is by definition not for carrying people or goods or for travel (ajoneuvolaki 17 §); anything built to carry a load is a trailer even when empty. So a tiny house is an O-category trailer. Caravan body or cargo: not found | checked (definition); caravan vs cargo not found | Traficom guide above |
| Oversize permit (erikoiskuljetuslupa) | Required if mass exceeds legal limits, or dimensions are exceeded "significantly", or for some other listed reasons; Traficom sets the detailed thresholds | checked | https://finlex.fi/fi/lainsaadanto/2018/729 |
| Oversize: classification rule | Load must go on a vehicle that does not needlessly exceed limits; avoid excess width first, height second | checked | https://finlex.fi/fi/lainsaadanto/2018/729 |
| Oversize: height above 4.40 m | Needs an erikoiskuljetuslupa | search summary | ELY table (link now 404): https://www.ely-keskus.fi/documents/13166/0/Milloin_erikoiskuljetuslupaa_ei_tarvita_EU-_ja_ETA-valtiossa_rekister%C3%B6idylle_ajoneuvolle_2020-10-23.pdf |
| Oversize: width/length allowed without a permit | not found (Traficom regulation TRAFICOM/420073/03.04.03.00/2019 could not be fetched) | not found | |
| Permit authority | Pirkanmaa ELY (now the elinvoimakeskus) issues oversize permits for all of Finland except Åland | search summary | ELY permit-conditions documents (search results) |
| Load securing: forces | Load must not move materially at 10 m/s2 forward, or at 5 m/s2 sideways or backward; support, lashing, locking or covering must be used; friction may be counted (47 §) | checked | https://finlex.fi/fi/lainsaadanto/1992/1257 |
| Load securing: lashings | Forward lashings as horizontal as possible, normally max 60 degrees to horizontal. Summed nominal lashing strength at least the load's weight forward and at least half of it sideways and backward (unless blocking or friction allows less). Tensioners must not add width (48 §) | checked | https://finlex.fi/fi/lainsaadanto/1992/1257 |
| Load placement | Low centre of gravity near the vehicle centreline; not above the technically permitted centre-of-gravity height (46 §) | checked | https://finlex.fi/fi/lainsaadanto/1992/1257 |
| Parked tiny house: building definition | A building (rakennus) is a separate, fixed object intended to stay in place, with its own entrance and roofed, wall-enclosed space | checked | https://finlex.fi/fi/lainsaadanto/2023/751 |
| Parked tiny house: temporary building | Temporary if, given its structure, value and use, it is meant to stay in place for no more than 10 years; may deviate from the act's requirements (10 §) | checked | https://finlex.fi/fi/lainsaadanto/2023/751 |
| Parked caravan: time limit before a permit is needed | not found (no explicit asuntovaunu rule in 751/2023) | not found | https://finlex.fi/fi/lainsaadanto/2023/751 |
| Case law: large house trailer | Kouvola administrative court (old MRL): a large house trailer (talovaunu) was treated as a building needing a building permit; ordinary camping with a parked caravan needs no permit | search summary (news report) | https://www.mtvuutiset.fi/artikkeli/rakennukseksi-kasvanut-asuntovaunu-ei-ole-enaa-retkeilya/1934094 |

### Notes

- The 4.40 m height and the 0.15 m relative-width rule were re-read directly in the Finlex page source (Finnish and Swedish text) during assembly.
- **Width catch for heavy THOWs:** over 3.5 t (O3), a centre-axle or full trailer may be at most 0.15 m wider than the towing vehicle. Behind a typical car about 1.9 m wide that is about 2.05 m. The checker should compare trailer width with towing-vehicle width whenever trailer total mass is over 3,500 kg. For O1/O2 no relative limit was found; only the general 2.60 m.
- **Mass decides the towing vehicle:** an overrun-braked trailer is capped at 3.5 t and at the car's own maximum registered total mass, so a 5 t house needs a towing vehicle over 3.5 t with a continuous brake system, and a C1E or higher licence.
- **Height:** 4.0 m is under the 4.40 m limit. The checker can warn above 4.20 m (route-check duty) and fail above 4.40 m (measured unladen).
- **Speed:** in practice 80 km/h for a THOW. 100 km/h only for trailers with classification mass up to 750 kg (O1), so mostly teardrops.
- **Licence uses registered masses**, not actual weights. Traficom's worked example: car allowed to tow 1,500 kg, a 1,800 kg total-mass trailer and a car of up to 1,700 kg total mass make 3,500 kg, so B is enough; a car up to 2,450 kg needs B96 (4,250 kg).
- **Self-built:** a built O-category vehicle going into first use must be individually approved and gets a new VIN. No official Finnish source says whether a timber house body counts as a caravan (matkailuperävaunu) or as cargo.
- **Not found:** breakaway-cable rule and an explicit unbraked limit by category (the Traficom technical-requirements and oversize regulation PDFs now redirect to the front page), and the no-permit oversize dimensions.
- **Land use:** rakentamislaki 751/2023 (replaced the MRL) defines a building as fixed and intended to stay in place, and a temporary building as one meant to stay up to 10 years. No explicit rule on how long a caravan can stay parked before it needs a permit; municipal building control decides case by case.

## Denmark

Main legal texts: dimension order BEK 1447/2025 (in force 01.01.2026; its height § 13 from 01.01.2027, old BEK 1331/2024 § 13 until then), detail rules for vehicles BEK 1484/2025 (replaced by BEK 1167/2026 on 01.01.2027, checked points read the same), færdselsloven LBK 118/2026, kørekortbekendtgørelsen BEK 875/2024, særtransport BEK 635/2023, BR18. Several official PDFs were read by downloading them and extracting text with pdftotext.

| Rule | Value | Status | Source |
|---|---|---|---|
| Max width, any vehicle (general) | 2.55 m (BEK 1447/2025 § 3, stk. 1) | checked | https://www.retsinformation.dk/eli/lta/2025/1447 |
| Max width, registrable trailer behind a car | Max 0.35 m wider than the towing car on each side (§ 3, stk. 4), on top of the 2.55 m cap | checked | https://www.retsinformation.dk/eli/lta/2025/1447 |
| Max height, car + trailer | 4.00 m (§ 13, stk. 1). 4.10 m is only for buses, lorries and their trailers under BEK 1331/2024 (until 31.12.2026); from 01.01.2027 that higher limit becomes 4.20 m for buses, lorries, tractors, work machines and their trailers. A car-towed trailer stays at 4.00 m either way | checked | https://www.retsinformation.dk/eli/lta/2025/1447 ; https://www.retsinformation.dk/eli/lta/2024/1331 |
| Height: driver's duty | The driver must make sure the vehicle clears viaducts, cables and similar (færdselsloven § 84, stk. 2) | checked | https://www.retsinformation.dk/eli/lta/2026/118 |
| Max length, trailer | "Påhængsvogn til bil": 12.00 m (§ 8, stk. 2) | checked | https://www.retsinformation.dk/eli/lta/2025/1447 |
| Max length, combination | Combinations other than a lorry with semi-trailer: 18.75 m (§ 11, stk. 1) | checked | https://www.retsinformation.dk/eli/lta/2025/1447 |
| Turning circle | Within outer radius 12.50 m and inner radius 5.30 m; no part may swing more than 0.60 m outside the tangent (§ 5) | checked | https://www.retsinformation.dk/eli/lta/2025/1447 |
| Max trailer mass vs car (car with permitted total weight up to 3500 kg) | Braked trailer: actual weight no more than the car's permitted total weight. Unbraked trailer: no more than 50 % of the car's kerb weight ("tjenestevægt"). For rigid-drawbar trailers the figure is the actual combined axle load (§ 22, stk. 1). Off-road cars: 1.5 x the car's permitted total weight, trailer max 3500 kg (§ 22, stk. 2) | checked | https://www.retsinformation.dk/eli/lta/2025/1447 |
| Coupling conditions for unbraked or overrun-braked trailers | Trailer actual axle load no more than the trailer weight in the car's registration; combination no more than the car's combination weight if one is given; car must be registered with a towbar; breakaway cable ("sprængwire") fixed to a bracket or eye near the car's coupling (detailforskrifter § 13) | checked | https://www.retsinformation.dk/eli/lta/2025/1484 ; new BEK 1167/2026: https://www.lovtidende.dk/api/pdf/259605 |
| Trailer classes | O1: up to 750 kg. O2: over 750 kg up to 3500 kg. O3: over 3500 kg up to 10000 kg. O4: over 10000 kg. Rigid-drawbar trailers are classed by combined axle load | checked | BEK 1484/2025 |
| Brakes, O1 | Not required. If fitted, they must meet the O2 rules (annex pt. 5.01.111) | checked | BEK 1484/2025 |
| Brakes, O2 | Service brake plus parking brake on all wheels. Service brake either overrun ("påløbsbremse") or connected to the car's brake. Automatic braking if the coupling breaks (for overrun brakes this can be a breakaway cable). Exemption: single axle (or two axles less than 1.00 m apart), up to 1500 kg, with a secondary chain or cable (pt. 5.01.110 and 5.01.112) | checked | BEK 1484/2025 |
| Brakes, O3 | Service brake must be connected to the car's brake as a two-line compressed-air system (pt. 5.01.113). Overrun brake not allowed | checked | BEK 1484/2025 |
| Licence B | Trailer up to 750 kg permitted total weight; a trailer over 750 kg if the combination's permitted total weight is max 3500 kg (BEK 875/2024 § 13, nr. 3-4) | checked | https://www.retsinformation.dk/eli/lta/2024/875 ; https://www.fstyr.dk/privat/koerekort/udvidelse-af-koerekort/koerekort-til-paahaengskoeretoej-til-bil |
| Licence B+ (code 96) | Trailer over 750 kg with combined permitted total weight over 3500 kg and up to 4250 kg; special course and practical test | checked | BEK 875/2024 § 13, nr. 4 |
| Licence BE | Trailer permitted total weight up to 3500 kg (§ 18, nr. 1); fstyr: combination max 7000 kg | checked | BEK 875/2024 § 18 ; fstyr page above |
| Licence C1E (trailer over 3500 kg behind a car) | Category B vehicle with a trailer over 3500 kg, combination up to 12000 kg (§ 18, nr. 2) | checked | BEK 875/2024 |
| Speed, car (up to 3500 kg) + trailer or caravan | 80 km/h (færdselsloven § 43, stk. 3) | checked | https://www.retsinformation.dk/eli/lta/2026/118 |
| Speed, Tempo 100 | 100 km/h on motorways only, 80 km/h elsewhere (§ 43, stk. 4). Car needs ABS and permitted total weight 3500 kg or less | checked | LBK 118/2026 ; https://www.fstyr.dk/privat/krav-til-koeretoejer/tempo-100 |
| Tempo 100 trailer conditions | Caravan, O1/O2 or towed equipment with a rigid drawbar; registered combined permitted axle load max 3500 kg; suitable for at least 100 km/h; tyres under 6 years with speed index at least L (120 km/h). Approved at an inspection (synsvirksomhed) or by the dealer for a new EU-approved trailer; recorded in the register (DMR); certificate carried and sticker shown at the rear. The certificate sets a minimum kerb weight for the towing car, depending on brakes, shock absorbers and an ISO 11555-1 stabiliser. Semi-trailers cannot be approved. Basis: BEK 458/2016; a new Tempo 100 order takes effect 01.01.2027 (number not given) | checked | https://cdn.fstyr.dk/faerdselsstyrelsen/Media/638304444439255597/Meddelelse%20nr%201996%20-%20Tempo%20100-p%C3%A5h%C3%A6ngsk%C3%B8ret%C3%B8jer%20til%20bil%20-%20Om%20k%C3%B8ret%C3%B8jers%20indretning%20og%20udstyr%20mv..pdf ; fstyr Tempo 100 page |
| Coupling (nose) load, legal limit | No statutory numeric limit found for car trailers. Tempo 100 notice: nose load "as high as practically possible" within the limits of car, towball and trailer makers; if no figure can be documented, the technically permitted nose load can be set administratively at 50 kg. Inspection guide: O3/O4 rigid-drawbar trailers must give 50-100 % of permitted coupling load when evenly loaded | checked (no general rule found) | Meddelelse 1996 (above); VOSAK, 1 Sept 2026: https://cdn.fstyr.dk/faerdselsstyrelsen/Media/639228236822922120/vosak_september-1.pdf |
| People in a caravan while driving | Forbidden (færdselsloven § 83 a) | checked | LBK 118/2026 |
| Approval of a home-built new trailer | National individual approval (NIV): apply to Færdselsstyrelsen through its digital self-service (the owner may apply), then approval at an inspection (synsvirksomhed). VOSAK says the NIV rules apply after 01.07.26 | checked | https://www.fstyr.dk/Media/638926588421348246/Vejledning%20til%20NIV-bekendtg%c3%b8relsen.pdf ; VOSAK section 14.02.2 |
| Documents at registration inspection, caravan | CoC, or a data declaration if unbraked or overrun-braked and up to 3500 kg; an approval declaration if other brakes and/or over 3500 kg. Caravans need a manufacturer's plate with the EU-required data (need not be original) | checked | VOSAK annex 2.01.141 and section 14 |
| House trailer vs caravan classification | A caravan ("campingvogn") is towed equipment with facilities for staying and sleeping; one built only for staying (site hut) is not a caravan. A dwelling trailer over 3500 kg on a trailer or semi-trailer chassis counts as a trailer ("påhængsvogn"), not a caravan | checked | VOSAK, vehicle type 100 and 141 |
| Minimum payload at registration | Trailer: permitted total weight at least 1.5 x unladen weight. Caravan: permitted total weight at least kerb weight + 10 kg x berths + 10 kg x length in m | checked | VOSAK p. 110-111 |
| Oversize permit (særtransport) | Only for lorries, lorry combinations, mobile cranes, large towed equipment and block vehicles; it does not cover car + trailer. Vejdirektoratet can permit loads over 3.30 m wide or over 4.10 m high (BEK 635/2023 § 15) | checked | https://www.retsinformation.dk/eli/lta/2023/635 |
| Load securing | Load must not endanger people or property and must not drag or fall onto the road; must not block the driver's view, lights or number plate (færdselsloven § 82). The minister may issue detailed rules (§ 82, stk. 4) | checked | LBK 118/2026 |
| Building permit for a transportable structure placed over 6 weeks | Needs a municipal building permit (BR18 § 6d). Huts and sheds that need no permit must not be used for sleeping (§ 6b) | checked | https://www.bygningsreglementet.dk/Administrative-bestemmelser/Krav?Layout=ShowAll |
| Landzone | New buildings or change of use need a landzone permit (planloven § 35, stk. 1). Municipalities have granted time-limited permits for dwelling trailers (e.g. Sønderborg, 27 m2) | search summary | Planklagenævnet / municipal decisions via jura.ku.dk and sonderborgkommune.dk (not fetched) |

### Notes

- **Height is 4.00 m**, not 4.10 m, for any car + trailer. A 4 m tall tiny house is at the limit with no margin, and the driver's clearance duty still applies.
- **Width cap is the smaller of 2.55 m and the car's width plus 0.70 m** (0.35 m each side). A 2.5 m house needs a car about 1.80 m wide or more. The checker should take the car's width as an input.
- **A 2.5-5 t tiny house on a car is a hard case.** Over 3500 kg it is O3: two-line air brakes (no overrun brake), C1E licence, outside the § 22 car limit and outside Tempo 100. Under 3500 kg it can be O2 with an overrun brake and BE; even then the trailer's actual mass may not exceed the car's permitted total weight nor the trailer weight in the car's registration.
- **Classification matters:** a dwelling trailer over 3500 kg is registered as a påhængsvogn, not a campingvogn; a unit without sleeping facilities is not a caravan either.
- The fstyr B+ page says the 4250 kg limit uses actual weights ("konkrete vægt"); the order (BEK 875/2024 § 13) says permitted total weight ("tilladt totalvægt"). Use the order's wording. Whether BEK 875/2024 is still the current licence order was not confirmed.
- The særtransport order 635/2023 was amended on 02.12.2026; the amendment was not read.
- No Danish-specific detailed load-securing rule for private car trailers was found (only the general duty in færdselsloven § 82), and no official text specifically on "tiny house on wheels".
- The Danish figures were collected by a research sub-agent reading the official texts; retsinformation.dk only renders with JavaScript, so they were not independently re-read during assembly.

## Common EU background (applies to Sweden, Finland and Denmark as EU members, and to Norway through the EEA)

| Rule | Value | Status | Source |
|---|---|---|---|
| Car's rated coupling-point mass | Not less than 4 % of the car's max towable mass and not less than 25 kg (Reg. (EU) 1230/2012 Annex I). A design rule for the car, not a loading law | search summary | https://legislation.gov.uk/eur/2012/1230/annex/I/part/A/data.pdf |
| Car's permissible unbraked towable mass | Lowest of: technical value, half the car's mass in running order; never over 750 kg (Reg. (EU) 1230/2012 Annex I) | search summary | https://legislation.gov.uk/eur/2012/1230/annex/I/part/A/data.pdf |

EUR-Lex could not be fetched from this session, so the EU rows come from legislation.gov.uk copies via search; re-check against the EUR-Lex consolidated text before coding them.
