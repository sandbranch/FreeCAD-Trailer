"""GUI commands."""

import FreeCAD as App
import FreeCADGui as Gui

from . import features, rules
from .init_gui import ICON


def _fit():
    if Gui.ActiveDocument and Gui.ActiveDocument.ActiveView:
        Gui.ActiveDocument.ActiveView.viewIsometric()
        Gui.SendMsgToActiveView("ViewFit")


def _check():
    """The selected check, the check of a selected chassis, or the only one."""
    doc = App.ActiveDocument
    if doc is None:
        return None
    checks = [o for o in doc.Objects if features.is_type(o, features.TYPE_CHECK)]
    for o in Gui.Selection.getSelection():
        if features.is_type(o, features.TYPE_CHECK):
            return o
        for c in checks:
            if c.Chassis == o or o in c.Parts:
                return c
    return checks[0] if len(checks) == 1 else None


class NewCommand:
    def GetResources(self):
        return {"Pixmap": ICON, "MenuText": "New trailer",
                "ToolTip": "A trailer chassis (frame, axles, wheels, coupling) and a check that sums "
                "everything on it and tests it against the rules of a country"}

    def IsActive(self):
        return True

    def Activated(self):
        from PySide import QtGui
        ps = rules.profiles()
        names = [f"{p.name} ({pid})" for pid, p in ps.items()]
        name, ok = QtGui.QInputDialog.getItem(Gui.getMainWindow(), "Trailer",
                                              "Country or state whose rules apply\n"
                                              "(change it, or add more under AlsoCheck, at any time):",
                                              names, 0, False)
        if not ok:
            return
        pid = list(ps)[names.index(name)]
        doc = App.ActiveDocument or App.newDocument("Trailer")
        doc.openTransaction("New trailer")
        features.make_trailer(doc, profile=pid)
        doc.commitTransaction()
        _fit()


class PointMassCommand:
    def GetResources(self):
        return {"Pixmap": ICON, "MenuText": "Point mass",
                "ToolTip": "A mass at a point (water tank, battery, gear) added to the check; move it "
                "with its Placement"}

    def IsActive(self):
        return _check() is not None

    def Activated(self):
        ck = _check()
        doc = ck.Document
        doc.openTransaction("Point mass")
        ch = ck.Chassis
        x = ch.DrawbarLength.Value + ch.BoxLength.Value / 2
        pm = features.make_point_mass(doc, mass=20.0, position=(x, 0, ch.FrameTop.Value + 300))
        ck.Parts = list(ck.Parts) + [pm]
        doc.recompute()
        doc.commitTransaction()


class AddPartsCommand:
    def GetResources(self):
        return {"Pixmap": ICON, "MenuText": "Add selected parts",
                "ToolTip": "Count the selected solids in the check: mass from their volume and "
                "material (set ShapeMaterial; without one 1000 kg/m3 is assumed and flagged)"}

    def IsActive(self):
        return _check() is not None and bool(Gui.Selection.getSelection())

    def Activated(self):
        ck = _check()
        sel = [o for o in Gui.Selection.getSelection()
               if o not in (ck, ck.Chassis) and o not in ck.Parts and hasattr(o, "Shape")]
        ck.Document.openTransaction("Add parts")
        ck.Parts = list(ck.Parts) + sel
        ck.Document.recompute()
        ck.Document.commitTransaction()


class PlaceAxleCommand:
    def GetResources(self):
        return {"Pixmap": ICON, "MenuText": "Place axle for nose load",
                "ToolTip": "Move the axle group so the laden nose load is a chosen share of the mass"}

    def IsActive(self):
        return _check() is not None

    def Activated(self):
        from PySide import QtGui
        ck = _check()
        prof = rules.profiles().get(ck.Profile)
        default = 7.0
        for r in prof.rules if prof else []:
            if r["kind"] == "nose_guidance":
                default = (r["min_fraction"] + r["max_fraction"]) / 2 * 100
        val, ok = QtGui.QInputDialog.getDouble(Gui.getMainWindow(), "Trailer",
                                               "Nose load, % of the laden mass:", default, 0.0, 30.0, 1)
        if not ok:
            return
        ck.Document.openTransaction("Place axle")
        features.place_axle(ck, val / 100)
        ck.Document.commitTransaction()


