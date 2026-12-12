# Trailer: trailer-borne dwellings for FreeCAD

A FreeCAD workbench for teardrops, caravans, pop-tops,
off-road campers and tiny houses on wheels. It models the trailer and
the body on it, and checks the design as you work: total mass against the
licence and brake limits, axle position and nose load from the centre of
gravity, side-to-side balance, and the size limits of your country.

Version 0.6: the trailer core (ball or gooseneck coupling), the teardrop
body, the stud-framed tiny house with dormers, a lifting roof (pop-top) on
box caravans built from the same parts, and fitted parts inside and out.

**Trailer core.** A chassis (frame of rectangular hollow sections, A-frame or
single drawbar, one to three axles, wheels, coupling), point masses for
tanks, batteries and gear, and a check that sums the chassis and anything
you add (any solid with a FreeCAD material counts), finds the centre of
gravity laden and unladen, the nose and axle loads, and tests the design
against the rules of a country: Sweden, Germany, Great Britain, New South
Wales and California so far. Pick the country when you start; add more
under AlsoCheck for a trailer that will travel. "Place axle for nose load"
moves the axle to give the nose load you ask for. With a gooseneck
coupling the drawbar becomes a raised neck over the truck bed (rails,
risers, the pin's tube); the check then looks at the pin weight share (15
to 25 %), the neck's clearance over the truck's bed rails and the swing of
the trailer's front corners past the cab.

**Teardrop body.** One object on the chassis, built from a side profile: a
smooth curve through points you can move (or a sketch you draw). From it
come the roof skin and sheathing, framed side walls (inner plywood, an edge
frame along the curve, posts, foam between them, sheathing and aluminium
outside), spars every 5 in following the roof, a ceiling lining, doors, the
platform, a bed box, the galley bulkhead and cabinet, and the galley hatch
with its ribs and gas struts. "Open or close the hatch" switches between
travel and camp; the checks always use travel. The body checks itself
against The Handmade Teardrop Trailer's rules (galley cabinets 3 in inside
the hatch, 7 in of wall round a door, gas strut lengths) and the wheels,
and "Sheet layout" nests every plywood part on 4 x 8 ft or metric sheets
and saves the cutting plan as DXF. The defaults are the book's 5 x 8 ft
trailer: the wall panels come out as its 14, 48 and 44 in sections.

![Teardrop on its chassis](docs/images/teardrop.png)
![Framing seen through the left side](docs/images/teardrop_framing.png)
![Camp state: hatch open on its struts](docs/images/teardrop_camp.png)

![Sheet layout](docs/images/teardrop_sheets.png)

**Tiny house, built from parts.** "Tiny house" puts a stud-framed house on
a 20 ft deck trailer as separate parts you can keep, delete or add to: the
subfloor (joists kept clear of the chassis crossmembers, foam, plywood,
finish floor), a wheel well box each side, four stud walls (plates, studs
every 24 in, king studs and headers round each door and window, foam,
sheathing run down over the floor edge, cladding, lining), a gable or shed
roof (rafters over the studs, ridge, foam, sheathing, steel roofing,
ceiling) and a loft. A TinyHouse object holds the shared choices (size,
roof, wall build-up, loft) so the corners and eaves always meet. The roof
can be a gable, a shed, a gambrel (barn) or an arch, and a gable can take
shed dormers on either side (the side wall raised under them, framed
cheeks, the dormer roof from the ridge); the loft gets a guard rail on its
open side with a gap for the stairs or ladder. On a gooseneck the house
runs over the neck: a raised floor with its own guard, the walls notched
over it. Doors
and windows are their own objects listed on each wall. "Stud wall" makes a
lone wall for anything else. The house checks the height stack-up and loft
headroom, the room under the loft and the loft escape window (Morrison), a
door over a wheel well, door width, joists over crossmembers (Louche) and
the mass per metre against Morrison's rule of thumb, and against the US
tiny house appendix to the IRC: the loft guard's height, ceiling heights
(6'8" in the room, 6'4" for a kitchen or bath under the loft), and the loft's
area and size counted only where its ceiling is high enough.

**Lifting roof (pop-top).** Roof type "Lifting": a rigid roof panel
(aluminium skin, foam core in an edge frame, plywood ceiling) that rises
level off the walls, fabric sides between, lifted by gas struts or
electric actuators at the corners or a scissor along each side. RoofRaised
(or "Raise or lower the roof") shows camp; the check always counts the
roof lowered, so the travel height is what the envelope sees. It checks
the standing height raised against the one you want, the struts' or
actuators' closed length against the wall (from Suspa's and LINAK's data
sheets), the force a strut must give, and the scissor arms' reach. "Pop-top
caravan" builds one on its own small chassis from the house parts with thin
walls (battens, foam, plywood, an aluminium skin): a kei-size box (3.4 x
1.47 m, 1.9 m high, as a Japanese maker's) or a 4.3 m European one. The
Caravan switch leaves out the tiny house books' checks. Sources in
[docs/poptop-sources.md](docs/poptop-sources.md).

**Fitted parts.** "Fitted part" adds storage stairs (plywood boxes, with a
landing platform as an option), a loft ladder, a ship's ladder (stringers,
treads, handrails both sides), a galley counter (carcass, butcher block
worktop, sink cut-out, a gap for the fridge), a storage box (bench, bed
platform), and outside a fold-down porch or a roof deck with a guard that
folds flat. Stairs and ladders are checked against the IRC tiny house
appendix and R311.7.12 (width, risers and treads, rung spacing, angle),
porch and roof deck against the guard rules of R312.1 (sources in
[docs/interior-sources.md](docs/interior-sources.md)). The stairs carry
their 6'2" headroom as a clearance zone that the check tests against every
other solid. Porch and roof deck show their camp state with Deployed; the
checks always count them folded, so a folded porch counts in the width or
length and a folded guard in the height.

**Equipment.** A catalogue of 50 real products with sourced masses and
sizes (batteries, fridges, water tanks, gas cylinders, solar panels,
windows, doors, roof vents, mattresses, toilets, heaters, stoves, running
gear), named by type. Place one in the model; its empty mass counts as
unladen and what it holds (water, gas) as payload, by how full it is.
Every figure links to its source in [docs/catalogue-sources.md](docs/catalogue-sources.md);
figures not read at the source are flagged in the report. A wood stove
carries its clearance to combustibles as a zone: 36 in for an unlisted
stove, the label's figure for a listed one, cut to 12 in by a shield.

Tools for any design: "Interference check" finds solids that overlap
anywhere on the trailer (a wall through the roof, a tank in a wheel well),
the check's "Clearances" section lists anything standing in a door's
swing, a stair's headroom or a stove's clearance, and "Bill of materials"
lists timber lengths by section, sheet areas and
masses by component.

![Tiny house on its trailer](docs/images/house.png)
![Its framing](docs/images/house_framing.png)

Coordinates: x rearward from the coupling at the origin, y to the right,
z up from the road; millimetres and kilograms.

The research it builds on is in [docs/](docs/sources.md):

- [Trailer rules](docs/trailer-rules/README.md) for countries, states and provinces
  in Europe, the UK and Ireland, Australia and New Zealand, Canada and the
  US, each fact with its source.
- [Maker surveys](docs/makers/)
  of real trailers from Europe, North America, Australia and New Zealand,
  and Japan and Asia.
- [Construction types](docs/construction-types.md): how trailer bodies are
  built, what moves on them, and how that maps to the workbench.

The rule checks are design aids that cite their source, not a
certification. Approval of a trailer stays with each country's inspection.

Licence: LGPL-2.1-or-later.
