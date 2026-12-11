"""Trailer: trailer-borne dwellings for FreeCAD.

The package root and the core modules (materials, massmodel, chassis, rules,
report) stay free of FreeCAD imports so they can be tested with plain pytest.
Only features.py, commands.py and init_gui.py import FreeCAD.

Coordinates, used everywhere (millimetres, kilograms):
  x: along the trailer, 0 at the coupling point (ball centre), positive
     towards the rear;
  y: across, 0 on the centre line, positive to the right-hand side
     (seen from the driver's seat);
  z: up, 0 on the road.
"""

__version__ = "0.5.0"
