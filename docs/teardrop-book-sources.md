# Sources: The Handmade Teardrop Trailer (Berger)

Used by the trailer core (step 1: chassis size, drawbar, axle position,
wheels, coupling, mass budget, nose load check) and the teardrop body
generator (step 2: side profile, walls, spars, skin, bed box, galley hatch,
doors). The Model column names the property or check in the code
(`teardrop.py`, `teardrop_feature.py`, `chassis.py`); "not modelled" where
nothing uses the fact yet. Facts and
dimensions only, paraphrased, with printed page numbers.

Matt Berger, *The Handmade Teardrop Trailer: Design and Build a Classic
Tiny Camper from Scratch*, Cedar Lane Press, 2019 (Library of Congress
data in the book's front matter). The author's own build is called the
"Weekndr Caravan". Private copy (not committed), a scan, OCR'd locally into the session scratchpad (never
committed). One printed page per PDF page: **printed page = PDF page - 1
up to PDF page 205 (printed 204); printed page 205 is missing from the
scan, so from PDF page 206 on, printed page = PDF page.** Checked against
the printed footers through the book. Every row was read on its page on
2026-12-11; figures with fractions (pp. 39, 46, 48, 49, 50, 61, 66, 74,
87, 96, 122, 126, 170, 172, 215) were looked at as page images because the
OCR garbles fractions.

The book is one builder's account, not a standard. Kind marks what each
number is:

- **rule**: stated as a general rule for any teardrop;
- **example**: what the author (or one interviewed builder) actually did;
- **guidance**: advice or a typical range, not a firm limit;
- **description**: a fact about a part or method, no number to model.

## Trailer, running gear and mass

