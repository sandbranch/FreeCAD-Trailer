# Trailer: FreeCAD workbench for trailer-borne dwellings

## Scope

Teardrops, caravans, pop-tops, off-road campers and tiny houses on wheels:
anything you live in that rides on a trailer. The workbench models the
trailer (chassis, axles, coupling, running gear), the body on it, what moves
(pop-tops, hatches, folding walls), and checks the result as you design:

- total mass against the steps that matter (licence, brakes, testing,
  towing vehicle limit);
- centre of gravity: axle position, nose (tongue) load, side-to-side
  balance;
- the size envelope of the chosen country or state;
- load securing between body and trailer.

The checks are warnings that cite the rule and its source, never a
certification. Approval still goes through each country's inspection.

Standalone: no dependency on the sibling workbenches. Helpers are copied,
not imported (Canopy's light-frame walls, roofs and bill of materials;
Dome's `vec.py`).

David asked for it on 2026-12-11. It started as "FreeCAD-Tiny" (tiny
houses on wheels) and was widened to all trailer types and renamed the
same day.

## The research behind it

`docs/sources.md` is the map of every source and where its facts live. Read
it first.

- `docs/trailer-rules/`: legal limits for about 20 countries, states and provinces in five regional
  files, each fact marked checked, search summary or not found, with its
  URL. `README.md` there compares them.
- `docs/makers/`: four regional surveys of real trailers (construction,
  roof, chassis, dimensions, masses, hitch loads).
- `docs/construction-types.md`: the taxonomy merged from the surveys. A
  trailer is four independent choices: A body structure (A1-A10), B what
  moves (B0-B11), C running gear, D how the body sits on the chassis
  (fixed, or a house carried as cargo).
- Books read from private copies (titles in `docs/sources.md`). Copyrighted: extract rules into notes with page
  citations, never commit the books, their OCR text or long quotes.

## Benchmarks

There is no tool that links a trailer design to its mass, balance and the
law. What people use today (details in `docs/sources.md`):

- SketchUp, QCad and graph paper for teardrops; TnTTT forum Design Library
  and its hand method "Trailer Balance 101".
- Spreadsheets and online calculators for weight and balance, then a
  weighbridge.
- Medeek Wall (SketchUp, paid) for house framing, with no trailer.
- FreeCAD BIM for walls, but not the framing inside them; the old Wood Frame
  workbench is unmaintained.

The Handmade Teardrop Trailer places its axle "after doing some fuzzy math"
(p. 61), and Morrison's Idiot's Guide tells tiny house builders to ask an
engineer for the weight (p. 163). Replacing that with a live
calculation is the core of this workbench.

## Architecture

- Pure Python core with no FreeCAD import, tested with plain pytest
  (the Knut and Canopy pattern): mass items, centre of gravity, axle and
  hitch loads, envelope, rule evaluation.
- Mass from any solid: every part has a material and density; any solid in
  the document (BIM furniture, a Part Design tank) can be counted too, so
  users may model the interior with other workbenches.
- Jurisdiction profiles as data files (JSON or TOML), one per country or
  state, each value with source URL, status and date. Rules are edited as
  data, not code. Re-check Norway, Denmark and Sweden after 2027-01-01.
- States: every mechanism gives at least a travel and a camp state. Rule
  checks run on the travel state.
- Feature objects per assembly (chassis, body, mechanism), not per part,
  as Knut does per wall.

## Development pathway

0. **Book notes (done 2026-12-11).** Rules and numbers from the books, with
   printed page citations, in `docs/teardrop-book-sources.md`,
   `docs/morrison-sources.md`, `docs/tiny-house-guide-sources.md` and
   `docs/systems-sources.md`. Not in any book: battery, solar and tank
   masses (need data sheets), ball height, deck height, an axle table by
   length (Tiny Home Builders' website).
1. **Trailer core.** Chassis frame from length, width and drawbar; axle
   count, rating and position; wheels and ride height; coupling (ball
   first). Mass model and centre of gravity over all solids. Checks: total
   mass against each step, nose load against the profile's rule or band,
   axle loads against ratings, side-to-side balance, envelope. Profiles
   for Sweden and one each from the other regions to start (Germany, Great
   Britain, Australia, a US state). Test cases from the surveys: a 3 m wide
   New Zealand tiny house, a 3,625 kg house against the 3,500 kg step, a
   kei-size Japanese trailer against the half-kerb-mass unbraked limit.
   Report panel and a text report.
2. **Teardrop body (A1).** Side profile as the master sketch (arcs and
   ellipses, the TnTTT way, or a user sketch); walls from plywood sheets
   with the profile cut; spars and ribs following the profile; skin; bed
   box; galley hatch (B10) with its open state. Plywood sheet layout (4 x 8
   ft and 1220 x 2440 / 1250 x 2500 mm) as DXF. Validate against the
   teardrop book's 5 x 8 ft trailer and the TAG XL figures.
3. **Stud-framed tiny house (A10).** Walls, openings, lofts, roof on the
   trailer deck; copy framing from Canopy. Headroom stack-up check
   (deck height + floor + room under loft + loft + roof against the
   envelope height). Axle tiers by length (Tiny Home Builders' table).
4. **Lifting roof (B1).** Level pop-top with travel and camp states (Alto,
   Crawler, Japanese kei trailers).
5. **Skeleton and panels (A7)** with laser-cut flat patterns as DXF (the
   Taxa way); **sandwich panels (A6)**.
6. Then by demand: framed and skinned (A3), GRP shell with a belt-line split
   (A5), aluminium semi-monocoque (A4), folding mechanisms (B4, B5),
   fifth wheel and gooseneck couplings, house as cargo (D2).

## Status

### Research done (2026-12-11)

Rules, maker surveys, construction taxonomy and source map as listed above.
Open gaps are listed at the end of `docs/sources.md` and in each file.

### Step 1 done (2026-12-11): the trailer core

**Code (`freecad/trailer/`):**

- Pure Python, no FreeCAD import: `materials.py` (densities with sources:
  FreeCAD 26.3 material cards for steel, aluminium, timber; Metsä datasheets
  for birch 680 and spruce 460 kg/m3 plywood, checked; Jackodur XPS),
  `massmodel.py` (MassItem, centre of gravity, coupling and axle loads by
  moments about the axle group, axle position for a wanted nose fraction),
  `chassis.py` (ChassisParams, members, wheels, frame mass), `rules.py`
  (profiles, rule kinds, findings), `report.py` (analyse(), text report).
- `profiles/*.json`: SE, DE, GB, AU-NSW, US-CA. Each rule has kind, value,
  source URL and status, taken from `docs/trailer-rules/`. Rule kinds:
  max_dimension, no_limit, max_wider_than_vehicle, min_axles_over_length,
  brake_required_above, overrun_max, requirement_above, unbraked_vs_tow,
  nose_min, nose_max, nose_guidance, nose_above_note, licence, securing,
  note, speed. Mass basis per rule: gross rating, laden, unladen or GTM.
- FreeCAD side: `features.py` with three objects kept apart so the
  dependency graph cannot loop: TrailerChassis (Part::FeaturePython, the
  frame and running gear), PointMass, and TrailerCheck (App::FeaturePython,
  links the chassis and Parts, chooses Profile, AlsoCheck for more
  countries, tow vehicle properties, results and Report). Nothing links to
  the check, so body objects may depend on the chassis.
- Commands: New trailer (asks the country), Point mass, Add selected parts,
  Place axle for nose load, Report.

**Decisions:**

- Country chosen at the start of a design but not locked: Profile can be
  changed, and AlsoCheck runs further profiles on the same design (David
  asked 2026-12-11 whether to split designs by country; answer: one design,
  many profiles, since the same trailer crosses borders).
- FreeCAD's "Default" material is 1e-9 kg/mm3 = 1 kg/m3, not a real
  density: parts without a material are counted at 1000 kg/m3 and listed as
  estimates in the report.
- Axles in a group share load equally (load-equalising suspension); stated
  in the report.
- Running gear (50 kg per axle) and fittings (20 kg) are placeholders,
  listed as estimates until replaced.

**Verification (2026-12-11):** `python3 -m pytest -q tests`: 13 passed
(lever rule, side split, axle placement, frame mass by hand, every profile
rule sourced, NZ 3 m house too wide in all five profiles, 3 625 kg house
beyond car licences in Sweden, kei-size trailer over the half-kerb-mass
unbraked limit, GB 7.6 m single axle, German nose minimum and a lifted
coupling). `tests/run_freecad_tests.sh` (FreeCAD 26.3 Flatpak): headless
test passes (solids valid, frame mass from solids equals the model, default
material flagged, payload only when laden, axle placed for exactly 7 %,
AlsoCheck, save, reopen, edit); GUI screenshots under xvfb looked at, copies
in `docs/images/`. A 7 % nose load passes in SE, DE, GB and NSW and warns
in California (DMV guidance 10 to 15 %).

### Step 2 done (2026-12-11): the teardrop body (A1)

**Code:** `geom2d.py` (side-view polygons: shoelace area and centroid,
mitred offsets with bevels and loop removal, clipping, Catmull-Rom spline,
Douglas-Peucker), `teardrop.py` (TeardropParams, build() into Pieces, each
a polygon in x-z extruded across y, so the core's mass equals FreeCAD's
solid volume; FlatParts for cutting), `sheets.py` (shelf nesting by
bounding box, copies of thin curved parts nested inside each other by
their true outlines first; R12 DXF of LINE and TEXT), `teardrop_feature.py`
(TeardropBody: one Part::FeaturePython for the whole body, linked to the
chassis; ViewProvider colours solids by component, X-ray view). Commands:
Teardrop body, Open or close the hatch, Sheet layout (DXF). TrailerCheck
now takes a body's travel-state extent and its own findings.

**Decisions:**

- Profile = smooth curve through points (fractions of length and height),
  as the book's bent batten; or a sketch in the XZ plane with the open top
  curve. Arcs and ellipses (the TnTTT way) are not offered separately: a
  spline through points covers them.
- Body defaults from the book: walls "oversize by another foot in each
  direction" beyond a 4 x 8 sheet (p. 74) and sections of 14 + 48 + 44 in
  (p. 48) give a 106 in profile on the 8 ft frame, rear flush, front 10 in
  over the drawbar; 12 ft hitch to bumper (p. 55) agrees.
- Panel seams: a door section one sheet wide centred on the door, the rest
  in sheet widths. Reproduces the book's three sections per side.
- Door frame clipped inside the edge frame: with a low sill the sill plate
  is the bottom of the door frame. Galley bulkhead runs up to the deeper of
  spars and hatch ribs.
- Mass items per component (roof aluminium, wall framing, spars...), in
  the travel state; camp state only moves the hatch.
- Estimates, marked in TeardropParams: door sill 50 mm, open angle 80
  degrees, strut mounts (tuned so the book's strut lengths fit: 341 mm
  closed, 493 mm open), counter and upper shelf heights and depths.

**Verification (2026-12-11):** 32 pytest tests (geometry; book sections
14/48/44 in; inner wall panels within the book's seven 1/2 in sheets; all
book checks pass by default and fail when broken; spars every 5 in; mass
between a bare commercial teardrop, 336 kg, and the author's own estimate,
635 kg; single plywood wall a little lighter, as p. 39 says; camp state
keeps travel mass and extent; no overlaps between convex pieces and the
rest; layout parts on their sheets without overlap; R12 DXF). FreeCAD
26.3 headless: 92 solids valid, every solid's volume equals its piece's
(1e-12), no two solids overlap (OCC common on every touching pair), check
counts the body, camp state, DXF, sketch profile, save, reopen, edit.
Screenshots under xvfb looked at; copies in `docs/images/`.

Body 302 kg on the default chassis, 437 kg unladen in all (the book author
estimates his own at about 635 kg dry, with battery, mattress, fenders
and hardware this model leaves out). On the default axle position the
nose load is 82 kg, over the example car's 75 kg: the Swedish check fails
it, as it should, until "Place axle" moves the axle.

Not modelled yet: front hatch (B10 variant), portholes and roof vent,
galley crossbeams, wall blocking, fenders, the two-tone siding.

### Step 3 core done (2026-12-11): parts, tools and the tiny house (A10)

David (2026-12-11): continue with other trailer and tiny house designs,
"as modular as possible. So that the user has parts to pick from and tools
to use to check the final design."

**Part protocol (`pieces.py`).** Every part builds a PartModel: Pieces
(a polygon in the xz, yz or xy plane extruded across the third axis, with
holes; material or a fixed mass), findings, flat parts for sheet nesting,
keep-out zones and timber lengths. `mass_items()` and `extent()` take a
Pose or a FreeCAD Placement. A FreeCAD object joins the check by having
proxy methods `mass_items`, `extent`, `findings` (and `model` for the
interference check and bill of materials). The teardrop uses the same
Piece and FlatPart.

**Shared framing (`framing.py`).** Wall outline with notches (door, wheel
well), edge frame, studs on a grid plus forced studs, king studs, cripples
over and under windows, door headers as a deeper edge offset, cavities.
Members, cavities and window frames tile the inside exactly (tested). The
teardrop's side walls use it too (posts, door frame, foam).

**Tiny house parts.** `studwall.py` (one wall, layers, openings, joining
parameters: sheathing and cladding run past the ends, lining inset, facing
tops dropped under the eaves, top line from the layout), `houseparts.py`
(subfloor with joists moved off the crossmembers, wheel well box, gable or
shed roof with rafters over the studs, ridge board, foam, sheathing,
roofing, ceiling; loft), `tinyhouse.py` (layout: places every part, the
corner and eave joins, wheel wells from the chassis wheels, stack-up and
house checks; CHASSIS_PRESET a 20 ft deck trailer, estimates marked).
FreeCAD: `house_feature.py` with TinyHouse (shared choices, no shape),
HousePart (one per Role; lone wall when House is empty) and Opening
objects; `interference.py` (OCC common over every part, weldment pairs
inside the chassis skipped). Commands: Tiny house, Stud wall, Door or
window, Interference check, Bill of materials.

**Decisions:**

- One object per part, not one body object: parts can be deleted, copied,
  added; the TinyHouse object keeps the shared dimensions so corners and
  eaves meet. Part properties that a house sets are not edited on the part.
- Openings are objects listed on the wall (Position from the wall start:
  left wall from the front, right wall from the rear, front wall from the
  right, rear wall from the left).
- Default door in the right wall (kerb side with right-hand traffic) in
  the front quarter, ahead of the wheel wells.
- The interference check skips pairs inside one plain solid compound (the
  chassis is a weldment); parts built from pieces are checked inside too.

**Verification (2026-12-11):** 45 pytest tests (framing tiles the wall
exactly, studs, kings, lone wall mass, door width, joists off crossmembers,
default house inside 13'6", gable and shed with no overlaps (sampled),
mass range, loft too high fails, loft escape window, door over a wheel well
fails, no wells when the wheels are outside). FreeCAD 26.3 headless: 211
house solids valid, every volume equal to its piece, no overlap by OCC
common over 1159 touching pairs, the check counts the house (1888 kg,
unladen 2589 kg) and takes its height (3884 mm), interference check clean
with chassis and wheels, shed roof, door over the well found, lone wall,
bill, save, reopen, loft removed. Screenshots looked at.

The default house is the shell only: Morrison's 400 to 600 lb/ft gives
3630 to 5440 kg for 20 ft, so the mass per length check warns (425 kg/m)
until interior, appliances, water and the deck boards are added. With the
default small car as tow vehicle the check fails the house, as it should.

Not modelled yet: deck boards and side flange, roof underlayment, interior
walls, stairs and ladder, gutters, the house-to-trailer anchoring count.

**Equipment catalogue (2026-12-11).** `catalogue.py`: 50 items from
`docs/catalogue-sources.md` (batteries, fridges, water, gas, solar,
windows and doors, vents, mattresses, toilets, heating, cooking, running
gear), generic labels (no brand names, tested), source URL and status on
each; anything not read at the source is flagged in the report. Empty
mass counts as unladen, contents (water, gas) as payload by Fill.
`equipment_feature.py`: Equipment object (box or cylinder of the real size,
placed by its Placement, base centre at the origin), command Equipment.
Openings take a catalogue window or door as Product for their mass.
Gaps: no 1000 kg braked axle, no EU trailer wheel mass, no overrun coupling
mass (listed in the sources file).

**Keep-outs and examples (2026-12-11).** PartModel keep-outs: a stud wall's
door sweeps a square its width deep inside the lining; the TrailerCheck
tests every part's zones against every other solid ("Clearances" in the
report). The wall flags openings that overlap; overlapping notches (a door
over a wheel well) merge into one profile, flagged as a fail. Default door
goes behind a front loft and behind the wheel wells, the right wall's
window out of the door's way. `tools/house_examples_gui.py` builds three
houses (20 ft gable with loft, 24 ft shed with front loft, 16 ft no loft),
fits them out from the catalogue clear of wells, door swing and ladder end,
places the axles for 12 % nose load, and repeats until the interference
and clearance checks are clean; `tools/make_examples.sh` builds teardrops
and houses and the examples page. Lessons from the examples: in a
16 ft house on a tandem the wells reach the rear wall (bed raised onto
them); a 24 ft house with a front loft pushed the door over the wells and
then into a window, both now caught by checks.

### Roof shapes and interior parts (2026-12-11)

David pointed at a collection of tiny house pictures from the web
(236 photos, never committed): patterns and their status are in
`docs/inspiration.md`. Built from it:

- **Roof profile.** RoofParams.profile() is the rafters' underside as a
  polyline across the house; bottom(), slope_at(), at(y, off) (a line
  square off it), top() and the bands of rafters, foam, sheathing,
  roofing and ceiling all come from it (mitred offset, then cut plumb at
  the ends: a short steep eave segment otherwise crossed itself). Kinds:
  Gable, Shed (unchanged masses), Gambrel (knee 0.45 of the half width in
  from the wall at 0.7 of the rise, estimates), Arched (circle through the
  eaves and crown, 8 segments a side, rise capped at 0.6 of the half width
  so the eaves stay no steeper than 2 in 1). End wall tops follow the
  profile's vertices. Gambrel and arched rafters are one rib across.
- **Loft guard** (in the loft part): posts and a top rail on the open
  side, stopped where the ceiling comes lower than the rail, a gap for the
  access (24 in, left by default). Height defaults to the least the IRC
  appendix asks (36 in or half the clear height); warns when lower.
- **Interior parts** (`interior.py`, `interior_feature.py` Fitting object,
  command "Interior part"): storage stairs (plywood boxes, landing platform
  option, 6'2" headroom as a keep-out zone over the nosing line), ladder,
  counter (carcass bays, worktop with sink hole, appliance gap), box.
  Placed by Placement, in the check, the interference check and the bill.
- **Stove clearance:** catalogue wood stoves carry a keep-out zone (36 in
  unlisted, the label's figure as Clearance, cut 66 % by Shielded).
- Rules from public copies of the IRC tiny house appendix (NJ 2018, CA
  Appendix BB, WA R327; the ICC reader refuses automated reading) and the
  Maine Fire Marshal's NFPA 211 tables: `docs/interior-sources.md`. They
  warn, not fail, and say "code (US, where adopted)".

**What the checks taught (2026-12-11):** under a 13'6" limit the stairs'
6'2" headroom zone runs into the ceiling even with a landing platform,
which is why so many US tiny houses use ladders; storage stairs along a
side wall in a 20 ft house land on the wheel well.

**Verification (2026-12-11):** 69 pytest tests (new: roof profiles, bands
never cross themselves, gambrel and arched houses without overlaps, loft
guard height and gap, stairs divide the rise, landing, stair and ladder
checks, counter and box pieces apart and their masses, stove zone).
FreeCAD headless: arched house solids valid and equal to their pieces,
no overlaps, ladder, counter, bench and shielded stove clear; the
unshielded stove's zone finds the walls; stairs found on the wheel well
and their headroom zone in the ceiling; bill with interior parts.

### Dormers, decks, porch, ship's ladder, gooseneck (v0.5, 2026-12-11)

David (2026-12-11): skip A-frames (done in the Mortise workbench); do
dormers, rooftop decks, fold-down porches, gooseneck trailers, ship's
ladders and the appendix's ceiling height and loft area checks.

- **Dormers.** RoofParams.dormers [(side, x0, x1, eave)] on gable roofs;
  sections() splits the roof along x, each section with its own profile
  (the dormer side from the ridge to the raised wall). Rafters, ridge,
  foam, sheathing, roofing and ceiling are built per section; framed
  cheeks (sheathing, studs, foam, lining) close each step. The side wall's
  top line steps up under the dormer (stable sort keeps vertical steps);
  end walls follow the section at their end. House object: DormerSide,
  DormerStart, DormerEnd, DormerEave.
- **Ceiling and loft area** (AQ103.1, AQ104.1): lowest ceiling and share of
  the floor with 6'8"; 6'4" under the loft (kitchen or bath only); loft
  area and size counted per section where the ceiling is 3 ft up (16 in
  under a 6:12 gable).
- **Ship's ladder** (interior.py), **porch and roof deck** (exterior.py),
  all kinds of the Fitting object (command "Fitted part"). Porch and roof
  deck have Deployed; mass_items and extent always use the folded state.
- **Gooseneck** (chassis Coupling): neck rails, risers ahead of the box,
  crossmembers (one over the pin), the tube; rules.gooseneck_checks (pin
  share 15 to 25 %, bed rails, cab swing); the profile's ball nose
  guidance is set aside. The house's front moves to the neck front; a
  "Floor upper" on the neck, walls notched over it, front wall raised, an
  "Upper guard" when the step is over 30 in, side windows raised over it.
- Sources added to docs/interior-sources.md (IRC R311.7.12, R312.1, R301.5
  via NJ summary and CA verbatim; gooseneck from etrailer expert answers
  and Tiny Home Builders: no truck maker guide was reached).

**What the checks taught (v0.5):** a wall notch starting at u = 0 made an
outline that folded back on itself (FreeCAD found the invalid solids, the
pure Python probe did not): fixed in wall_outline. The default side
windows fell into a gooseneck's raised floor: now a FAIL check ("opening
over a notch") and the defaults move them. A ship's ladder's handrails ran
into a flat roof over a 2.3 m eave: the interference check caught it. A
folded roof deck guard adds about 200 mm to the height, so a deck house
needs lower walls.

**Verification (v0.5):** pytest 92 passed (tests/test_v05.py: dormers, ceiling,
loft area, ship's ladder, porch, roof deck, gooseneck frame, checks and
house, wall outline). FreeCAD headless: gooseneck house with dormer and
porch (folded and down) and a flat-roof house with roof deck (folded and
up) and ship's ladder: every solid valid and equal to its piece, no
overlaps, the check keeps folded states.

### Step 4 done (v0.6, 2026-12-12): the lifting roof (B1) on box caravans

- **`poptop.py`**: roof kind LIFTING of RoofParams (so the house layout
  puts it on any box of walls). A flat panel (aluminium skin, foam in a
  timber edge frame, plywood ceiling; estimates) rests on the wall tops
  over a seal gap with a skirt outside the facing; RoofParams.raised lifts
  it `lift` mm. Fabric (acrylic canvas, Dickson data sheet) stands on the
  wall tops raised and lies folded in a band under the panel inside the
  lining for travel (same volume, so the same mass). Mechanisms: gas
  struts or actuators at the corners (pairs along the sides for more),
  their closed length from Suspa 16-4 (stroke + 52/58 mm) and LINAK LA36
  (stroke + 200/250 mm); or a scissor each side, arms 60 degrees raised.
- **Checks:** standing height raised against StandingHeight (a design
  target, makers 1825 to 2083 mm); lower mounts above the floor (closed
  length against the wall); stroke at least the lift and within Suspa's
  495 mm; force a unit against the roof's weight (and Suspa's 1200 N);
  scissor arms reach and lie flat inside; wind, latches not checked.
- **Layout:** walls flat at the eave whatever the state (end walls do
  not follow the raised profile); no loft under a lifting roof (warned);
  the appendix's ceiling checks are left out; stack-up rows for lowered,
  lift and raised. Default openings fit low walls (clamped under the
  header), a narrower 24 in door in boxes under 4 m, which goes ahead of
  the wells when there is no room behind them, and the right wall's window
  only when it fits beside the door.
- **Caravan switch** (TinyHouseParams.caravan): leaves out Morrison's mass
  per length and brakes notes and Louche's door width.
- **FreeCAD:** house properties Lift, RoofRaised, LiftMechanism,
  LiftUnits, LiftForce, StandingHeight, Caravan; HousePart.mass_items,
  extent and findings build with the roof lowered (house_layout(...,
  travel=True)); the interference check sees the shown state. Commands
  "Pop-top caravan" (presets tinyhouse.POPTOPS: kei-size 3.4 x 1.47 m,
  4.3 x 1.9 m) and "Raise or lower the roof". Metal cladding gets the
  component "metal skin" (grey).
- Sources: `docs/poptop-sources.md`.

**What the checks taught (v0.6):** the kei preset first came out 1590 mm
wide: tyres outside the body break the 1480 mm kei width, so the kei
frame is narrow and the wheels sit in wells. A 750 kg unbraked trailer
behind a 1150 kg car fails the half-kerb-mass rule in Sweden, Germany and
Britain (real, kept; the example uses a 1500 kg car). Actuators' built-in
length (stroke + 250 mm) puts their mounts 650 mm above the floor: the
furniture must leave the corners clear. The tiny house's defaults (80 in
door, 42 in windows) did not fit a 1.37 m wall.

**Verification (v0.6):** pytest 109 passed (tests/test_v06.py: kei height
1908 mm against the maker's 1905 and 1470 wide, no overlaps for every
mechanism on both presets lowered and raised, same mass in both states,
strut and actuator lengths, failing struts, standing height, forces,
scissors, no loft, caravan switch). FreeCAD headless: both presets, each
mechanism, lowered and raised: every solid valid and equal to its piece,
no overlaps, the roof rises its lift, the check's height and mass stay
the lowered roof's.

**Next:** a pop-up bed under the lifting roof, rigid hinged sides, a roof
hinged at one end (B2), gable dormers, fifth wheel, alternating tread
device, an outside ladder to a roof deck, deck boards, sandwich walls (A6).

## Conventions

- Licence LGPL-2.1-or-later, as FreeCAD and the sibling workbenches.
- FreeCAD is the Flatpak (26.3, 2026-12-11); screenshots need xvfb (offscreen has no GL);
  FreeCADCmd exits 0 on exceptions, so tests print success markers; the
  Flatpak has a private /tmp; use `FREECAD_USER_HOME=tests/out/fchome`.
- Cap memory on FreeCAD runs (`systemd-run --user --scope -p MemoryMax=2G`),
  run bulk tests one at a time, and use `timeout`, not `pkill -f`.
- No em-dashes or en-dashes in any file.
- No brand names as preset or command names: presets describe the type
  ("Teardrop, 5 x 8 ft"), makers are named only as cited examples.

## Website (2026-12-14)

`site/` is published by GitHub Pages (`.github/workflows/pages.yml`, on
pushes that touch `site/`): https://sandbranch.github.io/FreeCAD-Trailer/.
Same skeleton as the other FreeCAD workbench sites, with the family list
in the footer (Trailer is the ninth; every sibling's footer lists it).
The pictures are crops of `TRAILER_SHOT=2800x1800 sh tools/make_examples.sh`
renders; the examples table and the report excerpt were filled from
`tests/out/examples/*.json` on that run. Rebuild them when the examples
change.
