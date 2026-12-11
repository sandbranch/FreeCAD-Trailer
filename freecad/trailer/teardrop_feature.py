"""The teardrop body as a FreeCAD object (Part::FeaturePython).

One object for the whole body (the Knut pattern: one feature per
assembly). It links the chassis it sits on, takes its parameters from
teardrop.TeardropParams, and builds every piece as a prism of its side
view polygon. Add it to a TrailerCheck's Parts to count its mass: the
check asks the object for mass items, the travel-state extent and its own
findings (hatch clearance, gas struts, door margin, wheels).

The profile is the smooth curve through ProfilePoints (fractions of
length and height), or a sketch: link ProfileSketch to a sketch in the XZ
plane holding the top curve as one open path from the front bottom over
the roof to the rear bottom.
"""

import FreeCAD as App
import Part

from . import features as F
from . import sheets as S
from . import teardrop as T

TYPE_TEARDROP = "Trailer::Teardrop"

#: property -> (TeardropParams field, kind, group, doc)
TD_PROPS = [
    ("Length", "length", "Length", "Size", "Profile length; 0 = chassis box length"),
    ("Width", "width", "Length", "Size", "Width over the wall framing; 0 = chassis box width"),
    ("Height", "height", "Length", "Size", "Highest point of the profile above the floor"),
    ("RearFlush", "rear_flush", "Bool", "Size", "Profile rear at the frame rear (else placed by XOffset)"),
    ("XOffset", "x_offset", "Distance", "Size", "Profile front behind the box front, when not RearFlush"),
    ("InnerPly", "inner_ply", "Length", "Walls", "Inner wall plywood"),
    ("FrameDepth", "frame_depth", "Length", "Walls", "Wall framing depth (across the wall)"),
    ("FrameWidth", "frame_width", "Length", "Walls", "Wall framing width (in the wall plane)"),
    ("PostSpacing", "post_spacing", "Length", "Walls", "Wall post spacing"),
    ("Insulation", "insulation", "Bool", "Walls", "Rigid foam between the posts"),
    ("SinglePly", "single_ply", "Length", "Walls", "Plywood thickness of a single-plywood wall"),
    ("Aluminium", "aluminium", "Length", "Skin", "Aluminium skin thickness"),
    ("Sheathing", "sheathing", "Length", "Skin", "Plywood sheathing under the skin"),
    ("SparSize", "spar_size", "Length", "Roof", "Spar section (square)"),
    ("SparSpacing", "spar_spacing", "Length", "Roof", "Spar spacing along the curve"),
    ("Lining", "lining", "Length", "Roof", "Ceiling lining under the spars; 0 = none"),
    ("Floor", "floor", "Length", "Floor", "Platform plywood on the chassis"),
    ("DoorWidth", "door_width", "Length", "Doors", "Door opening width; 0 = no door"),
    ("DoorHeight", "door_height", "Length", "Doors", "Door opening height"),
    ("DoorX", "door_x", "Length", "Doors", "Opening front edge from the profile front"),
    ("DoorSill", "door_sill", "Length", "Doors", "Opening bottom above the floor"),
    ("DoorsBothSides", "doors_both_sides", "Bool", "Doors", "A door in each side wall"),
    ("DoorGap", "door_gap", "Length", "Doors", "Gap round the door leaf"),
    ("HatchLength", "hatch_length", "Length", "Hatch", "Hinge to the rear of the profile, horizontally"),
    ("RibDepth", "rib_depth", "Length", "Hatch", "Hatch rib depth"),
    ("RibThickness", "rib_thickness", "Length", "Hatch", "Hatch rib plywood"),
    ("RibCount", "rib_count", "Integer", "Hatch", "Number of hatch ribs"),
    ("OpenAngle", "open_angle", "Float", "Hatch", "Hatch opening in the camp state, degrees"),
    ("StrutBodyX", None, "Distance", "Hatch", "Gas strut body mount behind the hinge"),
    ("StrutBodyZ", None, "Distance", "Hatch", "Gas strut body mount above the hinge"),
    ("StrutHatchX", None, "Distance", "Hatch", "Gas strut hatch mount behind the hinge, closed"),
    ("StrutHatchZ", None, "Distance", "Hatch", "Gas strut hatch mount above the hinge, closed"),
    ("BedLength", "bed_length", "Length", "Bed", "Bed box length"),
    ("BedFrame", "bed_frame", "Length", "Bed", "Bed box frame height"),
    ("BedDeck", "bed_deck", "Length", "Bed", "Bed deck plywood"),
    ("Bulkhead", "bulkhead", "Length", "Galley", "Galley bulkhead plywood"),
    ("CounterHeight", "counter_height", "Length", "Galley", "Counter top above the floor; 0 = none"),
    ("CounterDepth", "counter_depth", "Length", "Galley", "Counter depth"),
    ("UpperHeight", "upper_height", "Length", "Galley", "Upper shelf top above the floor; 0 = none"),
    ("UpperDepth", "upper_depth", "Length", "Galley", "Upper shelf depth"),
]

