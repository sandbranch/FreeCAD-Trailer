"""Lifting roof (construction type B1, a level pop-top), pure Python.

A rigid roof panel that rises level off the walls' tops, with fabric side
walls between, lifted by gas struts or electric linear actuators at the
corners, or by a scissor along each side. It is a roof kind (LIFTING) of
houseparts.RoofParams, so the house layout puts it on any box of walls:
a box caravan, a kei-size trailer or a tiny house.

Travel state: the panel rests on the walls (a seal between), its skirt
hanging down outside the wall facing, the fabric folded in a band under
the panel inside the lining. Camp state (`raised`): the panel `lift` mm
higher and the fabric standing on the wall tops. The mechanism is drawn
in either state; the trailer check always uses travel (the house part
builds it lowered for the mass and the extent).

What makers do (docs/makers/, figures there with their sources): a rigid
roof raised by "a pair of electric linear actuators" (Safari Condo Alto
R, search summary) to 82 in inside; "scissors and pneumatic cylinders,
+45 cm" (Hunter Nature NTR 4X); horizontal-lift pop-tops on kei trailers
(CORO: 1425 mm inside, 1825 mm raised); travel and raised heights of
off-road pop-tops 2640/3040 mm (Lifestyle Iconn) and 2610/3160 mm (Zone
RV). So lifts of 400 to 550 mm. A van pop-up roof maker builds its top as
fibreglass sheets on foam in a PVC frame, 141 mm closed (Lippert Fiocco
sell sheet). Strut and actuator lengths are from data sheets (below), the
fabric from an acrylic canvas data sheet (materials.py); the panel's
build-up, the unit masses and the actuator section are estimates.
"""

import math

from . import geom2d as G
from .pieces import PartModel, Piece
from .rules import FAIL, INFO, WARN, Finding

STRUTS = "Gas struts"
ACTUATORS = "Actuators"
SCISSORS = "Scissors"
MECHANISMS = [STRUTS, ACTUATORS, SCISSORS]

#: Gas struts: Suspa type 16-4 (22 mm tube, 10 mm rod, stroke up to
#: 495 mm, 100 to 1200 N): extended length thread to thread is twice the
#: stroke plus 52 mm up to 248 mm stroke, plus about 58 mm from 295 mm
#: (948 mm for 445 mm), so closed = stroke + dead length.
SUSPA = ("Suspa gas strut type 16-4, https://suspa.com/global/products/gas-struts/gas-struts-type-16-4 "
         "(read 2026-12-12)")
STRUT_MAX_STROKE = 495.0
STRUT_FORCE = (100.0, 1200.0)
#: Actuators: LINAK LA36 data sheet (2013.12): built-in length 200 mm +
#: stroke under 300 mm stroke, 250 mm + stroke from 300 mm; 12 V push up
#: to 10 000 N by spindle and gear.
LINAK = ("LINAK LA36 data sheet, https://media.distrelec.com/Web/Downloads/_e/ng/"
         "linear_actuator_la36_data_sheet_eng.pdf (read 2026-12-12)")


def dead_length(mech, stroke):
    if mech == STRUTS:
        return 52.0 if stroke <= 248 else 58.0
    if mech == ACTUATORS:
        return 200.0 if stroke < 300 else 250.0
    return 0.0


#: Unit cross-sections (body, rod): the strut's from Suspa; the actuator's
#: and all unit masses are estimates (no data sheet gave them).
SECTION = {STRUTS: (22.0, 10.0), ACTUATORS: (60.0, 30.0)}
UNIT_MASS = {STRUTS: 0.5, ACTUATORS: 3.0, SCISSORS: 4.0}
G_ACC = 9.81


def units_of(p):
    """Lift units: struts or actuators at the corners (and between, in
    pairs along the sides), or one scissor a side."""
    if p.mechanism == SCISSORS:
        return 2
    n = p.units or (2 if p.mechanism == ACTUATORS else 4)
    return max(2, n + (n % 2))


def geometry(p):
    """Heights and lengths of the mechanism, shared by build() and the
    checks: (z_floor, z_wall_top, z_panel_travel, z_panel_now, stroke,
    closed, z_mount)."""
    z0 = p.floor_top + p.eave
    zt = z0 + p.seal
    zn = zt + (p.lift if p.raised else 0.0)
    stroke = p.stroke or p.lift
    closed = stroke + dead_length(p.mechanism, stroke)
    return p.floor_finish, z0, zt, zn, stroke, closed, zt - closed


