"""The stud-framed tiny house in FreeCAD: one object per part.

- TinyHouse (App::FeaturePython): the shared choices (size, roof, wall
  build-up, loft) and the chassis it stands on. It has no shape; it works
  out the layout (tinyhouse.layout) the parts take their place from, the
  height stack-up and the house-wide checks.
- HousePart (Part::FeaturePython): one part (the floor, a wheel well, a
  wall, the roof, the loft), by Role. Delete the parts you don't want,
  add more walls or lofts; each counts on its own in the TrailerCheck.
  A wall with no House is a lone stud wall sized by its own properties,
  for a box caravan or a shed on a flatbed.
- Opening (App::FeaturePython): a door or window. A wall lists its
  openings in Openings; Position is from the wall's start, its Placement
  origin (POSITION_FROM: the left wall from the front, the right wall from
  the rear, the front wall from the right side, the rear wall from the
  left side), Sill above the subfloor.

Every part is built from pieces.Piece prisms, so the check's masses equal
the solids' volumes times their densities.
"""

import FreeCAD as App
import Part

from . import catalogue as K
from . import features as F
from . import framing as Fr
from . import houseparts as H
from . import pieces as P
from . import report
from . import studwall as W
from . import tinyhouse as TH

TYPE_HOUSE = "Trailer::TinyHouse"
TYPE_PART = "Trailer::HousePart"
TYPE_OPENING = "Trailer::Opening"

POSITION_FROM = {
    "Wall left": "the front end",
    "Wall right": "the rear end",
    "Wall front": "the right side",
    "Wall rear": "the left side",
}

