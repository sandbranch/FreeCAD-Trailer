"""Teardrop body, plane geometry and sheet layout (pure Python)."""

import math

import pytest

from freecad.trailer import chassis as C
from freecad.trailer import geom2d as G
from freecad.trailer import report, rules
from freecad.trailer import sheets as S
from freecad.trailer import teardrop as T

IN = 25.4


def model(**kw):
    cp = C.ChassisParams(**{k[3:]: v for k, v in kw.items() if k.startswith("ch_")})
    cm = C.build(cp)
    p = T.TeardropParams(**{k: v for k, v in kw.items() if not k.startswith("ch_")})
    return T.build(p, cp, cm.wheels), cm


def finding(m, rule):
    return [f for f in m.findings if f.rule == rule]


# --- plane geometry ---------------------------------------------------------


def test_area_offset_clip():
    sq = G.rect(0, 0, 100, 50)  # clockwise in (x, z)
    assert G.area(sq) == pytest.approx(-5000)
    inner = G.offset(sq, 10, closed=True)  # right-hand side of a clockwise outline = inside
    assert abs(G.area(inner)) == pytest.approx(80 * 30)
    assert G.centroid(inner) == pytest.approx((50, 25))
    half = G.clip_rect(sq, 0, 50)
    assert abs(G.area(half)) == pytest.approx(2500)
    # Per-edge offsets: the last edge (closing, along z = 0) stays put.
    up = G.offset(sq, [10, 10, 10, 0], closed=True)
    assert G.bbox(up) == pytest.approx((10, 0, 90, 40))


def test_spline_passes_through_points():
    pts = [(0, 0), (100, 80), (250, 100), (400, 30)]
    s = G.catmull_rom(pts, 8)
    for p in pts:
        assert min(math.dist(p, q) for q in s) < 1e-9


def test_band_area_is_length_times_depth_on_a_straight_line():
    b = G.band([(0, 0), (500, 0)], 20)
    assert abs(G.area(b)) == pytest.approx(500 * 20)


# --- the book's trailer -----------------------------------------------------


def test_wall_panels_follow_the_book_sections():
    """Book p. 48: front 14 in, door section 48 in, galley 44 in."""
    m, _cm = model()
    x0 = G.bbox(m.outline)[0]
    edges = [x0] + m.wall_seams + [G.bbox(m.outline)[2]]
    lengths = [b - a for a, b in zip(edges, edges[1:])]
    assert lengths == pytest.approx([14 * IN, 48 * IN, 44 * IN], abs=1)
    # The hinge sits on the seam between door and galley sections.
    assert m.hinge[0] == pytest.approx(edges[2], abs=1)


def test_half_inch_plywood_within_the_book_list():
    """Book pp. 74-75: each wall from three 4 x 8 ft sheets of 1/2 in plywood;
    p. 50 buys seven such sheets for walls, shelves and flooring."""
    m, _cm = model()
    walls = [f for f in m.flat if f.name.startswith("Inner wall")]
    assert sum(f.count for f in walls) == 6
    sw, sl = T.SHEET_SIZES["4 x 8 ft"]
    sheets, big = S.nest(m.flat, sw, sl)
    assert not big
    assert S.summary(sheets)[("birch_plywood", 12.7)] <= 7


def test_book_checks_pass_by_default():
    m, _cm = model()
    levels = {f.rule: f.level for f in m.findings}
    assert levels["hatch clearance"] == rules.OK
    assert levels["gas struts"] == rules.OK
    assert levels["door margin"] == rules.OK
    assert not [f for f in m.findings if f.level == rules.FAIL]
    assert 12 * IN <= m.strut_closed < m.strut_open <= 20 * IN


def test_spars_every_five_inches_along_the_roof():
    m, _cm = model()
    spars = [p for p in m.pieces if p.component == "spars"]
    assert len(spars) == m.spar_count
    cs = [G.centroid(p.poly) for p in spars]
    gaps = [math.dist(a, b) for a, b in zip(cs, cs[1:-1])]
    assert all(abs(g - 5 * IN) < 8 for g in gaps)  # chords of a 5 in arc
    # The book's material list has 24 rafters for a roof with extra
    # spars at seams, window and vent (pp. 50, 87); ours has none of those.
    assert 16 <= m.spar_count <= 24


def test_masses_add_up_and_sit_between_references():
    m, cm = model()
    items = m.mass_items()
    assert sum(i.mass for i in items) == pytest.approx(m.mass)
    assert all(i.group == "body" for i in items)
    a = report.analyse(cm, items, report.Extent(*m.extent()), rules.profiles()["SE"], rules.TowVehicle())
    # Lighter than the book author's own trailer (about 1,400 lb = 635 kg
    # dry, p. 215, with battery, mattress and hardware this model leaves
    # out) and heavier than a bare commercial teardrop of about 740 lb =
    # 336 kg (p. 26).
    assert 336 < a.unladen.mass < 635


def test_single_plywood_wall_is_a_little_lighter():
    """Book p. 39: one 3/4 in plywood wall with aluminium is a little lighter."""
    walls = ("walls", "wall framing", "insulation", "side sheathing", "side aluminium", "doors")
    framed, _ = model()
    single, _ = model(wall=T.WALL_SINGLE, skin=T.SKIN_AL)
    mf = sum(p.mass for p in framed.pieces if p.component in walls)
    ms = sum(p.mass for p in single.pieces if p.component in walls)
    assert ms < mf
    assert not [p for p in single.pieces if p.component in ("wall framing", "insulation")]


