"""GUI check under xvfb: a chassis with point masses, saved as pictures.

Run under xvfb-run (see run_freecad_tests.sh), never on the desktop.
Log: tests/out/fc_gui_screenshot.txt (success marker TRAILER_GUI_OK).
Images: tests/out/trailer_*.png
"""
import os
import sys
import traceback

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "tests", "out")
os.makedirs(OUT, exist_ok=True)
logf = open(os.path.join(OUT, "fc_gui_screenshot.txt"), "w")


def log(*a):
    logf.write(" ".join(str(x) for x in a) + "\n")
    logf.flush()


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

    doc = App.newDocument("TrailerGui")
    grp, ch, ck = F.make_trailer(doc, profile="SE")
    x0, L = ch.DrawbarLength.Value, ch.BoxLength.Value
    pms = [F.make_point_mass(doc, "Battery", 30, (x0 + L * 0.3, -400, ch.FrameTop.Value + 150), "Unladen"),
           F.make_point_mass(doc, "Water", 40, (x0 + L * 0.55, 300, ch.FrameTop.Value + 200), "Payload"),
           F.make_point_mass(doc, "Galley gear", 60, (x0 + L * 0.9, 0, ch.FrameTop.Value + 400), "Payload")]
    ck.Parts = pms
    doc.recompute()
    log("status", ck.Status)

    from freecad.trailer import teardrop_feature as TF
    doc2 = App.newDocument("TeardropGui")
    grp2, ch2, ck2 = F.make_trailer(doc2, profile="SE")
    body = TF.make_teardrop(ch2, doc2)
    ck2.Parts = [body]
    doc2.recompute()
    log("teardrop", ck2.Status, f"{body.BodyMass:.1f} kg")

    from freecad.trailer import house_feature as HF
    from freecad.trailer import tinyhouse as TH
    doc3 = App.newDocument("HouseGui")
    grp3, ch3, ck3 = F.make_trailer(doc3, profile="US-CA", **TH.CHASSIS_PRESET)
    house, hparts, hops = HF.make_house(ch3, doc3)
    ck3.Parts = [house] + hparts
    doc3.recompute()
    log("house", ck3.Status, f"{sum(p.PartMass for p in hparts):.0f} kg")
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
        view = Gui.ActiveDocument.ActiveView
        view.setCameraType("Perspective")

        def look(name, target, eye):
            cam = view.getCameraNode()
            cam.position.setValue(coin.SbVec3f(*eye))
            cam.pointAt(coin.SbVec3f(*target), coin.SbVec3f(0, 0, 1))
            for _ in range(3):
                Gui.updateGui()
            cam.nearDistance.setValue(50.0)
            cam.farDistance.setValue(200000.0)
            view.saveImage(os.path.join(OUT, name), 1600, 1000, "White")
            log("saved", name)

        Gui.setActiveDocument(doc.Name)
        view = Gui.ActiveDocument.ActiveView
        view.setCameraType("Perspective")
        c = (x0 + L / 2 - 400, 0, 400)
        look("trailer_chassis.png", c, (c[0] - 3500, -4200, 3200))
        look("trailer_chassis_side.png", c, (c[0], -6500, 900))

        Gui.setActiveDocument(doc2.Name)
        view = Gui.ActiveDocument.ActiveView
        view.setCameraType("Perspective")
        c2 = (x0 + L / 2 - 200, 0, 1000)
        look("teardrop.png", c2, (c2[0] - 4200, -5200, 3300))
        body.XRay = True
        doc2.recompute()
        look("teardrop_framing.png", c2, (c2[0] - 1500, -6200, 2200))
        body.XRay = False
        body.State = "Camp"
        doc2.recompute()
        look("teardrop_camp.png", c2, (c2[0] + 5200, -4200, 2600))

        Gui.setActiveDocument(doc3.Name)
        view = Gui.ActiveDocument.ActiveView
        view.setCameraType("Perspective")
        x3 = ch3.DrawbarLength.Value + ch3.BoxLength.Value / 2
        c3 = (x3, 0, 2000)
        look("house.png", c3, (x3 - 9000, -9500, 5200))
        look("house_right.png", c3, (x3 + 7000, 9500, 4200))
        for p in hparts:
            p.XRay = True
        doc3.recompute()
        look("house_framing.png", c3, (x3 - 6000, -9500, 4200))
        log("TRAILER_GUI_OK")
    except Exception:
        log(traceback.format_exc())
    finally:
        logf.close()
        os._exit(0)


from PySide import QtCore  # noqa: E402

QtCore.QTimer.singleShot(2000, shoot)