def _ring(x0, y0, x1, y1, e):
    return G.rect(x0, y0, x1, y1), [G.rect(x0 + e, y0 + e, x1 - e, y1 - e)]


def build(p):
    """PartModel of a LIFTING roof (houseparts.RoofParams)."""
    m = PartModel(p.name)
    hw, L = p.width / 2, p.length
    f = p.facing + p.skirt_gap  # skirt's inside face, past the wall framing
    xo0, xo1, yo = -(f + p.skirt_t), L + f + p.skirt_t, hw + f + p.skirt_t
    zf, z0, zt, zb, stroke, closed, zm = geometry(p)
    mv = dict(moves=True)

    def xy(name, comp, mat, poly, za, zz, **kw):
        m.pieces.append(Piece(name, comp, mat, poly, za, zz, plane="xy", **{**mv, **kw}))

    # Panel: inner skin, core in an edge frame, outer skin (estimates).
    z = zb
    xy("Roof inner skin", "lining", p.ceiling_material, G.rect(xo0, -yo, xo1, yo), z, z + p.skin_in)
    z += p.skin_in
    e = min(p.edge, yo / 2)
    ring, hole = _ring(xo0, -yo, xo1, yo, e)
    xy("Roof edge frame", "roof framing", p.timber, ring, z, z + p.core, holes=hole)
    if p.insulation != "none":
        xy("Roof core", "insulation", p.insulation, hole[0], z, z + p.core)
    z += p.core
    xy("Roof outer skin", "roofing", p.roofing_material, G.rect(xo0, -yo, xo1, yo), z, z + p.skin_out)

    # Skirt: down from the panel outside the wall facing (sides full
    # length, ends between them).
    if p.skirt > 0:
        sk = G.rect(xo0, zb - p.skirt, xo1, zb)
        for sd in (-1, 1):
            a, b = sorted((sd * (hw + f), sd * yo))
            m.pieces.append(Piece(f"Roof skirt {'left' if sd < 0 else 'right'}", "roofing", p.roofing_material,
                                  sk, a, b, **mv))
        ske = G.rect(-(hw + f), zb - p.skirt, hw + f, zb)
        for name, a, b in (("front", xo0, -f), ("rear", L + f, xo1)):
            m.pieces.append(Piece(f"Roof skirt {name}", "roofing", p.roofing_material, ske, a, b, plane="yz",
                                  **mv))

    # Fabric: standing on the wall tops when raised; folded in a band
    # under the panel, inside the lining, for travel.
    d, tl = p.wall, p.lining
    x0i, x1i, half = d + tl, L - d - tl, hw - d - tl
    tf = p.fabric_t
    height = zb - z0
    if p.raised:
        yf, xa, xb = hw - d / 2, d / 2, L - d / 2
        for sd in (-1, 1):
            a, b = sorted((sd * yf, sd * (yf - tf)))
            m.pieces.append(Piece(f"Fabric {'left' if sd < 0 else 'right'}", "fabric", p.fabric,
                                  G.rect(xa, z0, xb, zb), a, b))
        for name, a, b in (("front", xa, xa + tf), ("rear", xb - tf, xb)):
            m.pieces.append(Piece(f"Fabric {name}", "fabric", p.fabric, G.rect(-yf + tf, z0, yf - tf, zb), a, b,
                                  plane="yz"))
        tb = 0.0
    else:
        hb = _band(p, zt, zf)
        tb = _folded(p, hb)
        zb0 = zt - hb
        for sd in (-1, 1):
            a, b = sorted((sd * half, sd * (half - tb)))
            m.pieces.append(Piece(f"Fabric folded {'left' if sd < 0 else 'right'}", "fabric", p.fabric,
                                  G.rect(x0i, zb0, x1i, zt), a, b))
        for name, a, b in (("front", x0i, x0i + tb), ("rear", x1i - tb, x1i)):
            m.pieces.append(Piece(f"Fabric folded {name}", "fabric", p.fabric,
                                  G.rect(-half + tb, zb0, half - tb, zt), a, b, plane="yz"))
    tb_t = _folded(p, _band(p, zt, zf))
    inset = tb_t + 10.0  # mechanism stays clear of the folded fabric

    # Mechanism.
    n = units_of(p)
    unit_mass = p.unit_mass if p.unit_mass > 0 else UNIT_MASS[p.mechanism]
    if p.mechanism == SCISSORS:
        aw, ah = 20.0, 40.0  # arm width across and depth (estimates)
        zlo = zt - 2 * ah - 10.0
        H = (zb - ah / 2) - (zlo + ah / 2)
        arm = p.arm or _auto_arm(p)
        span = math.sqrt(max(0.0, arm * arm - H * H))
        xc = L / 2
        for sd in (-1, 1):
            for j, (u0, u1) in enumerate(((-span / 2, span / 2), (span / 2, -span / 2))):
                pa = (xc + u0, zlo + ah / 2)
                pb = (xc + u1, zb - ah / 2)
                poly = _bar(pa, pb, ah)
                yy = half - inset - j * (aw + 5.0)
                a, b = sorted((sd * yy, sd * (yy - aw)))
                m.pieces.append(Piece(f"Scissor {'left' if sd < 0 else 'right'} arm {j + 1}", "mechanism", "",
                                      poly, a, b, mass_kg=unit_mass / 2, note="estimate", **mv))
    else:
        bw, rw = (p.unit_body, p.unit_rod) if p.unit_body > 0 else SECTION[p.mechanism]
        per = n // 2
        xs = [x0i + inset + bw / 2 + k * (x1i - x0i - 2 * inset - bw) / max(1, per - 1) for k in range(per)] \
            if per > 1 else [L / 2]
        body = max(10.0, closed - 25.0)  # rod showing when closed (estimate)
        for sd in (-1, 1):
            yc = sd * (half - inset - bw / 2)
            for k, x in enumerate(xs):
                tag = f"{'left' if sd < 0 else 'right'} {k + 1}"
                label = "Gas strut" if p.mechanism == STRUTS else "Actuator"
                sq = G.rect(x - bw / 2, yc - bw / 2, x + bw / 2, yc + bw / 2)
                xy(f"{label} {tag} body", "mechanism", "", sq, zm, zm + body, mass_kg=unit_mass, note="estimate",
                   moves=False)
                if zb > zm + body + 1:
                    sr = G.rect(x - rw / 2, yc - rw / 2, x + rw / 2, yc + rw / 2)
                    xy(f"{label} {tag} rod", "mechanism", "", sr, zm + body, zb)
    m.findings += findings(p)
    return m


