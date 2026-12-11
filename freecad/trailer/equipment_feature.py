"""Equipment from the catalogue as FreeCAD objects (Part::FeaturePython).

A box (or cylinder) of the item's size with its real mass, placed with its
Placement: the origin is the centre of its base. Fill says how full a tank
or gas cylinder is; the contents count as payload. Add it to a check's
Parts (the Equipment command does) and the interference check sees it too.
"""

import FreeCAD as App
import Part

from . import catalogue as K
from . import features as F
from . import report
from .house_feature import piece_solid

TYPE_EQUIPMENT = "Trailer::Equipment"


class Equipment:
    TYPE = TYPE_EQUIPMENT

    def __init__(self, obj):
        obj.Proxy = self
        self.setup(obj)

    def setup(self, obj):
        keys = [it.key for it in K.ITEMS]
        if "Item" not in obj.PropertiesList:
            obj.addProperty("App::PropertyEnumeration", "Item", "Equipment", "Catalogue item")
            obj.Item = keys
        elif list(obj.getEnumerationsOfProperty("Item")) != keys:
            cur = obj.Item
            obj.Item = keys
            if cur in keys:
                obj.Item = cur
        F._add(obj, "App::PropertyPercent", "Fill", "Equipment",
               "How full a tank or cylinder is (its contents count as payload)", 100)
        F._add(obj, "App::PropertyLength", "Clearance", "Stove",
               "Wood stoves: clearance to combustibles from the label; 0 = unlisted stove, 36 in", 0.0)
        F._add(obj, "App::PropertyBool", "Shielded", "Stove",
               "Wood stoves: walls shielded (sheet metal on an air space), clearance cut by 66 %", False)
        for prop, doc in [("Category", "Catalogue category"), ("Product", "What the mass is for"),
                          ("Source", "Where the mass comes from"), ("Status", "checked, search summary, ...")]:
            F._add(obj, "App::PropertyString", prop, "Result", doc, readonly=True)
        F._add(obj, "App::PropertyFloat", "EmptyMass", "Result", "kg", readonly=True)
        F._add(obj, "App::PropertyFloat", "ContentsMass", "Result", "kg at this fill", readonly=True)

    def onDocumentRestored(self, obj):
        self.setup(obj)

    def item(self, obj):
        return K.item(obj.Item)

    def model(self, obj):
        return K.model(self.item(obj), obj.Fill / 100.0, obj.Label, float(obj.Clearance) or None, obj.Shielded)

    def execute(self, obj):
        it = self.item(obj)
        m = self.model(obj)
        shape = Part.makeCompound([piece_solid(pc) for pc in m.pieces])  # keep-out zones are not shown
        shape.Placement = obj.Placement
        obj.Shape = shape
        obj.Category = it.category
        obj.Product = it.label
        obj.Source = it.source
        obj.Status = it.status
        obj.EmptyMass = it.mass
        obj.ContentsMass = it.holds * obj.Fill / 100.0

    def _xf(self, obj):
        pl = obj.Placement
        return lambda c: tuple(pl.multVec(App.Vector(*c)))

    def mass_items(self, obj):
        return K.mass_items(self.item(obj), obj.Fill / 100.0, obj.Label, transform=self._xf(obj))

    def extent(self, obj):
        bb = obj.Shape.BoundBox
        return report.Extent(bb.XMin, bb.XMax, max(abs(bb.YMin), abs(bb.YMax)), bb.ZMax)

    def findings(self, obj):
        return self.model(obj).findings

    def dumps(self):
        return None

    def loads(self, state):
        return None


COLOURS = {"Batteries": (0.2, 0.2, 0.25), "Water": (0.3, 0.55, 0.85), "Gas": (0.85, 0.3, 0.2),
           "Fridges": (0.92, 0.92, 0.92), "Solar": (0.15, 0.2, 0.4), "Beds": (0.9, 0.9, 0.82),
           "Heating": (0.3, 0.3, 0.3)}


def make_equipment(doc, key, position=(0, 0, 0), fill=100, name=None):
    it = K.item(key)
    obj = doc.addObject("Part::FeaturePython", name or "Equipment")
    Equipment(obj)
    obj.Item = key
    obj.Fill = int(fill)
    obj.Label = name or it.label
    obj.Placement.Base = App.Vector(*position)
    if App.GuiUp:
        obj.ViewObject.Proxy = 0
        obj.ViewObject.ShapeColor = COLOURS.get(it.category, (0.7, 0.7, 0.6))
    return obj
