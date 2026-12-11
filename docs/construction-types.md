# Construction types: one taxonomy from four maker surveys

The four surveys in [makers/](makers/) each classified trailers by how the
body is built, and each added types of its own. This page merges them into
one taxonomy for the workbench. Examples name the survey file where their
facts and sources are; no figures are repeated here.

The main finding: a trailer is best described on four independent axes,
not by one "type". A Taxa Mantis is a skeleton-and-panel body (axis A) with
a pop-top (axis B) on axle-less suspension (axis C) with the body fixed to
the chassis (axis D). Modelled this way the workbench needs about ten body
generators and a set of mechanisms that combine with any of them, instead
of one generator per trailer style.

## Axis A: body structure (the body generators)

| Code | Structure | Variants | Examples |
|---|---|---|---|
| A1 | Plywood or wood monocoque teardrop: side profile is the master sketch, spars and skin follow | stitch-and-glue epoxy plywood; aluminium-composite (ACM) skin over ply | Benroy and TnTTT plans, CLC kit (north-america); Kulba, Drop Campers Dropland (europe); KiwiLine (australia-new-zealand) |
| A2 | Foam-core "foamie": XPS core, glued canvas or fabric skin | | TnTTT community method (north-america) |
| A3 | Framed wall with thin skin ("stick and tin") | timber frame; aluminium frame; steel tube cage | Hiker, Vistabule (north-america); KABE, T@B 320 (europe); Eriba Touring steel cage (europe) |
| A4 | Aluminium stressed skin: riveted semi-monocoque or folded/riveted aluminium box | | Airstream (north-america); Crawler, Lume Traveler (europe); Track Tvan, Patriot X1 (australia-new-zealand); X-Cabin (japan-asia, joining not confirmed) |
| A5 | Moulded fibreglass (GRP) shell | two halves bonded at a belt line; one piece; double hull with services between hulls; cored infusion moulding; polyethylene or 3D-printed polymer | Boler, Escape, Casita, Scamp, Oliver, Happier Camper, Escapod (north-america); Wingamm, Raidhoo, Go-Pod (europe); Ultimate, Bubble (australia-new-zealand); AtoZ TAMA-T, Avenger Box (japan-asia) |
| A6 | Bonded sandwich panels, frameless or joined by profiles | foam core with GRP or aluminium skins; panels clamped by aluminium extrusions (Bailey Alu-Tech); PU frame profiles (Knaus Travelino) | Hero Camper, Kampera, Bailey, Knaus (europe); Zone RV, Bruder (australia-new-zealand); Prolite, nuCamp T@B and TAG (north-america); Airvan (japan-asia) |
| A7 | Skeleton with infill panels | laser-cut steel plate skeleton (Taxa); aluminium frame or exoskeleton (Alto, Drop X4, Opus); GRP skin on welded aluminium frame | Taxa, Safari Condo Alto, Polydrops, Genimax (north-america); Drop Campers X4, Iron Yak (europe); Opus, Mars, Lifestyle, Romotow, Silver Fern (australia-new-zealand); Mystic Cuco (japan-asia) |
| A8 | Pressed sheet-metal body, car style, with moulded inner liner | | Lidu Aquila (japan-asia) |
| A9 | Solid timber walls | | Bess IMAGO Iter (japan-asia) |
| A10 | Stud-framed house | timber studs; light steel studs (about 30 % lighter framing per Mint) | Minimaliste, Mint, Tumbleweed, Tiny Home Builders (north-america); Build Tiny, Häuslein (australia-new-zealand); Yadokari Roadie (japan-asia); Diekmann, Baluchon (europe) |

The steel or aluminium "off-road box with rooftop tent" that the surveys
listed as a type is A4 or A7 plus a B-axis mechanism, so it becomes a
preset, not a generator.

## Axis B: what moves (mechanisms, combinable with any body)

| Code | Mechanism | Examples |
|---|---|---|
| B0 | Fixed roof | most |
| B1 | Pop-top lifting level (rigid roof, soft or rigid sides) | Alto R (electric actuators), Mantis (north-america); Crawler, Lume, Hunter Nature (scissors and gas struts) (europe); CORO, TAMA-T (japan-asia); Zone and Bruder PT (australia-new-zealand) |
| B2 | Pop-top hinged at one end | Eriba Touring (europe) |
| B3 | Wind-up roof with canvas walls and pull-out bed ends | Jayco (australia-new-zealand) |
| B4 | Folding solid walls (A-frame or panel fold) | Avan Aliner (australia-new-zealand); Silver 442 (europe) |
| B5 | Tent unfolding from a hard floor: forward, rear, double fold | Cub, Opus OP2 (australia-new-zealand); folding trailer tents (europe) |
| B6 | Side-flip clamshell lid | Ultimate Xplor (australia-new-zealand) |
| B7 | Inflatable air-beam volume | Opus (australia-new-zealand, europe) |
| B8 | Telescopic or expanding rigid shell | Beauer 3X (europe) |
| B9 | Rotating body | Romotow T8 (australia-new-zealand) |
| B10 | Wall or hatch dropping into a deck; galley hatch | KWORKS x LIXIL mio space (japan-asia); Living Vehicle (north-america); every teardrop galley |
| B11 | Rooftop tent or roof load | Genimax HR (north-america); off-road boxes |

Every mechanism gives the model at least two states, travel and camp. The
rule checks run on the travel state; camp-state geometry is for clearance,
headroom and wind.

## Axis C: running gear

- Axles: count, rating and position from the mass model (Tiny Home Builders
  publishes axle tiers by length, north-america).
- Suspension: leaf spring, torsion (AL-KO, Knott), axle-less rubber
  (Timbren), independent trailing arm or coil, air with height range
  (Bruder: 300 mm travel). Ride height is a parameter that moves hitch
  height and ground clearance.
- Coupling: ball, off-road articulating coupling, fifth wheel, gooseneck.
- Wheels and skis (Genimax).

## Axis D: how the body sits on the chassis

- D1 Body fixed to the chassis (caravan body): the normal case.
- D2 House as cargo on a registered flat chassis, locked or bolted, possibly
  detachable (Mobile Unit Promotion Association, Trailer House Development,
  japan-asia; Build Tiny detachable trailers, australia-new-zealand). Matters
  for law: the rules files record that some countries treat a house on a
  trailer differently from a caravan body, and that load-securing rules then
  apply to the whole house.

## Consequences for the workbench

1. One shared core: chassis, axles, coupling, mass and centre of gravity
   from every solid with a density, travel and camp states, rule checks.
2. Body generators in rough order of demand and difficulty: A1 teardrop
   (largest home-built community, the book's method), A10 stud-framed house,
   A7 skeleton and panels (laser-cut flat patterns as DXF, the Taxa way),
   A6 sandwich panels, A3 framed and skinned, A5 GRP shell (split-mould
   belt line, openings cut afterwards), A4 aluminium semi-monocoque.
   A2, A8 and A9 are small variations of others.
3. Mechanisms as add-ons: B1 lifting roof and B10 galley hatch first, since
   they appear in every region; then B5 folding tent and B4 folding walls.
4. Presets from real trailers in the surveys, as test cases for the checks
   (e.g. a 3 m wide New Zealand tiny house against the 2.55 m limit; a 3,625
   kg house against the 3,500 kg step; a kei-size Japanese trailer against
   the half-kerb-mass unbraked limit).