#: property -> (TinyHouseParams field, kind, group, doc)
HOUSE_PROPS = [
    ("Length", "length", "Length", "Size", "Over the wall framing; 0 = the chassis box length"),
    ("Width", "width", "Length", "Size", "Over the wall framing"),
    ("XFront", "x_front", "Distance", "Size", "House front from the coupling; negative = the box front"),
    ("EaveHeight", "eave", "Length", "Roof", "Wall height above the subfloor (the low wall of a shed roof)"),
    ("Rise", "rise", "Length", "Roof", "Gable: eaves to ridge. Shed: low side to high side"),
    ("Overhang", "overhang", "Length", "Roof", "Eaves past the wall framing (counts in the width)"),
    ("Rake", "rake", "Length", "Roof", "Roof past the end walls"),
    ("RafterDepth", "rafter_depth", "Length", "Roof", "Rafter depth (2 x 4: 3-1/2 in)"),
    ("Roofing", "roofing", "Length", "Roof", "Steel roofing sheet thickness"),
    ("Stud", "stud", "Length", "Walls", "Stud thickness (in the wall plane)"),
    ("StudDepth", "stud_depth", "Length", "Walls", "Stud depth (wall framing depth)"),
    ("StudSpacing", "stud_spacing", "Length", "Walls", "Stud and rafter spacing"),
    ("Header", "header", "Length", "Walls", "Header depth over doors and windows"),
    ("WallSheathing", "wall_sheathing", "Length", "Walls", "Wall and roof sheathing plywood"),
    ("Cladding", "cladding", "Length", "Walls", "Cladding (siding) as an even layer"),
    ("Lining", "lining", "Length", "Walls", "Interior lining, walls and ceiling; 0 = none"),
    ("JoistDepth", "joist_depth", "Length", "Floor", "Subfloor joist depth"),
    ("JoistSpacing", "joist_spacing", "Length", "Floor", "Subfloor joist spacing"),
    ("FloorSheathing", "floor_sheathing", "Length", "Floor", "Subfloor plywood"),
    ("FinishFloor", "finish", "Length", "Floor", "Finish floor inside the walls; 0 = none"),
    ("WellClearance", "well_clearance", "Length", "Floor", "Tyre to wheel well box, all round"),
    ("Caravan", "caravan", "Bool", "Size", "A box caravan: the tiny house books' checks (mass per length, "
     "brakes, door width) are left out"),
    ("LoftLength", "loft_length", "Length", "Loft", "Along the house; 0 = no loft"),
    ("LoftAtFront", "loft_at_front", "Bool", "Loft", "Loft at the front end, else at the rear"),
    ("RoomUnderLoft", "room_under", "Length", "Loft", "Finished floor to the loft joists"),
    ("LoftGuard", "loft_guard", "Distance", "Loft",
     "Guard rail height on the loft's open side; negative = the least the IRC tiny house appendix asks; 0 = none"),
    ("LoftAccess", "loft_access", "Length", "Loft", "Gap in the guard for the stairs or ladder; 0 = none"),
    ("DormerStart", "dormer_start", "Length", "Dormer", "Shed dormer (gable roofs) from here along the house"),
    ("DormerEnd", "dormer_end", "Length", "Dormer", "... to here (the house length: through the end wall)"),
    ("DormerEave", "dormer_eave", "Length", "Dormer", "Raised side wall's height above the subfloor"),
    ("Lift", "lift", "Length", "Lifting roof", "How far a lifting roof rises (makers: 400 to 550 mm)"),
    ("RoofRaised", "roof_raised", "Bool", "Lifting roof",
     "Camp state: the roof up. The trailer check always counts it lowered"),
    ("LiftUnits", "lift_units", "Integer", "Lifting roof", "Gas struts or actuators, in pairs; 0 = 4 struts or 2 "
     "actuators"),
    ("LiftForce", "lift_force", "Float", "Lifting roof", "N a strut or actuator; 0 = not given"),
    ("StandingHeight", "standing", "Length", "Lifting roof", "Floor to the roof, raised, that you want"),
]
HOUSE_ENUMS = [
    ("RoofType", "roof", H.ROOFS, "Roof",
     "Gable: two slopes. Shed: one slope across, high side right. Gambrel: two slopes each side. "
     "Arched: a circle through the eaves"),
    ("LoftAccessSide", "loft_access_side", ["auto", "left", "right", "middle"], "Loft",
     "Where the guard's gap is; auto: a shed roof's high side, else left"),
    ("DormerSide", "dormer_side", ["none", "left", "right", "both"], "Dormer",
     "Shed dormer on a gable roof: from the ridge down to a raised side wall"),
    ("LiftMechanism", "lift_mechanism", ["Gas struts", "Actuators", "Scissors"], "Lifting roof",
     "Gas struts or electric actuators at the corners, or a scissor along each side"),
    ("CladdingMaterial", "cladding_material", ["cedar", "larch", "spruce", "pine", "aluminium"], "Materials",
     "Siding (aluminium: a caravan's sheet skin)"),
    ("LiningMaterial", "lining_material", ["pine", "spruce", "spruce_plywood", "birch_plywood"], "Materials",
     "Wall and ceiling lining"),
    ("Insulation", "insulation", ["xps", "none"], "Materials", "Foam in floor, walls and roof"),
    ("Timber", "timber", ["spruce", "pine", "softwood"], "Materials", "Framing"),
]

#: lone wall: property -> (StudWallParams field, kind, group, doc)
WALL_PROPS = [
    ("WallLength", "length", "Length", "Lone wall", "Length (only without a House)"),
    ("WallHeight", "height", "Length", "Lone wall", "Height (only without a House)"),
    ("WallRise", "rise", "Length", "Lone wall", "Gable or shed rise above the height (only without a House)"),
]

COLOURS = {
    "framing": (0.6, 0.42, 0.25), "floor framing": (0.6, 0.42, 0.25), "roof framing": (0.6, 0.42, 0.25),
    "insulation": (0.95, 0.75, 0.8), "sheathing": (0.86, 0.74, 0.55), "floor": (0.86, 0.74, 0.55),
    "roof": (0.86, 0.74, 0.55), "cladding": (0.55, 0.36, 0.24), "lining": (0.93, 0.85, 0.68),
    "roofing": (0.35, 0.38, 0.42), "floor finish": (0.7, 0.5, 0.3), "windows": (0.55, 0.75, 0.9), "doors": (0.35, 0.22, 0.14),
    "wheel wells": (0.75, 0.65, 0.5), "loft": (0.8, 0.62, 0.4), "loft guard": (0.45, 0.3, 0.18),
    "stairs": (0.82, 0.68, 0.48), "ladder": (0.45, 0.3, 0.18), "kitchen": (0.9, 0.88, 0.82),
    "furniture": (0.78, 0.7, 0.55), "porch deck": (0.62, 0.45, 0.3), "porch frame": (0.5, 0.36, 0.22),
    "roof deck": (0.62, 0.45, 0.3), "roof deck guard": (0.45, 0.3, 0.18),
    "fabric": (0.82, 0.78, 0.66), "mechanism": (0.25, 0.25, 0.28), "metal skin": (0.78, 0.8, 0.82),
}
SEE_THROUGH = ("cladding", "metal skin", "sheathing", "lining", "roofing", "roof", "insulation")


