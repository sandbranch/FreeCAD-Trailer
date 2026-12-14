"""Build the example tiny houses in FreeCAD, check and render them.

Run under xvfb by tools/make_examples.sh (needs the GUI for pictures).
Writes tests/out/examples/houses.json and <id>_*.png next to the teardrop
examples; tools/examples_page.py puts them on the page.
"""
import json
import os
import sys
import traceback

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
OUT = os.path.join(ROOT, "tests", "out", "examples")
# Image size; TRAILER_SHOT=2800x1800 for the website.
SHOT_W, SHOT_H = (int(v) for v in os.environ.get("TRAILER_SHOT", "1400x900").split("x"))
os.makedirs(OUT, exist_ok=True)
logf = open(os.path.join(OUT, "houses_log.txt"), "w")


def log(*a):
    logf.write(" ".join(str(x) for x in a) + "\n")
    logf.flush()


IN = 25.4
FT = 12 * IN

# Example tow vehicle: a heavy pickup. Values are example inputs for the
# check, not a real model's figures.
TOW = {"TowKerbMass": 2700.0, "TowGrossMass": 4000.0, "TowMaxBraked": 6800.0, "TowMaxUnbraked": 750.0,
       "TowMaxNose": 680.0, "TowWidth": 2030.0, "TowLengthToBall": 5900.0}

# A gooseneck asks for a truck with a bed hitch: example inputs again.
TOW_GOOSE = dict(TOW, TowMaxNose=1800.0, TowMaxBraked=9000.0, TowGrossMass=5000.0, TowCabToPin=1400.0,
                 TowBedRailHeight=1400.0)

# Small cars for the caravans: example inputs, not a real model's figures.
TOW_SMALL = {"TowKerbMass": 1500.0, "TowGrossMass": 1950.0, "TowMaxBraked": 1200.0, "TowMaxUnbraked": 750.0,
             "TowMaxNose": 75.0, "TowWidth": 1700.0, "TowLengthToBall": 4000.0}
TOW_SUV = {"TowKerbMass": 1700.0, "TowGrossMass": 2300.0, "TowMaxBraked": 2000.0, "TowMaxUnbraked": 750.0,
           "TowMaxNose": 100.0, "TowWidth": 1850.0, "TowLengthToBall": 4600.0}

FITTING = [  # (catalogue key, fill %, where): where = "left", "right" or "loft"
    ("fridge_230v_97l", 0, "left"), ("hob_induction_2zone", 0, "left"),
    ("water_tank_100l", 100, "left"), ("lifepo4_12v_100ah", 0, "right"),
    ("lifepo4_12v_100ah", 0, "right"), ("toilet_composting", 0, "right"),
    ("mattress_foam_queen_10in", 0, "loft"),
]

