# Sources: the map of everything this workbench draws on

This page is the focal point: every source used for the workbench, what it
is good for, and where its extracted facts live in this repository. Add to
it whenever a new source is used. Facts are never kept only here: they go
into the topic files linked below, each with its own source and status
(checked, search summary, not found).

Status of this page: started 2026-12-11.

## 1. Rules (legal limits the checks use)

Per jurisdiction, in [trailer-rules/](trailer-rules/README.md):

| File | Covers |
|---|---|
| [trailer-rules/README.md](trailer-rules/README.md) | Comparison of all regions, design consequences |
| [trailer-rules/nordic.md](trailer-rules/nordic.md) | Sweden, Norway, Finland, Denmark |
| [trailer-rules/eu-germany-netherlands-france.md](trailer-rules/eu-germany-netherlands-france.md) | EU acts, Germany, Netherlands, France |
| [trailer-rules/uk-ireland.md](trailer-rules/uk-ireland.md) | Great Britain, Northern Ireland notes, Ireland |
| [trailer-rules/australia-new-zealand.md](trailer-rules/australia-new-zealand.md) | Australia, New Zealand |
| [trailer-rules/canada-us.md](trailer-rules/canada-us.md) | US federal and states, Canadian provinces |

Japan's towing rules are collected in [makers/japan-asia.md](makers/japan-asia.md).

## 2. Makers (style and construction inputs, reference specs)

Per region, in [makers/](makers/): body construction type, roof type,
chassis, dimensions, masses and hitch loads of real trailers. These give
the body generators their construction families and give the checks
real-world calibration (e.g. hitch load as a share of mass by region).

| File | Covers |
|---|---|
| [makers/europe.md](makers/europe.md) | European teardrops, mini caravans, pop-tops, off-road campers |
| [makers/north-america.md](makers/north-america.md) | Canada and US, incl. Airstream, nuCamp, Taxa, fibreglass eggs |
| [makers/australia-new-zealand.md](makers/australia-new-zealand.md) | Camper trailers, off-road vans, NZ tiny houses |
| [makers/japan-asia.md](makers/japan-asia.md) | Japan, Korea, China |

## 2b. Construction taxonomy

[construction-types.md](construction-types.md) merges the four maker surveys
into four axes: body structure (the body generators), mechanisms (what
moves), running gear, and how the body sits on the chassis.

## 3. Books (private copies, not committed)

Copyrighted: rules are extracted into notes with page citations; the PDFs,
EPUBs and OCR text are never committed.

Read so far:

| Book | Used for | Notes |
|---|---|---|
| Matt Berger, *The Handmade Teardrop Trailer: Design and Build a Classic Tiny Camper from Scratch* | 60/40 axle rule, weight budget, about 1,400 lb dry, 5 x 8 ft frame, wheels, hitch; profile, wall, spar, hatch and door sizes; scan, OCR'd locally | [teardrop-book-sources.md](teardrop-book-sources.md) |
| Gabriella and Andrew Morrison, *Idiot's Guides: Tiny House Designing, Building and Living* | 13'6" envelope, 400-600 lb/ft, tongue weight 10-15%, hitch classes, stairs and ladders, anchoring, framing | [morrison-sources.md](morrison-sources.md) |
| Dan Louche, *Tiny House Design and Construction Guide* | 8.5 x 13.5 ft envelope, 5000-5200 lb axles, trailer choice, subfloor on the deck, framing, tie-down; no masses | [tiny-house-guide-sources.md](tiny-house-guide-sources.md) |
| Larry Brian Woodroof, *Tiny House Systems Demystified* (EPUB) | Water heater, toilets, propane, fridge clearances, roof AC limits; no electrical chapter, few masses | [systems-sources.md](systems-sources.md) |

Codes for the inside of a tiny house (loft stairs, ladders, guards) and
wood stove clearances, read in public copies:
[interior-sources.md](interior-sources.md). A private collection of pictures of
tiny houses, read for design patterns only (never committed):
[inspiration.md](inspiration.md).

Lifting roofs (pop-tops): makers' lifts and heights from the surveys,
gas strut and actuator lengths from Suspa's and LINAK's data sheets, pop-top
canvas from Dickson's: [poptop-sources.md](poptop-sources.md).

Not yet read, likely useful: *Tiny House Basics*,
*Dwelling Portably* (Bert Davis), *Micro Living* (Deek Diedricksen),
*Microshelters*, *Building Small*, *The Big Book of Small House Designs*.

## 4. Communities and plan sources

| Source | What it offers |
|---|---|
| [TnTTT (Teardrops n Tiny Travel Trailers)](https://www.tnttt.com/) | The largest teardrop builder forum; [Design Library](https://www.tnttt.com/Design_Library/Design_Library.html) with profile guides and old plans as DXF; [Trailer Balance 101](https://tnttt.com/Design_Library/Trailer%20Balance%20101.htm) hand method |
| Benroy, Generic and other community plans | Common home-built teardrop starting points ([Benroy plans copy](https://www.scribd.com/document/351227533/GenericBenroyPlans-pdf)) |
| [Wandertears DIY plans](https://wandertears.squarespace.com/diy) | Commercial DIY camper plans |
| [Instructables teardrop tiny home](https://www.instructables.com/Teardrop-Trailer-Tiny-Home) | Build log from a SketchUp kit (Wyoming Woody) |
| [WikiHouse](https://en.wikipedia.org/wiki/WikiHouse) | Open CNC plywood house system; a "Vermont Microhouse" repo is cited (not checked if trailer-based) |

## 5. Existing tools (what users do today)

| Tool | What it does | Gap this workbench fills |
|---|---|---|
| SketchUp, QCad, graph paper | How most teardrops are drawn today | No mass, balance or rules |
| [Medeek Wall](https://design.medeek.com/resources/medeekwallplugin.pl) (SketchUp, paid) | Wall framing and stud counts | No trailer, no balance |
| [Engineers Edge trailer balance](https://www.engineersedge.com/calculators/trailer-weight-balance.htm), [LoadMate](https://apps.apple.com/us/app/loadmate-us-weight-calculator/id6499019655) | Hand-entered weight and balance | Not linked to a model |
| Tiny house weight guides ([The Tiny Life](https://thetinylife.com/how-much-does-a-tiny-house-weigh/), [Tiny Home Builders](https://www.tinyhomebuilders.com/learn/tiny-house-weight-distribution), [Alfred University](https://tinyhouse.alfred.edu/engineering/)) | Spreadsheet method, then weigh at a scale | Not linked to a model |
| GVSU tiny house design tool ([thesis](https://scholarworks.gvsu.edu/theses/1002), [paper](https://doaj.org/article/70976d20b80743bb9075856e202daed9)) | Academic design tool with drawings and cost | Availability not checked |
| FreeCAD BIM, Wood Frame workbench (unmaintained) | Walls, not framing inside them ([forum](https://devtalk.freecad.org/t/an-open-source-home-in-the-bim-workbench/44038)) | Framing, trailer, checks |

## 6. Sibling workbenches (code to copy, not import)

- FreeCAD-Canopy: light-frame walls, sheathing, gable and shed roofs, bill
  of materials, load checks.
- FreeCAD-Dome: `vec.py`, `convex()`.

## 7. Open source gaps to fill

- Official pages that refused automated fetches (rsa.ie, NZTA, Légifrance,
  Taxa): read with a real browser.
- Rules changing 2027-01-01 (Norway, Denmark, Sweden): re-check in January.
