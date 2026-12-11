# Sources: tiny houses on wheels (Morrison, Idiot's Guides)

Used by the trailer core (envelope check, nose load band, axle load check,
side-to-side balance, mass per length guidance), the stud-framed tiny house
generator (A10: stud size and spacing, loft and stair defaults, anchoring
notes) and the headroom stack-up check. Facts and dimensions only,
paraphrased, with printed page numbers. US units as in the book; the rules
are US practice in 2017, not law outside the US. Where the book states a
road limit, the jurisdiction profiles in [trailer-rules/](trailer-rules/README.md)
win; this file only says what the book recommends.

Gabriella and Andrew Morrison, *Idiot's Guides: Tiny House Designing,
Building, & Living*, Alpha Books (DK, Penguin Random House), first American
edition 2017, ISBN 9781465462701. Private copy (not committed), 321 PDF pages, one
printed page per PDF page: **PDF page = printed page + 18** (checked on the
running heads of printed pp. 72, 107, 109 and 162). Every row was read on its
page on 2026-12-11 (text layer of the PDF); pp. 107 and 109 were also looked
at as images to confirm two misprints in the book (noted below).

Not in the book, although expected: a deck height, a full 13'6" stack-up
(deck + floor + room under loft + loft + roof), a loft headroom figure, an
egress window size, a roof pitch and a trailer axle rating table. Only
pieces of the stack-up are given (drop axles, room under the loft, rafter
depth, finish floor thickness).

