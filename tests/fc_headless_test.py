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
    # ---------------------------------------------------------- tiny house
    from freecad.trailer import house_feature as HF
    from freecad.trailer import tinyhouse as TH

    doc5 = App.newDocument("House")
    _g5, ch5, ck5 = features.make_trailer(doc5, profile="US-CA", **TH.CHASSIS_PRESET)
    house, parts, ops = HF.make_house(ch5, doc5)
    ck5.Parts = [house] + parts
    doc5.recompute()
    roles = [p.Role for p in parts]
    check(len(parts) == 9 and "Loft" in roles and "Wheel well left" in roles, f"house parts: {roles}")
    check(len(ops) == 5, f"default openings: {[o.Label for o in ops]}")
    allsolids, names = [], []
    for part in parts:
        m = part.Proxy.model(part)
        sols = part.Shape.Solids
        check(part.Shape.isValid() and len(sols) == len(m.pieces), f"{part.Label}: {len(sols)} solids valid")
        vol_err = max(abs(s.Volume - pc.volume) / max(pc.volume, 1.0) for s, pc in zip(sols, m.pieces))
        check(vol_err < 1e-6, f"{part.Label}: solid volumes equal the pieces' (worst {vol_err:.1e})")
        for s, pc in zip(sols, m.pieces):
            allsolids.append(s)
            names.append(f"{part.Label}/{pc.name}")
    overlap = 0.0
    pairs = 0
    for i in range(len(allsolids)):
        bi = allsolids[i].BoundBox
        for j in range(i + 1, len(allsolids)):
            if bi.intersect(allsolids[j].BoundBox):
                pairs += 1
                v = allsolids[i].common(allsolids[j]).Volume
                if v > 1.0:
                    overlap += v
                    log("overlap", names[i], names[j], round(v))
    check(overlap < 1.0, f"house: no solids overlap ({len(allsolids)} solids, {pairs} touching pairs, "
          f"{overlap:.1f} mm3)")
    a5 = ck5.Proxy.analysis(ck5)[0]
    house_mass = sum(p.PartMass for p in parts)
    check(abs(a5.unladen.mass - house_mass - sum(i.mass for i in C.build(features.chassis_params(ch5)).mass_items))
          < 0.5, f"check counts the house: {house_mass:.0f} kg, unladen {a5.unladen.mass:.0f} kg")
    top = max(p.Shape.BoundBox.ZMax for p in parts)
    check(abs(a5.design.height - top) < 0.5, f"check height from the parts: {a5.design.height:.0f} mm")
    check("kg per metre" in ck5.Report and "Loft headroom" in ck5.Report, "house checks in the report")
    log("stack-up:", house.StackUp.replace("\n", "; "))
    log("house check:", ck5.Status)
    for ln in ck5.Report.splitlines():
        if "[FAIL]" in ln or "[WARN]" in ln:
            log("  ", ln.strip())
    from freecad.trailer import interference
    il = interference.check_lines(ck5)
    for ln in il:
        log("  ", ln)
    check(il == ["No solids overlap."], "interference check: house, chassis and wheels clear")
    # Equipment from the catalogue inside the house, and a product window.
    from freecad.trailer import equipment_feature as EF
    lay5 = HF.house_layout(house)
    xf, deck = lay5.origin
    floor_z = deck + lay5.finish_top
    before = ck5.Proxy.analysis(ck5)[0]
    eqs = [EF.make_equipment(doc5, "fridge_230v_97l", (xf + 900, 700, floor_z)),
           EF.make_equipment(doc5, "water_tank_100l", (xf + 1500, -650, floor_z), fill=50),
           EF.make_equipment(doc5, "lifepo4_12v_100ah", (xf + 2200, -800, floor_z)),
           EF.make_equipment(doc5, "propane_steel_11kg", (xf + 2600, -800, floor_z))]
    ck5.Parts = list(ck5.Parts) + eqs
    doc5.recompute()
    after = ck5.Proxy.analysis(ck5)[0]
    d_un = after.unladen.mass - before.unladen.mass
    d_pay = after.laden.mass - after.unladen.mass - (before.laden.mass - before.unladen.mass)
    check(abs(d_un - (30 + 5.4 + 14 + 14.8)) < 1e-6 and abs(d_pay - (50 + 11)) < 1e-6,
          f"equipment: {d_un:.1f} kg unladen, {d_pay:.1f} kg payload (half a tank of water, the gas)")
    check(interference.check_lines(ck5) == ["No solids overlap."], "equipment stands clear of the house")
    check("door swing zone of Door" in ck5.Report and "Freestanding 230 V fridge" in ck5.Report,
          "fridge in the door's swing found")
    eqs[0].Placement.Base.x = xf + 4300
    doc5.recompute()
    check("door swing" not in ck5.Report, "fridge moved out of the swing: clear")
    eqs[1].Placement.Base.z = floor_z - 60
    doc5.recompute()
    il = interference.check_lines(ck5)
    check(len(il) > 1 and any("Finish floor" in ln for ln in il), f"tank sunk in the floor found: {il[1:3]}")
    eqs[1].Placement.Base.z = floor_z
    w1 = [o for o in ops if o.Label == "Window_L1"][0]
    wl = [p for p in parts if p.Role == "Wall left"][0]
    m_est = wl.PartMass
    w1.Product = "window_hinged_700x450"
    w1.Width, w1.Height = 745, 481
    doc5.recompute()
    win = [pc for pc in wl.Proxy.model(wl).pieces if pc.name == "Window_L1"][0]
    check(abs(win.mass - 6.5) < 1e-9, f"catalogue window mass on the wall ({m_est:.1f} -> {wl.PartMass:.1f} kg)")
    # Edit the house: shed roof, longer, no loft.
    house.RoofType = "Shed"
    house.Rise = 1000
    doc5.recompute()
    check(all(p.Shape.isValid() for p in parts), "shed roof rebuilt")
    # A window moved onto a stud bay, a door over the wheel well fails.
    door = [o for o in ops if o.Kind == "door"][0]
    wr = [p for p in parts if p.Role == "Wall right"][0]
    wl = wr.Proxy.placed(wr).params.notches[0]
    door.Position = wl[0] + 100
    doc5.recompute()
    check("wheel well" in wr.Findings, "door over the wheel well found")
    door.Position = TH.TinyHouseParams().length or 0.72 * ch5.BoxLength.Value
    doc5.recompute()
    # A lone wall, no house.
    lone = HF.make_part(doc5, "Wall left", None, "Lone wall", WallLength=3000, WallHeight=2200)
    doc5.recompute()
    check(lone.Shape.isValid() and lone.PartMass > 0, f"lone wall: {lone.PartMass:.1f} kg")
    lines = HF.bill(parts)
    check(any("Timber" in ln for ln in lines) and any("total" in ln for ln in lines), "bill of materials")
    for ln in lines:
        log("  ", ln)
    path5 = os.path.join(OUT, "house.FCStd")
    doc5.saveAs(path5)
    App.closeDocument(doc5.Name)
    doc6 = App.openDocument(path5)
    h6 = [o for o in doc6.Objects if features.is_type(o, HF.TYPE_HOUSE)][0]
    h6.LoftLength = 0
    doc6.recompute()
    loft6 = [o for o in doc6.Objects if features.is_type(o, HF.TYPE_PART) and o.Role == "Loft"][0]
    check(len(loft6.Shape.Solids) == 0, "house reopened, loft removed by LoftLength 0")

    # ------------------------------------------- arched roof and interior
    from freecad.trailer import interior as INT
    from freecad.trailer import interior_feature as IF
    doc7 = App.newDocument("Interior")
    _g7, ch7, ck7 = features.make_trailer(doc7, profile="US-CA", **TH.CHASSIS_PRESET)
    h7, parts7, _ops7 = HF.make_house(ch7, doc7, RoofType="Arched", Rise=731)
    ck7.Parts = [h7] + parts7
    doc7.recompute()
    bad = []
    for p in parts7:
        m = p.Proxy.model(p)
        for k, sol in enumerate(p.Shape.Solids):
            if not sol.isValid():
                bad.append(f"{p.Label}/{m.pieces[k].name if m else k}")
    check(not bad and all(p.Shape.isValid() for p in parts7), f"arched roof house: solids valid {bad[:6]}")
    for part in parts7:
        m = part.Proxy.model(part)
        if m is None:
            continue
        vol_err = max(abs(s.Volume - pc.volume) / max(pc.volume, 1.0) for s, pc in zip(part.Shape.Solids, m.pieces))
        check(vol_err < 1e-6, f"arched: {part.Label} volumes equal the pieces' ({vol_err:.1e})")
    il = interference.check_lines(ck7)
    check(il == ["No solids overlap."], f"arched roof house: no overlaps {il[:3]}")
    loft7 = [p for p in parts7 if p.Role == "Loft"][0]
    check(any("guard" in c for c in loft7.SolidComponents), "loft guard built")
    lay7 = HF.house_layout(h7)
    xf7, deck7 = lay7.origin
    lp = lay7.parts["Loft"].params
    fz = deck7 + lay7.finish_top
    rise = lp.top - lay7.finish_top
    lad = IF.make_fitting(doc7, "Ladder", Height=rise)
    run = INT.LadderParams(top=rise).run
    lad.Placement.Base = App.Vector(xf7 + lp.x0 - run, -lp.half, fz)
    cnt = IF.make_fitting(doc7, "Counter", (xf7 + 1900, lp.half - 600, fz), Length=800, SinkWidth=400)
    bench = IF.make_fitting(doc7, "Box", (xf7 + 2200, -lp.half + 500, fz), yaw=180, Length=1100)
    stove = EF.make_equipment(doc7, "stove_wood_tiny_3kw", (xf7 + 520, -650, fz))
    ck7.Parts = list(ck7.Parts) + [lad, cnt, bench, stove]
    doc7.recompute()
    for f in (lad, cnt, bench):
        m = f.Proxy.model(f)
        check(f.Shape.isValid() and len(f.Shape.Solids) == len(m.pieces) and abs(f.PartMass - m.mass) < 1e-9,
              f"{f.Label}: {len(m.pieces)} solids, {f.PartMass:.1f} kg")
    il = interference.check_lines(ck7)
    check(il == ["No solids overlap."], f"ladder, counter, bench and stove clear of the house: {il[:4]}")
    check("stove clearance zone" in ck7.Report, "unshielded stove: walls inside its 36 in clearance found")
    stove.Shielded = True
    doc7.recompute()
    check("stove clearance zone" not in ck7.Report, "shielded stove: clear at 12 in")
    a7 = ck7.Proxy.analysis(ck7)[0]
    log("interior house unladen", round(a7.unladen.mass), "kg")
    # Storage stairs on the ladder's spot run into the wheel well, and their
    # headroom zone into the arched ceiling.
    st = IF.make_fitting(doc7, "Stairs", Height=rise)
    sp = INT.StairParams(top=rise)
    st.Placement.Base = App.Vector(xf7 + lp.x0 - sp.run, -lp.half, fz)
    ck7.Parts = [p for p in ck7.Parts if p != lad] + [st]
    doc7.recompute()
    il = interference.check_lines(ck7)
    check(any("Stairs" in ln and "Wheel well" in ln for ln in il), f"stairs over the wheel well found: {il[1:3]}")
    check("stair headroom zone" in ck7.Report, "stair headroom under the loft's ceiling found")
    lines = HF.bill([p for p in parts7] + [st, cnt, bench])
    check(any("stairs" in ln for ln in lines) and any("kitchen" in ln for ln in lines), "bill with interior parts")

    # ------------------------------- gooseneck, dormer, porch, roof deck, ship's ladder

    def solids_ok(parts, what):
        bad = []
        for p in parts:
            m = p.Proxy.model(p)
            if m is None:
                continue
            if len(p.Shape.Solids) != len(m.pieces):
                bad.append(f"{p.Label}: {len(p.Shape.Solids)} solids, {len(m.pieces)} pieces")
                continue
            for sol, pc in zip(p.Shape.Solids, m.pieces):
                if not sol.isValid() or abs(sol.Volume - pc.volume) > 1e-6 * max(pc.volume, 1.0):
                    bad.append(f"{p.Label}/{pc.name}")
        check(not bad, f"{what}: every solid valid and equal to its piece {bad[:6]}")

    doc8 = App.newDocument("Gooseneck")
    preset = dict(TH.CHASSIS_PRESET, BoxLength=24 * 304.8, DrawbarLength=2400.0, CouplingHeight=1050.0,
                  GrossRating=7000.0, AxleRating=3500.0, CouplingRating=2500.0)
    _g8, ch8, ck8 = features.make_trailer(doc8, profile="US-CA", **preset)
    ch8.Coupling = "Gooseneck"
    ck8.TowMaxNose = 2000.0
    ck8.TowMaxBraked = 9000.0
    ck8.TowGrossMass = 4500.0
    ck8.TowCabToPin = 1400.0
    ck8.TowBedRailHeight = 1400.0
    doc8.recompute()
    check("Gooseneck tube" in [mb.name for mb in C.build(features.chassis_params(ch8)).members] and
          ch8.Shape.isValid(), "gooseneck chassis has its tube")
    h8, parts8, _ops8 = HF.make_house(ch8, doc8, DormerSide="left", DormerStart=5000.0, DormerEnd=10363.0,
                                      DormerEave=2950.0)
    roles8 = {p.Role for p in parts8}
    check({"Floor upper", "Upper guard"} <= roles8, f"gooseneck house: raised floor and its guard {sorted(roles8)}")
    lay8 = HF.house_layout(h8)
    xf8, deck8 = lay8.origin
    # Porch folded against the rear wall, centred on it.
    hp8 = lay8.params
    x_out = xf8 + lay8.length + hp8.wall_sheathing + hp8.cladding
    z_floor = deck8 + lay8.floor_top
    porch = IF.make_fitting(doc8, "Porch", (x_out, 900.0, z_floor), yaw=-90.0, Length=1800.0, Width=1200.0,
                            Height=z_floor)
    ck8.Parts = [h8] + parts8 + [porch]
    doc8.recompute()
    solids_ok(parts8 + [porch], "gooseneck house with a dormer and a porch")
    il = interference.check_lines(ck8)
    check(il == ["No solids overlap."], f"gooseneck house, dormer, porch: no overlaps {il[:4]}")
    rep8 = ck8.Report
    check("Pin weight" in rep8 and "bed rails" in rep8 and "swing" in rep8, "gooseneck checks in the report")
    check("ball couplings" in rep8, "the profile's ball nose guidance is set aside")
    a8 = ck8.Proxy.analysis(ck8)[0]
    w_folded = a8.design.width
    porch.Deployed = True
    doc8.recompute()
    check(porch.Shape.BoundBox.XMax > x_out + 1100, "porch down reaches out from the rear wall")
    check(abs(ck8.Proxy.analysis(ck8)[0].design.length - a8.design.length) < 1e-6 and
          abs(porch.PartMass - IF.Fitting.model(porch.Proxy, porch, travel=True).mass) < 1e-9,
          "the check keeps the porch folded")
    il = interference.check_lines(ck8)
    check(il == ["No solids overlap."], f"porch down: no overlaps {il[:4]}")
    log("gooseneck house unladen", round(a8.unladen.mass), "kg, length", round(a8.design.length),
        "width", round(w_folded))

    # A nearly flat shed roof with a roof deck, and a ship's ladder to the loft.
    doc9 = App.newDocument("RoofDeck")
    _g9, ch9, ck9 = features.make_trailer(doc9, profile="US-CA", **TH.CHASSIS_PRESET)
    h9, parts9, _ops9 = HF.make_house(ch9, doc9, RoofType="Shed", Rise=100.0, EaveHeight=3200.0,
                                      LoftAccessSide="middle")
    lay9 = HF.house_layout(h9)
    xf9, deck9 = lay9.origin
    roof9 = lay9.parts["Roof"].params
    lp9 = lay9.parts["Loft"].params
    rd = IF.make_fitting(doc9, "Roof deck", (xf9 + 600.0, -1000.0, deck9 + roof9.top(-1000.0)),
                         Length=2400.0, Width=2000.0, Slope=roof9.slope, GapPosition=200.0, GapWidth=700.0)
    rise9 = lp9.top - lay9.finish_top
    sl = IF.make_fitting(doc9, "Ship's ladder", Height=rise9)
    slp = INT.ShipsLadderParams(top=rise9, angle=56.0, width=22 * 25.4)
    sl.Placement.Base = App.Vector(xf9 + lp9.x0 - slp.run, -(slp.width + 2 * slp.stringer[0]) / 2,
                                   deck9 + lay9.finish_top)
    ck9.Parts = [h9] + parts9 + [rd, sl]
    doc9.recompute()
    solids_ok(parts9 + [rd, sl], "shed house, roof deck, ship's ladder")
    il = interference.check_lines(ck9)
    check(il == ["No solids overlap."], f"roof deck and ship's ladder clear of the house: {il[:4]}")
    z_travel = ck9.Proxy.analysis(ck9)[0].design.height
    rd.Deployed = True
    doc9.recompute()
    check(rd.Shape.BoundBox.ZMax > z_travel + 600, "roof deck guard up stands above the travel height")
    check(abs(ck9.Proxy.analysis(ck9)[0].design.height - z_travel) < 1e-6, "the check keeps the guard folded")
    il = interference.check_lines(ck9)
    check(il == ["No solids overlap."], f"roof deck guard up: no overlaps {il[:4]}")
    check("Ship's ladder" in "".join(sl.Findings.splitlines()) and "[warn]" not in sl.Findings,
          "ship's ladder passes its checks")
    lines = HF.bill(parts9 + [rd, sl])
    check(any("roof deck" in ln for ln in lines), "bill with the roof deck")

    # ------------------------------------------- lifting roof (B1) on box caravans
    for k10, (name10, mech10) in enumerate([("Kei-size pop-top, 3.4 x 1.47 m", "Gas struts"),
                                            ("Pop-top caravan, 4.3 x 1.9 m", "Actuators"),
                                            ("Pop-top caravan, 4.3 x 1.9 m", "Scissors")]):
        chv, hov = TH.POPTOPS[name10]
        doc10 = App.newDocument(f"PopTop{k10}")
        _g10, ch10, ck10 = features.make_trailer(doc10, profile="SE", **chv)
        h10, parts10, _ops10 = HF.make_house(ch10, doc10, **dict(hov, LiftMechanism=mech10))
        ck10.Parts = [h10] + parts10
        doc10.recompute()
        what = f"{name10.split(',')[0]}, {mech10.lower()}"
        solids_ok(parts10, what + " lowered")
        il = interference.check_lines(ck10)
        check(il == ["No solids overlap."], f"{what} lowered: no overlaps {il[:4]}")
        a10 = ck10.Proxy.analysis(ck10)[0]
        roof10 = [p for p in parts10 if p.Role == "Roof"][0]
        z_down = roof10.Shape.BoundBox.ZMax
        check(abs(a10.design.height - z_down) < 1e-6, f"{what}: the check's height is the lowered roof's")
        h10.RoofRaised = True
        for p in parts10:
            p.touch()
        doc10.recompute()
        solids_ok(parts10, what + " raised")
        check(abs(roof10.Shape.BoundBox.ZMax - z_down - h10.Lift.Value) < 1e-6, f"{what}: the roof rises its lift")
        il = interference.check_lines(ck10)
        check(il == ["No solids overlap."], f"{what} raised: no overlaps {il[:4]}")
        b10 = ck10.Proxy.analysis(ck10)[0]
        check(abs(b10.design.height - a10.design.height) < 1e-6 and
              abs(b10.design.unladen_mass - a10.design.unladen_mass) < 1e-6, f"{what}: the check keeps the roof lowered")
        log(what, "unladen", round(a10.design.unladen_mass), "kg, height", round(a10.design.height), "raised",
            round(roof10.Shape.BoundBox.ZMax), "width", round(a10.design.width))
        if k10 == 0:
            check(abs(a10.design.height - 1905) < 15 and a10.design.width <= 1480,
                  f"kei pop-top {a10.design.height:.0f} mm high (the maker's 1905) and {a10.design.width:.0f} mm "
                  f"wide (kei limit 1480)")

    log("TRAILER_HEADLESS_OK")
except Exception:
    log(traceback.format_exc())
finally:
    out.close()
