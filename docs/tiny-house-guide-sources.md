# Sources: Tiny House Design and Construction Guide (Louche)

Used by the tiny house envelope check (the 8.5 x 13.5 ft US envelope), the
axle rating defaults for stud-framed houses, the subfloor-on-deck build-up
and the house-to-trailer load securing of step 3 (stud-framed tiny house,
A10), and the default material thicknesses of its walls, roof and floor.
Facts and dimensions only, paraphrased, with printed page numbers.

Dan Louche, *Tiny House Design & Construction Guide: your guide to building
a mortgage free, environmentally sustainable home*, Tiny Home Builders
(tinyhomebuilders.com), 2014. Private copy (not committed), 145 PDF pages, one
printed page per PDF page: **PDF page N is printed page N - 1** (checked on
every page that carries a footer number, PDF 8 = p. 7 through PDF 144 =
p. 143). Read on 2026-12-11 from the PDF's text layer, page by page.

The book is one builder's method: almost every number is how Tiny Home
Builders builds its own houses (Kind "example"), not a code requirement.
It gives no masses at all: no trailer, house or component weights, no
weight per foot and no balance or tongue load advice. Those come from
Morrison ([morrison-sources.md](morrison-sources.md)) and the systems book
([systems-sources.md](systems-sources.md)). It also gives no trailer length
table; the only house length named is the builder's 20 ft homes (p. 116).

