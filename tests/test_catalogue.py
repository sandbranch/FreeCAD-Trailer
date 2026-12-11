"""Equipment catalogue (pure Python)."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from freecad.trailer import catalogue as K  # noqa: E402
from freecad.trailer.massmodel import PAYLOAD, UNLADEN  # noqa: E402
from freecad.trailer.pieces import Pose  # noqa: E402

BRANDS = ["victron", "dometic", "engel", "thetford", "ikea", "renogy", "aga", "calor", "westfalen",
          "worthington", "ragasco", "lippert", "fiamma", "maxx", "zinus", "separett", "nature's head", "webasto",
          "autoterm", "truma", "morsø", "campingaz", "coleman", "bosch", "knott", "al-ko", "dexter", "carlstar",
          "gallant", "battle born", "camec", "front runner", "vetus", "cubic", "dwarf", "heki", "lagan",
          "fan-tastic"]


def test_every_item_sourced_and_named_generically():
    keys = set()
    for it in K.ITEMS:
        assert it.key not in keys
        keys.add(it.key)
        assert it.source.startswith("https://"), it.key
        assert it.status in ("checked", "search summary", "parcel", "shipping"), it.key
        assert it.mass > 0 and all(d > 0 for d in it.size), it.key
        low = it.label.lower()
        for b in BRANDS:
            assert not re.search(r"\b" + re.escape(b) + r"\b", low), (it.key, b)


def test_items_are_in_the_sources_file():
    text = (ROOT / "docs" / "catalogue-sources.md").read_text()
    for it in K.ITEMS:
        assert it.source in text, it.key


def test_contents_are_payload_by_fill():
    it = K.item("water_tank_100l")
    items = K.mass_items(it, 0.25, "Tank", pose=Pose(1000, 200, 500))
    empty, water = items
    assert empty.category == UNLADEN and empty.mass == it.mass
    assert water.category == PAYLOAD and abs(water.mass - 25.0) < 1e-9
    assert (empty.x, empty.y) == (1000, 200) and water.z < empty.z
    assert len(K.mass_items(it, 0.0)) == 1


def test_unchecked_figures_are_flagged():
    m = K.model(K.item("mattress_foam_140x200_12cm"))
    assert m.findings and "parcel" in m.findings[0].text
    assert not K.model(K.item("lifepo4_12v_100ah")).findings
    assert "estimate" in K.note(K.item("propane_steel_5kg"))


def test_cylinder_mass_is_given_not_volume():
    m = K.model(K.item("propane_steel_11kg"))
    assert abs(m.mass - 14.8) < 1e-9 and len(m.pieces[0].poly) == 24
