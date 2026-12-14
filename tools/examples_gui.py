"""Build the example trailers in FreeCAD and render them (run under xvfb).

  tools/make_examples.sh   (runs this, then tools/examples_page.py)

Writes tests/out/examples/: one PNG per view and examples.json with the
numbers and reports. Log: tests/out/examples/log.txt (marker EXAMPLES_OK).
"""
import json
import os
import sys
import traceback

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "tests", "out", "examples")
# Image size; TRAILER_SHOT=2800x1800 for the website.
SHOT_W, SHOT_H = (int(v) for v in os.environ.get("TRAILER_SHOT", "1400x900").split("x"))
os.makedirs(OUT, exist_ok=True)
logf = open(os.path.join(OUT, "log.txt"), "w")


def log(*a):
    logf.write(" ".join(str(x) for x in a) + "\n")
    logf.flush()


IN = 25.4
FT = 304.8

#: The examples: chassis values, body values, payload (name, kg, fraction
#: of the body length from the front, height above the floor), nose target.
EXAMPLES = [
    {
        "id": "book",
        "title": "The book's 5 x 8 ft teardrop",
        "text": "The defaults: The Handmade Teardrop Trailer's own build. A 106 in profile on an "
                "8 ft frame with a 4 ft drawbar, framed walls with foam, aluminium over plywood, "
                "spars every 5 in, two doors, a queen bed and a galley under the hatch.",
        "chassis": {},
        "body": {},
        "payload": [("Bedding and clothes", 25, 0.35, 150), ("Galley gear and food", 35, 0.85, 500),
                    ("Water, 20 l", 20, 0.8, 200)],
        "nose": 0.08,
    },
    {
        "id": "light",
        "title": "Lightweight: single plywood walls",
        "text": "The book's lighter alternative (p. 39): one 3/4 in plywood sheet per wall with "
                "aluminium straight on it, no framing, no foam, no ceiling lining and no upper "
                "galley shelf. Same frame and profile.",
        "chassis": {},
        "body": {"Wall": "Single plywood", "Skin": "Aluminium", "Insulation": False, "Lining": 0,
                 "UpperHeight": 0},
        "payload": [("Bedding and clothes", 25, 0.35, 150), ("Galley gear and food", 35, 0.85, 500)],
        "nose": 0.08,
    },
    {
        "id": "compact",
        "title": "Compact 4 x 8 ft, one sheet tall",
        "text": "A narrow 4 ft wide frame and a body 48 in tall, so each wall panel stands on one "
                "sheet (the book's simple-box advice, p. 29). One door, a fuller nose and a short "
                "galley. On metric 1220 x 2440 sheets.",
        "chassis": {"BoxWidth": 4 * FT, "WheelDiameter": 530.0},
        "body": {"Length": 96 * IN, "Height": 48 * IN, "DoorsBothSides": False, "DoorX": 450.0,
                 "DoorHeight": 34 * IN, "DoorWidth": 24 * IN, "HatchLength": 36 * IN, "BedLength": 76 * IN,
                 "CounterHeight": 380.0, "UpperHeight": 0, "SheetSize": "1220 x 2440",
                 "ProfilePoints": [(0.0, 0.2), (0.03, 0.55), (0.12, 0.85), (0.28, 1.0), (0.5, 1.0),
                                   (0.7, 0.92), (0.86, 0.66), (0.96, 0.34), (1.0, 0.12)]},
        "payload": [("Bedding and clothes", 20, 0.35, 150), ("Galley gear", 25, 0.85, 400)],
        "nose": 0.08,
    },
    {
        "id": "tall",
        "title": "Standing room, 5 x 10 ft, braked",
        "text": "A longer 10 ft frame with a taller, squarer profile (60 in above the floor) and "
                "overrun brakes, rated 1 000 kg. Over 750 kg it needs brakes in every profile, and "
                "the heavier body shows what that means for the car and licence.",
        "chassis": {"BoxLength": 10 * FT, "AxleRating": 1000.0, "GrossRating": 1000.0,
                    "Brakes": "Overrun", "WheelDiameter": 640.0, "WheelWidth": 185.0},
        "body": {"Length": 124 * IN, "Height": 60 * IN, "BedLength": 78 * IN, "HatchLength": 46 * IN,
                 "DoorX": 600.0, "DoorHeight": 48 * IN, "OpenAngle": 75.0,
                 "ProfilePoints": [(0.0, 0.15), (0.015, 0.5), (0.06, 0.8), (0.15, 0.96), (0.3, 1.0),
                                   (0.6, 0.99), (0.78, 0.9), (0.9, 0.68), (0.97, 0.38), (1.0, 0.12)]},
        "payload": [("Bedding and clothes", 30, 0.35, 150), ("Galley gear and food", 45, 0.85, 500),
                    ("Water, 40 l", 40, 0.6, 150), ("Battery 100 Ah", 30, 0.9, 150)],
        "nose": 0.08,
    },
]

