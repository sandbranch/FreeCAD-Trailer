"""Roof shapes, loft guard, interior parts and the stove clearance."""

import math
import sys
from pathlib import Path

import pytest

from freecad.trailer import catalogue as K
from freecad.trailer import geom2d as G
from freecad.trailer import houseparts as H
from freecad.trailer import interior as I
from freecad.trailer import pieces as P
from freecad.trailer import tinyhouse as T

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import house_probe  # noqa: E402

IN = 25.4


def _texts(m):
    return " | ".join(f.text for f in m.findings)


# ------------------------------------------------------------------ roofs


def test_gable_profile_unchanged():
    p = H.RoofParams(kind=H.GABLE, width=2438, eave=2400, rise=700, floor_top=0)
    assert p.bottom(1219) == pytest.approx(2400)
    assert p.bottom(0) == pytest.approx(3100)
    assert p.slope == pytest.approx(700 / 1219)
    # top surface square to the slope, as before the profile rewrite
    k = math.sqrt(1 + p.slope ** 2)
    assert p.top(600) == pytest.approx(p.bottom(600) + (p.depth + p.sheathing + p.roofing) * k)


def test_arched_through_eaves_and_crown():
    p = H.RoofParams(kind=H.ARCHED, width=2438, eave=2400, rise=700, floor_top=0)
    assert p.bottom(0) == pytest.approx(3100)
    assert p.bottom(1219) == pytest.approx(2400)
    assert p.bottom(-1219) == pytest.approx(2400)
    # chords stay above the eave line inside the walls
    assert all(p.bottom(y) >= 2400 - 1e-6 for y in range(-1219, 1220, 25))
    assert "arch rise" not in _texts(H.build_roof(p))


def test_arched_rise_capped():
    p = H.RoofParams(kind=H.ARCHED, width=2438, eave=2400, rise=1200, floor_top=0)
    assert p.bottom(0) == pytest.approx(2400 + H.ARCH_MAX * 1219)
    assert "no steeper than 2 in 1" in _texts(H.build_roof(p))


def test_gambrel_knee():
    p = H.RoofParams(kind=H.GAMBREL, width=2438, eave=2400, rise=900, floor_top=0)
    ak = 1219 * (1 - p.knee)
    assert p.bottom(ak) == pytest.approx(2400 + 900 * p.knee_rise)
    assert p.slope_at(1100) > p.slope_at(200)  # steep lower slope, flat upper slope


@pytest.mark.parametrize("kind", H.ROOFS)
def test_roof_bands_do_not_cross_themselves(kind):
    p = H.RoofParams(kind=kind, width=2438, eave=2400, rise=700)
    for pc in H.build_roof(p).pieces:
        assert len(G.remove_loops(pc.poly, closed=True)) == len(pc.poly), pc.name
        assert G.area(pc.poly) != 0


@pytest.mark.parametrize("kw", [dict(roof=H.ARCHED, rise=731), dict(roof=H.GAMBREL, rise=900),
                                dict(roof=H.ARCHED, rise=600, loft_at_front=True)])
def test_new_roofs_no_overlaps(kw):
    lay = T.build(T.TinyHouseParams(**kw), house_probe.house_chassis())
    assert house_probe.overlaps(lay) == []


# ------------------------------------------------------------------ loft guard


def test_loft_guard_height_and_gap():
    lay = T.build(T.TinyHouseParams(), house_probe.house_chassis())
    lp = lay.parts["Loft"].params
    head = [f for f in lay.findings if f.rule == "loft headroom"][0]
    clear = float(head.text.split("headroom ")[1].split(" mm")[0])
    assert lp.guard == pytest.approx(math.ceil(min(36 * IN, clear / 2) / 5) * 5)
    posts = [pc for pc in lay.parts["Loft"].model.pieces if "guard post" in pc.name]
    assert posts
    g0, g1 = lp.gap
    for pc in posts:
        y0, y1 = min(y for _, y in pc.poly), max(y for _, y in pc.poly)
        assert y1 <= g0 + 1e-6 or y0 >= g1 - 1e-6
    assert not [f for f in lay.findings if f.rule == "loft guard"]


def test_loft_guard_too_low_warns():
    lay = T.build(T.TinyHouseParams(loft_guard=200), house_probe.house_chassis())
    assert [f for f in lay.findings if f.rule == "loft guard"]


# ------------------------------------------------------------------ stairs and ladder


def test_stairs_divide_the_rise():
    p = I.StairParams(top=2100)
    n, r, climb = p.steps()
    assert n * r == pytest.approx(2100) and r <= p.riser + 1e-9
    m = I.build(p)
    tops = sorted({round(pc.y1, 6) for pc in m.pieces if pc.plane == "xy"})
    assert tops[-1] == pytest.approx(2100 - r)  # the last riser climbs into the loft
    assert max(max(x for x, _ in pc.poly) for pc in m.pieces if pc.plane == "xy") == pytest.approx(p.run)
    assert m.keepouts and m.keepouts[0].rule == "stair headroom"
    assert not [f for f in m.findings if f.level == "warn"]


