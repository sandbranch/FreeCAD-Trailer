# Trailer: trailer-borne dwellings for FreeCAD

A FreeCAD workbench for teardrops, caravans, pop-tops,
off-road campers and tiny houses on wheels. It will model the trailer and
the body on it, and check the design as you work: total mass against the
licence and brake limits, axle position and nose load from the centre of
gravity, side-to-side balance, and the size limits of your country.

Version 0.1: the trailer core. A chassis (frame of rectangular hollow
sections, A-frame or single drawbar, one to three axles, wheels, coupling),
point masses for tanks, batteries and gear, and a check that sums the
chassis and anything you add (any solid with a FreeCAD material counts),
finds the centre of gravity laden and unladen, the nose and axle loads, and
tests the design against the rules of a country: Sweden, Germany, Great
Britain, New South Wales and California so far. Pick the country when you
start; add more under AlsoCheck for a trailer that will travel. "Place axle
for nose load" moves the axle to give the nose load you ask for. Body
generators (teardrop first) come next.

![Chassis with point masses](docs/images/trailer_chassis.png)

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

The rule checks will be design aids that cite their source, not a
certification. Approval of a trailer stays with each country's inspection.

Licence: LGPL-2.1-or-later.
