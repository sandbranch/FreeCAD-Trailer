import math

import pytest

from freecad.trailer import chassis, materials, rules
from freecad.trailer.massmodel import PAYLOAD, MassItem, axle_x_for_nose_fraction, static_loads, summarize
from freecad.trailer.report import Extent, analyse, text


def test_lever_rule():
    # 1000 kg with its centre 2 m behind the coupling, axle at 2.5 m: nose = 1000 * 0.5 / 2.5.
    s = summarize([MassItem("a", 1000, 2000)])
    l = static_loads(s, 2500, 1, 1600)
    assert l.nose == pytest.approx(200)
    assert l.axle_group == pytest.approx(800)
    assert l.left == pytest.approx(400) and l.right == pytest.approx(400)


def test_side_split_and_cg():
    s = summarize([MassItem("a", 600, 2000, 0), MassItem("b", 400, 2000, 400)])
    assert s.y == pytest.approx(160)
    l = static_loads(s, 2000, 2, 1600)
    assert l.nose == pytest.approx(0)
    assert l.right == pytest.approx(1000 * (0.5 + 160 / 1600))
    assert l.per_axle == [pytest.approx(500), pytest.approx(500)]


def test_axle_for_nose_fraction():
    s = summarize([MassItem("a", 1000, 2400)])
    a = axle_x_for_nose_fraction(s, 0.1)
    assert static_loads(s, a, 1, 1500).nose_fraction == pytest.approx(0.1)


def test_frame_mass_by_hand():
    p = chassis.ChassisParams()
    m = chassis.build(p)
    area = 60 * 40 - 54 * 34
    steel = materials.density_per_mm3("steel")
    rails = 2 * p.box_length
    n_cross = len([x for x in m.members if x.name.startswith("Crossmember")])
    cross = n_cross * (p.box_width - 2 * p.section_width)
    yr = p.box_width / 2 - p.section_width / 2
    draw = 2 * math.hypot(p.drawbar_length, yr)
    assert m.frame_mass == pytest.approx((rails + cross + draw) * area * steel)
    # crossmember gaps never larger than the spacing asked for
    xs = sorted(x.p0[0] for x in m.members if x.name.startswith("Crossmember"))
    assert max(b - a for a, b in zip(xs, xs[1:])) <= p.crossmember_spacing + 1e-6


def test_default_axle_and_wheels():
    p = chassis.ChassisParams()
    m = chassis.build(p)
    assert m.axle_x == pytest.approx(p.drawbar_length + 0.6 * p.box_length)
    assert len(m.wheels) == 2
    assert m.overall_width == pytest.approx(p.box_width + 2 * p.wheel_clearance + 2 * p.wheel_width)
    p2 = chassis.ChassisParams(axle_count=2)
    assert len(chassis.build(p2).axle_xs) == 2


def test_profiles_complete():
    ps = rules.profiles()
    assert {"SE", "DE", "GB", "AU-NSW", "US-CA"} <= set(ps)
    for p in ps.values():
        for r in p.rules:
            assert r.get("source"), (p.id, r.get("id"))
            assert r.get("status") in ("checked", "search summary"), (p.id, r.get("id"))


def _design(width=1524, gross=750, brakes="None", axles=1, box=8 * 304.8, body_mass=300, body_x=None):
    p = chassis.ChassisParams(box_width=width, gross_rating=gross, brakes=brakes, axle_count=axles,
                              box_length=box, axle_rating=max(750, gross / axles))
    m = chassis.build(p)
    bx = body_x if body_x is not None else p.drawbar_length + box / 2
    items = [MassItem("body", body_mass, bx, 0, 900, group="body")]
    ext = Extent(p.drawbar_length, p.drawbar_length + box, width / 2, 1500)
    return m, items, ext


def levels(findings, rid):
    return [f.level for f in findings if f.rule == rid]


def test_nz_three_metre_house_too_wide_everywhere():
    m, items, ext = _design(width=3000, gross=3500, brakes="Electric", axles=2, box=7200, body_mass=2500)
    for pid in ("SE", "DE", "GB", "AU-NSW", "US-CA"):
        a = analyse(m, items, ext, rules.profiles()[pid], rules.TowVehicle(max_braked=3500, max_nose=150))
        assert rules.FAIL in levels(a.findings, "width"), pid


def test_heavy_house_beyond_car_licences_in_sweden():
    m, items, ext = _design(gross=3625, brakes="Electric", axles=2, body_mass=2800)
    a = analyse(m, items, ext, rules.profiles()["SE"], rules.TowVehicle(gross_mass=3000, max_braked=3500))
    assert rules.WARN in levels(a.findings, "licence")
    assert rules.FAIL in levels(a.findings, "towing_limit")


def test_licence_steps_sweden():
    m, items, ext = _design(gross=1300, brakes="Overrun", body_mass=500)
    tow = rules.TowVehicle(gross_mass=2400, max_braked=1500)
    a = analyse(m, items, ext, rules.profiles()["SE"], tow)
    lic = [f.text for f in a.findings if f.rule == "licence"][0]
    assert lic.startswith("Licence needed: B96")  # 2400 + 1300 = 3700 kg


def test_unbraked_half_kerb():
    # a kei-size trailer behind a 900 kg car: unbraked limit 450 kg
    m, items, ext = _design(width=1470, gross=550, body_mass=250)
    a = analyse(m, items, ext, rules.profiles()["GB"], rules.TowVehicle(kerb_mass=900, max_unbraked=450))
    assert rules.FAIL in levels(a.findings, "unbraked")


def test_gb_long_single_axle():
    m, items, ext = _design(box=7600, gross=2000, brakes="Overrun", body_mass=1200)
    a = analyse(m, items, ext, rules.profiles()["GB"], rules.TowVehicle(max_braked=2500, max_nose=120))
    assert rules.FAIL in levels(a.findings, "axles")
    assert rules.FAIL in levels(a.findings, "length")


def test_german_nose_minimum_and_lifted_coupling():
    # body far behind the axle: the coupling lifts
    m, items, ext = _design(body_mass=400, body_x=8 * 304.8 + 1219)
    a = analyse(m, items, ext, rules.profiles()["DE"], rules.TowVehicle())
    assert rules.FAIL in levels(a.findings, "nose_min")
    assert rules.FAIL in levels(a.findings, "nose_sign")


def test_report_text_has_sources_and_no_dashes():
    m, items, ext = _design()
    prof = rules.profiles()["SE"]
    tow = rules.TowVehicle()
    t = text(analyse(m, items, ext, prof, tow), prof, tow)
    assert "Nose load" in t and "source:" in t
    assert "\u2013" not in t and "\u2014" not in t
