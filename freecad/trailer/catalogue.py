"""Equipment to pick from: masses and sizes of real products (pure Python).

Every item comes from docs/catalogue-sources.md (collected 2026-12-11),
which names the product behind each one; here they carry a generic label
only. The empty mass counts as unladen; what an item holds (water, gas)
counts as payload, by how full it is, since the rules treat the load
differently from the trailer.

Status: "checked" (read at the source), "search summary" (a lead from a
search result, not read on the page), "parcel" or "shipping" (a packed
weight, the product itself is lighter). Anything not checked is flagged in
the report as an estimate.
"""

from dataclasses import dataclass

from . import geom2d as G
from .massmodel import PAYLOAD, UNLADEN, MassItem
from .pieces import Keepout, PartModel, Piece, Pose
from .rules import INFO, WARN, Finding

SOURCES = "docs/catalogue-sources.md"


@dataclass(frozen=True)
class Item:
    key: str
    label: str
    category: str
    mass: float  # kg, empty
    size: tuple  # (L, W, H) mm; a cylinder is (D, D, H)
    holds: float = 0.0  # kg when full (water 1 kg/l, gas by its rated fill)
    holds_what: str = ""
    status: str = "checked"
    source: str = ""
    note: str = ""
    cylinder: bool = False


def _i(*a, **kw):
    return Item(*a, **kw)