def _val(v, kind):
    if kind in ("Length", "Distance"):
        return float(v.Value) if hasattr(v, "Value") else float(v)
    if kind == "Bool":
        return bool(v)
    if kind == "Integer":
        return int(v)
    return float(v)


def piece_solid(pc):
    """A FreeCAD solid of a Piece, in its part's own coordinates."""
    def vec(u, v, w):
        return App.Vector(*P.to3d(pc.plane, u, v, w))

    def wire(poly):
        vs = [vec(u, v, pc.y0) for u, v in poly]
        return Part.makePolygon(vs + [vs[0]])

    face = Part.Face(wire(pc.poly))
    for h in pc.holes:
        face = face.cut(Part.Face(wire(h)))
    d = vec(0, 0, pc.y1) - vec(0, 0, pc.y0)
    return face.extrude(d)


def placement(pose):
    return App.Placement(App.Vector(pose.x, pose.y, pose.z), App.Rotation(App.Vector(0, 0, 1), pose.yaw))


# ------------------------------------------------------------------ house


def house_params(obj):
    hp = TH.TinyHouseParams()
    for prop, field, kind, _g, _d in HOUSE_PROPS:
        setattr(hp, field, _val(getattr(obj, prop), kind))
    for prop, field, _v, _g, _d in HOUSE_ENUMS:
        v = getattr(obj, prop)
        setattr(hp, field, "" if v == "none" else v)
    return hp


def house_parts(house):
    """HousePart objects that take their place from this house."""
    return [o for o in house.InList if F.is_type(o, TYPE_PART) and o.House == house]


def openings_of(wall):
    out = []
    for o in getattr(wall, "Openings", []) or []:
        if not F.is_type(o, TYPE_OPENING):
            continue
        mass = o.Mass if o.Mass > 0 else None
        prod = getattr(o, "Product", "none")
        if mass is None and prod != "none":
            mass = K.item(prod).mass
        out.append(Fr.Opening(o.Position.Value, o.Sill.Value if o.Kind == "window" else 0.0, o.Width.Value,
                              o.Height.Value, o.Kind, o.Header.Value, o.Label, mass))
    return out


def house_layout(house, built=False, travel=False):
    """The house's layout; travel=True lowers a lifting roof (the check's state)."""
    hp = house_params(house)
    if travel:
        hp.roof_raised = False
    hp.openings = {}
    for part in house_parts(house):
        if part.Role in TH.WALLS:
            hp.openings[part.Role] = hp.openings.get(part.Role, []) + openings_of(part)
    cm = F.C.build(F.chassis_params(house.Chassis))
    return TH.build(hp, cm) if built else TH.layout(hp, cm)


