"""Dormers, ceiling and loft area checks, ship's ladder, fold-down porch,
roof deck and the gooseneck (v0.5)."""

import itertools
import math
import sys
from pathlib import Path

import pytest

from freecad.trailer import chassis as C
from freecad.trailer import exterior as E
from freecad.trailer import geom2d as G
from freecad.trailer import houseparts as H
from freecad.trailer import interior as I
from freecad.trailer import rules
from freecad.trailer import tinyhouse as T
from freecad.trailer.massmodel import MassItem, UNLADEN
from freecad.trailer.report import Extent, analyse

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import house_probe  # noqa: E402

IN = 25.4
FT = 12 * IN


def _rules(findings, rule):
    return [f for f in findings if f.rule == rule]


def _all(lay):
    return lay.findings + [f for pp in lay.parts.values() for f in pp.model.findings]


def _mass(lay):
    return sum(pc.mass for pp in lay.parts.values() for pc in pp.model.pieces)


def _box_overlaps(m):
    """Pairs of xy/xz/yz pieces whose true shapes overlap: same plane,
    overlapping extrusion, convex polygons intersecting."""
    bad = []
    for a, b in itertools.combinations(m.pieces, 2):
        A, B = a.bounds(), b.bounds()
        if not all(A[i] < B[i + 3] - 1e-6 and B[i] < A[i + 3] - 1e-6 for i in range(3)):
            continue
        if a.plane == b.plane and G.is_convex(a.poly) and G.is_convex(b.poly):
            c = G.clip_convex(a.poly, b.poly)
            if c and abs(G.area(c)) > 1.0:
                bad.append((a.name, b.name))
        elif a.plane != b.plane:
            bad.append((a.name, b.name))  # boxes in different planes: the bounds are the shapes here
    return bad


# ------------------------------------------------------------------ dormers


DORMER = [("left", 3048.0, 6096.0, 2950.0)]


def test_dormer_house_has_no_overlaps_and_more_loft():
    plain = T.build(T.TinyHouseParams(), house_probe.house_chassis())
    lay = T.build(T.TinyHouseParams(dormers=DORMER), house_probe.house_chassis())
    assert house_probe.overlaps(lay) == []
    area = lambda la: float(_rules(la.findings, "loft area")[0].text.split("Loft floor ")[1].split(" m2")[0])  # noqa
    assert area(lay) > area(plain)
    assert _mass(lay) > _mass(plain)
    names = [pc.name for pc in lay.parts["Roof"].model.pieces]
    assert any(n.startswith("Dormer cheek left") for n in names)


def test_dormer_raises_the_side_wall_only_over_its_span():
    lay = T.layout(T.TinyHouseParams(dormers=DORMER), house_probe.house_chassis())
    top = lay.parts["Wall left"].params.top_points
    assert top[:3] == [(0.0, 2400.0), (3048.0, 2400.0), (3048.0, 2950.0)]
    assert top[-1] == pytest.approx((6096.0, 2950.0))
    # The rear end wall follows the dormer's profile: higher on the left than the right.
    rear = lay.parts["Wall rear"].params.top_points
    assert rear[0][1] > rear[-1][1] + 400


def test_dormer_through_the_front_end_and_both_sides():
    lay = T.build(T.TinyHouseParams(dormers=[("right", 0.0, 2500.0, 2900.0), ("left", 1500.0, 3500.0, 2900.0)]),
                  house_probe.house_chassis())
    assert house_probe.overlaps(lay) == []


def test_short_dormer_and_shed_roof_are_refused():
    lay = T.build(T.TinyHouseParams(dormers=[("left", 1000.0, 1300.0, 2900.0)]), house_probe.house_chassis())
    assert any("not built" in f.text for f in _all(lay))
    lay = T.build(T.TinyHouseParams(roof=H.SHED, rise=1000, dormers=DORMER), house_probe.house_chassis())
    assert any("gable roofs only" in f.text for f in _all(lay))


def test_flat_dormer_warns():
    p = H.RoofParams(dormers=[("left", 0.0, 3000.0, 3000.0)])  # 600 of the 700 mm rise: very flat
    assert any(f.rule == "roof pitch" and "dormer" in f.text for f in H.build_roof(p).findings)


def test_dormer_list_from_fields():
    hp = T.TinyHouseParams(dormer_side="both", dormer_start=100.0, dormer_end=900.0, dormer_eave=2800.0)
    assert T.dormer_list(hp) == [("left", 100.0, 900.0, 2800.0), ("right", 100.0, 900.0, 2800.0)]
    assert T.dormer_list(T.TinyHouseParams()) == []