try:
    sys.path.insert(0, ROOT)
    import FreeCAD as App
    import FreeCADGui as Gui
    import freecad

    if os.path.join(ROOT, "freecad") not in list(freecad.__path__):
        freecad.__path__.append(os.path.join(ROOT, "freecad"))
    import freecad.trailer.init_gui  # noqa: F401
    Gui.activateWorkbench("TrailerWorkbench")
    App.ParamGet("User parameter:BaseApp/Preferences/View").SetBool("ShowNaviCube", False)
    from freecad.trailer import features as F
    from freecad.trailer import rules
    from freecad.trailer import sheets as S
    from freecad.trailer import teardrop as T
    from freecad.trailer import teardrop_feature as TF

    built = []
    for ex in EXAMPLES:
        doc = App.newDocument("Ex_" + ex["id"])
        grp, ch, ck = F.make_trailer(doc, profile="SE")
        for k, v in ex["chassis"].items():
            setattr(ch, k, v)
        body = TF.make_teardrop(ch, doc)
        for k, v in ex["body"].items():
            if k == "ProfilePoints":
                v = [App.Vector(u, w, 0) for u, w in v]
            setattr(body, k, v)
        doc.recompute()
        m = body.Proxy.model(body)
        x0 = min(q[0] for q in m.outline)
        L = max(q[0] for q in m.outline) - x0
        zf = ch.FrameTop.Value + body.Floor.Value
        parts = [body]
        for name, kg, f, h in ex["payload"]:
            parts.append(F.make_point_mass(doc, name.split(",")[0].replace(" ", ""), kg,
                                           (x0 + f * L, 0, zf + h), "Payload", name))
            parts[-1].Label = name
        ck.Parts = parts
        ck.AlsoCheck = ["DE", "GB", "AU-NSW", "US-CA"]
        doc.recompute()
        F.place_axle(ck, ex["nose"])
        doc.recompute()
        a, prof, tow = ck.Proxy.analysis(ck)
        rows = []
        for pid, p in rules.profiles().items():
            fs = rules.evaluate(p, a.design, tow)
            bad = [f for f in fs if f.level in (rules.FAIL, rules.WARN)]
            rows.append({"id": pid, "name": p.name,
                         "fail": sum(f.level == rules.FAIL for f in fs),
                         "warn": sum(f.level == rules.WARN for f in fs),
                         "notes": [f"{f.level}: {f.text}" for f in bad]})
        sw, sl = T.SHEET_SIZES[body.SheetSize]
        sh, big = S.nest(m.flat, sw, sl)
        built.append({
            "id": ex["id"], "title": ex["title"], "text": ex["text"],
            "body_mass": body.BodyMass, "unladen": a.unladen.mass, "laden": a.laden.mass,
            "nose": a.design.nose_laden, "nose_pct": a.loads_laden.nose_fraction * 100,
            "axle_x": a.design.coupling_to_axle, "axle_load": max(a.design.axle_loads),
            "length": a.design.length, "width": a.design.width, "height": a.design.height,
            "gross": ch.GrossRating, "brakes": ch.Brakes,
            "spars": body.SparCount, "posts": body.PostCount,
            "strut": [body.StrutClosed, body.StrutOpen],
            "sheet_size": body.SheetSize,
            "sheets": [[mat, t, n] for (mat, t), n in S.summary(sh).items()],
            "groups": {k: v for k, v in a.groups.items()},
            "body_items": [[i.name.replace("Body: ", ""), i.mass] for i in m.mass_items()],
            "payload": [[n, kg] for n, kg, _f, _h in ex["payload"]],
            "body_findings": [[f.level, f.text, f.source] for f in m.findings],
            "countries": rows,
            "report": ck.Report,
        })
        ex["doc"], ex["obj"], ex["ch"] = doc, body, ch
        log("built", ex["id"], f"{body.BodyMass:.1f}", ck.Status)
    json.dump(built, open(os.path.join(OUT, "examples.json"), "w"), indent=1)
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
            doc, body, ch = ex["doc"], ex["obj"], ex["ch"]
            Gui.setActiveDocument(doc.Name)
            view = Gui.ActiveDocument.ActiveView
            bb = body.Shape.BoundBox
            c = coin.SbVec3f(bb.Center.x - 500, 0, bb.Center.z - 300)
            view.setCameraType("Perspective")
            cam = view.getCameraNode()

            def look(eye, target=c):
                cam.position.setValue(coin.SbVec3f(*eye))
                cam.pointAt(target, coin.SbVec3f(0, 0, 1))
                cam.nearDistance.setValue(50.0)
                cam.farDistance.setValue(200000.0)

            cx, cz = bb.Center.x - 500, bb.Center.z - 300
            look((cx - 4600, -5600, cz + 3000))
            save(view, f"{ex['id']}_3d.png")
            body.XRay = True
            doc.recompute()
            look((cx - 1200, -6800, cz + 1700))
            save(view, f"{ex['id']}_xray.png")
            body.XRay = False
            body.State = "Camp"
            doc.recompute()
            look((cx + 5600, -4600, cz + 2600))
            save(view, f"{ex['id']}_camp.png")
            body.State = "Travel"
            doc.recompute()
            view.setCameraType("Orthographic")
            view.viewFront()
            view.fitAll()
            save(view, f"{ex['id']}_side.png")
        log("EXAMPLES_OK")
    except Exception:
        log(traceback.format_exc())
    finally:
        logf.close()
        os._exit(0)


from PySide import QtCore  # noqa: E402

QtCore.QTimer.singleShot(2000, shoot)
