# Sources: lofts, stairs, ladders, guards, decks, goosenecks and wood stove clearances

Used by `interior.py` (storage stairs, ladder, ship's ladder),
`exterior.py` (porch, roof deck), the loft guard, ceiling height and loft
area checks in `houseparts.py` and `tinyhouse.py`, the gooseneck checks
in `rules.py`, and the wood stove clearance zone in `catalogue.py`. Facts
only, paraphrased, with the section numbers. Read 2026-12-11.

## US tiny house appendix to the IRC

The ICC's own reader (codes.iccsafe.org) refuses automated reading, so the
text was read in three public copies of the appendix. They give the same
numbers except where noted:

- **NJ**: 2018 IRC Appendix Q as adopted in New Jersey (sections AQ...),
  https://up.codes/viewer/new_jersey/irc-2018/chapter/Q/tiny-houses
- **CA**: California Residential Code 2025, Appendix BB "Tiny Houses",
  section BB104 "Lofts",
  https://gocodebook.com/library/us/ca/ca-residential-code/appendix-bb-tiny-houses/section-bb104-lofts
- **WA**: Washington State amendment WAC 51-51-0327 (R327 "Sleeping
  lofts"), 2020 archive copy,
  https://lawfilesext.leg.wa.gov/Law/WACArchive/2020/htm/WAC%20%2051%20%20TITLE/WAC%20%2051%20-%2051%20%20CHAPTER/WAC%20%2051%20-%2051%20-0327.htm

The appendix applies only where a state or city adopts it. Outside the US
it is a reference, not a rule; the checks say so ("code (US, where
adopted)") and warn rather than fail.

| What | Rule | Sections | Model |
|---|---|---|---|
| Ceiling height | habitable space and hallways at least 6'8" (2032 mm); bathrooms, toilet rooms, kitchens 6'4" (1930 mm); lofts may be lower | NJ AQ103.1 | check over the main floor (lowest point, share of the floor with 6'8"), under the loft (6'4" kitchen or bath only), and over a gooseneck's raised floor |
| Loft | a floor more than 30 in above the main floor, open to it on one or more sides, ceiling under 6'8" | NJ AQ102.1 | the loft part; a gooseneck's raised floor that meets this is checked as a loft |
| Loft area | at least 35 sq ft (3.25 m2); WA also less than 70 sq ft | NJ AQ104.1.1, CA BB104.1.1, WA R327.2.1 | check (counted area); WA's upper limit as a note |
| Loft dimension | at least 5 ft (1524 mm) in every horizontal direction | NJ AQ104.1.2, CA BB104.1.2, WA R327.2.2 | check (counted width and the loft's length) |
| Low parts | ceiling under 3 ft does not count to the area (under 16 in when the gable is at least 6:12) | NJ AQ104.1.3, CA BB104.1.3, WA R327.2.3 | the area counts only where the ceiling is high enough, section by section along the roof (dormers count) |
| Stair width | at least 17 in (432 mm) at and above the handrail, 20 in (508 mm) below it | NJ AQ104.2.1.1, CA BB104.2.1.1, WA R327.3.1.2 | check, warn under 20 in |
| Stair headroom | at least 6'2" (1880 mm) above a line through the nosings (WA and CA: also the landing platform's) | NJ AQ104.2.1.2, CA BB104.2.1.2, WA R327.3.1.1 | keep-out zone over the nosing line, tested against every solid |
| Risers | 7 in (178 mm) to 12 in (305 mm) | NJ AQ104.2.1.3, CA BB104.2.1.3, WA R327.3.1.3 | check |
| Treads | depth at least 20 in minus 4/3 of the riser; equivalently riser at most 15 in minus 3/4 of the tread (NJ, CA) | same | check |
| Landing platform | where the loft ceiling is under 6'2" at the stair: top step as a platform 18 to 22 in deep (NJ), at least 20 in wide and deep (CA), 16 to 18 in below the loft floor | NJ AQ104.2.1.4, CA BB104.2.1.5, WA R327.3.1.5 (garbled in the copy) | stair option, checked |
| Intermediate landings | at least 24 in deep (CA 610 mm; WA prints 508 mm, a conversion error) | CA BB104.2.1.4, WA R327.3.1.4 | not modelled |
| Handrails, stair guards | refer to R311.7.8 and R312.1 (CA R318.7.8, R321.1) | | info finding: a handrail is needed |
| Ladder width | rungs at least 12 in (305 mm) wide | NJ AQ104.2.2.1, CA BB104.2.2.1, WA R327.3.2.1 | check |
| Rung spacing | 10 to 14 in (254 to 356 mm), even within 3/8 in | same | check (rungs divide the height evenly) |
| Rung load | 300 lb (CA, WA); NJ prints 200 lb | same | not checked |
| Ladder angle | 70 to 80 degrees from the floor | NJ AQ104.2.2.2, CA BB104.2.2.2, WA R327.3.2.2 | check |
| Alternating tread, ship's ladder | at least 20 in clear at and below the handrails; follow R311.7.11 / R311.7.12 | NJ AQ104.2.3-4, CA BB104.2.3-4, WA R327.3.3-4 | ship's ladder part: width check; alternating tread devices not modelled |
| Loft guard | at least 36 in (914 mm) or half the clear height to the ceiling, whichever is less | NJ AQ104.2.5, CA BB104.2.5, WA R327.4 | the house sets the guard to this by default; warns when lower |
| Loft escape | a roof access window in each sleeping loft counts as the escape opening when its bottom is at most 44 in above the loft floor and it meets R310.2.1's area | NJ AQ105.1, WA R327.5 | the 44 in sill check already in the house (Morrison p. 110 says the same) |

## Ship's ladders, guards and live loads (the IRC body)

The appendix points to the code's own sections. Read in two public
copies: the 2018 IRC as adopted in New Jersey (up.codes, chapter 3, read
through a summary of the page, not word for word) and the California
Residential Code 2025 (gocodebook.com, read verbatim). California numbers
its sections differently (stairs R318, handrails R320, guards R321).

- NJ: https://up.codes/viewer/new_jersey/irc-2018/chapter/3/building-planning
- CA stairs: https://gocodebook.com/library/us/ca/ca-residential-code/chapter-3-building-planning/section-r318-means-of-egress
- CA guards: https://gocodebook.com/library/us/ca/ca-residential-code/chapter-3-building-planning/section-r321-guards-and-window-fall-protection
- CA loads: https://gocodebook.com/library/us/ca/ca-residential-code/chapter-3-building-planning/section-r301-design-criteria (summary)

| What | Rule | Sections | Model |
|---|---|---|---|
| Ship's ladder treads | tread depth (nosing to nosing) at least 5 in; depth plus nosing projection at least 8 1/2 in; riser at most 9 1/2 in | IRC R311.7.12.1, CA R318.7.13.1 | checks; the angle is not limited (5 in treads at 9 1/2 in risers need 62 degrees or less) |
| Ship's ladder width, handrails | at least 20 in clear at and below the handrails; handrails both sides (to R311.7.8 / CA R320, heights not read) | IRC R311.7.12, CA R318.7.13 | width check; handrails modelled at 34 in, height not checked |
| Ship's ladder use | not a means of egress, except to lofts and similar areas of 200 sq ft or less without the only way to a kitchen or bathroom | CA R318.7.13 | info finding |
| Alternating tread device | same treads and width; tread width at least 7 in; 50 to 70 degrees; first tread at the platform's level | IRC R311.7.11, CA R318.7.12 | not modelled |
| Guard needed | open walking surfaces more than 30 in above the floor or grade below, within 36 in of the edge | IRC R312.1.1, CA R321.1.1 | porch: warns above 30 in; roof deck: always guarded; gooseneck raised floor: guard above 30 in |
| Guard height | at least 36 in (IRC 2018); California 42 in; stairs 34 in above the nosings | IRC R312.1.2, CA R321.1.2 | roof deck check (36 in, with California's 42 in stated) |
| Guard openings | no 4 in sphere passes (stairs' triangles 6 in, stair guards 4 3/8 in) | IRC R312.1.3, CA R321.1.3 | roof deck baluster gap check |
| Live loads | guards and handrails 200 lb at any point; decks 40 psf in the NJ summary, 60 psf in the CA summary (with balconies) | IRC Table R301.5, CA R301.5 | info finding only (the roof under a deck is not checked); the two summaries disagree: read the tables before relying on either |

## Gooseneck trailers

No truck maker's towing guide, RV industry or state page with a pin
weight share was reached (searched 2026-12-11). What was read:

| What | Fact | Source | Model |
|---|---|---|---|
| Pin weight | 15 to 25 % of the trailer's GVWR for fifth wheels and goosenecks; the expert's working figure is 22 % | etrailer.com expert answer, https://www.etrailer.com/question-851939.html | pin share check (warn outside 15 to 25 %); the profile's ball-coupling nose guidance is set aside |
| Bed rail clearance | about 6 in between the bed rails and the trailer's nose (a fifth wheel answer) | etrailer.com expert answer, https://www.etrailer.com/question-765928.html | neck underside against the truck's bed rail height |
| Turning | the front must clear the bed walls and cab on a turn; 8 ft of extra house length over the bed of a 10 ft truck bed for a 20 ft trailer | Tiny Home Builders, https://www.tinyhomebuilders.com/tiny-house-trailers/gooseneck-trailer | swing radius of the front corners from the pin against the truck's cab distance (geometry) |
| Neck geometry | no maker gave neck length or step height | | estimates: 300 mm ahead of the pin, 1100 mm step |

Morrison's guidance (see [morrison-sources.md](morrison-sources.md)) adds
the defaults: 9 in risers and 10 in treads (p. 107), stairs much narrower
than 24 in are hard to use (p. 251), ladder rails run past the loft floor
(p. 108).

## Wood stove clearances (NFPA 211)

Read in: Maine Office of State Fire Marshal and Maine Office of Energy
Resources, *Recommended Standards for the Installation of Wood Burning
Stoves*, citing NFPA 211 (1996 edition),
https://www1.maine.gov/DACF/mfs/projects/woodheatmaine/downloads/woodstove_installation.pdf
(read as PDF text). NFPA 211 itself is not free to read; later editions
were not checked.

| What | Rule | Where | Model |
|---|---|---|---|
| Listed stoves | install by the maker's instructions (label clearances) | p. 2, Table 1 | Equipment property Clearance: the label's figure |
| Unlisted radiant stove | 36 in to ceiling, front, sides and rear | Table 1 | default zone when Clearance is 0 |
| Unlisted circulating stove | ceiling 36 in, front 24 in, sides and rear 12 in | Table 1 | not offered separately (use Clearance) |
| Stovepipe | 18 in | Table 1 | not modelled (no flue part yet) |
| Shielding | 24 gauge sheet metal on a ventilated air space (and other systems) cuts the clearance by up to 66 % as a wall protector, 50 % as a ceiling protector; 36 in becomes 12 in | Table 2 (c, e to h) | Shielded: zone cut by 66 % on all sides (the ceiling's 50 % is not split out: a known simplification) |
| Floor | unlisted stoves need floor protection reaching at least 18 in (457 mm) past the stove on all sides | p. 6 | info finding; no hearth part yet |

Tiny stoves often say they are not listed for residential use (see the
catalogue's note on the 3 kW stove). Then the 36 in rule is the one to use.