class TinyHouse:
    TYPE = TYPE_HOUSE

    def __init__(self, obj):
        obj.Proxy = self
        self.setup(obj)

    def setup(self, obj):
        d = TH.TinyHouseParams()
        F._add(obj, "App::PropertyLink", "Chassis", "Trailer", "The chassis the house stands on")
        for prop, field, kind, group, doc in HOUSE_PROPS:
            F._add(obj, "App::Property" + kind, prop, group, doc, getattr(d, field))
        for prop, field, vals, group, doc in HOUSE_ENUMS:
            if prop not in obj.PropertiesList:
                obj.addProperty("App::PropertyEnumeration", prop, group, doc)
                setattr(obj, prop, vals)
                setattr(obj, prop, getattr(d, field) or "none")
            elif list(obj.getEnumerationsOfProperty(prop)) != list(vals):
                cur = getattr(obj, prop)
                setattr(obj, prop, vals)
                if cur in vals:
                    setattr(obj, prop, cur)
        F._add(obj, "App::PropertyString", "StackUp", "Result", "Height stack-up", readonly=True)
        F._add(obj, "App::PropertyString", "Findings", "Result", "House checks", readonly=True)

    def onDocumentRestored(self, obj):
        self.setup(obj)

    def execute(self, obj):
        if obj.Chassis is None:
            obj.Findings = "No chassis linked"
            return
        lay = house_layout(obj)
        obj.StackUp = "\n".join(f"{label}: {v:.0f} mm" for label, v in lay.stack)
        obj.Findings = "\n".join(f"[{f.level}] {f.text}" for f in lay.findings)

    def findings(self, obj):
        """House-wide checks for the TrailerCheck (it asks every linked part)."""
        if obj.Chassis is None:
            return []
        lay = house_layout(obj)
        out = list(lay.findings)
        cm = F.C.build(F.chassis_params(obj.Chassis))
        total = sum(i.mass for i in cm.mass_items)
        for part in house_parts(obj):
            total += sum(i.mass for i in part.Proxy.mass_items(part))
        if not lay.params.caravan:
            out.append(TH.mass_per_length_finding(total, lay.length))
        return out

    def mass_items(self, obj):
        return []  # the parts count themselves

    def extent(self, obj):
        return None

    def dumps(self):
        return None

    def loads(self, state):
        return None


# ------------------------------------------------------------------ parts


class HousePart:
    TYPE = TYPE_PART

    def __init__(self, obj):
        obj.Proxy = self
        self.setup(obj)

    def setup(self, obj):
        F._add(obj, "App::PropertyLink", "House", "Trailer",
               "The tiny house this part takes its size and place from (empty: a lone wall)")
        if "Role" not in obj.PropertiesList:
            obj.addProperty("App::PropertyEnumeration", "Role", "Trailer", "Which part of the house")
            obj.Role = TH.ROLES
        F._add(obj, "App::PropertyLinkList", "Openings", "Wall", "Doors and windows in this wall")
        sw = W.StudWallParams()
        for prop, field, kind, group, doc in WALL_PROPS:
            F._add(obj, "App::Property" + kind, prop, group, doc, getattr(sw, field))
        if "WallTop" not in obj.PropertiesList:
            obj.addProperty("App::PropertyEnumeration", "WallTop", "Lone wall", "Top of a lone wall")
            obj.WallTop = W.TOPS
        F._add(obj, "App::PropertyFloat", "PartMass", "Result", "kg", readonly=True)
        F._add(obj, "App::PropertyString", "Findings", "Result", "Part checks", readonly=True)
        F._add(obj, "App::PropertyStringList", "SolidComponents", "Result", "Component of each solid")
        obj.setEditorMode("SolidComponents", 2)
        F._add(obj, "App::PropertyBool", "XRay", "View", "Facing layers see-through, to look at the framing")

    def onDocumentRestored(self, obj):
        self.setup(obj)

    def placed(self, obj, travel=False):
        """The PlacedPart with its model built, or None; travel=True lowers
        a lifting roof."""
        if obj.House is None:
            if obj.Role not in TH.WALLS:
                return None
            p = W.StudWallParams(length=obj.WallLength.Value, height=obj.WallHeight.Value, top=obj.WallTop,
                                 rise=obj.WallRise.Value, openings=openings_of(obj), name=obj.Label)
            pp = TH.PlacedPart(obj.Role, p, None)
        else:
            lay = house_layout(obj.House, travel=travel)
            pp = lay.parts.get(obj.Role)
            if pp is None:
                return None
            if obj.Role in TH.WALLS:
                pp.params.openings = openings_of(obj)
                pp.params.name = obj.Label
        pp.model = TH.build_part(pp)
        return pp

    def execute(self, obj):
        pp = self.placed(obj)
        if pp is None:
            obj.Shape = Part.Shape()
            obj.Findings = "No house linked, or the house has no such part (no loft, no wheel wells)"
            return
        solids = [piece_solid(pc) for pc in pp.model.pieces]
        shape = Part.makeCompound(solids)
        if pp.pose is not None:
            pl = placement(pp.pose)
            if not obj.Placement.isSame(pl, 1e-9):
                obj.Placement = pl
        shape.Placement = obj.Placement
        obj.Shape = shape
        obj.SolidComponents = [pc.component for pc in pp.model.pieces]
        obj.PartMass = pp.model.mass
        obj.Findings = "\n".join(f"[{f.level}] {f.text}" for f in pp.model.findings)

    def _xf(self, obj):
        pl = obj.Placement
        return lambda c: tuple(pl.multVec(App.Vector(*c)))

    def mass_items(self, obj):
        pp = self.placed(obj, travel=True)
        if pp is None:
            return []
        return P.mass_items(pp.model.pieces, prefix=obj.Label + ": ", group=obj.Label,
                            transform=self._xf(obj))

    def extent(self, obj):
        pp = self.placed(obj, travel=True)
        if pp is None:
            return None
        e = P.extent(pp.model.pieces, transform=self._xf(obj))
        return report.Extent(*e) if e else None

    def findings(self, obj):
        pp = self.placed(obj, travel=True)
        return pp.model.findings if pp else []

    def model(self, obj):
        pp = self.placed(obj)
        return pp.model if pp else None

    def dumps(self):
        return None

    def loads(self, state):
        return None


