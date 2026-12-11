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

FITTING = [  # (catalogue key, fill %, where): where = "left", "right" or "loft"
    ("fridge_230v_97l", 0, "left"), ("hob_induction_2zone", 0, "left"),
    ("water_tank_100l", 100, "left"), ("lifepo4_12v_100ah", 0, "right"),
    ("lifepo4_12v_100ah", 0, "right"), ("toilet_composting", 0, "right"),
    ("stove_wood_tiny_mini", 0, "right"), ("mattress_foam_queen_10in", 0, "loft"),
]

EXAMPLES = [
    {"id": "house20", "title": "20 ft gable house with a sleeping loft",
     "text": "The workbench's default: a 20 ft house on a tandem deck trailer, 2 x 4 walls at 24 in, a "
             "gable roof, a loft over the rear 10 ft with 6'4\" under it, one door and four windows.",
     "chassis": {}, "house": {}, "fit": FITTING},
    {"id": "house24", "title": "24 ft shed roof, loft at the front",
     "text": "Longer, with a shed roof rising to the right so the loft has its headroom along one whole "
             "wall (Morrison's reason for a shed roof), and the loft over the hitch end.",
     "chassis": {"BoxLength": 24 * FT, "DrawbarLength": 5 * FT},
     "house": {"RoofType": "Shed", "Rise": 950, "EaveHeight": 2250, "LoftAtFront": True},
     "fit": FITTING + [("water_tank_100l", 100, "left")]},
    {"id": "house16", "title": "16 ft cabin, no loft, tall walls",
     "text": "A short single-room house: no loft, walls 2.6 m high, lighter 3500 lb axles. The whole "
             "room has standing height under a ceiling that follows the roof.",
     "chassis": {"BoxLength": 16 * FT, "AxleRating": 1588.0, "GrossRating": 3176.0, "RunningGearMass": 100.0},
     "house": {"LoftLength": 0, "EaveHeight": 2600},
     "fit": [("mattress_foam_140x200_16cm", 0, "rear"), ("hob_induction_2zone", 0, "left"),
             ("fridge_230v_97l", 0, "right"), ("lifepo4_12v_100ah", 0, "right"),
             ("toilet_composting", 0, "right"), ("water_tank_60l_underbody", 100, "left")]},
]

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
    from freecad.trailer import rules
    from freecad.trailer import tinyhouse as TH

    def fit_out(doc, house, fit):
        """Place catalogue items along the walls, clear of the wheel wells,
        the door's swing and each other."""
        lay = HF.house_layout(house)
        xf, deck = lay.origin
        hp = lay.params
        d, tl = hp.stud_depth, hp.lining
        inner = hp.width / 2 - d - tl
        x0, x1 = d + tl + 30, lay.length - d - tl - 30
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
        if loft:  # the ladder end of the room under the loft is kept free
            lp = loft.params
            for side in ("left", "right"):
                blocked[side].append((lp.x0 - 700, lp.x0) if not hp.loft_at_front else (lp.x1, lp.x1 + 700))
        cursor = {"left": x0, "right": x0}
        objs = []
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
            x = cursor[where]
            moved = True
            while moved:
                moved = False
                for a, b in blocked[where]:
                    if x < b and x + L > a:
                        x = b
                        moved = True
            return x if x + L <= x1 else None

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
            else:
                x = spot(where, L)
                if x is None:  # full: try the other side
                    where = "right" if where == "left" else "left"
                    x = spot(where, L)
                if x is None:
                    log("no room for", key)
                    continue
                cursor[where] = x + L + 40
                y = (-1 if where == "left" else 1) * (inner - W / 2 - 15)
                pos = (xf + x + L / 2, y, deck + lay.finish_top)
            objs.append(EF.make_equipment(doc, key, pos, fill))
        return objs

    built = []
    for ex in EXAMPLES:
        doc = App.newDocument("Ex_" + ex["id"])
        values = dict(TH.CHASSIS_PRESET)
        values.update(ex["chassis"])
        grp, ch, ck = F.make_trailer(doc, profile="US-CA", **values)
        for k, v in TOW.items():
            setattr(ck, k, v)
        house, parts, ops = HF.make_house(ch, doc, **ex["house"])
        ck.Parts = [house] + parts
        ck.AlsoCheck = ["SE", "DE", "GB", "AU-NSW"]
        doc.recompute()
        door = [o for o in ops if o.Kind == "door"][0]
        eqs = []
        # The wheel wells move with the axle, and the axle with the load:
        # place the axle, put the door and the equipment clear of the
        # wells, and again until nothing moves into anything.
        for _round in range(4):
            F.place_axle(ck, 0.12)
            doc.recompute()
            lay = HF.house_layout(house)
            fl = lay.parts["Floor"].params
            hp = lay.params
            front = hp.stud_depth + hp.lining + hp.loft_length if hp.loft_length and hp.loft_at_front else 0.0
            dflt = TH.default_openings(lay.length, hp.width - 2 * hp.stud_depth, hp.eave, front,
                                       [(fl.wells[0][0], fl.wells[0][1])] if fl.wells else [])
            door.Position = [o for o in dflt["Wall right"] if o.kind == "door"][0].u
            for e in eqs:
                doc.removeObject(e.Name)
            eqs = fit_out(doc, house, ex["fit"])
            ck.Parts = [house] + parts + eqs
            doc.recompute()
            F.place_axle(ck, 0.12)
            doc.recompute()
            clash = interference.check_lines(ck)
            if clash == ["No solids overlap."] and "swing" not in ck.Report and "openings overlap" not in ck.Report:
                break
            log("round", _round, ex["id"], clash[:2])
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
        pfind = [f for part in parts for f in part.Proxy.findings(part)]
        built.append({
            "id": ex["id"], "title": ex["title"], "text": ex["text"],
            "house_mass": sum(p.PartMass for p in parts),
            "equipment": [[e.Label, e.EmptyMass, e.ContentsMass, e.Status] for e in eqs],
            "unladen": a.unladen.mass, "laden": a.laden.mass, "nose": a.design.nose_laden,
            "nose_pct": a.loads_laden.nose_fraction * 100, "axle_x": a.design.coupling_to_axle,
            "axle_load": max(a.design.axle_loads), "axles": int(ch.AxleCount), "axle_rating": ch.AxleRating,
            "length": a.design.length, "width": a.design.width, "height": a.design.height,
            "gross": ch.GrossRating, "groups": dict(a.groups), "components": comps,
            "stack": house.StackUp, "findings": [[f.level, f.text, f.source] for f in hfind + pfind],
            "bill": HF.bill(parts), "clash": clash, "countries": rows, "report": ck.Report,
        })
        ex["doc"], ex["house"], ex["parts"], ex["ch"] = doc, house, parts, ch
        log("built", ex["id"], f"{a.unladen.mass:.0f}", ck.Status, clash[0])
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
            view.saveImage(os.path.join(OUT, name), 1400, 900, "White")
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

            k = span / 6096
            look((xc - 7200 * k, -8200 * k, 5200), (xc - 300, 0, 1900))
            save(view, f"{ex['id']}_3d.png")
            look((xc + 6200 * k, 8600 * k, 4600), (xc, 0, 1900))
            save(view, f"{ex['id']}_right.png")
            for p in parts:
                p.XRay = True
            doc.recompute()
            look((xc - 5200 * k, -8400 * k, 4600), (xc, 0, 1700))
            save(view, f"{ex['id']}_xray.png")
            for p in parts:
                p.XRay = False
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