class ReportCommand:
    def GetResources(self):
        return {"Pixmap": ICON, "MenuText": "Report",
                "ToolTip": "Masses, centre of gravity, nose and axle loads, and every check with "
                "its source"}

    def IsActive(self):
        return _check() is not None

    def Activated(self):
        from PySide import QtGui
        ck = _check()
        ck.Document.recompute()
        dlg = QtGui.QDialog(Gui.getMainWindow())
        dlg.setWindowTitle("Trailer report")
        lay = QtGui.QVBoxLayout(dlg)
        te = QtGui.QPlainTextEdit(ck.Report)
        te.setReadOnly(True)
        te.setMinimumSize(760, 560)
        lay.addWidget(te)
        dlg.exec_()


def _teardrop():
    """The selected teardrop body, or the only one."""
    from . import teardrop_feature as TF
    doc = App.ActiveDocument
    if doc is None:
        return None
    for o in Gui.Selection.getSelection():
        if features.is_type(o, TF.TYPE_TEARDROP):
            return o
    bodies = [o for o in doc.Objects if features.is_type(o, TF.TYPE_TEARDROP)]
    return bodies[0] if len(bodies) == 1 else None


class TeardropCommand:
    def GetResources(self):
        return {"Pixmap": ICON, "MenuText": "Teardrop body",
                "ToolTip": "A teardrop body on the chassis: profile curve, framed walls, spars, skin, "
                "doors, bed box, galley and hatch, counted in the check"}

    def IsActive(self):
        return _check() is not None

    def Activated(self):
        from . import teardrop_feature as TF
        ck = _check()
        doc = ck.Document
        doc.openTransaction("Teardrop body")
        body = TF.make_teardrop(ck.Chassis, doc)
        ck.Parts = list(ck.Parts) + [body]
        for g in ck.InList:
            if g.isDerivedFrom("App::DocumentObjectGroup"):
                g.addObject(body)
        doc.recompute()
        doc.commitTransaction()
        _fit()


class HatchCommand:
    def GetResources(self):
        return {"Pixmap": ICON, "MenuText": "Open or close the hatch",
                "ToolTip": "Switch the teardrop between its travel state (hatch closed, used by the "
                "checks) and its camp state (hatch open)"}

    def IsActive(self):
        return _teardrop() is not None

    def Activated(self):
        body = _teardrop()
        body.Document.openTransaction("Hatch")
        body.State = "Camp" if body.State == "Travel" else "Travel"
        body.Document.recompute()
        body.Document.commitTransaction()


class SheetLayoutCommand:
    def GetResources(self):
        return {"Pixmap": ICON, "MenuText": "Sheet layout (DXF)",
                "ToolTip": "Nest the teardrop's plywood parts on sheets and save the cutting layout "
                "as DXF"}

    def IsActive(self):
        return _teardrop() is not None

    def Activated(self):
        from PySide import QtGui
        from . import teardrop_feature as TF
        body = _teardrop()
        path, _f = QtGui.QFileDialog.getSaveFileName(Gui.getMainWindow(), "Sheet layout",
                                                     body.Label + "-sheets.dxf", "DXF (*.dxf)")
        if not path:
            return
        lines = TF.export_dxf(body, path)
        QtGui.QMessageBox.information(Gui.getMainWindow(), "Sheet layout",
                                      "\n".join(lines) + f"\n\nSaved {path}")


