"""Parametric FreeCAD objects.

Three objects, kept apart so the dependency graph never loops (the trap
that broke FreeCAD-Timber, see FreeCAD-Mortise's notes):

- TrailerChassis: the frame, axles, wheels and coupling. Its Shape is the
  chassis; its parameters are the chassis.ChassisParams fields.
- PointMass: a mass at a point (water, battery, gear, people's luggage),
  drawn as a small sphere at its Placement.
- TrailerCheck: links one chassis and any parts (its own PointMasses, the
  body generators' objects, or any solid in the document with a material),
  sums them, and runs the checks of the chosen country. Nothing links back
  to the check, so bodies may depend on the chassis freely.

Coordinates are the document's own: x rearward from the coupling at the
origin, y to the right, z up from the road (see __init__.py). Keep the
chassis at the origin.
"""

import FreeCAD as App
import Part

from . import chassis as C
from . import report, rules
from .massmodel import PAYLOAD, UNLADEN, MassItem

TYPE_CHASSIS = "Trailer::Chassis"
TYPE_POINT = "Trailer::PointMass"
TYPE_CHECK = "Trailer::Check"

BRAKES = ["None", "Overrun", "Electric"]
CATEGORIES = ["Unladen", "Payload"]
DEFAULT_DENSITY = 1000.0  # kg/m3, assumed for parts with no material (flagged)


def is_type(obj, type_name):
    return getattr(getattr(obj, "Proxy", None), "TYPE", None) == type_name


def _add(obj, kind, name, group, doc, value=None, readonly=False):
    if name not in obj.PropertiesList:
        obj.addProperty(kind, name, group, doc)
        if value is not None:
            setattr(obj, name, value)
    if readonly:
        obj.setEditorMode(name, 1)


# --------------------------------------------------------------------------
# Chassis
# --------------------------------------------------------------------------

#: property name -> (ChassisParams field, kind, group, doc)
CHASSIS_PROPS = [
    ("BoxLength", "box_length", "Length", "Frame", "Frame box length, front to rear"),
    ("BoxWidth", "box_width", "Length", "Frame", "Frame box width over the rails"),
    ("DrawbarLength", "drawbar_length", "Length", "Frame", "Coupling point to the front of the box"),
    ("SectionHeight", "section_height", "Length", "Frame", "Rectangular hollow section height"),
    ("SectionWidth", "section_width", "Length", "Frame", "Rectangular hollow section width"),
    ("SectionWall", "section_wall", "Length", "Frame", "Rectangular hollow section wall"),
    ("CrossmemberSpacing", "crossmember_spacing", "Length", "Frame", "Largest gap between crossmembers"),
    ("FrameTop", "frame_top", "Length", "Frame", "Top of the frame above the road"),
    ("AxleCount", "axle_count", "Integer", "Axles", "Number of axles"),
    ("AxleSpacing", "axle_spacing", "Length", "Axles", "Distance between axles of a group"),
    ("AxleX", "axle_x", "Length", "Axles", "Axle group centre behind the coupling; 0 = 60 % of the box"),
    ("AxleRating", "axle_rating", "Float", "Axles", "Rated load per axle, kg"),
    ("RunningGearMass", "running_gear_mass", "Float", "Axles",
     "Mass per axle with hubs, wheels and tyres, kg (estimate until replaced)"),
    ("WheelDiameter", "wheel_diameter", "Length", "Axles", "Tyre outer diameter"),
    ("WheelWidth", "wheel_width", "Length", "Axles", "Tyre width"),
    ("WheelsOutside", "wheels_outside", "Bool", "Axles", "Wheels outside the frame (fenders)"),
    ("WheelClearance", "wheel_clearance", "Length", "Axles", "Frame side to tyre, wheels outside"),
    ("CouplingHeight", "coupling_height", "Length", "Coupling", "Ball centre above the road (gooseneck: the "
                                                                "ball in the truck bed)"),
    ("NeckAhead", "neck_ahead", "Length", "Coupling", "Gooseneck: upper deck ahead of the pin"),
    ("NeckRise", "neck_rise", "Length", "Coupling", "Gooseneck: upper deck frame above the main frame"),
    ("FittingsMass", "fittings_mass", "Float", "Coupling",
     "Coupling head, jockey wheel, lights, kg (estimate until replaced)"),
    ("CouplingRating", "coupling_rating", "Float", "Coupling", "Trailer coupling's rated vertical load, kg"),
    ("GrossRating", "gross_rating", "Float", "Ratings", "Trailer's rated maximum mass (its plate), kg"),
]