ENUMS = [
    ("Wall", "wall", T.WALLS, "Walls", "Framed (plywood, framing, insulation) or a single plywood sheet"),
    ("Skin", "skin", T.SKINS, "Skin", "Outside skin of roof, hatch and sides"),
    ("State", "state", T.STATES, "Hatch", "Travel: hatch closed (the checks always use this). Camp: open"),
    ("SheetSize", "sheet", list(T.SHEET_SIZES), "Sheets", "Sheet size for the cutting layout"),
    ("PlyMaterial", "ply_material", ["birch_plywood", "spruce_plywood"], "Materials", "Walls, ribs, galley"),
    ("SheathingMaterial", "sheathing_material", ["spruce_plywood", "birch_plywood"], "Materials",
     "Sheathing under the skin"),
    ("FloorMaterial", "floor_material", ["spruce_plywood", "birch_plywood"], "Materials", "Platform"),
    ("Timber", "timber", ["softwood", "spruce", "pine"], "Materials", "Framing, spars, bed box"),
]

COLOURS = {
    "roof aluminium": (0.78, 0.80, 0.82), "hatch aluminium": (0.78, 0.80, 0.82),
    "side aluminium": (0.78, 0.80, 0.82), "roof composite panel": (0.75, 0.77, 0.8),
    "hatch composite panel": (0.75, 0.77, 0.8), "side composite panel": (0.75, 0.77, 0.8),
    "doors": (0.25, 0.35, 0.55), "insulation": (0.95, 0.75, 0.8), "struts": (0.8, 0.1, 0.1),
    "wall framing": (0.6, 0.42, 0.25), "spars": (0.6, 0.42, 0.25), "bed box": (0.6, 0.42, 0.25),
    "hatch ribs": (0.85, 0.65, 0.4), "floor": (0.55, 0.5, 0.42),
}
PLY = (0.86, 0.74, 0.55)


def params(obj):
    p = T.TeardropParams()
    for prop, field, kind, _g, _d in TD_PROPS:
        if field is None:
            continue
        v = getattr(obj, prop)
        if kind in ("Length", "Distance"):
            v = float(v.Value) if hasattr(v, "Value") else float(v)
        elif kind == "Integer":
            v = int(v)
        elif kind == "Bool":
            v = bool(v)
        else:
            v = float(v)
        setattr(p, field, v)
    for prop, field, _vals, _g, _d in ENUMS:
        setattr(p, field, getattr(obj, prop))
    p.strut_body = (obj.StrutBodyX.Value, obj.StrutBodyZ.Value)
    p.strut_hatch = (obj.StrutHatchX.Value, obj.StrutHatchZ.Value)
    p.profile = [(v.x, v.y) for v in obj.ProfilePoints]
    if obj.ProfileSketch is not None:
        p.curve = sketch_curve(obj.ProfileSketch)
    return p


def sketch_curve(sk):
    """(x, z) points along a sketch's open path, in document coordinates."""
    shape = getattr(sk, "Shape", None)
    if shape is None or shape.isNull() or not shape.Edges:
        raise ValueError(f"{sk.Label}: no curve in the sketch")
    edges = Part.__sortEdges__(shape.Edges)
    wire = Part.Wire(edges)
    if wire.isClosed():
        raise ValueError(f"{sk.Label}: draw only the top curve, open, front bottom to rear bottom")
    pts = wire.discretize(Distance=15.0)
    return [(v.x, v.z) for v in pts]


def piece_solid(pc):
    def wire(poly):
        vs = [App.Vector(x, pc.y0, z) for x, z in poly]
        return Part.makePolygon(vs + [vs[0]])

    face = Part.Face(wire(pc.poly))
    for h in pc.holes:
        face = face.cut(Part.Face(wire(h)))
    return face.extrude(App.Vector(0, pc.y1 - pc.y0, 0))