Gui.addCommand("Trailer_New", NewCommand())
Gui.addCommand("Trailer_PointMass", PointMassCommand())
Gui.addCommand("Trailer_AddParts", AddPartsCommand())
Gui.addCommand("Trailer_PlaceAxle", PlaceAxleCommand())
Gui.addCommand("Trailer_Report", ReportCommand())
Gui.addCommand("Trailer_Teardrop", TeardropCommand())
Gui.addCommand("Trailer_Hatch", HatchCommand())
Gui.addCommand("Trailer_SheetLayout", SheetLayoutCommand())


# ------------------------------------------------------------- tiny house


def _house():
    from . import house_feature as HF
    doc = App.ActiveDocument
    if doc is None:
        return None
    for o in Gui.Selection.getSelection():
        if features.is_type(o, HF.TYPE_HOUSE):
            return o
        if features.is_type(o, HF.TYPE_PART) and o.House is not None:
            return o.House
    houses = [o for o in doc.Objects if features.is_type(o, HF.TYPE_HOUSE)]
    return houses[0] if len(houses) == 1 else None


def _selected_wall():
    from . import house_feature as HF
    from . import tinyhouse as TH
    for o in Gui.Selection.getSelection():
        if features.is_type(o, HF.TYPE_PART) and o.Role in TH.WALLS:
            return o
    return None


def _group_with(ck, objs):
    for g in ck.InList:
        if g.isDerivedFrom("App::DocumentObjectGroup"):
            g.addObjects(objs)
            return


class TinyHouseCommand:
    def GetResources(self):
        return {"Pixmap": ICON, "MenuText": "Tiny house",
                "ToolTip": "A stud-framed house on the trailer as separate parts (floor, wheel wells, four "
                "walls with doors and windows, roof, loft), all counted in the check. With no trailer "
                "yet, a 20 ft deck trailer is made first"}

    def IsActive(self):
        return True

    def Activated(self):
        from . import house_feature as HF
        from . import tinyhouse as TH
        ck = _check()
        doc = App.ActiveDocument or App.newDocument("TinyHouse")
        doc.openTransaction("Tiny house")
        if ck is None:
            _g, _ch, ck = features.make_trailer(doc, profile="US-CA", **TH.CHASSIS_PRESET)
        house, parts, ops = HF.make_house(ck.Chassis, doc)
        ck.Parts = list(ck.Parts) + [house] + parts
        grp = doc.addObject("App::DocumentObjectGroup", "House")
        grp.addObjects([house] + parts)
        og = doc.addObject("App::DocumentObjectGroup", "Openings")
        og.addObjects(ops)
        grp.addObject(og)
        _group_with(ck, [grp])
        doc.recompute()
        doc.commitTransaction()
        _fit()


class PopTopCommand:
    def GetResources(self):
        return {"Pixmap": ICON, "MenuText": "Pop-top caravan",
                "ToolTip": "A box caravan under a lifting roof (rigid roof, fabric sides, gas struts, "
                "actuators or scissors) on its own small chassis, built from the house parts. "
                "RoofRaised on the house shows it up; the check counts it lowered"}

    def IsActive(self):
        return True

    def Activated(self):
        from PySide import QtGui
        from . import house_feature as HF
        from . import tinyhouse as TH
        names = list(TH.POPTOPS)
        name, ok = QtGui.QInputDialog.getItem(Gui.getMainWindow(), "Pop-top caravan", "Size", names, 0, False)
        if not ok:
            return
        chassis, house = TH.POPTOPS[name]
        doc = App.ActiveDocument or App.newDocument("PopTop")
        doc.openTransaction("Pop-top caravan")
        ck = _check()
        if ck is None:
            _g, _ch, ck = features.make_trailer(doc, profile="SE", **chassis)
        h, parts, ops = HF.make_house(ck.Chassis, doc, **house)
        h.Label = name.split(",")[0]
        ck.Parts = list(ck.Parts) + [h] + parts
        grp = doc.addObject("App::DocumentObjectGroup", "Caravan")
        grp.addObjects([h] + parts)
        og = doc.addObject("App::DocumentObjectGroup", "Openings")
        og.addObjects(ops)
        grp.addObject(og)
        _group_with(ck, [grp])
        doc.recompute()
        doc.commitTransaction()
        _fit()