EXAMPLES = [
    {"id": "house20", "title": "20 ft gable house with a sleeping loft",
     "text": "The workbench's default: a 20 ft house on a tandem deck trailer, 2 x 4 walls at 24 in, a "
             "gable roof, a loft over the rear 10 ft with 6'4\" under it, one door and four windows.",
     "chassis": {}, "house": {}, "fit": FITTING},
    {"id": "house24", "title": "24 ft shed roof, loft at the front",
     "text": "Longer, with a shed roof rising to the right so the loft has its headroom along one whole "
             "wall (Morrison's reason for a shed roof), and the loft over the hitch end. The loft's edge "
             "falls over the wheel wells, so the ladder stands in the middle, between them.",
     "chassis": {"BoxLength": 24 * FT, "DrawbarLength": 5 * FT},
     "house": {"RoofType": "Shed", "Rise": 950, "EaveHeight": 2250, "LoftAtFront": True,
               "LoftAccessSide": "middle"},
     "fit": FITTING + [("water_tank_100l", 100, "left")]},
    {"id": "house16", "title": "16 ft cabin, no loft, tall walls",
     "text": "A short single-room house: no loft, walls 2.6 m high, lighter 3500 lb axles. The whole "
             "room has standing height under a ceiling that follows the roof.",
     "chassis": {"BoxLength": 16 * FT, "AxleRating": 1588.0, "GrossRating": 3176.0, "RunningGearMass": 100.0},
     "house": {"LoftLength": 0, "EaveHeight": 2600},
     "fit": [("mattress_foam_140x200_16cm", 0, "rear"), ("hob_induction_2zone", 0, "left"),
             ("fridge_230v_97l", 0, "right"), ("lifepo4_12v_100ah", 0, "right"),
             ("toilet_composting", 0, "right"), ("water_tank_60l_underbody", 100, "left")]},
    {"id": "house20arch", "title": "20 ft arched roof, ladder, galley and a wood stove",
     "text": "The same trailer with an arched roof (a circle through both eaves, 731 mm rise), so the loft "
             "has more headroom at its sides than under a gable. Fitted from the interior parts: a ladder in "
             "the loft guard's gap, a galley counter with a sink cut-out and the hob on it, a bench box, and "
             "a small wood stove shielded down to 12 in.",
     "chassis": {}, "house": {"RoofType": "Arched", "Rise": 731},
     "access": "Ladder",
     "interior": [("Counter", "left", 1500, {"SinkWidth": 400, "SinkPosition": 200},
                   ["hob_induction_2zone"]),
                  ("Box", "right", 1000, {"Height": 450, "Width": 500}, [])],
     "fit": [("stove_wood_tiny_3kw", 0, "right"), ("fridge_230v_97l", 0, "left"),
             ("lifepo4_12v_100ah", 0, "right"), ("toilet_composting", 0, "right"),
             ("mattress_foam_queen_10in", 0, "loft")]},
    {"id": "house24gambrel", "title": "24 ft gambrel roof with storage stairs",
     "text": "A barn-shaped roof: steep lower slopes, flatter upper ones, for a wider loft. Storage stairs "
             "climb to the loft in the guard's gap. The check finds what such stairs meet under a 13'6\" "
             "limit: their 6'2\" headroom zone runs into the ceiling.",
     "chassis": {"BoxLength": 24 * FT}, "house": {"RoofType": "Gambrel", "Rise": 850, "EaveHeight": 2250},
     "access": "Stairs",
     "interior": [("Counter", "right", 1500, {"SinkWidth": 400, "SinkPosition": 200},
                   ["hob_induction_2zone"])],
     "fit": [("fridge_230v_97l", 0, "left"), ("water_tank_100l", 100, "left"),
             ("lifepo4_12v_100ah", 0, "right"), ("toilet_composting", 0, "left"),
             ("mattress_foam_queen_10in", 0, "loft")]},
    {"id": "house24dormer", "title": "24 ft gable with dormers, a ship's ladder and a fold-down porch",
     "text": "Shed dormers on both sides over the rear loft raise its walls to 2.95 m, so the loft counts more "
             "floor at sitting height. A ship's ladder (56 degrees, handrails both sides) climbs to it in the "
             "middle of the guard. A porch folds down from the rear wall; for travel it stands folded against "
             "the wall, where it counts in the length.",
     "chassis": {"BoxLength": 24 * FT},
     "house": {"Rise": 900, "DormerSide": "both", "DormerStart": 24 * FT - 3400, "DormerEnd": 24 * FT,
               "DormerEave": 2950, "LoftAccessSide": "middle"},
     "access": "Ship's ladder", "exterior": [("Porch", {"Length": 1800, "Width": 1200})],
     "interior": [("Counter", "left", 1500, {"SinkWidth": 400, "SinkPosition": 200}, ["hob_induction_2zone"])],
     "fit": [("fridge_230v_97l", 0, "right"), ("water_tank_100l", 100, "left"),
             ("lifepo4_12v_100ah", 0, "right"), ("toilet_composting", 0, "right"),
             ("mattress_foam_queen_10in", 0, "loft")]},
    {"id": "house32goose", "title": "Gooseneck: a bedroom over the truck bed",
     "text": "A 24 ft deck behind a gooseneck neck that reaches 2.7 m forward over the truck bed. The house "
             "runs over the neck too: a raised floor 1.15 m up holds the bed, behind a guard, reached by "
             "storage stairs. With under 6'8\" over it, the appendix counts that floor as a loft, and the check "
             "finds the stairs' 6'2\" headroom running into the roof: under 13'6\" this bedroom is reached like "
             "a loft. The axles sit for a 20 % pin weight; the check looks at the truck's bed rails and cab "
             "as well.",
     "chassis": {"BoxLength": 24 * FT, "DrawbarLength": 2400.0, "CouplingHeight": 1050.0, "AxleRating": 3175.0,
                 "GrossRating": 6350.0, "CouplingRating": 2000.0, "Coupling": "Gooseneck", "NeckRise": 1150.0},
     "tow": TOW_GOOSE, "nose": 0.20,
     "house": {"LoftLength": 0, "LoftAccessSide": "left"},
     "upper_access": "Stairs",
     "interior": [("Counter", "left", 1800, {"SinkWidth": 400, "SinkPosition": 250}, ["hob_induction_2zone"]),
                  ("Box", "right", 1400, {"Height": 450, "Width": 550}, [])],
     "fit": [("fridge_230v_97l", 0, "right"), ("water_tank_100l", 100, "left"),
             ("lifepo4_12v_100ah", 0, "right"), ("lifepo4_12v_100ah", 0, "right"),
             ("toilet_composting", 0, "right"), ("mattress_foam_queen_10in", 0, "upper")]},
    {"id": "house20deck", "title": "20 ft flat roof with a roof deck",
     "text": "A shed roof with only 100 mm of fall carries a deck of larch boards on tapered sleepers, with a "
             "36 in guard and balusters under 4 in apart. The guard folds flat onto the deck for travel; folded "
             "it still adds to the height, so the walls are lower to stay under 13'6\".",
     "chassis": {},
     "house": {"RoofType": "Shed", "Rise": 100, "EaveHeight": 3030, "LoftAccessSide": "middle"},
     "exterior": [("Roof deck", {"x": 700.0, "Length": 2400, "Width": 2000, "GapPosition": 200,
                                 "GapWidth": 700})],
     "fit": FITTING},
    {"id": "poptopkei", "title": "Kei-size pop-top caravan",
     "text": "A box caravan to the Japanese kei size (3.4 x 1.47 x 2.0 m) from the same house parts, with thin "
             "walls: 30 mm battens and foam, 3 mm plywood, an aluminium skin. The roof panel rises 450 mm "
             "level on four gas struts, fabric between, so a room 1.38 m high when travelling stands 1.83 m "
             "inside at camp. The check counts the roof lowered: 1908 mm high against the maker's 1905.",
     "poptop": "Kei-size pop-top, 3.4 x 1.47 m", "chassis": {}, "house": {},
     "profile": "SE", "tow": TOW_SMALL, "nose": 0.065, "raise": True,
     "interior": [("Counter", "left", 750, {"Width": 450, "Height": 750}, ["hob_induction_2zone"])],
     "fit": [("coolbox_compressor_40l", 0, "right"), ("lifepo4_12v_100ah", 0, "right"),
             ("jerrycan_20l", 100, "right")]},
    {"id": "poptop43", "title": "4.3 m pop-top caravan on actuators",
     "text": "A European-size pop-top (4.3 x 1.9 x 2.18 m, as an aluminium box caravan) with braked running "
             "gear. Two electric actuators lift the roof 450 mm, giving 2.05 m inside. Their built-in length "
             "(stroke plus 250 mm) puts the lower mounts 650 mm above the floor, which the counter and benches "
             "must leave clear.",
     "poptop": "Pop-top caravan, 4.3 x 1.9 m", "chassis": {}, "house": {},
     "profile": "SE", "tow": TOW_SUV, "nose": 0.065, "raise": True,
     "interior": [("Counter", "left", 1000, {"SinkWidth": 300, "SinkPosition": 40, "Width": 500},
                   ["hob_induction_2zone"]),
                  ("Box", "right", 950, {"Height": 450, "Width": 500}, [])],
     "fit": [("fridge_builtin_45l", 0, "left"), ("jerrycan_20l", 100, "left")]},
]