class TeardropBody:
    TYPE = TYPE_TEARDROP

    def __init__(self, obj):
        obj.Proxy = self
        self.setup(obj)

    def setup(self, obj):
        d = T.TeardropParams()
        F._add(obj, "App::PropertyLink", "Chassis", "Trailer", "The chassis the body sits on")
        F._add(obj, "App::PropertyLink", "ProfileSketch", "Profile",
               "Optional: a sketch in the XZ plane with the top curve (front bottom, over, rear bottom)")
        if "ProfilePoints" not in obj.PropertiesList:
            obj.addProperty("App::PropertyVectorList", "ProfilePoints", "Profile",
                            "Points the profile curve passes through: x = fraction of the length from the "
                            "front, y = fraction of the height above the floor")
            obj.ProfilePoints = [App.Vector(u, v, 0) for u, v in d.profile]
        for prop, field, kind, group, doc in TD_PROPS:
            if field is None:
                val = {"StrutBodyX": d.strut_body[0], "StrutBodyZ": d.strut_body[1],
                       "StrutHatchX": d.strut_hatch[0], "StrutHatchZ": d.strut_hatch[1]}[prop]
            else:
                val = getattr(d, field)
            F._add(obj, "App::Property" + kind, prop, group, doc, val)
        for prop, field, vals, group, doc in ENUMS:
            if prop not in obj.PropertiesList:
                obj.addProperty("App::PropertyEnumeration", prop, group, doc)
                setattr(obj, prop, vals)
                setattr(obj, prop, getattr(d, field))
        for prop, kind, doc in [("BodyMass", "Float", "Body mass, kg (travel state)"),
                                ("SparCount", "Integer", "Roof spars"), ("PostCount", "Integer", "Posts per wall"),
                                ("StrutClosed", "Float", "Gas strut mount distance closed, mm"),
                                ("StrutOpen", "Float", "Gas strut mount distance open, mm"),
                                ("SheetCount", "String", "Sheets by material"),
                                ("Findings", "String", "Body checks")]:
            F._add(obj, "App::Property" + kind, prop, "Result", doc, readonly=True)
        F._add(obj, "App::PropertyStringList", "SolidComponents", "Result", "Component of each solid")
        obj.setEditorMode("SolidComponents", 2)
        F._add(obj, "App::PropertyBool", "XRay", "View",
               "Show the left skin, sheathing and walls see-through, to look at the framing")

    def onDocumentRestored(self, obj):
        self.setup(obj)

    def model(self, obj):
        if obj.Chassis is None:
            return None
        cm = F.C.build(F.chassis_params(obj.Chassis))
        return T.build(params(obj), cm.params, cm.wheels)

    def execute(self, obj):
        m = self.model(obj)
        if m is None:
            obj.Findings = "No chassis linked"
            return
        solids, comps = [], []
        for pc in m.pieces:
            solids.append(piece_solid(pc))
            comps.append(pc.component)
        obj.Shape = Part.makeCompound(solids)
        obj.SolidComponents = comps
        obj.BodyMass = m.mass
        obj.SparCount = m.spar_count
        obj.PostCount = m.post_count
        obj.StrutClosed = m.strut_closed
        obj.StrutOpen = m.strut_open
        sh, big = self.sheets(obj, m)
        obj.SheetCount = "; ".join(f"{mat} {t:g} mm: {n}" for (mat, t), n in S.summary(sh).items())
        obj.Findings = "\n".join(f"[{f.level}] {f.text}" for f in m.findings)

    def sheets(self, obj, m=None):
        m = m or self.model(obj)
        sw, sl = T.SHEET_SIZES[obj.SheetSize]
        return S.nest(m.flat, sw, sl)

    def mass_items(self, obj):
        m = self.model(obj)
        return m.mass_items() if m else []

    def extent(self, obj):
        m = self.model(obj)
        if m is None:
            return None
        p = m.params
        state = p.state
        p.state = T.TRAVEL
        travel = T.build(p, F.C.build(F.chassis_params(obj.Chassis)).params) if state != T.TRAVEL else m
        x0, x1, hw, zmax = travel.extent()
        return F.report.Extent(x0, x1, hw, zmax)

    def findings(self, obj):
        m = self.model(obj)
        return m.findings if m else []

    def dumps(self):
        return None

    def loads(self, state):
        return None


class ViewProviderTeardrop:
    """Colours each solid by its component (plywood, aluminium, foam...)."""

    def __init__(self, vobj):
        vobj.Proxy = self

    def attach(self, vobj):
        self.Object = vobj.Object

    def updateData(self, obj, prop):
        if prop in ("Shape", "SolidComponents", "XRay") and obj.ViewObject is not None:
            self.colour(obj)

    def colour(self, obj):
        solids = obj.Shape.Solids
        comps = list(obj.SolidComponents)
        if len(solids) != len(comps):
            return
        xray = getattr(obj, "XRay", False)
        mats = []
        for s, c in zip(solids, comps):
            see = xray and (c.startswith("roof") or c.startswith("hatch ") and "rib" not in c or
                            (c.startswith("side") or c in ("walls", "doors", "insulation"))
                            and s.BoundBox.YMax <= 1e-6)
            m = App.Material()
            m.DiffuseColor = COLOURS.get(c, PLY)
            m.Transparency = 0.85 if see else 0.0
            mats += [m] * len(s.Faces)
        try:
            obj.ViewObject.ShapeAppearance = mats
        except Exception:
            try:
                obj.ViewObject.DiffuseColor = [m.DiffuseColor for m in mats]
            except Exception:
                pass

    def onChanged(self, vobj, prop):
        pass

    def getIcon(self):
        from .init_gui import ICON
        return ICON

    def dumps(self):
        return None

    def loads(self, state):
        return None


def make_teardrop(chassis_obj, doc=None, name="Teardrop", **values):
    doc = doc or chassis_obj.Document
    obj = doc.addObject("Part::FeaturePython", name)
    TeardropBody(obj)
    obj.Chassis = chassis_obj
    for k, v in values.items():
        setattr(obj, k, v)
    if App.GuiUp:
        ViewProviderTeardrop(obj.ViewObject)
        obj.ViewObject.DisplayMode = "Shaded"  # the curves' facet edges would stripe the skin
    return obj


def export_dxf(obj, path):
    """Write the sheet layout of a teardrop body; returns the report lines."""
    sh, big = obj.Proxy.sheets(obj)
    with open(path, "w") as f:
        f.write(S.dxf(sh))
    return S.report_lines(sh, big, obj.SheetSize)