ITEMS = [
    # Batteries
    _i("lifepo4_12v_100ah", "LiFePO4 battery 12.8 V 100 Ah", "Batteries", 14.0, (321, 152, 197),
       source="https://www.victronenergy.com/upload/documents/Datasheet-12,8-&-25,6-Volt-Lithium-Iron-"
       "Phosphate-Batteries-Smart-EN.pdf"),
    _i("lifepo4_12v_100ah_group31", "LiFePO4 battery 12 V 100 Ah, group 31 case", "Batteries", 14.1,
       (324, 174, 227), source="https://battlebornbatteries.com/cdn/shop/files/BB10012_Data_Sheet.pdf"),
    _i("agm_12v_100ah", "AGM battery 12 V 100 Ah, deep cycle", "Batteries", 26.0, (260, 168, 215),
       source="https://www.victronenergy.com/upload/documents/Datasheet-AGM-Super-Cycle-battery-EN.pdf"),
    _i("agm_12v_110ah", "AGM battery 12 V 110 Ah, deep cycle", "Batteries", 32.0, (330, 171, 220),
       source="https://www.victronenergy.com/upload/documents/Datasheet-GEL-and-AGM-Batteries-EN.pdf"),
    # Fridges
    _i("coolbox_compressor_45l", "Compressor cool box, about 45 l", "Fridges", 19.4, (694, 398, 476),
       source="https://www.dometic.com/en/product/dometic-cfx3-45-9620009573",
       note="other listings of the same box: 18.7 kg"),
    _i("coolbox_compressor_40l", "Compressor chest fridge, 40 l", "Fridges", 24.0, (648, 364, 508),
       source="https://www.mygenerator.com.au/assets/images/resource/pdf/Engel_MT-V45F_Product_Card.pdf"),
    _i("fridge_builtin_45l", "Built-in 12 V compressor fridge, about 45 l", "Fridges", 17.0, (500, 380, 534),
       source="https://media.dometic.com/externalassets/dometic-coolmatic-crx-50-s_76329.pdf"),
    _i("fridge_builtin_84l", "Built-in 12 V compressor fridge, tall, 84 l", "Fridges", 21.1, (486, 418, 975),
       source="https://www.thetford.com/app/uploads/2024/07/Thetford_12V-Refrigerators_2024_EN.pdf"),
    _i("fridge_230v_97l", "Freestanding 230 V fridge, 97 l + 16 l freezer", "Fridges", 30.0, (570, 550, 832),
       source="https://www.ikea.com/se/en/p/lagan-fridge-with-freezer-compartment-freestanding-white-30578801/"),
    # Water
    _i("water_tank_40l_flat", "Water tank, flat upright, 40 l", "Water", 8.46, (1260, 65, 550), 40.0, "water",
       source="https://www.dometic.com/en/product/front-runner-upright-water-tank-flat?geo-redirect=off"),
    _i("water_tank_60l_underbody", "Water tank, underbody, 59 l", "Water", 3.85, (865, 190, 490), 59.0, "water",
       source="https://www.mygenerator.com.au/product/camec-59-litre-water-tank", note="shop page"),
    _i("water_tank_100l", "Water tank, rigid, 100 l", "Water", 5.4, (910, 300, 410), 100.0, "water",
       source="https://www.asap-supplies.com/products/can-rigid-fresh-water-tank-100-litre-high-profile-"
       "91-x-30-x-41cm-9-97026", note="shop page"),
    _i("jerrycan_20l", "Jerrycan 20 l", "Water", 1.0, (360, 165, 450), 20.0, "water",
       source="https://itemscatalogue.redcross.int/relief--4/household--8/household-equipment-kits-and-sets--53/"
       "jerrycan-plastic-rigid--HCONJCAN01.aspx", note="size not found: about 360 x 165 x 450 assumed"),
    # Gas
    _i("propane_steel_11kg", "Propane cylinder, steel, 11 kg", "Gas", 14.8, (300, 300, 605), 11.0, "propane",
       source="https://caravanclub.se/content/uploads/Information-fr%C3%A5n-AGA-L%C3%A4r-dig-hantera-Gasol.pdf",
       cylinder=True),
    _i("propane_steel_6kg", "Propane cylinder, steel, 6 kg", "Gas", 9.1, (256, 256, 495), 6.0, "propane",
       source="https://shop.calor.co.uk/6kg-propane-gas-bottle.html",
       note="maker gives 7.3 to 10.9 kg tare; the middle is used", cylinder=True),
    _i("propane_steel_5kg", "Propane cylinder, steel, 5 kg", "Gas", 8.0, (230, 230, 480), 5.0, "propane",
       status="search summary",
       source="https://westfalen.com/fileadmin/user_upload/Westfalen_Din-lang_Volle-Kraft.pdf", cylinder=True),
    _i("propane_composite_5kg", "Propane cylinder, composite, 5 kg", "Gas", 3.8, (310, 310, 390), 5.0, "propane",
       source="https://circlek.no/media-assets/uploads/2025-04/Flaskeoversikt%20propan%202025_NO.pdf",
       note="an older leaflet gives 4.6 kg", cylinder=True),
    _i("propane_composite_10kg", "Propane cylinder, composite, 10 kg", "Gas", 5.3, (310, 310, 590), 10.0,
       "propane", source="https://circlek.no/media-assets/uploads/2025-04/Flaskeoversikt%20propan%202025_NO.pdf",
       cylinder=True),
    _i("propane_steel_20lb", "Propane cylinder, steel, US 20 lb", "Gas", 7.53, (312, 312, 437), 9.07, "propane",
       source="https://buildingproducts.worthingtonenterprises.com/docs/default-source/default-document-library/"
       "went_portable_comp_sheet_03142025.pdf", cylinder=True),
    # Solar
    _i("solar_rigid_100w", "Solar panel, rigid, 100 W", "Solar", 6.5, (1076, 509, 35),
       source="https://uk.renogy.com/cdn/shop/files/RNG-100D-SS_V2.1.pdf"),
    _i("solar_rigid_130w", "Solar panel, rigid, 130 W", "Solar", 7.1, (1020, 668, 30),
       source="https://www.victronenergy.com/upload/documents/Datasheet-BlueSolar-Monocrystalline-Panels-"
       "current-models-EN.pdf"),
    _i("solar_flexible_100w", "Solar panel, flexible, 100 W", "Solar", 2.4, (1093, 582, 3),
       source="https://uk.renogy.com/cdn/shop/files/RNG-100DB-H-G3_20Datashhet.pdf"),
    # Windows and doors (also offered as opening masses)
    _i("window_hinged_500x450", "Caravan window, hinged, acrylic, 500 x 450", "Windows and doors", 4.8,
       (545, 40, 481), source="https://www.dometic.com/en/product/dometic-s4-9104115558",
       note="outer frame and depth assumed (ordered size + 45 / 31 mm, as the 700 x 450)"),
    _i("window_hinged_700x450", "Caravan window, hinged, acrylic, 700 x 450", "Windows and doors", 6.5,
       (745, 40, 481), source="https://www.dometic.com/en/product/dometic-s4-9104115558",
       note="depth not found: 40 mm assumed"),
    _i("window_hinged_900x500", "Caravan window, hinged, acrylic, 900 x 500", "Windows and doors", 8.4,
       (948, 40, 531), source="https://www.dometic.com/en/product/dometic-s4-9104115558",
       note="depth not found: 40 mm assumed"),
    _i("window_hinged_1450x600", "Caravan window, hinged, acrylic, 1450 x 600", "Windows and doors", 14.9,
       (1495, 40, 631), source="https://www.dometic.com/en/product/dometic-s4-9104115558",
       note="outer frame and depth assumed (ordered size + 45 / 31 mm, as the smaller sizes)"),
    _i("door_caravan_light", "Caravan entry door, light", "Windows and doors", 12.5, (620, 40, 1806),
       source="https://www.dometic.com/en/product/dometic-carad-400f-door-9104115743",
       note="depth not found: 40 mm assumed"),
    _i("door_caravan_framed", "Caravan entry door, aluminium, 1850", "Windows and doors", 24.5, (653, 40, 1870),
       source="https://www.dometic.com/en/product/dometic-carad-door-9104114672",
       note="depth not found: 40 mm assumed"),
    _i("door_teardrop_26x36in", "Teardrop entry door with window, 26 x 36 in", "Windows and doors", 18.1,
       (737, 51, 991), status="shipping",
       source="https://www.lippert.com/challenger-805-teardrop-trailer-entry-door-with-window-26in-x-36in-"
       "left-hinge-black-v000759543"),
    # Vents
    _i("roof_hatch_400", "Roof hatch 400 x 400, no fan", "Vents", 3.3, (535, 520, 60),
       source="https://www.dometic.com/en/product/dometic-mini-heki-fl-9620008618",
       note="height not found: 60 mm assumed"),
    _i("roof_vent_400", "Roof vent 40 x 40 cm, manual", "Vents", 2.8, (455, 455, 60),
       source="https://fiamma.it/virtual-tour/wp-content/uploads/2023/02/Vent_EN.pdf",
       note="height not found: 60 mm assumed"),
    _i("roof_fan_14in", "Roof fan vent 14 x 14 in", "Vents", 5.13, (419, 419, 241),
       source="https://www.dometic.com/en/product/fan-tastic-model-3350-vent-fan-9108879210"),
    # Beds
    _i("mattress_foam_140x200_12cm", "Foam mattress 140 x 200, 12 cm", "Beds", 11.6, (2000, 1400, 120),
       status="parcel", source="https://www.ikea.com/se/en/p/afjaell-foam-mattress-firm-white-10568638/"),
    _i("mattress_foam_140x200_16cm", "Memory foam mattress 140 x 200, 16 cm", "Beds", 17.9, (2000, 1400, 160),
       status="parcel", source="https://www.ikea.com/cz/en/p/abygda-foam-mattress-firm-white-00481462/"),
    _i("mattress_foam_queen_10in", "Memory foam mattress, US queen, 10 in", "Beds", 24.0, (2032, 1524, 254),
       status="search summary",
       source="https://www.shopabunda.com/products/zinus-10-inch-green-tea-memory-foam-mattress-new-version-"
       "fiberglass-free-medium-firm-feel-zoned-pressure-relief-certified-safe-foams-fabric-bed-in-a-box-queen"),
    # Toilets
    _i("toilet_separating", "Urine-separating dry toilet with fan", "Toilets", 8.5, (497, 398, 470),
       source="https://www.waterlesstoilets.co.uk/toilets/separett-tiny-with-urine-container/",
       note="mass from a shop page; size from the maker"),
    _i("toilet_composting", "Composting toilet, separating", "Toilets", 10.4, (483, 508, 533),
       source="https://natureshead.net/nature-s-head-composting-toilet/"),
    _i("toilet_cassette_portable", "Portable cassette toilet", "Toilets", 4.9, (450, 388, 448), 15.0,
       "flush water", source="https://www.thetford.com/au/products-and-support/porta-potti-565p-piston-flush-"
       "portable-toilet/"),
    # Heating
    _i("heater_diesel_air_2kw", "Diesel air heater 2 kW (heater unit)", "Heating", 3.0, (310, 119, 120),
       source="https://cdn.shopify.com/s/files/1/0510/2800/0922/files/Air-heaters-flyer-rev.5.pdf",
       note="kits with pump, tank and ducts are 6 to 7 kg"),
    _i("water_heater_230v_5l", "Water heater 230 V, 5 l", "Heating", 2.0, (370, 220, 230), 5.0, "water",
       source="https://www.jacksonsleisure.com/content/pdf/truma/Therme/truma-watersystems-therme-operating-en.pdf"),
    _i("stove_wood_small_cast", "Wood stove, small, cast iron, 5.9 kW", "Heating", 80.0, (368, 388, 715),
       source="https://morsoe.com/other/product/indoor/wood-burning-stove/p1442_int"),
    _i("stove_wood_tiny_3kw", "Wood stove, tiny, about 3 kW", "Heating", 34.0, (216, 260, 432),
       status="search summary", source="https://fireandsaw.com/cubic-mini-vs-dwarf-tiny-wood-stove",
       note="the maker says it is not certified for residential heating"),
    _i("stove_wood_tiny_mini", "Wood stove, mini", "Heating", 11.8, (267, 279, 305), status="search summary",
       source="https://fireandsaw.com/product/cub-cubic-mini-wood-stove/", note="sources give 11.3 to 12.2 kg"),
    # Cooking
    _i("hob_gas_2burner", "Built-in two-burner gas hob with lid", "Cooking", 3.7, (480, 370, 83),
       source="https://www.dometic.com/en/product/dometic-pi8022-9600027604"),
    _i("stove_gas_2burner_portable", "Portable two-burner gas stove", "Cooking", 3.5, (490, 350, 100),
       status="search summary", source="https://www.campingaz.com/Iberia/p-27770-camping-kitchen-2.aspx"),
    _i("hob_induction_2zone", "Induction hob, 2 zones, 30 cm", "Cooking", 6.8, (527, 306, 51),
       source="https://media3.bsh-group.com/Documents/specsheet/en-GB/PIB375FB1E.pdf"),
    # Running gear and fittings (to replace the chassis estimates)
    _i("jockey_wheel_48mm", "Jockey wheel, 48 mm tube, 200 x 50", "Running gear", 4.55, (200, 50, 600),
       source="https://www.berger-camping.com/item/knott-tk48-support-wheel-200-x-50-mm-solid-rubber-464401",
       note="shop page; size along the tube assumed"),
    _i("coupling_head_ball_1600", "Ball coupling head, up to 1600 kg", "Running gear", 1.9, (300, 100, 120),
       status="search summary", source="https://ep.alko-tech.com/en_gb/get-download-file-data/13603",
       note="size assumed"),
    _i("axle_torsion_750_unbraked", "Rubber torsion axle, unbraked, 750 kg", "Running gear", 26.0,
       (1070, 120, 150), status="search summary",
       source="https://unitrailer.ie/product-eng-91--Unbraked-axle-for-trailers-AL-KO-optima-1070-mm-750-kg-"
       "100x4.html", note="size assumed from the 1070 mm mounting width"),
    _i("axle_torsion_3500lb_braked", "Rubber torsion axle, braked, 3500 lb", "Running gear", 81.6,
       (1900, 150, 150), source="https://www.theoempartsstore.com/D10TA35-550H-ZL.html",
       note="shop page; size assumed"),
]

