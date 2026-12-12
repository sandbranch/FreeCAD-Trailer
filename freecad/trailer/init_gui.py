"""Trailer workbench registration (loaded by FreeCAD as freecad.trailer.init_gui)."""

import os

import FreeCADGui as Gui

ICON = os.path.join(os.path.dirname(__file__), "resources", "icons", "trailer.svg")


class TrailerWorkbench(Gui.Workbench):
    MenuText = "Trailer"
    ToolTip = "Trailer-borne dwellings: chassis, mass, balance and road-rule checks"
    Icon = ICON

    def Initialize(self):
        from . import commands  # noqa: F401  registers the commands

        cmds = ["Trailer_New", "Trailer_Equipment", "Trailer_PointMass", "Trailer_AddParts",
                "Trailer_PlaceAxle", "Trailer_Report"]
        bodies = ["Trailer_Teardrop", "Trailer_Hatch", "Trailer_SheetLayout"]
        house = ["Trailer_TinyHouse", "Trailer_PopTop", "Trailer_RoofLift", "Trailer_Wall", "Trailer_Opening",
                 "Trailer_Fitting"]
        tools = ["Trailer_Interference", "Trailer_Bill"]
        self.appendToolbar("Trailer", cmds)
        self.appendToolbar("Trailer bodies", bodies)
        self.appendToolbar("Trailer house", house)
        self.appendToolbar("Trailer tools", tools)
        self.appendMenu("Trailer", cmds + ["Separator"] + bodies + ["Separator"] + house + ["Separator"] + tools)

    def GetClassName(self):
        return "Gui::PythonWorkbench"


Gui.addWorkbench(TrailerWorkbench())