class ViewProviderPart:
    """Colours each solid by its component; XRay shows the framing."""

    def __init__(self, vobj):
        vobj.Proxy = self

    def attach(self, vobj):
        self.Object = vobj.Object

    def updateData(self, obj, prop):
        if prop in ("Shape", "SolidComponents", "XRay") and obj.ViewObject is not None:
            colour(obj, COLOURS)

    def onChanged(self, vobj, prop):
        pass

    def getIcon(self):
        from .init_gui import ICON
        return ICON

    def dumps(self):
        return None

    def loads(self, state):
        return None


def colour(obj, table, see=SEE_THROUGH):
    solids = obj.Shape.Solids
    comps = list(obj.SolidComponents)
    if len(solids) != len(comps):
        return
    xray = getattr(obj, "XRay", False)
    mats = []
    for s, c in zip(solids, comps):
        m = App.Material()
        m.DiffuseColor = table.get(c, (0.8, 0.7, 0.5))
        m.Transparency = 0.85 if xray and c in see else 0.0
        mats += [m] * len(s.Faces)
    try:
        obj.ViewObject.ShapeAppearance = mats
    except Exception:
        try:
            obj.ViewObject.DiffuseColor = [m.DiffuseColor for m in mats]
        except Exception:
            pass


# --------------------------------------------------------------- openings


class Opening:
    TYPE = TYPE_OPENING

    def __init__(self, obj):
        obj.Proxy = self
        self.setup(obj)

    def setup(self, obj):
        if "Kind" not in obj.PropertiesList:
            obj.addProperty("App::PropertyEnumeration", "Kind", "Opening", "Door (from the floor) or window")
            obj.Kind = ["window", "door"]
        for prop, val, doc in [("Position", 1000.0, "From the wall's start (see the wall's Role)"),
                               ("Sill", 900.0, "Window: rough opening bottom above the subfloor"),
                               ("Width", 30 * TH.IN, "Rough opening width"),
                               ("Height", 42 * TH.IN, "Rough opening height"),
                               ("Header", 5.5 * TH.IN, "Header depth over it")]:
            F._add(obj, "App::PropertyLength" if prop != "Position" else "App::PropertyDistance", prop,
                   "Opening", doc, val)
        F._add(obj, "App::PropertyFloat", "Mass", "Opening",
               "kg of the door or window unit; 0 = the Product's, or an estimate from the wall (flagged)",
               0.0)
        keys = ["none"] + [it.key for it in K.ITEMS if it.category == "Windows and doors"]
        if "Product" not in obj.PropertiesList:
            obj.addProperty("App::PropertyEnumeration", "Product", "Opening",
                            "A catalogue window or door: its mass is used when Mass is 0")
            obj.Product = keys

    def onDocumentRestored(self, obj):
        self.setup(obj)

    def execute(self, obj):
        pass

    def dumps(self):
        return None

    def loads(self, state):
        return None