| What | Book | Page | Kind | Model |
|---|---|---|---|---|
| Height limit | US states allow 13'6" to 14'6"; design to 13'6" to travel through all states | p. 74 | guidance | US profile default height 13'6" (4.11 m); envelope height check |
| Width limit | 8'6" national limit; measured at the widest point, incl. lights, vent shrouds | p. 74 | rule (as stated) | envelope width check over all solids, not the box |
| Length | trailers up to about 60 ft allowed on highways; not a practical limit for a tiny house | pp. 74-75 | guidance | envelope length check (profile value) |
| Weight limits | posted per road or bridge, often per axle (example: 5,000 lb per axle) | p. 75 | description | axle load check against a user road limit (optional) |
| Per-axle example | 17,000 lb house, 10 % on the tongue: 1,700 lb on the tow vehicle, 15,300 lb over three trailer axles = 5,100 lb each | p. 75 | example | test case for the axle load calculation |
| Long trailers | 30 ft or longer: consider gooseneck, fifth wheel or pintle, ideally a 1-ton dual-wheel truck | p. 75 | guidance | warning: bumper pull over 30 ft |
| Wide-load permits | over 8'6" and under 12 ft: simple permit (often under 50 USD per state); 12 to 16 ft: permit, DOT number and escort car | p. 76 | description (US) | not modelled (profile note) |
| Towing speed | stay at or under 45 mph; triple the braking distance | p. 79 | guidance | not modelled |
| Trailer brakes | required on every tiny house on wheels, electric, adjustable to the load | pp. 79-80 | guidance | braked by default in the US tiny house preset |
| GVWR, GTWR | definitions; weigh at a public scale for total, tongue and per-axle loads | p. 80 | description | report wording; weighbridge comparison |
| CDL threshold | combined tow vehicle and house over 26,000 lb needs a commercial licence in many states | p. 80 | description (US) | licence step in US profiles (check against the state file) |
| Receiver classes | Class 1 and 2 tow up to 3,500 lb, too small for a house that easily weighs 10,000 lb and up | p. 137 | description | not modelled (tow vehicle side) |
| Class 3 | 8,000 lb GTWR, up to 12,000 lb with weight distribution; 2 x 2 in receiver | p. 137 | description | coupling rating presets (bumper pull) |
| Class 4 | 10,000 lb, up to 14,000 lb with weight distribution; 2 x 2 in receiver | p. 137 | description | coupling rating presets |
| Class 5 | up to 20,000 lb GTWR; 2 x 2 or 2.5 x 2.5 in receiver | p. 137 | description | coupling rating presets |
| Pintle | 10,000 to 60,000 lb, some rattle | pp. 137-138 | description | later coupling type |
| Tongue weight | never over 15 % of gross trailer weight; better near 10 % | p. 137 | rule (author's) | nose load band 10 to 15 % for the US tiny house preset; warn above 15 % |
| Trailer styles | car hauler (deck between wheels, low, narrow), deck over (deck above wheels, wide, high, mostly single storey), custom (low deck extended past the wells, wells intrude) | pp. 138-139 | description | chassis option: deck between / over / extended past wheels; deck height and width follow |
| Gooseneck, fifth wheel | fifth wheel hitches commonly 25,000 lb GTWR, gooseneck 30,000 lb; coupling near the truck's rear axle | p. 139 | description | later coupling types (step 6) |
| Over 28 ft | upgrade from bumper pull to gooseneck or fifth wheel; room over the neck has standing height | p. 140 | guidance | warning: bumper pull over 28 ft |
| Drop axles | lower the deck and gain about 4 to 5 in of ceiling height; poor for long trips and grade changes | p. 109 | guidance | axle type option: drop axle lowers deck height |
| Room under loft | author chose 4 in above a 6 ft person (6'4"); 6'2" visitors were comfortable | p. 109 | example | stack-up check default: room under loft 6'4" (1.93 m) |
| Rafters | hOMe uses 4 x 4 rafters on a shed roof with rigid foam above (Oregon snow zone); 2 x 10 rafters lose 6 in of headroom; tighten 24 in o.c. to 12 in o.c. rather than deepen | p. 109 | example | roof rafter default 4 x 4, spacing option 12 / 16 / 24 in; stack-up uses rafter depth |
| Rafter misprint | the book prints "4' x by 4'" rafters; p. 160 confirms 4 x 4 in | pp. 109, 160 | note | (as above) |
| Shed roof | maximises loft headroom over the whole uphill wall, against a gable | p. 109 | guidance | roof type option; stack-up picks the high side |
| Loft size | 7'6" x 10 ft loft fits a queen bed and two dressers | pp. 103, 110, 114 | example | loft preset 7'6" x 10 ft |
| Loft area | one or two lofts can add 50 % or more of usable floor | p. 107 | description | not modelled (report shows loft area) |
| Stairs | where Appendix V is not adopted aim for 9 in riser, 10 in tread (not code); top step replaced by a landing twice as deep and twice as tall as a step | p. 107 | guidance | stair generator default; landing option |
| IRC edition misprint | the book prints "Appendix V of the 2028 IRC" (clearly a misprint; edition not stated correctly) | p. 107 | note | not modelled |
| Stairs, storage | hOMe stairs from stacked plywood boxes, 25 sq ft of storage under them | pp. 107, 252 | example | not modelled |
| Stairs, width | tiny house stairs much narrower than 24 in are hard to use | p. 251 | guidance | stair width warning below 24 in |
| Ladders | not straight vertical; pick an angle; rail extended past the loft floor; light (attic ladder without its frame) | pp. 108, 252 | guidance | ladder angle parameter |
| Ships ladder | 65 to 75 degrees; riser 9 to 11 in, tread run 5 to 7 in; handrail; IRC allows it but not as the primary egress | pp. 252-253 | description | ladder preset ranges |
| Alternating tread | in the IRC but not as the primary egress | p. 253 | description | not modelled |
| Loft egress | windows large enough for escape and a firefighter with gear; folding fire ladder | p. 110 | guidance | not modelled (no size given) |
| Roof escape window | meets code egress with no more than 44 in from floor to sill (the book says "ground") | p. 110 | rule (as stated) | loft window check: sill height at most 44 in |
| Mass per length | wood framed 8'6" x 13'6" house: 400 to 600 lb per linear foot including the trailer | p. 163 | guidance | early mass estimate before a model exists: 595 to 893 kg/m; sanity band on the result |
| Weight estimate | from material weight tables, store product pages, trailer maker's figure; an engineer can estimate it | pp. 162-163 | guidance | the mass model replaces this |
| Oversize trailer | err towards a stronger trailer; axles and frame are hard to change once built on | p. 163 | guidance | axle rating margin warning |
| Weight distribution | balance over the axles and side to side; heavy kitchen on one side unbalances; too much ahead of or behind the axles is unsafe | p. 162 | guidance | side-to-side balance check; nose load check |
| Bathroom at the tongue | common and heavy; balance it (hOMe has it there) | p. 119 | guidance | nose load check |
| Kitchen and bath at one end | counterweight the other end (loft, furniture) | p. 121 | guidance | nose load check |
| Sway bars | recommended | p. 162 | guidance | not modelled |
| Interior width | most tiny houses on wheels about 8 ft inside; 8 x 5 ft bathroom fits a full tub | p. 119 | example | bathroom preset 8 x 5 ft |
| Narrow bath | 8 ft x 30 in bathroom beside the kitchen | p. 121 | example | not modelled |
| Bathroom finishes | tile and stone are heavy and crack with road movement; use light, flexible products | p. 119 | guidance | material density note |
| Black tank | RV black tanks 8 to 40 gal; 40 gal lasts two people about 10 days; water 8.35 lb/gal: 8 gal = 70 lb, 40 gal = 325 lb plus the tank | p. 125 | description | tank mass items (water density 1.0 kg/l; book's lb figures as a check) |
| Fridges | electric 4 cu ft 60 lb, 7 cu ft 90 lb, 10 cu ft 130 lb, 15 cu ft 150 lb, 18 cu ft 200 lb; RV propane 14 cu ft 240 lb; residential propane 15 cu ft 260 lb; high-efficiency 16 cu ft 300 lb; propane fridges 300+ lb | p. 92 | description (averages) | appliance mass presets |
| Batteries | deep cycle, flooded most common; can weigh over 100 lb each; need venting; often put in a closet on the tongue end | p. 267 | description | battery mass item; nose load check |
| Battery bank sizing | daily need x 1.5 x days of autonomy x 2, divided by system voltage = minimum Ah | p. 267 | guidance | not modelled |
| Portable power station | the cited unit weighs 103 lb | p. 268 | example | not modelled |
| Solar panels | count in the height limit; cover in transit; about 30 degrees tilt when parked | p. 268 | guidance | envelope height includes roof equipment (travel state) |
| Snow | 2 ft of packed snow on a 28 x 8 ft house weighs over 6,000 lb; steeper roofs shed snow | pp. 160-161 | example | not modelled (roof load check, later) |
| Snow, rafters | 4 x 4 at 24 in may do in warm climates; in snow zones tighten to 12 in o.c. | pp. 160-161 | guidance | rafter spacing option |
| Wind on the road | 45 mph towing, 50 mph side wind, a truck passing at 70 to 75 mph: engineer for it | pp. 159-160 | description | not modelled |
| Wind, parked | follow IRC Appendix E (manufactured housing anchoring) or engineered anchors | p. 159 | guidance | not modelled |
| Seismic, decel. | road shocks and braking add loads; anchor the house when parked even if moving often | pp. 160-161 | guidance | not modelled |
| Ground anchoring | perimeter foundation (wheels off), slab with embedded anchors and jacks, or jack stands with welded hooks and screw-in ground anchors; anchors and jacks together resist uplift and tip-over | pp. 140, 221 | description | camp state option: on jacks (load off the wheels) |
| Trailer plans | frame member sizes, steel grade, axle details and placement, hold-down points house-to-trailer and trailer-to-ground | p. 176 | guidance | chassis report lists these |
| House to trailer, straps | park model practice: steel straps welded to the frame, over the roof, nailed to studs, 2 to 4 places | p. 222 | description | anchoring option (straps) |
| House to trailer, bolts | most common: anchor bolts welded to the frame through the bottom plate, heavy hold-down brackets (HTT4 type) nailed to the studs, lock nuts, tightened before closing the walls | pp. 222-223 | description | anchoring option (bolts); hold-down positions in the framing |
| Wall to roof | hurricane clips (H2.5 type) | p. 223 | description | roof-to-wall connector item in the bill of materials |
| Floor | sheathing direct on the trailer frame (most headroom, thermal bridge) or a 2 x 4 floor over or across the frame members (insulation, utilities); or SIP floor | pp. 212-213 | description | floor option: on frame / framed (2 x 4) / SIP; stack-up uses its depth |
| Studs | 2 x 4 most common in tiny houses (space); 2 x 6 is US house practice for insulation | p. 216 | description | stud size default 2 x 4, option 2 x 6 |
| Stud spacing | 16 or 24 in o.c.; tighter is stronger, wider is lighter and insulates better | p. 216 | description | stud spacing option 12 / 16 / 24 in |
| Layout | first stud at 15 1/4 or 23 1/4 in so sheet edges land on stud centres | p. 217 | rule | framing layout offset (half a stud) |
| 12 in studs | 16 or 12 in o.c. studs (or interior sheathing) needed behind some wall finishes | p. 248 | guidance | stud spacing option 12 in |
| Fasteners | nails not screws for shear (except structural screws); 8d toe-nail and sheathing, 16d framing; glue every wood joint | pp. 217-218 | guidance | not modelled |
| Steel studs | light gauge; some claim 60 % frame weight saving; wrap in rigid foam (2 in foam takes 4 in off the room width) | p. 218 | description | later framing material option |
| SIPs | weigh about the same as a stud wall | p. 220 | description | sandwich panel density close to a stud wall |
| Siding | avoid fibre cement (heavy); wood, shingles, light metal; stainless nails for cedar | p. 242 | guidance | siding material density presets |
| Gutters | count in the width; take 5 in (shed) to 10 in (gable, both sides) off the interior; remove for transit | pp. 241-242 | guidance | envelope width check includes gutters (travel state) |
| Roofing | standing seam metal preferred (low slope, wind, 50 years); composition shingles rated for high wind; adhesive membrane under | p. 241 | guidance | roof covering presets |
| Interior walls | thin 4 x 8 ft vinyl-faced subfloor plywood over interior sheathing (light) | p. 249 | example | not modelled |
| Finish floor | ceiling heights are measured from the finished floor; 3/4 in wood instead of 1/4 in costs 1/2 in | p. 249 | guidance | stack-up includes finish floor thickness |
| Flooring | tile heavy and cracks with movement | p. 249 | guidance | material density note |
| Cabinets | particleboard cabinets heavy; use custom or RV units; plan their place for balance; base cabinet 34 1/2 in, counter 1 1/2 in, uppers 18 in above the counter | pp. 253-254 | guidance / description | cabinet mass items; kitchen preset heights |
| Plans | 24 ft hOMe (one or no loft) and 28 ft hOMe (two lofts, stairs), plans and elevations | pp. 183-187 | example | test cases: 24 and 28 ft US tiny house |