class RoofLiftCommand:
    def GetResources(self):
        return {"Pixmap": ICON, "MenuText": "Raise or lower the roof",
                "ToolTip": "Switch a house with a lifting roof between travel (lowered, used by the "
                "checks) and camp (raised)"}

    def IsActive(self):
        h = _house()
        return h is not None and h.RoofType == "Lifting"

    def Activated(self):
        h = _house()
        h.Document.openTransaction("Roof lift")
        h.RoofRaised = not h.RoofRaised
        from . import house_feature as HF
        for part in HF.house_parts(h):
            part.touch()
        h.Document.recompute()
        h.Document.commitTransaction()


class WallCommand:
    def GetResources(self):
        return {"Pixmap": ICON, "MenuText": "Stud wall",
                "ToolTip": "A lone stud wall (framing, sheathing, cladding, lining) sized by its own "
                "properties: place it with its Placement. Counted in the check"}

    def IsActive(self):
        return App.ActiveDocument is not None

    def Activated(self):
        from . import house_feature as HF
        doc = App.ActiveDocument
        doc.openTransaction("Stud wall")
        w = HF.make_part(doc, "Wall left", None, "Wall")
        ck = _check()
        if ck is not None:
            ck.Parts = list(ck.Parts) + [w]
            _group_with(ck, [w])
        doc.recompute()
        doc.commitTransaction()


class OpeningCommand:
    def GetResources(self):
        return {"Pixmap": ICON, "MenuText": "Door or window",
                "ToolTip": "Add a window to the selected wall (set Kind to door for a door); its framing, "
                "header and the holes in the facing follow"}

    def IsActive(self):
        return _selected_wall() is not None

    def Activated(self):
        from . import house_feature as HF
        wall = _selected_wall()
        doc = wall.Document
        doc.openTransaction("Door or window")
        op = HF.make_opening(doc, "window", 1000.0, 900.0, name="Window")
        wall.Openings = list(wall.Openings) + [op]
        for g in wall.InList:
            if g.isDerivedFrom("App::DocumentObjectGroup"):
                for sub in g.Group:
                    if sub.isDerivedFrom("App::DocumentObjectGroup") and sub.Label.startswith("Openings"):
                        sub.addObject(op)
        doc.recompute()
        doc.commitTransaction()


def _show(title, lines):
    from PySide import QtGui
    dlg = QtGui.QDialog(Gui.getMainWindow())
    dlg.setWindowTitle(title)
    lay = QtGui.QVBoxLayout(dlg)
    te = QtGui.QPlainTextEdit("\n".join(lines))
    te.setReadOnly(True)
    te.setMinimumSize(700, 500)
    lay.addWidget(te)
    dlg.exec_()


class BillCommand:
    def GetResources(self):
        return {"Pixmap": ICON, "MenuText": "Bill of materials",
                "ToolTip": "Timber lengths by section, sheet areas and masses by component of the "
                "selected house and interior parts (or all of them)"}

    def IsActive(self):
        return App.ActiveDocument is not None

    def Activated(self):
        from . import house_feature as HF
        from . import interior_feature as IF

        def ok(o):
            return features.is_type(o, HF.TYPE_PART) or features.is_type(o, IF.TYPE_FITTING)
        sel = [o for o in Gui.Selection.getSelection() if ok(o)]
        if not sel:
            sel = [o for o in App.ActiveDocument.Objects if ok(o)]
        _show("Bill of materials", HF.bill(sel))


class InterferenceCommand:
    def GetResources(self):
        return {"Pixmap": ICON, "MenuText": "Interference check",
                "ToolTip": "Find solids that overlap among the chassis and every part in the check "
                "(walls through the roof, a tank in a wheel well)"}

    def IsActive(self):
        return _check() is not None

    def Activated(self):
        from . import interference
        ck = _check()
        ck.Document.recompute()
        _show("Interference check", interference.check_lines(ck))