def _band(p, zt, zf):
    return min(p.bundle, max(10.0, zt - zf - 10.0))


def _folded(p, hb):
    """Thickness of the folded fabric band hb mm high: the same volume as
    the fabric standing (so the mass is the same in both states)."""
    hw, d, tl, tf = p.width / 2, p.wall, p.lining, p.fabric_t
    yf, h = hw - d / 2, p.lift + p.seal
    camp = tf * h * (2 * (p.length - d) + 2 * (2 * yf - 2 * tf))
    run, half = p.length - 2 * (d + tl), hw - d - tl
    tb = camp / (hb * (2 * run + 4 * half))
    for _ in range(4):  # the end bands sit between the side bands
        tb = camp / (hb * (2 * run + 4 * half - 4 * tb))
    return tb


def _bar(pa, pb, t):
    (xa, za), (xb, zb) = pa, pb
    lx, lz = xb - xa, zb - za
    k = math.hypot(lx, lz) or 1.0
    nx, nz = -lz / k * t / 2, lx / k * t / 2
    poly = [(xa + nx, za + nz), (xa - nx, za - nz), (xb - nx, zb - nz), (xb + nx, zb + nz)]
    return poly if G.area(poly) > 0 else list(reversed(poly))


def _auto_arm(p):
    """Scissor arm length (pivot to pivot): 60 degrees up when raised."""
    ah = 40.0
    H = p.lift + p.seal + ah + 10.0
    return math.ceil(H / math.sin(math.radians(60)) / 10) * 10


def panel_mass(p):
    """kg of what the mechanism lifts: panel and skirt (half the fabric
    hangs from the panel too)."""
    from .pieces import density
    hw, L = p.width / 2, p.length
    f = p.facing + p.skirt_gap
    ax, ay = L + 2 * (f + p.skirt_t), 2 * (hw + f + p.skirt_t)
    area = ax * ay
    e = min(p.edge, ay / 4)
    kg = area * p.skin_in * density(p.ceiling_material) + area * p.skin_out * density(p.roofing_material)
    core = (ax - 2 * e) * (ay - 2 * e)
    kg += (area - core) * p.core * density(p.timber)
    if p.insulation != "none":
        kg += core * p.core * density(p.insulation)
    kg += 2 * (ax + ay) * p.skirt * p.skirt_t * density(p.roofing_material)
    fab = 2 * (L + p.width) * (p.lift + p.seal) * p.fabric_t * density(p.fabric)
    return kg * 1e-9 + fab * 1e-9 / 2