# ------------------------------------------------------------------ ceiling and loft area


def test_ceiling_heights():
    lay = T.layout(T.TinyHouseParams(), house_probe.house_chassis())
    ch = _rules(lay.findings, "ceiling height")
    assert all(f.level == "info" for f in ch)
    assert any("under the loft" in f.text for f in ch)
    low = T.layout(T.TinyHouseParams(eave=1900, loft_length=0), house_probe.house_chassis())
    assert [f for f in _rules(low.findings, "ceiling height") if f.level == "warn"]
    under = T.layout(T.TinyHouseParams(room_under=1800), house_probe.house_chassis())
    assert any(f.level == "warn" and "under the loft" in f.text for f in _rules(under.findings, "ceiling height"))


def test_loft_area():
    lay = T.layout(T.TinyHouseParams(), house_probe.house_chassis())
    la = _rules(lay.findings, "loft area")
    assert [f.level for f in la] == ["info"]
    small = T.layout(T.TinyHouseParams(roof=H.SHED, rise=1000, loft_at_front=True), house_probe.house_chassis())
    assert len([f for f in _rules(small.findings, "loft area") if f.level == "warn"]) == 2
    big = T.layout(T.TinyHouseParams(dormers=[("left", 0, 6096, 3000), ("right", 0, 6096, 3000)], rise=900,
                                     loft_length=14 * FT), house_probe.house_chassis())
    assert any("Washington" in f.text for f in _rules(big.findings, "loft area"))


def test_loft_area_counts_16_in_under_a_steep_gable():
    # 700 mm over 1219 mm is steeper than 6:12: 16 in counts; a flat gable needs 3 ft.
    steep = T.layout(T.TinyHouseParams(), house_probe.house_chassis())
    assert "406 mm" in _rules(steep.findings, "loft area")[0].text
    flat = T.layout(T.TinyHouseParams(rise=500), house_probe.house_chassis())
    assert "914 mm" in _rules(flat.findings, "loft area")[0].text


# ------------------------------------------------------------------ ship's ladder


def test_ships_ladder_default_passes_and_parts_apart():
    p = I.ShipsLadderParams()
    m = I.build(p)
    assert not [f for f in m.findings if f.level == "warn"]
    n, r, g = p.steps()
    assert r <= 9.5 * IN and g >= 5 * IN and n * r == pytest.approx(p.top)
    for a, b in itertools.combinations(m.pieces, 2):
        if a.y0 < b.y1 - 1e-6 and b.y0 < a.y1 - 1e-6:
            c = G.clip_convex(a.poly, b.poly)
            assert not c or abs(G.area(c)) < 1.0, (a.name, b.name)
    xs = [x for pc in m.pieces for x, _z in pc.poly]
    assert min(xs) == pytest.approx(0.0, abs=1e-6) and max(xs) == pytest.approx(p.run)


@pytest.mark.parametrize("kw, rule", [(dict(angle=68), "ship's ladder treads"),
                                      (dict(width=18 * IN), "ship's ladder width"),
                                      (dict(tread=8 * IN), "ship's ladder treads"),
                                      (dict(riser=11 * IN, angle=50), "ship's ladder risers")])
def test_ships_ladder_checks(kw, rule):
    assert [f for f in I.build(I.ShipsLadderParams(**kw)).findings if f.rule == rule and f.level == "warn"]


# ------------------------------------------------------------------ porch and roof deck


def _ext(m):
    b = [pc.bounds() for pc in m.pieces]
    return [min(x[i] for x in b) for i in range(3)] + [max(x[i + 3] for x in b) for i in range(3)]


def test_porch_folds_flat_against_the_wall():
    up = E.PorchParams(deployed=True)
    down = E.build(up)
    folded = E.build(E.PorchParams())
    assert down.mass == pytest.approx(folded.mass)
    e = _ext(folded)
    assert e[4] - e[1] == pytest.approx(up.thickness) and e[5] == pytest.approx(up.depth)
    e = _ext(down)
    assert e[4] == pytest.approx(up.depth) and e[2] == pytest.approx(-up.height)
    assert _box_overlaps(down) == [] and _box_overlaps(folded) == []


def test_porch_guard_rule():
    assert any(f.level == "warn" for f in E.build(E.PorchParams(height=800)).findings if f.rule == "porch guard")
    assert all(f.level == "info" for f in E.build(E.PorchParams()).findings if f.rule == "porch guard")