# ONLY=id1,id2 rebuilds just those and keeps the others in houses.json.
ONLY = [k for k in os.environ.get("ONLY", "").split(",") if k]
if ONLY:
    EXAMPLES = [ex for ex in EXAMPLES if ex["id"] in ONLY]

try:
    import FreeCAD as App
    import FreeCADGui as Gui
    import freecad

    if os.path.join(ROOT, "freecad") not in list(freecad.__path__):
        freecad.__path__.append(os.path.join(ROOT, "freecad"))
    import freecad.trailer.init_gui  # noqa: F401
    Gui.activateWorkbench("TrailerWorkbench")
    App.ParamGet("User parameter:BaseApp/Preferences/View").SetBool("ShowNaviCube", False)
    from freecad.trailer import catalogue as K
    from freecad.trailer import equipment_feature as EF
    from freecad.trailer import features as F
    from freecad.trailer import house_feature as HF
    from freecad.trailer import interference
    from freecad.trailer import interior as INT
    from freecad.trailer import interior_feature as IF
    from freecad.trailer import rules
    from freecad.trailer import tinyhouse as TH

    def fit_out(doc, house, fit, access="Ladder", interior=(), upper_access=None):
        """Place the loft's ladder or stairs in the guard's gap, interior
        parts and catalogue items along the walls, clear of the wheel
        wells, the door's swing and each other."""
        lay = HF.house_layout(house)
        xf, deck = lay.origin
        hp = lay.params
        d, tl = hp.stud_depth, hp.lining
        inner = hp.width / 2 - d - tl
        x0, x1 = max(d + tl, lay.upper) + 30, lay.length - d - tl - 30
        blocked = {"left": [], "right": []}
        if "Wheel well left" in lay.parts:
            w = lay.parts["Wheel well left"].params
            blocked["left"].append((w.x0 - 30, w.x1 + 30))
            blocked["right"].append((w.x0 - 30, w.x1 + 30))
        wr = lay.parts["Wall right"].params
        for o in wr.openings:
            if o.kind == "door":
                a = lay.length - o.u1
                blocked["right"].append((a - 50, a + o.width + 50))
        loft = lay.parts.get("Loft")
        objs = []
        fz = deck + lay.finish_top
        if loft:  # the ladder or stairs in the guard's gap
            lp = loft.params
            rise = lp.top - lay.finish_top
            side = TH.access_side(hp)
            if access == "Stairs":
                run, wid = INT.StairParams(top=rise).run, 24 * IN
            elif access == "Ship's ladder":
                slp = INT.ShipsLadderParams(top=rise)
                run, wid = slp.run, slp.width + 2 * slp.stringer[0]
            else:
                lad = INT.LadderParams(top=rise, extension=300)
                for angle in (75.0, 80.0):  # steeper when the foot would land on a wheel well
                    lad.angle = angle
                    run = lad.run + lad.rail[1] + 40
                    foot = (lp.x0 - run, lp.x0) if not hp.loft_at_front else (lp.x1, lp.x1 + run)
                    if not any(foot[0] < b and foot[1] > a for a, b in blocked.get(TH.access_side(hp), [])):
                        break
                wid = 16 * IN + 2 * lad.rail[0]
            # y0 of the access across the house (its left edge, -y side)
            ya = {"left": -inner, "right": inner - wid, "middle": -wid / 2}[side]
            if not hp.loft_at_front:
                xo, yaw, yo = lp.x0 - run, 0.0, ya
                span = (lp.x0 - run - 50, lp.x0)
            else:
                xo, yaw, yo = lp.x1 + run, 180.0, ya + wid
                span = (lp.x1, lp.x1 + run + 50)
            if access == "Ladder":
                xo += (40 if not hp.loft_at_front else -40) + (lad.rail[1] if not hp.loft_at_front else -lad.rail[1])
            values = {"Height": rise}
            if access == "Ladder":
                values.update(RailExtension=300, Angle=lad.angle)
            wl = lay.parts.get("Wheel well " + side)
            if access == "Stairs" and wl is not None:  # build the stairs over the wheel well
                w = wl.params
                ys = (-inner - 10, -w.y_inner + 5) if side == "left" else (w.y_inner - 5, inner + 10)
                fx = sorted((x - xo) if yaw == 0 else (xo - x) for x in (w.x0 - 5, w.x1 + 5))
                fy = sorted((y - yo) if yaw == 0 else (yo - y) for y in ys)
                if fx[1] > 0 and fx[0] < run and fy[1] > 0 and fy[0] < wid:
                    values.update(NotchStart=max(fx[0], 0.0), NotchEnd=min(fx[1], run),
                                  NotchHeight=w.height - lay.finish_top + 5,
                                  NotchDepth=fy[1] if fy[0] <= 0 else -(wid - fy[0]))
            objs.append(IF.make_fitting(doc, access, (xf + xo, yo, fz), yaw=yaw, **values))
            if side in blocked:
                blocked[side].append(span)
            for other in ("left", "right"):
                if other != side:
                    blocked[other].append((lp.x0 - 400, lp.x0) if not hp.loft_at_front else (lp.x1, lp.x1 + 400))
        if lay.upper > 0 and upper_access:  # storage stairs up to the raised floor, in its guard's gap
            sp = INT.StairParams(top=lay.step)
            wid = sp.width
            side = TH.access_side(hp)
            ya = {"left": -inner, "right": inner - wid, "middle": -wid / 2}[side]
            objs.append(IF.make_fitting(doc, upper_access, (xf + lay.upper + sp.run, ya + wid, fz), yaw=180.0,
                                        Height=lay.step))
            for sd in blocked:
                if sd == side or side == "middle":
                    blocked[sd].append((lay.upper, lay.upper + (sp.run + 50 if sd == side else 400)))
        # Across the rear wall first (a bed), turned a quarter.
        for key, fill, where in fit:
            if where != "rear":
                continue
            L, W, H = K.item(key).size
            if L > 2 * inner - 30:
                log("too long for the rear", key)
                continue
            x1 -= W
            z = deck + lay.finish_top
            if "Wheel well left" in lay.parts:  # a bed over the wheel wells stands on them
                w = lay.parts["Wheel well left"].params
                if x1 < w.x1 and x1 + W > w.x0:
                    z = deck + w.height
            pos = (xf + x1 + W / 2, 0.0, z)
            obj = EF.make_equipment(doc, key, pos, fill)
            obj.Placement.Rotation = App.Rotation(App.Vector(0, 0, 1), 90)
            objs.append(obj)
            x1 -= 40

        def spot(where, L):
            """First place from the front end with room for L, clear of the
            blocked spans and what is already placed on that side."""
            x = x0
            moved = True
            while moved:
                moved = False
                for a, b in blocked[where]:
                    if x < b and x + L > a:
                        x = b
                        moved = True
            return x if x + L <= x1 else None

        for kind, where, length, values, on in interior:
            depth = values.get("Width", IF.DEFAULTS[kind].get("Width", 600.0))
            height = values.get("Height", IF.DEFAULTS[kind].get("Height", 900.0))
            x = spot(where, length)
            if x is None:
                log("no room for", kind)
                continue
            blocked[where].append((x, x + length + 40))
            if where == "left":
                pos, yaw = (xf + x + length, -inner + depth, fz), 180.0
            else:
                pos, yaw = (xf + x, inner - depth, fz), 0.0
            objs.append(IF.make_fitting(doc, kind, pos, yaw=yaw, Length=length,
                                        **{"Width": depth, "Height": height, **values}))
            for k, key in enumerate(on):  # equipment standing on it (a hob on the counter)
                it = K.item(key)
                sx = values.get("SinkPosition", 0) + values.get("SinkWidth", 0) if values.get("SinkWidth") else 0
                cx = x + sx + 60 + it.size[0] / 2 if where == "right" else x + length - sx - 60 - it.size[0] / 2
                cy = (-1 if where == "left" else 1) * (inner - depth / 2)
                objs.append(EF.make_equipment(doc, key, (xf + cx, cy, fz + height)))
        for key, fill, where in fit:
            if where == "rear":
                continue
            it = K.item(key)
            L, W, H = it.size
            if where == "loft":
                if not loft:
                    continue
                lp = loft.params
                pos = (xf + (lp.x0 + lp.x1) / 2, 0.0, deck + lp.top)
            elif where == "upper":  # on the gooseneck's raised floor, against the front wall
                pos = (xf + d + tl + 30 + L / 2, 0.0, deck + lay.finish_top + lay.step)
            else:
                gap = K.stove_clearance(None, True) + 5 if K.is_stove(it) else 15
                x = spot(where, L + 2 * gap)
                if x is None:  # full: try the other side
                    where = "right" if where == "left" else "left"
                    x = spot(where, L + 2 * gap)
                if x is None:
                    log("no room for", key, L, {k: [(round(a), round(b)) for a, b in v] for k, v in blocked.items()},
                        round(x1))
                    continue
                blocked[where].append((x, x + L + 2 * gap + 40))
                y = (-1 if where == "left" else 1) * (inner - W / 2 - gap)
                pos = (xf + x + gap + L / 2, y, deck + lay.finish_top)
            obj = EF.make_equipment(doc, key, pos, fill)
            if K.is_stove(it):
                obj.Shielded = True
            objs.append(obj)
        return objs

    def exterior(doc, house, items):
        """A porch folded against the rear wall, a roof deck on the roof."""
        lay = HF.house_layout(house)
        xf, deck = lay.origin
        hp = lay.params
        objs = []
        for kind, values in items:
            values = dict(values)
            if kind == "Porch":
                x_out = xf + lay.length + hp.wall_sheathing + hp.cladding
                z = deck + lay.floor_top
                objs.append(IF.make_fitting(doc, kind, (x_out, values["Length"] / 2, z), yaw=-90.0, Height=z,
                                            **values))
            else:
                roof = lay.parts["Roof"].params
                y0 = -values["Width"] / 2
                x = values.pop("x")
                objs.append(IF.make_fitting(doc, kind, (xf + x, y0, deck + roof.top(y0)), Slope=roof.slope,
                                            **values))
        return objs

    built = []
    for ex in EXAMPLES:
        doc = App.newDocument("Ex_" + ex["id"])
        base, hvals = TH.POPTOPS[ex["poptop"]] if ex.get("poptop") else (TH.CHASSIS_PRESET, {})
        values = dict(base)
        values.update(ex["chassis"])
        main = ex.get("profile", "US-CA")
        grp, ch, ck = F.make_trailer(doc, profile=main, **values)
        for k, v in ex.get("tow", TOW).items():
            setattr(ck, k, v)
        nose = ex.get("nose", 0.12)
        house, parts, ops = HF.make_house(ch, doc, **{**hvals, **ex["house"]})
        ck.Parts = [house] + parts
        ck.AlsoCheck = [p for p in ["US-CA", "SE", "DE", "GB", "AU-NSW"] if p != main]
        doc.recompute()
        door = [o for o in ops if o.Kind == "door"][0]
        eqs = []
        # The wheel wells move with the axle, and the axle with the load:
        # place the axle, put the door and the equipment clear of the
        # wells, and again until nothing moves into anything.
        for _round in range(4):
            log("start", ex["id"], "round", _round)
            F.place_axle(ck, nose)
            doc.recompute()
            lay = HF.house_layout(house)
            fl = lay.parts["Floor"].params
            hp = lay.params
            front = hp.stud_depth + hp.lining + hp.loft_length if hp.loft_length and hp.loft_at_front else 0.0
            dflt = TH.default_openings(lay.length, hp.width - 2 * hp.stud_depth, hp.eave, max(front, lay.upper),
                                       lay.well_spans, lay.step, lay.upper)
            door.Position = [o for o in dflt["Wall right"] if o.kind == "door"][0].u
            # A short wall may have no room left beside the door: drop the window.
            # The right wall's window follows the door (or goes, on a short wall).
            names = {o.name: o for o in dflt["Wall right"]}
            for wall in parts:
                if wall.Role == "Wall right":
                    keep = [o for o in wall.Openings if o.Kind == "door" or o.Label.replace("_", " ") in names]
                    for o in keep:
                        if o.Kind == "window":
                            o.Position = names[o.Label.replace("_", " ")].u
                    if len(keep) != len(wall.Openings):
                        wall.Openings = keep
            for e in eqs:
                doc.removeObject(e.Name)
            eqs = fit_out(doc, house, ex["fit"], ex.get("access", "Ladder"), ex.get("interior", ()),
                          ex.get("upper_access"))
            log("  fitted", len(eqs))
            eqs += exterior(doc, house, ex.get("exterior", ()))
            ck.Parts = [house] + parts + eqs
            doc.recompute()
            F.place_axle(ck, nose)
            doc.recompute()
            log("  checking")
            clash = interference.check_lines(ck)
            if clash == ["No solids overlap."] and "door swing zone" not in ck.Report and "openings overlap" not in ck.Report \
                    and "stove clearance zone" not in ck.Report:
                break
            log("round", _round, ex["id"], clash[:2])
        if ex.get("raise"):  # the camp state must be clear too
            house.RoofRaised = True
            for p in parts:
                p.touch()
            doc.recompute()
            log("raised", ex["id"], interference.check_lines(ck)[:3])
            house.RoofRaised = False
            for p in parts:
                p.touch()
            doc.recompute()
        a, prof, tow = ck.Proxy.analysis(ck)
        rows = []
        for pid, p in rules.profiles().items():
            fs = rules.evaluate(p, a.design, tow)
            bad = [f for f in fs if f.level in (rules.FAIL, rules.WARN)]
            rows.append({"id": pid, "name": p.name, "fail": sum(f.level == rules.FAIL for f in fs),
                         "warn": sum(f.level == rules.WARN for f in fs),
                         "notes": [f"{f.level}: {f.text}" for f in bad]})
        comps = {}
        for part in parts:
            m = part.Proxy.model(part)
            if m is None:
                continue
            for pc in m.pieces:
                comps[pc.component] = comps.get(pc.component, 0.0) + pc.mass
        hfind = house.Proxy.findings(house)
        pfind = [f for part in parts + [e for e in eqs if hasattr(e, "Kind")] for f in part.Proxy.findings(part)]
        built.append({
            "id": ex["id"], "title": ex["title"], "text": ex["text"],
            "house_mass": sum(p.PartMass for p in parts),
            "equipment": [[e.Label, e.EmptyMass, e.ContentsMass, e.Status] for e in eqs
                          if hasattr(e, "EmptyMass")],
            "interior": [[e.Label, e.Kind, e.PartMass, e.Findings] for e in eqs if hasattr(e, "Kind")
                         and hasattr(e, "PartMass")],
            "unladen": a.unladen.mass, "laden": a.laden.mass, "nose": a.design.nose_laden,
            "nose_pct": a.loads_laden.nose_fraction * 100, "axle_x": a.design.coupling_to_axle,
            "axle_load": max(a.design.axle_loads), "axles": int(ch.AxleCount), "axle_rating": ch.AxleRating,
            "length": a.design.length, "width": a.design.width, "height": a.design.height,
            "gross": ch.GrossRating, "groups": dict(a.groups), "components": comps,
            "stack": house.StackUp, "nose_target": nose * 100, "coupling": ch.Coupling,
            "camp": bool(ex.get("exterior") or ex.get("raise")), "main": main, "findings": [[f.level, f.text, f.source] for f in hfind + pfind],
            "bill": HF.bill(parts), "clash": clash, "countries": rows, "report": ck.Report,
        })
        ex["doc"], ex["house"], ex["parts"], ex["ch"] = doc, house, parts, ch
        ex["deploy"] = [e for e in eqs if getattr(e, "Kind", "") in ("Porch", "Roof deck")]
        ex["raise_obj"] = house if ex.get("raise") else None
        log("built", ex["id"], f"{a.unladen.mass:.0f}", ck.Status, clash[0])
    if ONLY and os.path.exists(os.path.join(OUT, "houses.json")):
        old = json.load(open(os.path.join(OUT, "houses.json")))
        new = {b["id"]: b for b in built}
        built = [new.pop(o["id"], o) for o in old] + list(new.values())
    json.dump(built, open(os.path.join(OUT, "houses.json"), "w"), indent=1)