def chassis_params(obj):
    p = C.ChassisParams()
    for prop, field, kind, _g, _d in CHASSIS_PROPS:
        v = getattr(obj, prop)
        if kind == "Length":
            v = float(v.Value) if hasattr(v, "Value") else float(v)
        elif kind == "Integer":
            v = int(v)
        elif kind == "Bool":
            v = bool(v)
        else:
            v = float(v)
        setattr(p, field, v)
    p.drawbar_style = obj.DrawbarStyle
    p.coupling = getattr(obj, "Coupling", C.BALL)
    p.brakes = obj.Brakes
    p.frame_material = obj.FrameMaterial
    return p


def _tube(m):
    """A rectangular hollow section along a member's centre line."""
    v0, v1 = App.Vector(*m.p0), App.Vector(*m.p1)
    d = v1 - v0
    L = d.Length
    outer = Part.makeBox(L, m.width, m.height, App.Vector(0, -m.width / 2, -m.height / 2))
    t = m.wall
    if t > 0 and m.width > 2 * t and m.height > 2 * t:
        inner = Part.makeBox(L + 2, m.width - 2 * t, m.height - 2 * t,
                             App.Vector(-1, -(m.width - 2 * t) / 2, -(m.height - 2 * t) / 2))
        outer = outer.cut(inner)
    outer.Placement = App.Placement(v0, App.Rotation(App.Vector(1, 0, 0), d))
    return outer


def chassis_shapes(model):
    """{name: shape} for every chassis part."""
    p = model.params
    out = {}
    for m in model.members:
        out[m.name] = _tube(m)
    for k, w in enumerate(model.wheels):
        out[f"Wheel {k + 1}"] = Part.makeCylinder(w.diameter / 2, w.width,
                                                  App.Vector(w.x, w.y - w.width / 2, w.z),
                                                  App.Vector(0, 1, 0))
    beam = 50.0
    half = model.track / 2 - p.wheel_width / 2
    for k, x in enumerate(model.axle_xs):
        out[f"Axle {k + 1}"] = Part.makeBox(beam, 2 * half, beam,
                                            App.Vector(x - beam / 2, -half, p.wheel_diameter / 2 - beam / 2))
    zc = p.frame_top - p.section_height / 2
    if p.gooseneck:  # the coupler socket at the foot of the tube
        out["Coupling"] = Part.makeCylinder(45, 90, App.Vector(0, 0, p.coupling_height - 20))
        return out
    head = Part.makeBox(300, 90, 70, App.Vector(-60, -45, p.coupling_height - 35))
    if abs(zc - p.coupling_height) > 1:
        lo, hi = sorted((zc, p.coupling_height))
        head = head.fuse(Part.makeBox(60, 60, hi - lo, App.Vector(180, -30, lo)))
    out["Coupling"] = head.fuse(Part.makeSphere(25, App.Vector(0, 0, p.coupling_height)))
    return out


class TrailerChassis:
    TYPE = TYPE_CHASSIS

    def __init__(self, obj):
        obj.Proxy = self
        self.setup(obj)

    def setup(self, obj):
        d = C.ChassisParams()
        for prop, field, kind, group, doc in CHASSIS_PROPS:
            _add(obj, "App::Property" + kind, prop, group, doc, getattr(d, field))
        if "DrawbarStyle" not in obj.PropertiesList:
            obj.addProperty("App::PropertyEnumeration", "DrawbarStyle", "Frame", "Drawbar shape")
            obj.DrawbarStyle = C.DRAWBAR_STYLES
            obj.DrawbarStyle = d.drawbar_style
        if "Coupling" not in obj.PropertiesList:
            obj.addProperty("App::PropertyEnumeration", "Coupling", "Coupling",
                            "Ball (bumper pull, drawbar) or gooseneck (a raised neck over the truck bed; "
                            "DrawbarLength is then the pin to the box front)")
            obj.Coupling = C.COUPLINGS
            obj.Coupling = d.coupling
        if "FrameMaterial" not in obj.PropertiesList:
            obj.addProperty("App::PropertyEnumeration", "FrameMaterial", "Frame", "Frame material")
            obj.FrameMaterial = ["steel", "aluminium"]
            obj.FrameMaterial = d.frame_material
        if "Brakes" not in obj.PropertiesList:
            obj.addProperty("App::PropertyEnumeration", "Brakes", "Ratings", "Trailer brakes")
            obj.Brakes = BRAKES
            obj.Brakes = d.brakes
        _add(obj, "App::PropertyFloat", "FrameMass", "Result", "Frame mass, kg", readonly=True)
        _add(obj, "App::PropertyString", "Warnings", "Result", "Geometry warnings", readonly=True)

    def onDocumentRestored(self, obj):
        self.setup(obj)

    def model(self, obj):
        return C.build(chassis_params(obj))

    def execute(self, obj):
        m = self.model(obj)
        obj.Shape = Part.makeCompound(list(chassis_shapes(m).values()))
        obj.FrameMass = m.frame_mass
        obj.Warnings = "; ".join(m.warnings)

    def dumps(self):
        return None

    def loads(self, state):
        return None