BY_KEY = {it.key: it for it in ITEMS}
CATEGORIES = sorted({it.category for it in ITEMS})


def item(key):
    return BY_KEY[key]


#: Solid fuel stoves: clearances to combustibles. Unlisted radiant stoves
#: need 36 in to walls, ceiling and in front; listed stoves follow their
#: label. A shield (24 gauge sheet metal on a ventilated air space) cuts the
#: clearance by up to 66 %, so 36 in becomes 12 in. Maine State Fire
#: Marshal, Recommended Standards for the Installation of Wood Burning
#: Stoves, Tables 1 and 2 (NFPA 211, 1996). See docs/interior-sources.md.
STOVE_SOURCE = ("Maine State Fire Marshal, Recommended Standards for the Installation of Wood Burning "
                "Stoves (NFPA 211, 1996), Tables 1 and 2: "
                "https://www1.maine.gov/DACF/mfs/projects/woodheatmaine/downloads/woodstove_installation.pdf")
STOVE_UNLISTED = 36 * 25.4
STOVE_SHIELD_CUT = 0.66


def is_stove(it):
    return it.key.startswith("stove_wood")


def stove_clearance(clearance=None, shielded=False):
    c = STOVE_UNLISTED if clearance is None or clearance <= 0 else clearance
    return c * (1 - STOVE_SHIELD_CUT) if shielded else c


