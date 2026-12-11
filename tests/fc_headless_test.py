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

    # --- Teardrop body -----------------------------------------------------
    from freecad.trailer import teardrop as T
    from freecad.trailer import teardrop_feature as TF

    doc3 = App.newDocument("TeardropHeadless")
    grp3, ch3, ck3 = features.make_trailer(doc3, profile="SE")
    bare = ck3.UnladenMass
    body = TF.make_teardrop(ch3, doc3)
    ck3.Parts = [body]
    doc3.recompute()
    sh = body.Shape
    model3 = body.Proxy.model(body)
    check(sh.isValid() and len(sh.Solids) == len(model3.pieces),
          f"teardrop solids valid ({len(sh.Solids)} = {len(model3.pieces)} pieces)")
    worst = 0.0
    for solid, pc in zip(sh.Solids, model3.pieces):
        if pc.volume > 0:
            worst = max(worst, abs(solid.Volume - pc.volume) / pc.volume)
    check(worst < 1e-6, f"every solid's volume equals its piece's (worst {worst:.2e})")
    check(abs(ck3.UnladenMass - bare - body.BodyMass) < 1e-6,
          f"check counts the body: {body.BodyMass:.1f} kg, unladen {ck3.UnladenMass:.1f} kg")
    check("Body checks, Teardrop" in ck3.Report and "pp. 80, 171" in ck3.Report or
          "hatch line" in ck3.Report, "body checks in the report")
    log("sheets:", body.SheetCount)
    log(body.Findings)
    # Pairwise: solids that touch must not share volume (sample of neighbours).
    solids = sh.Solids
    overlap = 0.0
    for i in range(len(solids)):
        for j in range(i + 1, len(solids)):
            if solids[i].BoundBox.intersect(solids[j].BoundBox):
                if model3.pieces[i].material and model3.pieces[j].material:
                    v = solids[i].common(solids[j]).Volume
                    if v > 1.0:
                        overlap += v
                        log("overlap", model3.pieces[i].name, model3.pieces[j].name, round(v))
    check(overlap < 1.0, f"no solids overlap ({overlap:.1f} mm3)")

    height = ck3.Proxy.analysis(ck3)[0].design.height
    nose = ck3.NoseLoad
    body.State = "Camp"
    doc3.recompute()
    a3 = ck3.Proxy.analysis(ck3)[0]
    check(abs(a3.design.height - height) < 1e-6 and abs(ck3.NoseLoad - nose) < 1e-6,
          "camp state: checks still use the travel state")
    check(body.Shape.BoundBox.ZMax > height + 300, f"camp state: hatch open ({body.Shape.BoundBox.ZMax:.0f} mm)")
    body.State = "Travel"

    lines = TF.export_dxf(body, os.path.join(OUT, "teardrop-sheets.dxf"))
    txt = open(os.path.join(OUT, "teardrop-sheets.dxf")).read()
    check(txt.startswith("0\nSECTION") and txt.rstrip().endswith("EOF") and "Hatch rib" in txt,
          "sheet layout written as DXF: " + "; ".join(lines[1:]))

    # A sketch drawn in the XZ plane drives the profile.
    import Sketcher
    zf = ch3.FrameTop.Value + body.Floor.Value
    x0 = ch3.DrawbarLength.Value
    sk = doc3.addObject("Sketcher::SketchObject", "Profile")
    sk.Placement = App.Placement(App.Vector(0, 0, 0), App.Rotation(App.Vector(1, 0, 0), 90))
    pts = [App.Vector(x0 + 50, zf + 250, 0), App.Vector(x0 + 300, zf + 1050, 0),
           App.Vector(x0 + 1000, zf + 1350, 0), App.Vector(x0 + 1900, zf + 1000, 0),
           App.Vector(x0 + 2400, zf + 200, 0)]
    bs = Part.BSplineCurve()
    bs.interpolate(pts)
    sk.addGeometry(bs, False)
    doc3.recompute()
    body.ProfileSketch = sk
    doc3.recompute()
    ms = body.Proxy.model(body)
    for solid, pc in zip(body.Shape.Solids, ms.pieces):
        if not solid.isValid():
            log("invalid solid:", pc.name, len(pc.poly), [f.text for f in ms.findings if f.level != "ok"][:3])
    ol = ms.outline
    ox0, ox1 = ol[0][0], ol[-1][0]  # ends of the curve (a spline may bulge past them)
    check(body.Shape.isValid() and abs(ox0 - (x0 + 50)) < 2 and abs(ox1 - (x0 + 2400)) < 2,
          f"profile from a sketch: x {ox0:.0f} to {ox1:.0f}")
    body.ProfileSketch = None
    doc3.recompute()

    path3 = os.path.join(OUT, "teardrop.FCStd")
    doc3.saveAs(path3)
    App.closeDocument(doc3.Name)
    doc4 = App.openDocument(path3)
    b4 = [o for o in doc4.Objects if features.is_type(o, TF.TYPE_TEARDROP)][0]
    b4.DoorsBothSides = False
    doc4.recompute()
    check(b4.Shape.isValid() and b4.BodyMass > 0, f"teardrop reopened and edited: {b4.BodyMass:.1f} kg")
    log("TRAILER_HEADLESS_OK")
except Exception:
    log(traceback.format_exc())
finally:
    out.close()