def make_chassis(doc=None, name="Chassis", **values):
    doc = doc or App.ActiveDocument or App.newDocument("Trailer")
    obj = doc.addObject("Part::FeaturePython", name)
    TrailerChassis(obj)
    for k, v in values.items():
        setattr(obj, k, v)
    if App.GuiUp:
        obj.ViewObject.Proxy = 0
        obj.ViewObject.ShapeColor = (0.25, 0.25, 0.28)
    return obj


# --------------------------------------------------------------------------
# Point mass
# --------------------------------------------------------------------------


class PointMass:
    TYPE = TYPE_POINT

    def __init__(self, obj):
        obj.Proxy = self
        self.setup(obj)

    def setup(self, obj):
        _add(obj, "App::PropertyFloat", "Mass", "Mass", "Mass, kg", 10.0)
        if "Category" not in obj.PropertiesList:
            obj.addProperty("App::PropertyEnumeration", "Category", "Mass",
                            "Unladen: part of the trailer in running order. Payload: water, gear, food")
            obj.Category = CATEGORIES
            obj.Category = "Payload"
        _add(obj, "App::PropertyString", "Note", "Mass", "Where the number comes from")

    def onDocumentRestored(self, obj):
        self.setup(obj)

    def execute(self, obj):
        r = max(30.0, min(150.0, 40.0 * max(obj.Mass, 0.1) ** (1 / 3)))
        s = Part.makeSphere(r)
        s.Placement = obj.Placement
        obj.Shape = s

    def mass_items(self, obj):
        b = obj.Placement.Base
        return [MassItem(obj.Label, float(obj.Mass), b.x, b.y, b.z,
                         PAYLOAD if obj.Category == "Payload" else UNLADEN,
                         "payload" if obj.Category == "Payload" else "systems", obj.Note)]

    def dumps(self):
        return None

    def loads(self, state):
        return None


def make_point_mass(doc=None, name="PointMass", mass=10.0, position=(0, 0, 0), category="Payload",
                    note=""):
    doc = doc or App.ActiveDocument
    obj = doc.addObject("Part::FeaturePython", name)
    PointMass(obj)
    obj.Mass = mass
    obj.Category = category
    obj.Note = note
    obj.Placement.Base = App.Vector(*position)
    if App.GuiUp:
        obj.ViewObject.Proxy = 0
        obj.ViewObject.ShapeColor = (0.85, 0.45, 0.1) if category == "Payload" else (0.2, 0.5, 0.85)
    return obj


# --------------------------------------------------------------------------
# Mass of any object
# --------------------------------------------------------------------------


def _density_of(obj):
    """(kg/m3, source) from a part's ShapeMaterial, or the default."""
    mat = getattr(obj, "ShapeMaterial", None)
    if mat is None or mat.Name == "Default":
        # FreeCAD's "Default" material is 1e-9 kg/mm3 = 1 kg/m3: no real density.
        return DEFAULT_DENSITY, "no material set: 1000 kg/m3 assumed"
    try:
        q = App.Units.Quantity(mat.PhysicalProperties.get("Density"))
        dens = q.getValueAs("kg/m^3").Value
    except Exception:
        return DEFAULT_DENSITY, "material without density: 1000 kg/m3 assumed"
    return dens, f"FreeCAD material {mat.Name}"


def mass_items_of(obj):
    """MassItems for a linked part: its own method, else its solid and material."""
    prox = getattr(obj, "Proxy", None)
    if prox is not None and hasattr(prox, "mass_items"):
        return prox.mass_items(obj)
    shape = getattr(obj, "Shape", None)
    if shape is None or shape.isNull() or shape.Volume <= 0:
        return []
    dens, src = _density_of(obj)
    items = []
    for k, s in enumerate(shape.Solids or [shape]):
        c = s.CenterOfMass if hasattr(s, "CenterOfMass") else s.BoundBox.Center
        cat = PAYLOAD if getattr(obj, "TrailerPayload", False) else UNLADEN
        note = ("estimate: " + src) if "assumed" in src else src
        items.append(MassItem(obj.Label if len(shape.Solids) <= 1 else f"{obj.Label} {k + 1}",
                              s.Volume * dens * 1e-9, c.x, c.y, c.z, cat, "body", note))
    return items


