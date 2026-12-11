"""Headless FreeCAD test for the Trailer objects.

Run (FreeCADCmd exits 0 even on exceptions, so check the marker line):
  flatpak run --command=FreeCADCmd org.freecad.FreeCAD tests/fc_headless_test.py
Output: tests/out/fc_headless_test.txt; success ends with TRAILER_HEADLESS_OK.
"""
import os
import sys
import traceback

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
OUT = os.path.join(ROOT, "tests", "out")
os.makedirs(OUT, exist_ok=True)
out = open(os.path.join(OUT, "fc_headless_test.txt"), "w")


def log(*a):
    out.write(" ".join(str(x) for x in a) + "\n")
    out.flush()


def check(cond, msg):
    log(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        raise AssertionError(msg)


try:
    import FreeCAD as App
    import Part
    import freecad

    if os.path.join(ROOT, "freecad") not in list(freecad.__path__):
        freecad.__path__.append(os.path.join(ROOT, "freecad"))
    from freecad.trailer import chassis as C
    from freecad.trailer import features, materials

    doc = App.newDocument("TrailerHeadless")
    grp, ch, ck = features.make_trailer(doc, profile="SE")
    check(ch.Shape.isValid() and len(ch.Shape.Solids) > 8, f"chassis solids valid ({len(ch.Shape.Solids)})")

    # Frame mass from the solids equals the pure model's (tubes only).
    model = C.build(features.chassis_params(ch))
    tubes = [s for s in ch.Shape.Solids][: len(model.members)]
    vol = sum(s.Volume for s in tubes)
    check(abs(vol * materials.density_per_mm3("steel") - model.frame_mass) / model.frame_mass < 0.02,
          f"frame mass from solids {vol * 7.8e-6:.1f} kg vs model {model.frame_mass:.1f} kg")
    check(ck.Status != "No chassis linked", f"check ran: {ck.Status}")
    base = ck.UnladenMass

    # A body box of birch plywood volume, as a plain solid with a material.
    box = doc.addObject("Part::Box", "Body")
    box.Length, box.Width, box.Height = 2400, 1500, 1200
    box.Placement.Base = App.Vector(ch.DrawbarLength.Value, -750, ch.FrameTop.Value)
    doc.recompute()
    ck.Parts = [box]
    doc.recompute()
    check(abs(ck.UnladenMass - base - box.Shape.Volume * 1e-9 * 1000) < 0.5,
          f"default-material box counted at 1000 kg/m3 ({ck.UnladenMass - base:.0f} kg)")
    check("estimate" in ck.Report, "default material flagged as an estimate")

    # Replace by a point mass setup: 300 kg body mid box, 100 kg payload at the rear.
    ck.Parts = []
    x0 = ch.DrawbarLength.Value
    L = ch.BoxLength.Value
    body = features.make_point_mass(doc, "BodyMass", 300, (x0 + L * 0.5, 0, 900), "Unladen", "test")
    gear = features.make_point_mass(doc, "Gear", 100, (x0 + L * 0.9, 0, 700), "Payload", "test")
    ck.Parts = [body, gear]
    ch.GrossRating = 900
    ch.Brakes = "Overrun"
    doc.recompute()
    check(abs(ck.LadenMass - ck.UnladenMass - 100) < 1e-6, "payload counted only when laden")
    x = features.place_axle(ck, 0.07)
    check(abs(ck.NoseFraction - 7.0) < 0.05, f"axle placed for 7 % nose load: x {x:.0f}, got {ck.NoseFraction:.2f} %")
    check(ch.Shape.isValid(), "chassis valid after moving the axle")
    ck.AlsoCheck = ["DE", "GB", "AU-NSW", "US-CA"]
    doc.recompute()
    check("Also checked, Germany" in ck.Report and "Also checked, Great Britain" in ck.Report,
          "extra countries reported")
    log(ck.Report)

    # Save and reload keeps everything working.
    path = os.path.join(OUT, "headless.FCStd")
    doc.saveAs(path)
    App.closeDocument(doc.Name)
    doc2 = App.openDocument(path)
    ck2 = [o for o in doc2.Objects if features.is_type(o, features.TYPE_CHECK)][0]
    ck2.Chassis.BoxLength = 3000
    doc2.recompute()
    check(ck2.Status and ck2.LadenMass > 0, f"reopened, edited, recomputed: {ck2.Status}")
    log("TRAILER_HEADLESS_OK")
except Exception:
    log(traceback.format_exc())
finally:
    out.close()