def model(it, fill=1.0, name=None, clearance=None, shielded=False):
    """PartModel of an item standing on its base, centred on x and y at the
    origin: one piece with the empty mass (the interference check sees it).
    A wood stove adds its clearance zone (clearance in mm: the label's
    figure, or None for the unlisted 36 in)."""
    L, W, H = it.size
    m = PartModel(name or it.label)
    if it.cylinder:
        poly = [(L / 2 * c, W / 2 * s) for c, s in _circle(24)]
    else:
        poly = G.rect(-L / 2, -W / 2, L / 2, W / 2)
    m.pieces.append(Piece(it.label, it.category.lower(), "", poly, 0.0, H, plane="xy", mass_kg=it.mass,
                          note=note(it)))
    if it.status != "checked":
        m.findings.append(Finding(INFO, f"{name or it.label}: mass is a {it.status} figure "
                                  f"({it.mass:g} kg), see {SOURCES}.", "catalogue", it.source, it.status))
    if is_stove(it):
        c = stove_clearance(clearance, shielded)
        lab = "label" if clearance and clearance > 0 else "unlisted stove"
        zone = Piece(f"{name or it.label} clearance", "keep-out", "",
                     G.rect(-L / 2 - c, -W / 2 - c, L / 2 + c, W / 2 + c), 0.0, H + c, plane="xy")
        m.keepouts.append(Keepout(f"{name or it.label} clearance", zone, "stove clearance", STOVE_SOURCE, WARN))
        m.findings.append(Finding(INFO, f"{name or it.label}: {c:.0f} mm clear to combustibles all round and "
                                  f"above ({lab}{', shielded' if shielded else ''}); the floor under it needs "
                                  f"protection reaching 18 in (457 mm) past it unless listed for a "
                                  f"combustible floor.", "stove clearance", STOVE_SOURCE, "checked"))
    return m


def _circle(n):
    import math
    return [(math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n)) for k in range(n)]


def note(it):
    s = f"catalogue {it.key} ({it.status}, {SOURCES})"
    if it.status != "checked":
        s = "estimate: " + s
    return s + (f"; {it.note}" if it.note else "")


def mass_items(it, fill=1.0, name=None, pose=None, transform=None):
    """Empty mass as unladen, contents (fill 0 to 1) as payload, at the
    item's centre."""
    pose = pose or Pose()
    c = (0.0, 0.0, it.size[2] / 2)
    if transform is not None:
        c = transform(c)
    else:
        c = pose.apply(c)
    label = name or it.label
    out = [MassItem(label, it.mass, *c, UNLADEN, "equipment", note(it))]
    if it.holds > 0 and fill > 0:
        # Contents sit low in a part-full tank: centre at half the fill height.
        cz = (0.0, 0.0, it.size[2] * max(0.0, min(1.0, fill)) / 2)
        cz = transform(cz) if transform is not None else pose.apply(cz)
        out.append(MassItem(f"{label}: {it.holds_what}", it.holds * max(0.0, min(1.0, fill)), *cz, PAYLOAD,
                            "equipment", f"{fill * 100:.0f} % of {it.holds:g} kg"))
    return out