def extent_of(objs):
    bb = None
    own = []
    for o in objs:
        if is_type(o, TYPE_POINT):
            continue
        prox = getattr(o, "Proxy", None)
        if prox is not None and hasattr(prox, "extent"):
            # Bodies with moving parts give their travel-state extent.
            e = prox.extent(o)
            if e is not None:
                own.append(e)
            continue
        s = getattr(o, "Shape", None)
        if s is None or s.isNull():
            continue
        bb = s.BoundBox if bb is None else bb.united(s.BoundBox)
    if bb is not None:
        own.append(report.Extent(bb.XMin, bb.XMax, max(abs(bb.YMin), abs(bb.YMax)), bb.ZMax))
    if not own:
        return None
    return report.Extent(min(e.xmin for e in own), max(e.xmax for e in own),
                         max(e.half_width for e in own), max(e.zmax for e in own))


def body_findings(objs):
    """(label, findings) of linked parts that check themselves (bodies)."""
    out = []
    for o in objs:
        prox = getattr(o, "Proxy", None)
        if prox is not None and hasattr(prox, "findings"):
            out.append((o.Label, prox.findings(o)))
    return out


# --------------------------------------------------------------------------
# Check
# --------------------------------------------------------------------------

TOW_PROPS = [
    ("TowKerbMass", "kerb_mass", "Kerb mass (in running order), kg"),
    ("TowGrossMass", "gross_mass", "Maximum permitted mass, kg"),
    ("TowMaxBraked", "max_braked", "Maximum braked trailer, kg (registration document)"),
    ("TowMaxUnbraked", "max_unbraked", "Maximum unbraked trailer, kg"),
    ("TowMaxNose", "max_nose", "Rated coupling (nose) load, kg"),
    ("TowWidth", "width", "Body width, mm"),
    ("TowLengthToBall", "length_to_ball", "Front of the car to the ball centre, mm"),
    ("TowCabToPin", "cab_to_pin", "Gooseneck: ball to the back of the cab, mm; 0 = not checked"),
    ("TowBedRailHeight", "bed_rail_height", "Gooseneck: truck bed rails above the road, mm; 0 = not checked"),
]