class EquipmentCommand:
    def GetResources(self):
        return {"Pixmap": ICON, "MenuText": "Equipment",
                "ToolTip": "Pick a battery, tank, gas cylinder, fridge, solar panel, toilet, heater... from "
                "the catalogue of real products with sourced masses; place it with its Placement. Water "
                "and gas count as payload by how full they are"}

    def IsActive(self):
        return _check() is not None

    def Activated(self):
        from PySide import QtGui
        from . import catalogue as K
        from . import equipment_feature as EF
        names = [f"{it.category}: {it.label} ({it.mass:g} kg{'' if it.status == 'checked' else ', ' + it.status})"
                 for it in K.ITEMS]
        name, ok = QtGui.QInputDialog.getItem(Gui.getMainWindow(), "Equipment", "Item:", names, 0, False)
        if not ok:
            return
        it = K.ITEMS[names.index(name)]
        ck = _check()
        ch = ck.Chassis
        doc = ck.Document
        doc.openTransaction("Equipment")
        pos = (ch.DrawbarLength.Value + ch.BoxLength.Value / 2, 0.0, ch.FrameTop.Value + 150.0)
        eq = EF.make_equipment(doc, it.key, pos)
        ck.Parts = list(ck.Parts) + [eq]
        _group_with(ck, [eq])
        doc.recompute()
        doc.commitTransaction()
        Gui.Selection.clearSelection()
        Gui.Selection.addSelection(eq)


class FittingCommand:
    def GetResources(self):
        return {"Pixmap": ICON, "MenuText": "Fitted part",
                "ToolTip": "Storage stairs, a loft ladder, a ship's ladder, a counter run, a storage box (bench, "
                "bed platform), a fold-down porch or a rooftop deck. Stairs and ladders are checked against the "
                "IRC tiny house appendix, guards against R312; the stairs' headroom is a clearance zone. Porch "
                "and roof deck fold for travel (Deployed shows them down). Place it with its Placement"}

    def IsActive(self):
        return _check() is not None

    def Activated(self):
        from PySide import QtGui
        from . import interior as I
        from . import interior_feature as IF
        kind, ok = QtGui.QInputDialog.getItem(Gui.getMainWindow(), "Fitted part", "Kind:", IF.KINDS, 0, False)
        if not ok:
            return
        ck = _check()
        ch = ck.Chassis
        doc = ck.Document
        doc.openTransaction("Fitted part")
        pos = (ch.DrawbarLength.Value + ch.BoxLength.Value / 2, 0.0, ch.FrameTop.Value + 150.0)
        house = _house()
        values = {}
        if house is not None and kind in (I.STAIRS, I.LADDER, I.SHIPS_LADDER):
            from . import house_feature as HF
            lay = HF.house_layout(house)
            loft = lay.parts.get("Loft")
            if loft is not None:
                values["Height"] = loft.params.top - lay.finish_top
        fit = IF.make_fitting(doc, kind, pos, **values)
        ck.Parts = list(ck.Parts) + [fit]
        _group_with(ck, [fit])
        doc.recompute()
        doc.commitTransaction()
        Gui.Selection.clearSelection()
        Gui.Selection.addSelection(fit)


Gui.addCommand("Trailer_Fitting", FittingCommand())
Gui.addCommand("Trailer_Equipment", EquipmentCommand())
Gui.addCommand("Trailer_TinyHouse", TinyHouseCommand())
Gui.addCommand("Trailer_PopTop", PopTopCommand())
Gui.addCommand("Trailer_RoofLift", RoofLiftCommand())
Gui.addCommand("Trailer_Wall", WallCommand())
Gui.addCommand("Trailer_Opening", OpeningCommand())
Gui.addCommand("Trailer_Bill", BillCommand())
Gui.addCommand("Trailer_Interference", InterferenceCommand())