def make_opening(doc, kind="window", position=1000.0, sill=900.0, width=762.0, height=1067.0, header=139.7,
                 mass=0.0, name="Window"):
    obj = doc.addObject("App::FeaturePython", name)
    Opening(obj)
    obj.Kind = kind
    obj.Position = position
    obj.Sill = sill
    obj.Width = width
    obj.Height = height
    obj.Header = header
    obj.Mass = mass
    if App.GuiUp:
        obj.ViewObject.Proxy = 0
    return obj


def make_part(doc, role, house=None, name=None, **values):
    obj = doc.addObject("Part::FeaturePython", name or role.replace(" ", ""))
    HousePart(obj)
    obj.Role = role
    obj.House = house
    obj.Label = name or role
    for k, v in values.items():
        setattr(obj, k, v)
    if App.GuiUp:
        ViewProviderPart(obj.ViewObject)
    return obj


def make_house(chassis_obj, doc=None, openings=True, **values):
    """A tiny house object and one part per role (wheel wells and loft
    only when the layout has them), with the default doors and windows.
    Returns (house, parts, openings)."""
    doc = doc or chassis_obj.Document
    house = doc.addObject("App::FeaturePython", "TinyHouse")
    TinyHouse(house)
    house.Chassis = chassis_obj
    for k, v in values.items():
        setattr(house, k, v)
    if App.GuiUp:
        house.ViewObject.Proxy = 0
    lay = house_layout(house)
    parts, ops = [], []
    hp = lay.params
    front = hp.stud_depth + hp.lining + hp.loft_length if hp.loft_length > 0 and hp.loft_at_front else 0.0
    front = max(front, lay.upper)
    wells = lay.well_spans
    defaults = TH.default_openings(lay.length, hp.width - 2 * hp.stud_depth, hp.eave, front, wells, lay.step,
                                   lay.upper) \
        if openings else {}
    for role in TH.ROLES:
        if role not in lay.parts:
            continue
        part = make_part(doc, role, house)
        mine = []
        for o in defaults.get(role, []):
            op = make_opening(doc, o.kind, o.u, o.v, o.width, o.height, o.header, 0.0, o.name)
            mine.append(op)
        if mine:
            part.Openings = mine
            ops += mine
        parts.append(part)
    return house, parts, ops


def bill(parts):
    """Bill of materials over HousePart objects: timber lengths by section,
    sheet parts and masses by component. Returns text lines."""
    from collections import defaultdict
    timber = defaultdict(float)
    count = defaultdict(int)
    sheets = defaultdict(float)
    comps = defaultdict(float)
    for part in parts:
        m = part.Proxy.model(part)
        if m is None:
            continue
        for t in m.timber:
            key = (t.material, round(t.section[0], 1), round(t.section[1], 1))
            timber[key] += t.length
            count[key] += 1
        for fp in m.flat:
            sheets[(fp.material, fp.thickness)] += abs(P.G.area(fp.outline)) * fp.count / 1e6
        for pc in m.pieces:
            comps[pc.component] += pc.mass
    lines = ["Timber (sawn lengths, before waste):"]
    for (mat, a, b), L in sorted(timber.items()):
        lines.append(f"  {P.label(mat)} {a:g} x {b:g} mm: {count[(mat, a, b)]} pieces, {L / 1000:.1f} m")
    lines.append("Sheet parts (area, before nesting):")
    for (mat, t), a in sorted(sheets.items()):
        lines.append(f"  {P.label(mat)} {t:g} mm: {a:.1f} m2")
    lines.append("Mass by component:")
    for c, mass in sorted(comps.items(), key=lambda kv: -kv[1]):
        lines.append(f"  {c}: {mass:.1f} kg")
    lines.append(f"  total: {sum(comps.values()):.1f} kg")
    return lines
