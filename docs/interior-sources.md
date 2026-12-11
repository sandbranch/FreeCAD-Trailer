# Sources: loft stairs, ladders, guards and wood stove clearances

Used by `interior.py` (storage stairs, ladder), the loft guard in
`houseparts.py` and `tinyhouse.py`, and the wood stove clearance zone in
`catalogue.py`. Facts only, paraphrased, with the section numbers. Read
2026-12-11.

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
| Ceiling height | habitable space and hallways at least 6'8" (2032 mm); bathrooms, toilet rooms, kitchens 6'4" (1930 mm); lofts may be lower | NJ AQ103.1 | not checked yet |
| Loft | a floor more than 30 in above the main floor, open to it on one or more sides, ceiling under 6'8" | NJ AQ102.1 | the loft part |
| Loft area | at least 35 sq ft (3.25 m2); WA also less than 70 sq ft | NJ AQ104.1.1, CA BB104.1.1, WA R327.2.1 | not checked yet |
| Loft dimension | at least 5 ft (1524 mm) in every horizontal direction | NJ AQ104.1.2, CA BB104.1.2, WA R327.2.2 | not checked yet |
| Low parts | ceiling under 3 ft does not count to the area (under 16 in when the gable is at least 6:12) | NJ AQ104.1.3, CA BB104.1.3, WA R327.2.3 | not checked yet |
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
| Alternating tread, ship's ladder | at least 20 in clear at and below the handrails; follow R311.7.11 / R311.7.12 | NJ AQ104.2.3-4, CA BB104.2.3-4, WA R327.3.3-4 | not modelled |
| Loft guard | at least 36 in (914 mm) or half the clear height to the ceiling, whichever is less | NJ AQ104.2.5, CA BB104.2.5, WA R327.4 | the house sets the guard to this by default; warns when lower |
| Loft escape | a roof access window in each sleeping loft counts as the escape opening when its bottom is at most 44 in above the loft floor and it meets R310.2.1's area | NJ AQ105.1, WA R327.5 | the 44 in sill check already in the house (Morrison p. 110 says the same) |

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
