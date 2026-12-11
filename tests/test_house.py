"""Stud walls, framing and the tiny house layout (pure Python)."""

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import house_probe  # noqa: E402
from freecad.trailer import framing as Fr  # noqa: E402
from freecad.trailer import geom2d as G  # noqa: E402
from freecad.trailer import houseparts as H  # noqa: E402
from freecad.trailer import pieces as P  # noqa: E402
from freecad.trailer import studwall as W  # noqa: E402
from freecad.trailer import tinyhouse as TH  # noqa: E402

IN = 25.4


def _no_overlap_2d(polys):
    for i, (na, a) in enumerate(polys):
        for nb, b in polys[i + 1:]:
            if G.is_convex(a):
                c = G.clip_convex(b, a)
                assert len(c) < 3 or abs(G.area(c)) < 1.0, (na, nb)


def test_framing_fills_the_wall_exactly():
    """Members, cavities and window frame tile the inside of the edge frame:
    a gable wall with a door, a window and a wheel well notch."""
    door = Fr.Opening(1000, 0, 900, 2032, "door", 140)
    win = Fr.Opening(3000, 900, 1200, 1000, "window", 140)
    ol = Fr.wall_outline(6000, [(0, 2400), (3000, 3000), (6000, 2400)],
                         [(door.u, door.u1, door.v1), (4500, 5500, 300)])
    fw = Fr.frame_wall(ol, [door, win], 38.1, 610)
    parts = list(fw.members) + list(fw.cells)
    _no_overlap_2d(parts)
    covered = sum(abs(G.area(p)) for _n, p in parts) + abs(G.area(fw.frames[0][1]))
    assert abs(abs(G.area(fw.inner)) - covered) < 1.0


def test_studs_every_spacing_and_kings_beside_openings():
    p = W.StudWallParams(length=4000, height=2400,
                         openings=[Fr.Opening(1500, 900, 762, 1067, "window", 139.7, "W")])
    m = W.build(p)
    studs = [pc for pc in m.pieces if pc.name.startswith("Stud")]
    cripples = [pc for pc in m.pieces if pc.name.startswith("Cripple")]
    assert cripples, "a grid stud over the window becomes cripples"
    xs = sorted(G.centroid(pc.poly)[0] for pc in studs)
    assert any(abs(x - (1500 - 38.1 * 1.5)) < 1 for x in xs), "king stud left of the window"
    gaps = [b - a for a, b in zip(xs, xs[1:]) if not (a < 1500 and b > 1500 + 762)]
    assert max(gaps) <= 24 * IN + 1, "studs at most 24 in apart away from the window"


def test_lone_wall_mass_is_volume_times_density():
    m = W.build(W.StudWallParams(length=3000, height=2400))
    for pc in m.pieces:
        assert abs(pc.mass - pc.volume * P.density(pc.material) * 1e-9) < 1e-9
    assert 80 < m.mass < 250


def test_door_narrower_than_standard_warns():
    m = W.build(W.StudWallParams(openings=[Fr.Opening(1000, 0, 24 * IN, 80 * IN, "door", 139.7, "D")]))
    assert any(f.rule == "door width" and f.level == "warn" for f in m.findings)


def test_subfloor_joists_miss_crossmembers():
    p = H.SubfloorParams(length=6096, avoid=[(590, 640), (1200, 1250), (1800, 1850)])
    m = H.build_subfloor(p)
    assert not [f for f in m.findings if f.rule == "joists over frame"]
    joists = [pc for pc in m.pieces if pc.name.startswith("Joist")]
    for pc in joists:
        x0, _y0, x1, _y1 = G.bbox(pc.poly)
        assert not any(x1 > a and x0 < b for a, b in p.avoid)


def test_house_default_layout():
    cm = house_probe.house_chassis()
    lay = TH.build(TH.TinyHouseParams(), cm)
    assert set(lay.parts) == set(TH.ROLES) - {"Floor upper", "Upper guard"}  # those only on a gooseneck
    top = dict(lay.stack)["Highest point above the road"]
    assert top <= 13.5 * 12 * IN, "inside the US 13'6\" envelope (Morrison p. 74)"
    assert abs(lay.floor_top - (0.5 + 3.5 * IN + 23 / 32 * IN)) < 1e-6
    loft = lay.parts["Loft"].params
    assert abs(loft.room_under - 76 * IN) < 1e-6
    assert not [f for f in lay.findings if f.level == "fail"]
    for pp in lay.parts.values():
        assert not [f for f in pp.model.findings if f.level == "fail"], pp.role


def test_house_parts_do_not_overlap():
    cm = house_probe.house_chassis()
    for roof in H.ROOFS:
        lay = TH.build(TH.TinyHouseParams(roof=roof), cm)
        assert house_probe.overlaps(lay) == [], roof


def test_house_mass_in_a_sane_range():
    """Shell only (no interior, appliances or water): below Morrison's
    400 to 600 lb/ft with the trailer (p. 163), as it should be."""
    cm = house_probe.house_chassis()
    lay = TH.build(TH.TinyHouseParams(), cm)
    house = sum(pp.model.mass for pp in lay.parts.values())
    total = house + sum(i.mass for i in cm.mass_items)
    assert 1500 < house < 2600
    f = TH.mass_per_length_finding(total, lay.length)
    assert f.level == "warn" and "kg per metre" in f.text


def test_loft_too_high_fails_and_low_room_is_noted():
    cm = house_probe.house_chassis()
    lay = TH.layout(TH.TinyHouseParams(room_under=2300), cm)
    assert any(f.rule == "loft" and f.level == "fail" for f in lay.findings)
    low = TH.build(TH.TinyHouseParams(room_under=1700), cm)
    assert any(f.rule == "room under loft" for f in low.parts["Loft"].model.findings)


def test_loft_window_sill_for_escape():
    cm = house_probe.house_chassis()
    hp = TH.TinyHouseParams()
    lay = TH.layout(hp, cm)
    loft_top = lay.parts["Loft"].params.top - lay.floor_top
    hp.openings = {"Wall rear": [Fr.Opening(800, loft_top + 1300, 600, 400, "window", 139.7, "Loft window")]}
    lay = TH.layout(hp, cm)
    assert any(f.rule == "loft egress" for f in lay.findings)
    hp.openings = {"Wall rear": [Fr.Opening(800, loft_top + 500, 600, 400, "window", 139.7, "Loft window")]}
    assert not any(f.rule == "loft egress" for f in TH.layout(hp, cm).findings)


def test_door_over_wheel_well_fails():
    cm = house_probe.house_chassis()
    lay = TH.layout(TH.TinyHouseParams(), cm)
    a, b, _h = lay.parts["Wall right"].params.notches[0]
    hp = TH.TinyHouseParams(openings={"Wall right": [Fr.Opening(a + 50, 0, 914, 2032, "door", 139.7, "D")]})
    lay = TH.build(hp, cm)
    assert any(f.level == "fail" for f in lay.parts["Wall right"].model.findings)


def test_no_wells_when_wheels_outside_the_house():
    cm = house_probe.house_chassis(box_width=1600.0)
    lay = TH.layout(TH.TinyHouseParams(width=1500.0), cm)
    assert "Wheel well left" not in lay.parts


def test_despike_keeps_area():
    poly = [(0, 0), (10, 0), (10, 10), (10, 20), (10, 5), (0, 5)]
    d = G.despike(poly)
    assert math.isclose(abs(G.area(d)), abs(G.area(poly)))
    assert (10, 20) not in d
