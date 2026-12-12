"""Material densities used by the mass model, each with its source.

Volumetric materials carry a density in kg/m3; sheet products sold by area
(aluminium composite panel) carry a mass per square metre for a given
thickness. Every value names where it came from and whether it was read
there ("checked") or only seen in search results ("search summary").

FreeCAD's own material library (FreeCAD 26.3, Materials module) is used as a
source where it has the material: its cards are what a user sees when they
assign ShapeMaterial to their own parts, so the two stay consistent.
"""

from dataclasses import dataclass

FREECAD_CARDS = "FreeCAD 26.3 material library (Materials.MaterialManager), read 2026-12-11"


@dataclass(frozen=True)
class Material:
    key: str
    label: str
    density: float  # kg/m3
    source: str
    status: str
    note: str = ""


MATERIALS = {
    m.key: m
    for m in [
        Material("steel", "Structural steel (S235/S355)", 7800.0,
                 FREECAD_CARDS + ": Steel-S235JR, Steel-S355J2G3", "checked"),
        Material("aluminium", "Aluminium alloy 6061-T6", 2700.0,
                 FREECAD_CARDS + ": Aluminum-6061-T6", "checked"),
        Material("spruce", "Spruce (Norway spruce)", 405.0,
                 FREECAD_CARDS + ": Norway Spruce", "checked",
                 "air-dry timber varies with moisture; structural C24 is often taken heavier"),
        Material("pine", "Pine (Scots pine)", 550.0,
                 FREECAD_CARDS + ": Scots Pine", "checked"),
        Material("softwood", "Softwood, generic", 475.0,
                 FREECAD_CARDS + ": Softwood", "checked"),
        Material("birch_plywood", "Birch plywood", 680.0,
                 "Metsä Wood birch plywood datasheets: average density 680 kg/m3 at RH 65 % "
                 "(https://www.metsagroup.com/contentassets/2e9ddda886f04453825068d3b37afcdc/"
                 "metsa-wood-form-product-datasheet-en.pdf)", "checked"),
        Material("spruce_plywood", "Spruce plywood", 460.0,
                 "Metsä Wood spruce plywood datasheet: average density 460 kg/m3 at RH 65 % "
                 "(https://www.metsagroup.com/contentassets/832493da2a7142c5906ef197409c5579/"
                 "metsa-wood-spruce-product-datasheet-en.pdf)", "checked"),
        Material("xps", "XPS insulation board", 35.0,
                 "BEWI Jackodur XPS technical data sheet 0225: density (EN 1602) above 30 to "
                 "above 38 kg/m3 by grade; 35 chosen inside that range "
                 "(https://www.bewi.com/wp-content/uploads/2023/12/"
                 "BEWI-Jackodur-XPS-Technical-Data-Sheet-0225.pdf)", "checked",
                 "the value is a choice inside the checked range"),
        Material("cedar", "Western red cedar", 368.0,
                 FREECAD_CARDS + ": Western Red Cedar", "checked"),
        Material("larch", "Larch", 577.0, FREECAD_CARDS + ": Western Larch", "checked"),
        Material("hardwood", "Hardwood, generic", 735.0, FREECAD_CARDS + ": Hardwood", "checked"),
        Material("acrylic", "Acrylic glass (PMMA)", 1160.0,
                 FREECAD_CARDS + ": Acrylic-Glass-Generic", "checked"),
        Material("glass", "Glass", 2520.0, FREECAD_CARDS + ": Glass-Generic", "checked"),
        Material("acrylic_canvas", "Acrylic canvas (awning and pop-top fabric)", 483.0,
                 "Dickson Orchestra data sheet: 290 g/m2, 0.60 mm thick (+/-5 %), so 483 kg/m3 "
                 "(https://dickson-constant.com/en/orchestra-lin-8904.html, read 2026-12-12)", "checked"),
    ]
}


@dataclass(frozen=True)
class SheetProduct:
    key: str
    label: str
    thickness: float  # mm
    mass_per_m2: float  # kg/m2
    source: str
    status: str


SHEETS = {
    s.key: s
    for s in [
        SheetProduct("acm4", "Aluminium composite panel 4 mm, PE core", 4.0, 5.5,
                     "Alucobond technical data (0.5 mm cover sheets; 3/4/6 mm = 4.5/5.5/7.3 kg/m2), "
                     "https://www.scribd.com/document/561330635/Alucobond-TI-ProInfo-En",
                     "search summary"),
    ]
}


def density(key):
    """Density in kg/m3 for a material key (KeyError if unknown)."""
    return MATERIALS[key].density


def density_per_mm3(key):
    """Density in kg/mm3, the unit FreeCAD volumes (mm3) need."""
    return MATERIALS[key].density * 1e-9


def mass_of_volume(volume_mm3, key):
    return volume_mm3 * density_per_mm3(key)
