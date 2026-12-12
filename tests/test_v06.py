"""Lifting roof (B1, poptop.py) on a box caravan from the house parts."""

import sys
from dataclasses import replace
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from freecad.trailer import chassis as C  # noqa: E402
from freecad.trailer import houseparts as H  # noqa: E402
from freecad.trailer import pieces as P  # noqa: E402
from freecad.trailer import poptop as PT  # noqa: E402
from freecad.trailer import tinyhouse as TH  # noqa: E402
from house_probe import overlaps  # noqa: E402

HOUSE = {"Width": "width", "EaveHeight": "eave", "RoofType": "roof", "Stud": "stud", "StudDepth": "stud_depth",
         "StudSpacing": "stud_spacing", "Header": "header", "WallSheathing": "wall_sheathing",
         "Cladding": "cladding", "CladdingMaterial": "cladding_material", "Lining": "lining",
         "LiningMaterial": "lining_material", "JoistDepth": "joist_depth", "JoistSpacing": "joist_spacing",
         "FloorSheathing": "floor_sheathing", "FinishFloor": "finish", "LoftLength": "loft_length",
         "RafterDepth": "rafter_depth", "Overhang": "overhang", "Rake": "rake", "Rise": "rise", "Lift": "lift",
         "LiftMechanism": "lift_mechanism", "StandingHeight": "standing", "Caravan": "caravan"}
CHASSIS = {"BoxLength": "box_length", "BoxWidth": "box_width", "DrawbarLength": "drawbar_length",
           "FrameTop": "frame_top", "WheelDiameter": "wheel_diameter", "WheelWidth": "wheel_width",
           "AxleCount": "axle_count", "AxleRating": "axle_rating", "GrossRating": "gross_rating",
           "CouplingRating": "coupling_rating", "Brakes": "brakes", "RunningGearMass": "running_gear_mass"}
KEI = "Kei-size pop-top, 3.4 x 1.47 m"
EURO = "Pop-top caravan, 4.3 x 1.9 m"


def preset(name, **kw):
    ch, ho = TH.POPTOPS[name]
    cm = C.build(C.ChassisParams(**{CHASSIS[k]: v for k, v in ch.items()}))
    hp = TH.TinyHouseParams(**{HOUSE[k]: v for k, v in ho.items()})
    for k, v in kw.items():
        setattr(hp, k, v)
    return hp, cm


def top(lay):
    return max(z for pp in lay.parts.values() for pc in pp.model.pieces
               for _u, z in ([(u, v) for u, v in pc.poly] if pc.plane != "xy" else [(0, pc.y1)])) + lay.origin[1]


def roof_of(lay):
    return lay.parts["Roof"].model


def test_kei_preset_heights_match_the_maker():
    """3400 x 1470 x 1905 mm, 1425 mm inside (CORO, docs/makers/japan-asia.md)."""
    hp, cm = preset(KEI)
    lay = TH.build(hp, cm)
    assert top(lay) == pytest.approx(1905, abs=15)
    up = TH.build(replace(hp, roof_raised=True), cm)
    assert top(up) - top(lay) == pytest.approx(hp.lift)
    width = max(abs(p) for pp in lay.parts.values() for pc in pp.model.pieces if pc.plane == "xz"
                for p in (pc.y0, pc.y1))
    assert 2 * width == pytest.approx(1470, abs=10)


@pytest.mark.parametrize("mech", PT.MECHANISMS)
@pytest.mark.parametrize("name", [KEI, EURO])
def test_no_overlaps_and_same_mass_both_states(name, mech):
    hp, cm = preset(name, lift_mechanism=mech)
    down = TH.build(hp, cm)
    up = TH.build(replace(hp, roof_raised=True), cm)
    assert not overlaps(down), overlaps(down)[:3]
    assert not overlaps(up), overlaps(up)[:3]
    assert roof_of(up).mass == pytest.approx(roof_of(down).mass, rel=1e-6)
    walls = [f.text for pp in down.parts.values() if pp.role in TH.WALLS for f in pp.model.findings
             if f.level == "fail" or "edge framing" in f.text]
    assert not walls