def test_roof_deck_states_and_checks():
    up = E.build(E.RoofDeckParams(deployed=True, gap=(300, 900)))
    flat = E.build(E.RoofDeckParams(gap=(300, 900)))
    assert _ext(flat)[5] < 300 < _ext(up)[5]
    assert up.mass == pytest.approx(flat.mass)
    assert _box_overlaps(up) == [] and _box_overlaps(flat) == []
    p = E.RoofDeckParams(slope=0.1)
    m = E.build(p)
    sleeper = [pc for pc in m.pieces if pc.name.startswith("Sleeper")][0]
    assert G.bbox(sleeper.poly)[3] == pytest.approx(p.deck_top - p.board[0])
    assert any(f.level == "warn" for f in E.build(E.RoofDeckParams(guard=800)).findings)
    assert any("sphere" in f.text for f in E.build(E.RoofDeckParams(baluster_gap=5 * IN)).findings)


# ------------------------------------------------------------------ gooseneck


def _goose(**kw):
    return house_probe.house_chassis(coupling=C.GOOSENECK, drawbar_length=2400, coupling_height=1050, **kw)


def test_gooseneck_chassis_frame():
    m = _goose()
    names = [mb.name for mb in m.members]
    assert "Gooseneck tube" in names and "Neck rail left" in names
    assert not any(n.startswith("Drawbar") for n in names)
    tube = [mb for mb in m.members if mb.name == "Gooseneck tube"][0]
    assert tube.p0[2] == pytest.approx(1050)
    assert any(abs(mb.p0[0]) < 1e-6 for mb in m.members if mb.name.startswith("Neck crossmember"))


def test_gooseneck_checks():
    m = _goose()
    items = [MassItem("house", 3000.0, 4300.0, 0.0, 1500.0, UNLADEN, "house")]
    ext = Extent(-400.0, m.rear_x, 1300.0, 4100.0)
    tow = rules.TowVehicle(max_braked=8000, max_nose=1500, gross_mass=4500, cab_to_pin=1200,
                           bed_rail_height=1400)
    a = analyse(m, items, ext, rules.profiles()["US-CA"], tow)
    rs = {f.rule: f for f in a.findings}
    assert "pin_share" in rs and "bed_rails" in rs and "cab_swing" in rs
    assert rs["cab_swing"].level == "warn"  # 1360 mm swing past a cab 1200 mm away
    assert a.design.length == pytest.approx(m.rear_x + 400.0)
    assert any("ball couplings" in f.text for f in a.findings)
    ball = analyse(house_probe.house_chassis(), items, Extent(0.0, 8000.0, 1300.0, 4100.0),
                   rules.profiles()["US-CA"], tow)
    assert not any(f.rule in ("pin_share", "bed_rails", "cab_swing") for f in ball.findings)


def test_gooseneck_house():
    lay = T.build(T.TinyHouseParams(), _goose())
    assert lay.upper == pytest.approx(2700.0) and lay.step == pytest.approx(1100.0)
    assert {"Floor upper", "Upper guard"} <= set(lay.parts)
    assert house_probe.overlaps(lay) == []
    assert (0.0, lay.upper, lay.step) in lay.parts["Wall left"].params.notches
    assert any(f.rule == "raised floor" and "loft" in f.text for f in lay.findings)
    door = [o for o in lay.parts["Wall right"].params.openings if o.kind == "door"][0]
    assert lay.length - door.u1 > lay.upper  # the door opens onto the main floor


def test_window_into_a_raised_floor_fails():
    from freecad.trailer import framing as Fr
    from freecad.trailer import studwall as W
    p = W.StudWallParams(notches=[(0.0, 2700.0, 1100.0)],
                         openings=[Fr.Opening(2000.0, 900.0, 600.0, 900.0, "window", 140.0, "W")])
    assert any(f.rule == "opening over a notch" for f in W.build(p).findings)
    lay = T.layout(T.TinyHouseParams(), _goose())
    for role in ("Wall left", "Wall right"):
        p = lay.parts[role].params
        assert not any(f.rule == "opening over a notch" for f in W.build(p).findings), role


def test_wall_outline_with_a_notch_from_the_start_is_simple():
    from freecad.trailer import framing as Fr
    out = Fr.wall_outline(5000.0, [(0.0, 2400.0), (5000.0, 2400.0)], [(0.0, 2000.0, 1100.0)])
    assert out[0] == (0.0, 1100.0) and (0.0, 0.0) not in out
    assert G.area(out) == pytest.approx(-(5000 * 2400 - 2000 * 1100)) or \
        G.area(out) == pytest.approx(5000 * 2400 - 2000 * 1100)