class TrailerCheck:
    TYPE = TYPE_CHECK

    def __init__(self, obj):
        obj.Proxy = self
        self.setup(obj)

    def setup(self, obj):
        _add(obj, "App::PropertyLink", "Chassis", "Trailer", "The chassis")
        _add(obj, "App::PropertyLinkList", "Parts", "Trailer",
             "Everything on the chassis: point masses, body parts, any solid with a material")
        ids = list(rules.profiles())
        if "Profile" not in obj.PropertiesList:
            obj.addProperty("App::PropertyEnumeration", "Profile", "Rules", "Country or state")
            obj.Profile = ids
            obj.Profile = "SE" if "SE" in ids else ids[0]
        elif list(obj.getEnumerationsOfProperty("Profile")) != ids:
            cur = obj.Profile
            obj.Profile = ids
            if cur in ids:
                obj.Profile = cur
        _add(obj, "App::PropertyStringList", "AlsoCheck", "Rules",
             "More countries to check the same design against, by profile id (e.g. DE, GB): "
             "for a trailer that will travel")
        d = rules.TowVehicle()
        for prop, field, doc in TOW_PROPS:
            _add(obj, "App::PropertyFloat", prop, "Tow vehicle", doc, getattr(d, field))
        for prop, doc in [("UnladenMass", "kg"), ("LadenMass", "kg"), ("NoseLoad", "Laden, kg"),
                          ("NoseFraction", "Laden nose load / laden mass, %"),
                          ("AxleLoad", "Laden, per axle, kg")]:
            _add(obj, "App::PropertyFloat", prop, "Result", doc, readonly=True)
        _add(obj, "App::PropertyString", "Status", "Result", "Failures and warnings", readonly=True)
        _add(obj, "App::PropertyString", "Report", "Result", "Full report", readonly=True)
        obj.setEditorMode("Report", 2)

    def onDocumentRestored(self, obj):
        self.setup(obj)

    def tow(self, obj):
        t = rules.TowVehicle()
        for prop, field, _doc in TOW_PROPS:
            setattr(t, field, float(getattr(obj, prop)))
        return t

    def analysis(self, obj):
        if obj.Chassis is None:
            return None, None, None
        model = C.build(chassis_params(obj.Chassis))
        items = []
        for o in obj.Parts:
            items.extend(mass_items_of(o))
        prof = rules.profiles().get(obj.Profile)
        tow = self.tow(obj)
        a = report.analyse(model, items, extent_of(obj.Parts), prof, tow)
        return a, prof, tow

    def execute(self, obj):
        a, prof, tow = self.analysis(obj)
        if a is None:
            obj.Status = "No chassis linked"
            return
        d = a.design
        obj.UnladenMass = a.unladen.mass
        obj.LadenMass = a.laden.mass
        obj.NoseLoad = d.nose_laden
        obj.NoseFraction = a.loads_laden.nose_fraction * 100
        obj.AxleLoad = max(d.axle_loads) if d.axle_loads else 0.0
        fails = sum(1 for f in a.findings if f.level == rules.FAIL)
        warns = sum(1 for f in a.findings if f.level == rules.WARN)
        text = report.text(a, prof, tow)
        for label, found in body_findings(obj.Parts):
            if not found:
                continue
            fails += sum(f.level == rules.FAIL for f in found)
            warns += sum(f.level == rules.WARN for f in found)
            text += f"\n\nBody checks, {label}:\n" + "\n".join(report.finding_lines(found))
        try:
            from . import interference
            clash = interference.keepout_hits([o for o in obj.Parts if o is not None])
        except Exception as e:  # geometry trouble must not stop the check
            clash = [rules.Finding(rules.WARN, f"Clearance check could not run: {e}", "clearances")]
        if clash:
            fails += sum(f.level == rules.FAIL for f in clash)
            warns += sum(f.level == rules.WARN for f in clash)
            text += "\n\nClearances (keep-out zones):\n" + "\n".join(report.finding_lines(clash))
        all_profiles = rules.profiles()
        for pid in obj.AlsoCheck:
            other = all_profiles.get(pid.strip())
            if other is None:
                text += f"\n\nUnknown profile '{pid}'. Known: {', '.join(all_profiles)}"
                continue
            more = [f for f in rules.evaluate(other, d, tow) if f.level in (rules.FAIL, rules.WARN)]
            fails += sum(f.level == rules.FAIL for f in more)
            warns += sum(f.level == rules.WARN for f in more)
            text += "\n\n" + "\n".join(report.other_profile_lines(d, other, tow))
        obj.Status = "OK" if not (fails or warns) else f"{fails} fail, {warns} warning"
        obj.Report = text

    def dumps(self):
        return None

    def loads(self, state):
        return None


def make_check(chassis_obj, doc=None, name="TrailerCheck", parts=(), profile=None):
    doc = doc or chassis_obj.Document
    obj = doc.addObject("App::FeaturePython", name)
    TrailerCheck(obj)
    obj.Chassis = chassis_obj
    obj.Parts = list(parts)
    if profile:
        obj.Profile = profile
    if App.GuiUp:
        obj.ViewObject.Proxy = 0
    return obj


def make_trailer(doc=None, profile=None, **chassis_values):
    """A chassis and a check in a group: the starting point."""
    doc = doc or App.ActiveDocument or App.newDocument("Trailer")
    ch = make_chassis(doc, **chassis_values)
    ck = make_check(ch, doc, profile=profile)
    grp = doc.addObject("App::DocumentObjectGroup", "Trailer")
    grp.addObjects([ch, ck])
    doc.recompute()
    return grp, ch, ck


def place_axle(check_obj, fraction):
    """Move the axle group so the laden nose load is the given fraction."""
    from .massmodel import axle_x_for_nose_fraction

    a, _p, _t = check_obj.Proxy.analysis(check_obj)
    if a is None:
        return None
    x = axle_x_for_nose_fraction(a.laden, fraction)
    # The chassis' own mass moves with the axle only a little (running
    # gear), so iterate a few times to settle.
    for _ in range(5):
        check_obj.Chassis.AxleX = x
        a, _p, _t = check_obj.Proxy.analysis(check_obj)
        x = axle_x_for_nose_fraction(a.laden, fraction)
    check_obj.Chassis.AxleX = x
    check_obj.Document.recompute()
    return x