def test_folded_fabric_and_moving_pieces():
    hp, cm = preset(KEI)
    m = roof_of(TH.build(hp, cm))
    folded = [pc for pc in m.pieces if pc.component == "fabric"]
    assert len(folded) == 4 and all("folded" in pc.name for pc in folded)
    assert all(pc.moves for pc in m.pieces if pc.name.startswith("Roof"))
    assert P.label("acrylic_canvas").startswith("Acrylic canvas")


def test_strut_and_actuator_lengths_from_the_data_sheets():
    hp, cm = preset(KEI)
    rp = TH.layout(hp, cm).parts["Roof"].params
    for mech, stroke, closed in [(PT.STRUTS, 450, 508), (PT.STRUTS, 200, 252), (PT.ACTUATORS, 450, 700),
                                 (PT.ACTUATORS, 250, 450)]:
        g = PT.geometry(replace(rp, mechanism=mech, lift=stroke))
        assert g[4] == stroke and g[5] == pytest.approx(closed)


def test_struts_longer_than_the_wall_fail():
    hp, cm = preset(KEI, lift=1400)
    f = [x for x in roof_of(TH.build(hp, cm)).findings if x.level == "fail"]
    assert any("under the floor" in x.text for x in f)


def test_standing_height_warns_and_passes():
    hp, cm = preset(KEI, standing=1900)
    assert any(f.rule == "standing height" for f in roof_of(TH.build(hp, cm)).findings)
    hp, cm = preset(EURO)
    assert not any(f.rule == "standing height" for f in roof_of(TH.build(hp, cm)).findings)


def test_force_checks():
    hp, cm = preset(KEI, lift_force=50.0)
    assert any(f.level == "warn" and "will not stay up" in f.text for f in roof_of(TH.build(hp, cm)).findings)
    rp = TH.layout(*preset(KEI)).parts["Roof"].params
    heavy = replace(rp, skin_out=40.0)  # about 540 kg of aluminium
    assert any("more than the 22 mm struts" in f.text for f in PT.findings(heavy))
    assert any("longer than the 22 mm" in f.text for f in PT.findings(replace(rp, lift=520.0)))


def test_scissor_arms_checked():
    rp = TH.layout(*preset(KEI, lift_mechanism=PT.SCISSORS)).parts["Roof"].params
    assert not [f for f in PT.findings(rp) if f.level == "fail"]
    assert any("cannot reach" in f.text for f in PT.findings(replace(rp, arm=300.0)))
    assert any("longer than the room" in f.text for f in PT.findings(replace(rp, arm=3000.0)))


def test_no_loft_under_a_lifting_roof():
    hp, cm = preset(EURO, loft_length=1500.0)
    lay = TH.layout(hp, cm)
    assert "Loft" not in lay.parts
    assert any("lifting roof" in f.text for f in lay.findings)


def test_roof_profile_follows_the_state():
    rp = H.RoofParams(kind=H.LIFTING, width=1500, length=3000, eave=1400, facing=4)
    up = replace(rp, raised=True)
    assert up.bottom(0) - rp.bottom(0) == pytest.approx(rp.lift)
    assert rp.top(0) - rp.bottom(0) == pytest.approx(rp.skin_in + rp.core + rp.skin_out)
    assert rp.slope == 0


def test_caravan_leaves_out_the_tiny_house_books():
    hp, cm = preset(KEI)
    lay = TH.build(hp, cm)
    text = " ".join(f.text for f in lay.findings) + " ".join(f.text for pp in lay.parts.values()
                                                             for f in pp.model.findings)
    assert "Morrison" not in text and "standard width" not in text
    lay = TH.build(replace(hp, caravan=False), cm)
    assert any("Morrison" in f.text for f in lay.findings)
