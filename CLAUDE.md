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
engineer for the weight (pp. 163-164). Replacing that with a live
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

0. **Book notes.** Extract the rules from the teardrop book and the tiny
   house guides into `docs/book-notes.md` with page citations: axle rule,
   weight budget, frame sizes, wheels and hitch, the 13'6" stack-up, loft
   headroom, weight per foot. Read the other tiny house books for
   tank and battery masses (Tiny House Systems Demystified).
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

### Research done (2026-12-11), no code yet

Rules, maker surveys, construction taxonomy and source map as listed above.
Open gaps are listed at the end of `docs/sources.md` and in each file.

## Conventions

- Licence LGPL-2.1-or-later, as FreeCAD and the sibling workbenches.
- FreeCAD is the Flatpak; screenshots need xvfb (offscreen has no GL);
  FreeCADCmd exits 0 on exceptions, so tests print success markers; the
  Flatpak has a private /tmp; use `FREECAD_USER_HOME=tests/out/fchome`.
- Cap memory on FreeCAD runs (`systemd-run --user --scope -p MemoryMax=2G`),
  run bulk tests one at a time, and use `timeout`, not `pkill -f`.
- No em-dashes or en-dashes in any file.
- No brand names as preset or command names: presets describe the type
  ("Teardrop, 5 x 8 ft"), makers are named only as cited examples.
