"""Fitted parts as FreeCAD objects (Part::FeaturePython): storage stairs,
a loft ladder, a ship's ladder, a counter run, a storage box, and outside
a fold-down porch and a rooftop deck (travel and camp states).

One object class, Fitting, with a Kind; the properties that a kind does
not use are ignored. Place it with its Placement (see interior.py for
each kind's frame). It joins the check like any part: mass, extent,
findings, and keep-out zones (the stairs' headroom) for the clearance
check. Porch and roof deck: Deployed shows the camp state; the checks
(mass, extent) always use the travel state, folded.
"""

import FreeCAD as App
import Part

from . import exterior as E
from . import features as F
from . import interior as I
from . import pieces as P
from . import report
from .house_feature import COLOURS, ViewProviderPart, piece_solid

TYPE_FITTING = "Trailer::Fitting"
KINDS = I.KINDS + E.KINDS

IN = I.IN

#: property -> (kind, group, doc, default)
PROPS = [
    ("Length", "Length", "Size", "Counter, box, porch and roof deck: length (a porch: along the wall)", 1800.0),
    ("Width", "Length", "Size", "Stairs and ladders: width (ladders: clear between the rails or stringers). "
                                "Counter and box: depth. Porch: out from the wall. Roof deck: across", 24 * IN),
    ("Height", "Length", "Size", "Stairs and ladders: floor to the loft floor. Counter and box: height. Porch: "
                                 "deck top above the ground", 2100.0),
    ("Deployed", "Bool", "State", "Porch and roof deck: down and up (camp); the checks use the folded state",
     False),
    ("Riser", "Length", "Stairs", "Target riser; the real one divides the height evenly", 9 * IN),
    ("Tread", "Length", "Stairs", "Tread depth (ship's ladder: the tread board, front to back)", 10 * IN),
    ("Landing", "Bool", "Stairs", "Top step as a landing platform 16 to 18 in under the loft floor", False),
    ("NotchStart", "Length", "Stairs", "Room left under the steps (a wheel well): from x", 0.0),
    ("NotchEnd", "Length", "Stairs", "... to x; 0 = no notch", 0.0),
    ("NotchDepth", "Distance", "Stairs", "... this deep from the stairs' left side (y = 0); negative: from "
                                         "the right side", 0.0),
    ("NotchHeight", "Length", "Stairs", "... and up from the floor", 0.0),
    ("Angle", "Angle", "Ladder", "Lean from the floor (ship's ladder: its nosing line)", 75.0),
    ("HandrailHeight", "Length", "Ladder", "Ship's ladder: handrail top above the nosing line", 34 * IN),
    ("RungSpacing", "Length", "Ladder", "Target rung spacing", 12 * IN),
    ("RailExtension", "Length", "Ladder", "Rails past the loft floor", 0.0),
    ("SinkPosition", "Length", "Counter", "Sink cut-out from the counter's start", 300.0),
    ("SinkWidth", "Length", "Counter", "Sink cut-out width; 0 = none", 0.0),
    ("GapPosition", "Length", "Counter", "Appliance gap (fridge, washer) from the start. Roof deck: the "
                                         "way up, an opening in the guard at y = 0", 0.0),
    ("GapWidth", "Length", "Counter", "Appliance gap or guard opening width; 0 = none", 0.0),
    ("Slope", "Float", "Roof deck", "The roof's rise per run across the deck (+y); sleepers follow it", 0.0),
    ("GuardHeight", "Length", "Roof deck", "Guard top above the deck", 36 * IN),
    ("Dividers", "Integer", "Box", "Dividers inside the box", 1),
]


def _v(x):
    return float(x.Value) if hasattr(x, "Value") else float(x)