except Exception:
    log(traceback.format_exc())


def shoot():
    try:
        from pivy import coin
        mw = Gui.getMainWindow()
        mw.resize(1600, 1000)
        mw.showMaximized()
        for _ in range(5):
            Gui.updateGui()

        def save(view, name):
            for _ in range(3):
                Gui.updateGui()
            view.saveImage(os.path.join(OUT, name), SHOT_W, SHOT_H, "White")
            log("saved", name)

        for ex in EXAMPLES:
            doc, parts, ch = ex["doc"], ex["parts"], ex["ch"]
            Gui.setActiveDocument(doc.Name)
            view = Gui.ActiveDocument.ActiveView
            view.setCameraType("Perspective")
            cam = view.getCameraNode()
            xc = ch.DrawbarLength.Value + ch.BoxLength.Value / 2
            span = ch.BoxLength.Value

            def look(eye, target):
                cam.position.setValue(coin.SbVec3f(*eye))
                cam.pointAt(coin.SbVec3f(*target), coin.SbVec3f(0, 0, 1))
                cam.nearDistance.setValue(50.0)
                cam.farDistance.setValue(200000.0)

            k = max(span / 6096, 0.55)
            v = min(1.0, max(k, 0.6))  # lower eye and target for a small caravan
            look((xc - 7200 * k, -8200 * k, 5200 * v), (xc - 300 * k, 0, 1900 * v))
            save(view, f"{ex['id']}_3d.png")
            look((xc + 6200 * k, 8600 * k, 4600 * v), (xc, 0, 1900 * v))
            save(view, f"{ex['id']}_right.png")
            for p in parts:
                p.XRay = True
            doc.recompute()
            look((xc - 5200 * k, -8400 * k, 4600 * v), (xc, 0, 1700 * v))
            save(view, f"{ex['id']}_xray.png")
            for p in parts:
                p.XRay = False
            doc.recompute()
            if ex.get("deploy") or ex.get("raise_obj"):
                for e in ex["deploy"]:
                    e.Deployed = True
                if ex.get("raise_obj"):
                    ex["raise_obj"].RoofRaised = True
                    for p in parts:
                        p.touch()
                doc.recompute()
                look((xc + 7400 * k, -7600 * k, 5600 * v), (xc + 600 * k, 0, 1900 * v))
                save(view, f"{ex['id']}_camp.png")
                for e in ex["deploy"]:
                    e.Deployed = False
                if ex.get("raise_obj"):
                    ex["raise_obj"].RoofRaised = False
                    for p in parts:
                        p.touch()
                doc.recompute()
            view.setCameraType("Orthographic")
            view.viewFront()
            view.fitAll()
            save(view, f"{ex['id']}_side.png")
        log("HOUSES_OK")
    except Exception:
        log(traceback.format_exc())
    finally:
        logf.close()
        os._exit(0)


from PySide import QtCore  # noqa: E402

QtCore.QTimer.singleShot(2000, shoot)
