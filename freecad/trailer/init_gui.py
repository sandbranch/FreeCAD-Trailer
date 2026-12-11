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

        cmds = ["Trailer_New", "Trailer_PointMass", "Trailer_AddParts", "Trailer_PlaceAxle",
                "Trailer_Report"]
        self.appendToolbar("Trailer", cmds)
        self.appendMenu("Trailer", cmds)

    def GetClassName(self):
        return "Gui::PythonWorkbench"


Gui.addWorkbench(TrailerWorkbench())