| What | Book | Page | Kind | Model |
|---|---|---|---|---|
| Axle position | single axle is enough; place it so about 60% of the weight is in front of the axle and 40% behind ("60-40 rule") | p. 38 | rule | axle position check: nose share 60% target, `Axle.Position` default |
| Axle position in practice | not exact: frame and body weight are uneven (galley heavy at the tail, curved front uses more material); "after doing some fuzzy math" the author set the axle slightly nearer the hitch than the 40/60 point; fine-tune by loading gear | p. 61 | example | the reason for a live CoG calculation; report shows the actual split, not just the rule |
| Tow capacity | most six-cylinder cars and vans tow 2,500 to 3,500 lb; author aimed at the low end, 2,500 lb | p. 54 | guidance | towing vehicle limit check, default 2,500 lb (1,134 kg) |
| Weight budget (planning) | 2 adults + 2 kids about 500 lb; provisions, luggage, gear 400 lb; body materials (wood, aluminium, insulation, glue, finish) about 600 lb; frame and wheels about 1,000 lb; total 2,500 lb | p. 54 | example | budget preset "Teardrop, family of four": payload items and a frame mass of about 454 kg, body about 272 kg |
| Weight budget (finished) | tow vehicle rated 2,700 lb; minus 450 lb people, 150 lb clothes and gear, 100 lb food and water leaves 2,000 lb; the finished trailer weighs about 1,400 lb dry, leaving 600 lb | p. 215 | example | validation case: 5 x 8 ft teardrop dry mass about 635 kg (author's estimate, not weighed) |
| Overbuilding | an unsure home builder often ends up with a 1,500 lb "bunker on wheels": more material, fuel, wear | p. 26 | guidance | warning band for a 5 x 8 ft teardrop above about 680 kg |
| Commercial reference | a small-batch maker's teardrops weigh about 740 lb dry (about 750 lb in a caption); a stainless skin adds about 45 lb over aluminium | pp. 26, 27 | example | calibration point for lightweight builds; skin material mass delta |
| Kit trailers | a bolt-together boxed trailer is not one to trust with more than 1,500 lb at 60 mph; buy a welded steel or aluminium frame from a dealer | p. 38 | guidance | not modelled (warning text only) |
| Frame size | standard 5 x 8 ft frame: wide enough for a queen bed, long enough for a tailgate kitchen; narrower means a smaller mattress | p. 55 | example | preset "Teardrop, 5 x 8 ft": `Chassis.Width` 1524, `Chassis.Length` 2438 |
| Tongue | tongue adds 4 ft, 12 ft overall bumper to hitch; in hindsight 2 ft longer would give room for a bike rack | p. 55 | example | `Drawbar.Length` 1219 default; overall length 3658 |
| Long-nosed classic | a classic teardrop with an extended rounded front needs an extra-long tongue for clearance to the car | p. 28 | guidance | drawbar clearance check against the body's front overhang |
| Frame material | steel preferred (most trailers on the lot); tubular steel main frame, angle iron for four crossbeams equally spaced along the length (the p. 61 sketch labels them flat iron, fixed with 1 in machine screws); lighter options: U-channel, angle iron | pp. 56, 61 | example | chassis section presets: rectangular tube rails, angle or flat crossmembers, count 4 |
| Wheels | 15 in road wheels for a softer ride and more clearance; 14 in or 13 in to save money; below 13 in should be avoided | pp. 38, 56 | guidance | wheel size options 13, 14, 15 in; warning below 13 in |
| Suspension | torsion axle (rubber in a steel tube) over leaf springs for a softer ride and less sway | p. 58 | description | axle type option |
| Brakes | electric brakes with a proportional controller; a breakaway (brake) chain pulls a pin and locks the brakes if the trailer comes loose | pp. 39, 43-44, 57 | description | brake option on the axle; breakaway required where the profile says so |
| Coupling | Class III receiver, 2 in ball recommended for this weight; a heavier trailer needs a larger ball | pp. 38, 54 | guidance | coupling preset "Ball 2 in (50.8 mm)" |
| Ball height | ball mount height matters for tongue weight and balance; no number given | p. 38 | guidance | not modelled from this book (coupling height comes from the rules files) |
| Safety chains | a pair welded to the trailer, crossed under the coupling, each clipped to the opposite side | pp. 39, 216 | rule | not modelled (checklist text) |
| Tongue jack, stands | hand-crank post at the front, raised fully before driving; two fold-down rear support legs | pp. 39, 50, 59 | example | jack and stand masses as mass items |
| Lights and plug | a utility trailer needs at least a 4-pin plug (running, brake, turn); 7-pin adds brakes and battery charging | pp. 43, 58 | guidance | not modelled |
| Light set | 2 red and 2 orange marker lights, 2 rear brake/turn lights, a licence plate light; wiring colours drawn on the frame | pp. 47, 50 | example | not modelled |
| Fenders | steel fenders; fit them after the walls are built (welded first made the wall-to-fender seal harder) | pp. 50, 59 | guidance | fender as a separate part, mass item |
| Lug nuts | torque to 95 (the book says "95 pounds") | p. 216 | example | not modelled |
| Registration (California, as told) | over 16 ft long counts as a "coach"; inspector checked one axle, under 16 ft, under 85 in wide | p. 215 | description | not modelled (rules come from `trailer-rules/`) |
| Frame cost | built-to-order frame about $2,000 in 2016 incl. tax, registration, delivery | p. 60 | description | not modelled |

## Body: profile, walls, framing, skin

| What | Book | Page | Kind | Model |
|---|---|---|---|---|
| Simple box | keep each side panel within one 4 x 8 ft sheet and the body is essentially a box; use bought doors, windows, vents | p. 29 | guidance | plywood layout: wall panels split at sheet widths (`teardrop.build`, seams) |
| Profile size | the author's walls are about a foot larger than a 4 x 8 ft sheet each way, so each side is three vertical 4 x 8 ft sheets of 1/2 in birch plywood (kitchen, door, front panel) | pp. 74, 75 | example | `Length` default 106 in; the walls overhang the 8 ft frame (`RearFlush`, front overhang reported); 3 wall panels per side |
| Wall sections | galley section cut from a sheet 56 in tall by 44 in wide; centre door section 56 in by 48 in; front headboard section 48 in by 14 in | p. 48 | example | seams: a door section one sheet wide centred on the door, the rest in sheet widths; gives 14, 48, 44 in (test) |
| Drawing the curve | bend a long thin cedar strip end to end, clamp, eyeball, trace; carry the curve from one panel to the next; fair with a block plane | pp. 75-79 | description | `ProfilePoints` through a Catmull-Rom spline (passes through every point, like the batten), or `ProfileSketch` |
| Wall build-up | 1/2 in plywood inner wall + 2 x 2 framing (actually 1-1/2 in) = 2 in; screws 1-5/8 in so they stop short of the inner face | p. 95 | example | `InnerPly` 12.7, `FrameDepth` 38.1, `FrameWidth` 38.1 |
| Lighter alternative | many teardrops use one 3/4 in plywood wall with aluminium siding, no framing; a little lighter and strong enough with good plywood | p. 39 | guidance | `Wall` = Single plywood, `SinglePly` 19.05; test: a little lighter than framed |
| Plywood grade | cabinet-grade plywood, not big-box sheathing: stronger, resists warping and rot | p. 26 | guidance | material preset |
| Roof spars | 2 x 2 rafters from tailgate to hitch, set every 5 in, with extras at plywood seams and around the front window and roof vent | p. 87 | example | `SparSpacing` 127, `SparSize` 38.1; spars follow the curve up to the hinge (extras at seams, window and vent not modelled) |
| Wall posts | upright 2 x 2s aligned with every other rafter and at each panel seam; blocking so no span exceeds 8 in; blocking for hinges, lights, hardware | pp. 87, 95, 96 | example | `PostSpacing` 254 (every other spar), posts at panel seams, door frame; blocking not modelled |
| Top plate | 1-1/2 x 1/4 in Alaskan yellow cedar bent along the profile edge | pp. 50, 97 | example | edge strip part |
| Insulation | 1-1/2 in rigid foam (foil face out in warm climates, in for cold) in the framing cavities | pp. 50, 115 | example | `Insulation` (XPS between posts, frame depth thick) |
| Insulation debate | a closed teardrop must keep a vent open for air, so insulation gains little; a maker calls insulated walls a mistake that adds weight | pp. 27, 115 | guidance | insulation optional |
| Interior lining | resawn redwood and cedar strips 3/16 in thick, lengthwise; cheaper: fibreboard or thin finished plywood that bends to the curve | pp. 50, 99, 100 | example | `Lining` 4.76 under the spars (ceiling); wall lining not modelled |
| Exterior siding | two-tone: 3/16 in redwood boards (5 in wide, up to 110 in long) on top; 0.032 in aluminium over 1/4 in exterior plywood on the bottom | pp. 49, 145, 148 | example | `Skin` = Aluminium over plywood: `Aluminium` 0.81, `Sheathing` 6.35 (two-tone siding not modelled) |
| Common skin | sheet aluminium over plywood sheathing is the most common exterior | p. 143 | guidance | default `Skin` |
| Skin alternatives | painted aluminium coil in widths up to 60 in; anodised aluminium; Filon fibreglass; aluminium composite panels (lighter than plywood of the same size, as one builder reports) | pp. 150, 151 | description | `Skin` options: Aluminium, Aluminium composite panel, Plywood |
| Roof material | a wood roof is a poor choice in hot desert climates | p. 39 | guidance | not modelled |
| Roof vent | 12 V fan in a standard 14 in opening; rafters short and reinforced around it | pp. 50, 92 | example | roof opening part 356 x 356 mm with framing |
| Air | a sealed teardrop can run out of air in a few hours; sleep with a vent or window open | pp. 41, 216 | rule | not modelled (safety note in the report) |

## Base and bed box

| What | Book | Page | Kind | Model |
|---|---|---|---|---|
| Platform | 3/4 in exterior plywood covering the steel frame edge to edge (two 4 x 8 sheets) | pp. 50, 64, 66 | example | `Floor` 19.05 over the chassis box |
| Underside | the author missed sealing the platform underside: epoxy it or lay aluminium first | p. 64 | guidance | optional underside layer |
| Body to frame | 2 x 4s on the platform 8 in apart; every other one sits over the frame and is lag-bolted through steel and plywood (2-1/2 x 5/16 in lag bolts, 20 of them) | pp. 50, 66, 70 | example | body-to-chassis fixings (load securing check), count from spacing |
| Bed box | 2 x 4 frame with end boards 4 in x 61 in and side boards 4 in x 81 in on the platform; kept low for headroom | pp. 63, 66 | example | `BedLength` 2057, `BedFrame` 88.9, deck 19.05; width = inside the walls (the book's 61 in is wider than its walls' inside) |
| Bed frame plan | 80 in by 58-1/4 in, with storage bays 28 in and 38 in long, 25 and 27 in wide | p. 46 | example | bed deck dimensions |
| Mattress | rolled queen mattress | pp. 50, 55 | example | mattress item (queen) |
| Under-bed storage | hinged hatches on piano hinges with flat folding handles; foam mat liner instead of insulation | pp. 113, 114 | example | not modelled |

## Doors, front hatch, galley hatch

| What | Book | Page | Kind | Model |
|---|---|---|---|---|
| Bought doors | a stock teardrop side door (foam core, window, vent, locks) drops into a cut opening; the safer choice for keeping water out | pp. 40, 51, 118 | guidance | door leaf drawn in the wall's build-up; a bought door: replace its mass |
| Door opening | 27-1/2 in wide by 42 in tall (author's own doors) | p. 48 | example | `DoorWidth` 698.5, `DoorHeight` 1066.8, `DoorX` 616 (centred in the door section) |
| Material round opening | leave at least 7 in of wall around a door opening | p. 84 | guidance | check `door margin`: opening to the curved profile at least 178 mm |
| Door clearance | about 1/4 in gap when trimming the door, about 1/8 in once framed, for weather strip | p. 122 | example | `DoorGap` 3 |
| Portholes | two 12 in round aluminium-framed windows | pp. 50, 160 | example | window part, 305 mm |
| Front hatch | curved ribs of 3/4 in plywood following the profile; sits 1/4 in proud and overhangs 1/4 in at the bottom as a drip edge; Hurricane Hinge | pp. 126, 127 | example | front hatch (B10 variant) parameters |
| Galley hatch frame | curved ribs from 3/4 in plywood, 2-1/2 in deep, joined by 2 x 3/4 in mahogany crossbeams with half-laps; an extra rib each side; redwood panels outside | pp. 50, 171, 172 | example | `RibDepth` 63.5, `RibThickness` 19.05, `RibCount` 4; crossbeams not modelled |
| Hatch seal sketch | 2 in wide curved plywood ribs and cross ribs, 1/2 in interior plywood wall edged with 1/8 in maple veneer, upper and lower stops, wall seal | p. 170 | example | hatch-to-wall seal clearance (sketch says 2 in where the text says 2-1/2 in) |
| Hatch clearance | set galley cabinets at least 3 in below the wall edge so the closed hatch clears them; the author set his 2 in too high and had to notch | pp. 80, 171 | rule | check `hatch clearance`: counter and upper shelf corners at least 76 mm inside the wall edge |
| Hinge | Hurricane Hinge (aluminium extrusion, no moving parts); piano hinges are harder to keep dry | pp. 42, 188 | guidance | hinge type option |
| Gas struts | pair of struts about 20 in extended, about 60 lb rating | p. 42 | guidance | strut preset |
| Gas strut fit | fully extended (just under 20 in) when open, no shorter than 12 in between mounts when closed; a 60 lb pair suited his hatch; 120 lb each would hold 240 lb and be too stiff to close; mount piston end up | pp. 190, 191 | example | check `gas struts`: mounts 305 mm or more apart closed, 508 mm or less open; `StrutBodyX/Z`, `StrutHatchX/Z`, `OpenAngle` |

## Galley, 12 V system, finish

| What | Book | Page | Kind | Model |
|---|---|---|---|---|
| Galley layout | pantry and base cabinets divided into thirds; cabinets glued and screwed to the walls are the main lateral (sway) bracing | pp. 74, 80 | description | galley bottom, counter, two dividers (thirds), upper shelf, bulkhead |
| Galley contents | collapsible sink basin, removable cooler, propane camp stove, battery cubby | pp. 42, 43, 50 | example | mass items (user-entered) |
| Cabinet stock | two 3/4 in birch plywood sheets for the cases (three 3/4 in sheets for cabinets and hatch ribs in the list) | pp. 50, 74 | example | sheet count in the plywood layout |
| Battery | one deep-cycle marine battery in the galley, charged from the car through the 7-pin plug; mass not given | pp. 43, 44, 131 | example | battery mass item; mass from `systems-sources.md` or a data sheet |
| Loads | two reading lights, two exterior lights, kitchen light, fan, two 12 V sockets; 4-circuit breaker, main switch, 14 gauge wire | pp. 50, 131 | example | not modelled |
| Solar | a common setup: 75 to 100 W panel, 100 Ah battery, charge controller, inverter (not fitted by the author) | p. 141 | guidance | mass items "solar panel", "battery 100 Ah" |
| Finish | about 1-1/2 gallons of two-part epoxy on the wood, then exterior polyurethane for UV | pp. 50, 199, 200 | example | finish mass (small; optional) |

## Material list (summary, pp. 50-51)

Counts as listed for the author's 5 x 8 ft build; not copied in full.

| What | Book | Page | Kind | Model |
|---|---|---|---|---|
| Sheet goods | 3/4 in exterior ply x 2 (platform); 3/4 in finished ply x 1 (bed box) and x 3 (galley, hatch ribs); 1/2 in finished ply x 7 (inner walls, shelves, floor); 1/4 in finished ply x 1; 1/4 in exterior ply x 2 (sheathing); aluminium 10 ft x 30 in x 0.032 in x 3; 1-1/2 in foam x 2 | p. 50 | example | test: inner wall panels within the seven 1/2 in sheets; DXF sheet layout (`Sheet layout` command) |
| Lumber | 12 x 6 ft 2 x 4 (frame to platform); 24 x 8 ft redwood 2 x 2 (rafters); 30 x 8 ft pine 2 x 2 (wall and door posts); 13 cedar and 30 redwood boards 110 x 6 x 3/16 in; 8 mahogany 8 ft x 2 x 3/4 in (hatch crossbeams) | p. 50 | example | validation of spar and post counts (about 2 x 2 stock for 5 in spacing) |
| Hardware | 2 Hurricane Hinges, 2 gas struts 60 lb, 2 piano hinges 48 in, 3 lock sets, 4 ice-box hinges, 2 portholes, 14 in roof fan | p. 50 | example | not modelled |
| Effort and cost | 200 to 300 hours for a first build; author's materials and tools $6,771.75 | p. 51 | description | not modelled |