def params(obj, travel=False):
    """The kind's params; travel=True folds a porch or roof deck."""
    k = obj.Kind
    up = bool(obj.Deployed) and not travel
    if k == E.PORCH:
        return E.PorchParams(length=_v(obj.Length), depth=_v(obj.Width), height=_v(obj.Height), deployed=up,
                             name=obj.Label)
    if k == E.ROOF_DECK:
        gap = (_v(obj.GapPosition), _v(obj.GapPosition) + _v(obj.GapWidth)) if _v(obj.GapWidth) > 0 else None
        return E.RoofDeckParams(length=_v(obj.Length), width=_v(obj.Width), slope=float(obj.Slope),
                                guard=_v(obj.GuardHeight), gap=gap, deployed=up, name=obj.Label)
    if k == I.SHIPS_LADDER:
        return I.ShipsLadderParams(top=_v(obj.Height), angle=_v(obj.Angle), width=_v(obj.Width),
                                   riser=_v(obj.Riser), tread=_v(obj.Tread), handrail=_v(obj.HandrailHeight),
                                   name=obj.Label)
    if k == I.STAIRS:
        notch = None
        nd = _v(obj.NotchDepth)
        if _v(obj.NotchEnd) > _v(obj.NotchStart) and _v(obj.NotchHeight) > 0 and nd != 0:
            y0, y1 = (0.0, nd) if nd > 0 else (_v(obj.Width) + nd, _v(obj.Width))
            notch = (_v(obj.NotchStart), _v(obj.NotchEnd), y0, y1, _v(obj.NotchHeight))
        return I.StairParams(top=_v(obj.Height), width=_v(obj.Width), riser=_v(obj.Riser), tread=_v(obj.Tread),
                             landing=bool(obj.Landing), notch=notch, name=obj.Label)
    if k == I.LADDER:
        return I.LadderParams(top=_v(obj.Height), angle=_v(obj.Angle), width=_v(obj.Width),
                              spacing=_v(obj.RungSpacing), extension=_v(obj.RailExtension), name=obj.Label)
    if k == I.COUNTER:
        cp = I.CounterParams(length=_v(obj.Length), depth=_v(obj.Width), height=_v(obj.Height), name=obj.Label)
        if _v(obj.GapWidth) > 0:
            cp.gaps = [(_v(obj.GapPosition), _v(obj.GapPosition) + _v(obj.GapWidth))]
        if _v(obj.SinkWidth) > 0:
            cp.sink = (_v(obj.SinkPosition), _v(obj.SinkPosition) + _v(obj.SinkWidth), 80.0, cp.depth - 120.0)
        return cp
    return I.BoxParams(length=_v(obj.Length), depth=_v(obj.Width), height=_v(obj.Height),
                       dividers=int(obj.Dividers), name=obj.Label)


class Fitting:
    TYPE = TYPE_FITTING

    def __init__(self, obj):
        obj.Proxy = self
        self.setup(obj)

    def setup(self, obj):
        if "Kind" not in obj.PropertiesList:
            obj.addProperty("App::PropertyEnumeration", "Kind", "Fitting", "What it is")
            obj.Kind = KINDS
        elif list(obj.getEnumerationsOfProperty("Kind")) != KINDS:
            cur = obj.Kind
            obj.Kind = KINDS
            if cur in KINDS:
                obj.Kind = cur
        for prop, kind, group, doc, val in PROPS:
            F._add(obj, "App::Property" + kind, prop, group, doc, val)
        F._add(obj, "App::PropertyFloat", "PartMass", "Result", "kg", readonly=True)
        F._add(obj, "App::PropertyString", "Findings", "Result", "Part checks", readonly=True)
        F._add(obj, "App::PropertyStringList", "SolidComponents", "Result", "Component of each solid")
        obj.setEditorMode("SolidComponents", 2)

    def onDocumentRestored(self, obj):
        self.setup(obj)

    def model(self, obj, travel=False):
        p = params(obj, travel)
        return E.build(p) if obj.Kind in E.KINDS else I.build(p)

    def execute(self, obj):
        m = self.model(obj)
        shape = Part.makeCompound([piece_solid(pc) for pc in m.pieces])
        shape.Placement = obj.Placement
        obj.Shape = shape
        obj.SolidComponents = [pc.component for pc in m.pieces]
        obj.PartMass = m.mass
        obj.Findings = "\n".join(f"[{f.level}] {f.text}" for f in m.findings)

    def _xf(self, obj):
        pl = obj.Placement
        return lambda c: tuple(pl.multVec(App.Vector(*c)))

    def mass_items(self, obj):
        return P.mass_items(self.model(obj, travel=True).pieces, prefix=obj.Label + ": ", group=obj.Label,
                            transform=self._xf(obj))

    def extent(self, obj):
        e = P.extent(self.model(obj, travel=True).pieces, transform=self._xf(obj))
        return report.Extent(*e) if e else None

    def findings(self, obj):
        return self.model(obj).findings

    def dumps(self):
        return None

    def loads(self, state):
        return None


DEFAULTS = {
    I.STAIRS: {},
    I.LADDER: {"Width": 16 * IN},
    I.SHIPS_LADDER: {"Width": 22 * IN, "Angle": 56.0, "Tread": 9.25 * IN},
    E.PORCH: {"Length": 1800.0, "Width": 1200.0, "Height": 700.0},
    E.ROOF_DECK: {"Length": 2400.0, "Width": 2000.0},
    I.COUNTER: {"Length": 1800.0, "Width": 600.0, "Height": 900.0},
    I.BOX: {"Length": 1500.0, "Width": 500.0, "Height": 450.0},
}


def make_fitting(doc, kind, position=(0, 0, 0), yaw=0.0, name=None, **values):
    obj = doc.addObject("Part::FeaturePython", name or kind)
    Fitting(obj)
    obj.Kind = kind
    for k, v in {**DEFAULTS.get(kind, {}), **values}.items():
        setattr(obj, k, v)
    obj.Label = name or kind
    obj.Placement = App.Placement(App.Vector(*position), App.Rotation(App.Vector(0, 0, 1), yaw))
    if App.GuiUp:
        ViewProviderPart(obj.ViewObject)
    return obj


__all__ = ["Fitting", "make_fitting", "TYPE_FITTING", "COLOURS"]