| What | Book | Page | Kind | Model |
|---|---|---|---|---|
| Envelope | tiny houses on wheels are generally at most 8.5 ft wide and 13.5 ft tall | p. 11 | guidance | default US envelope in the profile when no state file is chosen (the state files in `trailer-rules/` win) |
| House length | the builder's homes are 20 ft long | p. 116 | example | preset length for the stud-framed house |
| Trailer type | utility or equipment trailer; buy new, the trailer is the foundation | pp. 41, 38 | guidance | not modelled |
| No dovetail | the deck must be flat; a dovetail (beavertail) slope needs wooden packing to level it | pp. 41-42 | guidance | chassis deck is flat; warning if a dovetail is chosen under a house |
| No sidewalls, ramps, front guard | remove top rail and uprights (the subfloor overhangs the deck width), ramps and their pin; a front guard can be built around | pp. 42-43 | guidance | chassis options off for house bodies |
| Axles | heavy duty axles, 5000 to 5200 lb each, recommended on longer trailers; lighter may do on short ones | p. 42 | guidance | default axle rating 5200 lb (2360 kg) per axle for A10 presets; axle load check |
| Side flange | angle iron welded along the sides, flush with the deck, to fix the subfloor and cut its overhang; or bolted brackets only where joists overhang (lighter, cheaper) | pp. 43, 74 | guidance | load securing: flange or bracket option, bracket count from joists |
| Levelling | four corner stands (6 ton SUV jack stands) on firm pads; level on the steel frame, not the deck boards | p. 44 | guidance | not modelled (camp state support points later) |
| Deck boards | every other deck board may be removed before the subfloor goes on, to save weight | p. 47 | guidance | deck board option "half removed" in the mass model |
| Underside | aluminium flashing over the whole deck under the subfloor, laps at least 4 in | p. 47 | guidance | layer in the floor build-up (mass) |
| Subfloor framing | 2x4 joists are enough because the steel frame carries the floor (2x6 or more in a house); built in three parts: ahead of, between and behind the wheel wells | pp. 47-48 | rule (author's) | floor joist size 2x4 default; floor sections split at the wheel wells |
| Joists vs frame | joists must not sit over the steel cross members, so lag screws can be driven up through the deck | p. 48 | rule | check: joist positions clear of chassis cross members |
| Deck to subfloor | 3/8 x 3-1/2 in galvanised hex lag screws with washers from below, about 2 per joist, staggered; about 30 to 50 in all depending on length | pp. 51-52, 74 | example | load securing: lag screw count and pattern |
| Floor insulation | 2 in plus two 3/4 in foam boards, 3-1/2 in in all, gaps foamed | p. 52 | example | floor build-up layer (XPS, mass) |
| Subfloor sheathing | 23/32 in (sold as 3/4) tongue and groove plywood, grain across the joists, glue and 2 in screws | pp. 33, 55 | example | floor sheathing thickness 18.3 mm default |
| Plywood vs OSB | plywood: stiffer, more durable and lighter than OSB, and recovers after wetting | p. 33 | guidance | default sheathing material plywood |
| Wall and roof sheathing | 15/32 in (sold as 1/2) plywood, walls sheathed vertically, glue and 2 in screws, about 6 in at edges and 12 in in the field | pp. 33, 63-64, 79-80 | example | wall and roof sheathing thickness 11.9 mm default |
| Sheathing laps the floor | the wall sheathing runs down over the subfloor edge, the main wall to floor tie | pp. 63, 74 | description | wall sheathing extends to the subfloor bottom |
| Studs | 16 or 24 in centres; 24 in is usually enough in a tiny house | p. 12 | guidance | stud spacing default 24 in (610 mm) |
| Lumber | most framing 2x4 (1-1/2 x 3-1/2 in); 2x4 rafters suffice for the short spans, larger only for heavy snow | p. 32 | guidance | rafter size 2x4 default; snow load warning |
| Top plate | single top plate when rafters land over studs | p. 12 | guidance | single top plate, rafters aligned to studs |
| All walls bearing | generally all four walls are load bearing; openings that cut a stud need a header | p. 12 | guidance | header on any opening that cuts a stud |
| Header | two 2x members with 1/2 in plywood between, plywood edge up | p. 61 | rule (author's) | header build-up |
| Wall to floor | kick plate screwed down every 12 in with 3-1/2 in screws | pp. 58, 74 | example | load securing (wall to floor) |
| Loft ceiling | a 2x4 loft floor left only 3-1/2 in for lights and fans; use 2x6 | p. 18 | example | loft joist default 2x6 |
| Loft decking | cheap plywood, or 1x6 pine tongue and groove | p. 33 | example | loft deck material option |
| Ridge | rafters nailed to a ridge beam (often two pieces joined by a scab) | p. 70 | description | ridge beam member |
| Roof decking | H clips between rafters at sheet seams when rafters are 24 in apart; seams staggered | p. 79 | rule (author's) | not modelled |
| Underlayment | 30 lb felt under the metal roof, laps about 6 in | pp. 33, 80 | example | roof build-up layer (mass) |
| Strapping | metal straps so the fasteners work in shear, not withdrawal; 1-1/4 in wafer head screws | p. 73 | guidance | load securing check lists each joint |
| Deck boards are weak | the factory screws holding deck boards to the steel are not made for uplift; tie the house to the steel frame directly too | p. 73 | rule | check: warn if the house is fixed only to deck boards |
| Hurricane ties | hurricane straps at every rafter to top plate; a 12 in strap over the ridge between rafter pairs (or collar ties) | p. 77 | guidance | rafter tie count in the bill of materials |
| Upper walls | strap across the joint to dormer walls; offset sheathing seams from it | p. 77 | guidance | not modelled |
| Roof covering | metal roof, best for the high winds on the road | p. 96 | guidance | default roof covering metal |
| Metal panels | screws at about 18 in up the panel, 1 in panel overhang, butyl tape at laps on any pitch | p. 100 | example | not modelled |
| Siding | cedar lap siding (light); fibre cement lap siding too heavy and brittle for a tiny house | pp. 33, 90-91 | guidance | default cladding material cedar; warning for fibre cement |
| Interior lining | no drywall (heavy, cracks at joints); sheet or tongue and groove slat paneling | pp. 33, 129 | guidance | default lining material wood paneling; warning for gypsum |
| Wall insulation | closed cell spray foam about R-6.25 per in (vapour barrier at 2 in); XPS about R-5 per in; fibreglass about R-3.4, not recommended | pp. 125-127 | guidance | insulation material table (R per in; densities from elsewhere) |
| Flooring | hardwood (flexes with the trailer on the road), vinyl tiles in the bathroom | pp. 35, 134 | example | floor finish layer |
| Shower | one piece 36 in shower, set in before the walls go up | p. 37 | example | bathroom fixture preset |
| Water heater | tankless | p. 38 | guidance | systems preset |
| Plumbing | 1/2 in CPVC supply; 2 in PVC drains, 3 in after drains merge; shower trap under the house | pp. 107, 113 | example | not modelled |
| Electrical | 14 gauge throughout, 15 A breakers: left side, right side and a dedicated air conditioner circuit in the 20 ft homes; shore power by extension cord | p. 116 | example | not modelled |
| Windows | up to 20 percent of the material cost; aluminium clad wood | p. 34 | description | not modelled |
| Front door | standard width, so furniture and appliances can get in | p. 34 | guidance | door width warning below standard |
| Material cost | USD 12,000 to 16,000 in materials for a house | p. 31 | example | not modelled |