def test_camp_state_keeps_travel_mass_and_extent():
    travel, _ = model()
    camp, _ = model(state=T.CAMP)
    assert camp.mass == pytest.approx(travel.mass)
    for a, b in zip(camp.mass_items(), travel.mass_items()):
        assert (a.x, a.z) == pytest.approx((b.x, b.z))
    assert camp.extent() == pytest.approx(travel.extent())
    # but the hatch really is up
    hatch = [p for p in camp.pieces if p.moves]
    assert max(G.bbox(p.poly)[3] for p in hatch) > travel.extent()[3] + 300


def test_hatch_clearance_fails_for_a_tall_cabinet():
    m, _cm = model(upper_height=1350.0)
    f = [f for f in finding(m, "hatch clearance") if f.level != rules.OK]
    assert f and "3 in" in f[0].text and "pp. 80, 171" in f[0].source


def test_strut_and_door_warnings():
    m, _cm = model(strut_body=(50.0, -100.0))
    assert finding(m, "gas struts")[0].level == rules.WARN
    m, _cm = model(door_sill=300.0)
    assert finding(m, "door margin")[0].level in (rules.WARN, rules.FAIL)


def test_wheels_under_the_body_fail():
    m, _cm = model(ch_wheels_outside=False)
    assert [f for f in finding(m, "wheels") if f.level == rules.FAIL]


def test_drawn_curve_sets_size():
    cp = C.ChassisParams()
    zf = cp.frame_top + 0.75 * IN
    curve = [(1300, zf + 200), (1500, zf + 1000), (2200, zf + 1300), (3000, zf + 900), (3600, zf + 150)]
    p = T.TeardropParams(curve=G.catmull_rom(curve, 12), counter_height=0, upper_height=0)
    m = T.build(p, cp)
    x0, _z0, x1, z1 = G.bbox(m.outline)
    assert (x0, x1) == pytest.approx((1300, 3600))
    assert z1 == pytest.approx(zf + 1300, abs=40)


def test_no_overlaps_between_solid_pieces():
    """Pieces that share a y range must not overlap in the side view.

    Exact for every pair where one piece is convex (spars, posts, boards,
    panels): the other is clipped by it. Layers made by offsetting the
    curve (skin, sheathing, edge frame) are disjoint by construction."""
    m, _cm = model()
    solid = [p for p in m.pieces if p.material]
    clash = []
    for i, a in enumerate(solid):
        for b in solid[i + 1:]:
            if min(a.y1, b.y1) - max(a.y0, b.y0) <= 0.01:
                continue
            for cvx, other in ((a, b), (b, a)):
                if G.is_convex(cvx.poly) and not cvx.holes:
                    common = G.clip_convex(other.poly, cvx.poly)
                    ov = abs(G.area(common)) if len(common) >= 3 else 0.0
                    for h in other.holes:
                        hc = G.clip_convex(h, cvx.poly)
                        ov -= abs(G.area(hc)) if len(hc) >= 3 else 0.0
                    if ov > 1.0:
                        clash.append((a.name, b.name, round(ov)))
                    break
    assert not clash, clash[:10]


def shrink(poly, d=0.5):
    """Pull a polygon in a little toward its centroid, so touching is no overlap."""
    cx, cz = G.centroid(poly)
    out = []
    for x, z in poly:
        L = math.hypot(x - cx, z - cz) or 1.0
        out.append((x - (x - cx) / L * d, z - (z - cz) / L * d))
    return out


# --- sheet layout -----------------------------------------------------------


def test_layout_parts_on_their_sheets_without_overlap():
    m, _cm = model()
    for size in T.SHEET_SIZES.values():
        sheets, big = S.nest(m.flat, *size)
        n_parts = sum(f.count for f in m.flat)
        assert sum(len(s.parts) for s in sheets) + len(big) == n_parts
        for s in sheets:
            for p in s.parts:
                x0, z0, x1, z1 = G.bbox(p.outline)
                assert x0 >= -1e-6 and z0 >= -1e-6 and x1 <= s.width + 1e-6 and z1 <= s.length + 1e-6
            for i, a in enumerate(s.parts):
                for b in s.parts[i + 1:]:
                    assert not S.overlaps(shrink(a.outline), shrink(b.outline)), (a.name, b.name)


def test_hatch_ribs_nest_inside_each_other():
    m, _cm = model()
    sheets, _big = S.nest(m.flat, *T.SHEET_SIZES["4 x 8 ft"])
    holding = [sum(p.name.startswith("Hatch rib") for p in s.parts) for s in sheets]
    assert sum(holding) == 4 and max(holding) >= 2


def test_dxf_is_plain_r12():
    m, _cm = model()
    sheets, _big = S.nest(m.flat, *T.SHEET_SIZES["1220 x 2440"])
    text = S.dxf(sheets)
    lines = text.splitlines()
    assert lines[:4] == ["0", "SECTION", "2", "HEADER"]
    assert lines[-2:] == ["0", "EOF"]
    assert text.count("\nLINE\n") > 100
    assert "\u2013" not in text and "\u2014" not in text


def test_offset_of_a_sharp_notch_has_no_loop():
    """A concave corner offset inward makes a swallowtail; it must be cut."""
    v = [(0, 0), (0, 100), (50, 100), (50, 20), (60, 20), (60, 100), (200, 100), (200, 0)]
    inner = G.offset(v, 15, closed=True)
    n = len(inner)
    for i in range(n):
        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue
            assert G._seg_hit(inner[i], inner[(i + 1) % n], inner[j], inner[(j + 1) % n]) is None