def findings(p):
    out = []
    zf, z0, zt, _zn, stroke, closed, zm = geometry(p)
    down = zt - zf
    up = down + p.lift
    out.append(Finding(INFO, f"Lifting roof: {down:.0f} mm from the floor to the roof panel lowered, {up:.0f} mm "
                       f"raised ({p.lift:.0f} mm lift).", "lifting roof"))
    if p.standing > 0 and up < p.standing - 1e-6:
        out.append(Finding(WARN, f"Raised, the roof is {up:.0f} mm above the floor: under the {p.standing:.0f} mm "
                           f"standing height asked for (StandingHeight). Raise the walls or the lift.",
                           "standing height", "design target (makers raise to 1825 to 2083 mm inside: "
                           "docs/makers/)", "estimate"))
    n = units_of(p)
    kg = panel_mass(p)
    newton = kg * G_ACC
    if p.mechanism == SCISSORS:
        H = p.lift + p.seal + 50.0
        arm = p.arm or _auto_arm(p)
        if arm <= H:
            out.append(Finding(FAIL, f"Scissor arms {arm:.0f} mm long cannot reach the {H:.0f} mm between their "
                               f"pivots raised.", "scissors"))
        x0i, x1i = p.wall + p.lining, p.length - p.wall - p.lining
        if arm > x1i - x0i - 40:
            out.append(Finding(FAIL, f"Scissor arms {arm:.0f} mm long lie flat for travel: longer than the room "
                               f"({x1i - x0i:.0f} mm).", "scissors"))
        out.append(Finding(INFO, f"The scissors carry {kg:.0f} kg of roof ({newton:.0f} N); they need gas struts "
                           f"or a motor to lift it (as the makers' scissors and pneumatic cylinders).",
                           "lift force"))
    else:
        if p.stroke and stroke < p.lift - 1e-6:
            out.append(Finding(FAIL, f"Stroke {stroke:.0f} mm is less than the {p.lift:.0f} mm lift.", "lift"))
        if zm < zf + 1e-6:
            out.append(Finding(FAIL, f"The {p.mechanism.lower()} are {closed:.0f} mm long closed: their lower mounts "
                               f"would be {zf - zm:.0f} mm under the floor. Lower the lift or raise the walls.",
                               "lift"))
        else:
            out.append(Finding(INFO, f"{n} {p.mechanism.lower()}, {closed:.0f} mm closed, stroke {stroke:.0f} mm; "
                               f"lower mounts {zm - zf:.0f} mm above the floor (keep the corners clear below "
                               f"the roof).", "lift", SUSPA if p.mechanism == STRUTS else LINAK, "checked"))
        if p.mechanism == STRUTS and stroke > STRUT_MAX_STROKE:
            out.append(Finding(WARN, f"Stroke {stroke:.0f} mm: longer than the 22 mm gas struts in the table "
                               f"(up to {STRUT_MAX_STROKE:.0f} mm).", "lift", SUSPA, "checked"))
        need = newton / n
        out.append(Finding(INFO, f"The roof panel weighs about {kg:.0f} kg: {need:.0f} N a unit to hold it up.",
                           "lift force"))
        if p.mechanism == STRUTS and need > STRUT_FORCE[1]:
            out.append(Finding(WARN, f"{need:.0f} N a strut: more than the 22 mm struts give (up to "
                               f"{STRUT_FORCE[1]:.0f} N). Use more struts or a bigger size.", "lift force", SUSPA,
                               "checked"))
        if p.unit_force > 0 and p.unit_force * n < newton - 1e-6:
            out.append(Finding(WARN, f"{n} units of {p.unit_force:.0f} N hold {p.unit_force * n:.0f} N; the roof "
                               f"needs {newton:.0f} N: it will not stay up on its own.", "lift force"))
    out.append(Finding(INFO, "Not checked: wind on the raised roof, the travel latches and the fabric's "
                       "weathering.", "lifting roof"))
    return out