def test_stairs_landing_platform():
    p = I.StairParams(top=2100, landing=True)
    m = I.build(p)
    plat = [pc for pc in m.pieces if pc.name == "Landing platform tread"][0]
    assert plat.y1 == pytest.approx(2100 - 17 * IN)
    assert not [f for f in m.findings if f.level == "warn"]
    bad = I.build(I.StairParams(top=2100, landing=True, landing_depth=12 * IN, landing_rise=22 * IN))
    assert len([f for f in bad.findings if f.rule == "landing platform"]) == 2


def test_stairs_checks():
    def warns(**kw):
        return {f.rule for f in I.build(I.StairParams(**kw)).findings if f.level == "warn"}
    assert warns(width=18 * IN) == {"stair width"}
    assert warns(top=2600, riser=13 * IN) == {"stair riser"}  # 8 risers of 325 mm
    assert warns(top=12 * 7.5 * IN, riser=7.5 * IN, tread=8 * IN) == {"stair tread"}  # needs 10 in
    assert warns(riser=7.5 * IN, tread=11 * IN) == {"stair riser"}  # 2100 mm in 12 risers of 175 mm, under 7 in
    m = I.build(I.StairParams(width=22 * IN))
    assert [f for f in m.findings if f.rule == "stair width" and f.level == "info"]


def test_ladder_checks():
    ok = I.build(I.LadderParams(top=2100, extension=300))
    assert not [f for f in ok.findings if f.level == "warn"]
    bad = I.build(I.LadderParams(top=2100, angle=85, width=10 * IN, spacing=16 * IN))
    assert {"ladder width", "ladder rungs", "ladder angle"} <= {f.rule for f in bad.findings}
    # rails stand on the floor
    rail = [pc for pc in ok.pieces if "rail" in pc.name][0]
    assert min(z for _, z in rail.poly) == pytest.approx(0.0)


# ------------------------------------------------------------------ counter, box


def _boxes_overlap(m):
    def bb(pc):
        pts = [P.to3d(pc.plane, u, v, w) for u, v in pc.poly for w in (pc.y0, pc.y1)]
        return [(min(p[i] for p in pts), max(p[i] for p in pts)) for i in range(3)]
    bbs = [(pc.name, bb(pc)) for pc in m.pieces]
    out = []
    for i in range(len(bbs)):
        for j in range(i + 1, len(bbs)):
            a, b = bbs[i][1], bbs[j][1]
            if all(min(a[k][1], b[k][1]) - max(a[k][0], b[k][0]) > 0.01 for k in range(3)):
                out.append((bbs[i][0], bbs[j][0]))
    return out


def test_counter_and_box_pieces_apart():
    c = I.build(I.CounterParams(length=2400, gaps=[(1800, 2400)], sink=(300, 800, 80, 480)))
    assert _boxes_overlap(c) == []
    # no carcass in the fridge gap
    for pc in c.pieces:
        if pc.name != "Worktop":
            xs = [p[0] for p in pc.poly] if pc.plane != "yz" else [pc.y0, pc.y1]
            assert max(xs) <= 1800 + 1e-6
    whole = I.build(I.CounterParams(length=2400, gaps=[(1800, 2400)]))
    top = [pc for pc in whole.pieces if pc.name == "Worktop"][0]
    cut = [pc for pc in c.pieces if pc.name == "Worktop"][0]
    assert top.mass - cut.mass == pytest.approx(500 * 400 * 38 * 735e-9)
    b = I.build(I.BoxParams(length=1000, depth=500, height=450, dividers=1))
    assert _boxes_overlap(b) == []
    t = 18
    vol = 1000 * 500 * t + 2 * 1000 * (450 - t) * t + 3 * (500 - 2 * t) * (450 - t) * t
    assert b.mass == pytest.approx(vol * 460e-9)


# ------------------------------------------------------------------ stove


def test_stove_clearance():
    it = K.item("stove_wood_tiny_3kw")
    m = K.model(it)
    z = m.keepouts[0].piece
    xs = [x for x, _ in z.poly]
    assert max(xs) - min(xs) == pytest.approx(it.size[0] + 2 * 36 * IN)
    assert z.y1 == pytest.approx(it.size[2] + 36 * IN)
    assert K.stove_clearance(None, True) == pytest.approx(36 * IN * 0.34)
    lab = K.model(it, clearance=400)
    xs = [x for x, _ in lab.keepouts[0].piece.poly]
    assert max(xs) - min(xs) == pytest.approx(it.size[0] + 800)
    assert not K.model(K.item("fridge_230v_97l")).keepouts


def test_stairs_notched_over_a_wheel_well():
    plain = I.build(I.StairParams())
    cut = I.build(I.StairParams(notch=(800, 1600, 0, 150, 140)))
    # the left side panels (18 mm) lose 800 x 140; fronts at x 1016, 1270, 1524 lose 140 x 132
    lost = (800 * 140 * 18 + 3 * 18 * 140 * (150 - 18)) * 460e-9
    assert plain.mass - cut.mass == pytest.approx(lost)
    for pc in cut.pieces:
        if pc.plane == "xz" and pc.y0 < 150 - 1e-6:
            xs = [u for u, _ in pc.poly]
            zs = [v for _, v in pc.poly]
            assert min(zs) >= 140 - 1e-6 or max(xs) <= 800 + 1e-6 or min(xs) >= 1600 - 1e-6, pc.name
