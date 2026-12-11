# Trailer rules for trailer-borne dwellings: overview

Research done 2026-12-11 for a FreeCAD workbench that designs teardrop
campers, home-built caravans and tiny houses on wheels (THOWs), and checks
a design against a jurisdiction's rules. Each regional file holds the full
tables with a status per fact (checked, search summary, not found) and the
source URL. This page only collects what drives the workbench's checks.
Figures here are copied from those files; check the regional file before
coding any number.

| File | Jurisdictions |
|---|---|
| [nordic.md](nordic.md) | Sweden, Norway, Finland, Denmark |
| [eu-germany-netherlands-france.md](eu-germany-netherlands-france.md) | EU framework, Germany, Netherlands, France |
| [uk-ireland.md](uk-ireland.md) | Great Britain (Northern Ireland notes), Ireland |
| [australia-new-zealand.md](australia-new-zealand.md) | Australia (national plus NSW, WA, SA), New Zealand |
| [canada-us.md](canada-us.md) | US federal, California, Texas, New York and others; Canada: Ontario, BC, Quebec, Alberta |

## Size envelope without a permit

| Jurisdiction | Width | Height | Trailer length | Combination |
|---|---|---|---|---|
| Sweden | 2.60 m | no general limit | no separate limit | 24.0 m |
| Norway | 2.55 m | no general limit (light trailers) | 12.00 m | 12.40 to 19.50 m by road class |
| Finland | 2.60 m | 4.40 m (route check above 4.20 m) | 12.50 m without drawbar | 18.75 m |
| Denmark | 2.55 m, and at most 0.35 m wider than the car each side | 4.00 m | 12.00 m | 18.75 m |
| Germany | 2.55 m | 4.00 m | 12 m | 18 m |
| Netherlands | 2.55 m | 4.00 m | 12 m | 18 m |
| France | 2.55 m | no general limit in the Code de la route | 12 m | 18 m |
| Great Britain | 2.55 m | no legal limit | 7 m behind a vehicle up to 3,500 kg (A-frame excluded); over 7 m needs 2 axles | |
| Ireland | 2.50 m for a car-towed caravan | no general limit | 12 m incl. drawbar | 18.75 m |
| Australia | 2.5 m | 4.3 m | 8.5 m coupling to axle centre; rear overhang max 3.7 m | 19 m |
| New Zealand | 2.55 m | 4.3 m (search summary) | 12.5 m | 22 m |
| US | 102 in (2.59 m) on the National Network; Texas 8 ft for passenger vehicles | state: 13 ft 6 in (NY, PA, FL, KY), 14 ft (CA, TX, OR, WA), 14 ft 6 in (CO) | | 65 ft (CA, TX) |
| Canada | 2.6 m | 4.15 m (ON, BC); Alberta 4.0 m for non-commercial trailers | | 23 m (ON), 20 m (BC, AB) |

## Mass, licence and brakes: where the steps are

- **3,500 kg is the line almost everywhere outside North America.** No EU
  car is type-approved to tow more than 3,500 kg braked. Above it: Denmark
  requires two-line air brakes, Finland bars overrun brakes, Sweden drops
  to 40 or 30 km/h, UK and Ireland require annual testing, New Zealand a
  Certificate of Fitness, and licences step up to C1E. Australia's step is
  4.5 t ATM (heavy vehicle under HVNL; VSB1 stops). North America's licence
  step is 4,600 kg in Ontario and BC.
- **Licences (EU scheme):** B: trailer up to 750 kg, or combination up to
  3,500 kg. B96 / code 96: combination up to 4,250 kg. BE: trailer up to
  3,500 kg. GB since 2021: a B licence includes BE.
- **Brakes required from:** 750 kg (EU, UK, Australia one axle); Australia
  all wheels plus breakaway over 2 t GTM, overrun only up to 2 t; New
  Zealand over 2,000 kg; Ontario 1,360 kg; BC 1,400 kg (surge brakes up to
  2,800 kg); Alberta 910 kg; US states 1,000 to 4,500 lb.
- **Unbraked trailers:** at most half the car's mass (EU type approval, UK,
  France); Germany allows unbraked only with a single axle.

## Nose (tongue) load

Only two legal numbers found:

- **Germany (§ 44 StVZO):** at least 4 % of the trailer's actual mass,
  though no more than 25 kg is ever required; over 3.5 t: 4 %, capped at
  500 kg, at most 15 % or 2 t.
- **Finland:** centre-axle trailer must press down, at most 10 % of axle
  mass or 1,000 kg.

Everywhere else it is the car's and hitch's rated limit plus guidance:
UK clubs 5 to 7 % (search summary) and 50 to 100 kg typical; Australia
5 to 10 % (NSW) and 8 to 10 % (WA); US and Canada 10 to 15 %. The
teardrop book's 60/40 axle rule implies a US-style high nose load, so the
workbench must make the target a per-jurisdiction setting, not a constant.

## Speed

80 km/h in the Nordics, Germany and Ireland; 90 km/h in New Zealand and
on Dutch motorways; UK 50/60 mph; California 55 mph; France keeps car
limits up to 3.5 t. 100 km/h schemes (Germany, Norway, Denmark) depend on
the trailer to car mass ratio and are effectively out of reach for a
heavy THOW (Germany: a 3.5 t caravan needs a car of about 4.4 t empty mass).

## Load securing

Sweden and the Netherlands: 0.8 g forward, 0.5 g sideways and backward
(Netherlands 0.6 if it can tip). Norway light trailers: 1.0 g forward.
Finland: 10 m/s² forward. Open everywhere: whether a house on a trailer is
"load" or the trailer's body.

## Home-built approval

Sweden registreringsbesiktning; Germany Einzelgenehmigung § 21 StVZO with a
TÜV/DEKRA report; Netherlands RDW individual approval (own plate over 750
kg); France DREAL one-off approval (own registration over 500 kg); GB IVA
per DVSA guidance, statutory duty unclear; Australia VSB1 plus RAV entry
approval since 2023; US by state (e.g. California special construction).
North America also has dwelling standards: a THOW 8 ft or wider is by
definition a HUD manufactured home unless certified as an RV (NFPA 1192 /
ANSI A119.5); Alberta requires CSA Z240 for any RV built; ICC/THIA 1215
for tiny houses on wheels is still in committee.

## Parked: building law in one line each

Sweden: Boverket treats a long-placed caravan as a building (bygglov may be
needed); komplementbostadshus since 2025-12-01. Norway: application after
2 months. Denmark: permit after 6 weeks. Germany: building permit when
used as a dwelling (Bavaria checked). France: déclaration préalable over
3 months a year outside campsites. UK: caravan definition up to 20 m x
6.8 m. New Zealand: Dall v MBIE [2020] NZDC 2612, a THOW on its wheels is
a vehicle, not a building.

## What this means for the workbench

1. A jurisdiction profile (data file per region) holding: width, height,
   length limits, the mass steps (licence, brakes, testing), nose-load rule
   or guidance band, speed, securing accelerations. Each value carries its
   source URL and status from these files.
2. Checks run on the computed model: envelope (including Denmark's and
   Finland's width relative to the tow vehicle, so the tow vehicle is an
   input), total mass against each step, axle position from the centre of
   gravity against the nose-load rule, side-to-side balance, securing loads
   on the tie-downs.
3. The useful default design target in Europe is 3,500 kg or less, 2.55 m
   wide; in Ireland 2.50 m; in GB under 7 m box length or two axles.

## Still open (details in each file)

- Ireland: braking, breakaway and home-built approval (rsa.ie refused fetches).
- New Zealand: nearly all transport numbers are search summaries; confirm in
  the NZTA rule PDFs with a real browser.
- France: read from a mirror of Légifrance; re-check key articles.
- Quebec values all unverified; Denmark's checks are a sub-agent's.
- EU 96/53 revision still in negotiation; Norway, Denmark and Sweden have
  changes on 2027-01-01: re-check in January 2027.
