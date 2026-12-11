"""Interior parts to pick from, pure Python: storage stairs, a loft ladder,
a counter run and a storage box (bench, bed platform, dinette seat).

Each part builds a PartModel in its own frame and is placed by the user
(a FreeCAD Placement), like catalogue equipment. Frames:

- Stairs: they climb along +x from x = 0 (the first riser's face) to the
  loft edge at x = run; y from 0 to the width; z from the floor up to
  `top`, the loft floor. Each step is a plywood box (storage stairs).
- Ladder: the foot of its back face at the origin, leaning along +x; the
  back face meets the loft floor's edge at (run, top).
- Ship's ladder: the front of the stringers' feet at the origin, climbing
  along +x to the loft edge at x = run; y from 0 (outside of the left
  stringer) to width + 2 stringers.
- Counter: x along the run from 0 to length, y from the front (0) to the
  wall (depth), z from the floor.
- Box: x 0..length, y 0..depth, z 0..height.

Checks: the US tiny house appendix to the IRC (2018 IRC Appendix Q as
adopted in New Jersey; California Residential Code Appendix BB; the
Washington State amendment R327), which all three give the same numbers
for, and Morrison's guidance. Sources: docs/interior-sources.md. These
apply where the appendix is adopted; elsewhere they are a reference.
"""

import math
from dataclasses import dataclass, field

from . import geom2d as G
from .pieces import Keepout, PartModel, Piece, Timber
from .rules import INFO, WARN, Finding

IN = 25.4
FT = 12 * IN
APPX = ("IRC tiny house appendix: 2018 IRC AQ104 (New Jersey adoption), "
        "California Residential Code BB104, Washington WAC 51-51-0327 (R327)")
APPX_STATUS = "code (US, where adopted)"
MORRISON = "Idiot's Guides: Tiny House (Morrison, 2017)"

STAIRS = "Stairs"
LADDER = "Ladder"
SHIPS_LADDER = "Ship's ladder"
COUNTER = "Counter"
BOX = "Box"
KINDS = [STAIRS, LADDER, SHIPS_LADDER, COUNTER, BOX]
SHIP_SRC = ("IRC R311.7.12 ship's ladders (2018, New Jersey adoption, read in a summary) and California "
            "Residential Code R318.7.13 (2025, read verbatim); the appendix (AQ104.2.4 / BB104.2.4 / "
            "R327.3.4) points to them for lofts")


def _code(level, text, rule, section):
    return Finding(level, text, rule, f"{APPX}: {section}", APPX_STATUS)


# ------------------------------------------------------------------ stairs


@dataclass
class StairParams:
    top: float = 2100.0  # finished floor to the loft floor (mm)
    width: float = 24 * IN  # Morrison p. 251: much narrower is hard to use
    riser: float = 9 * IN  # target riser; the real one divides `top` evenly (Morrison p. 107: 9 in)
    tread: float = 10 * IN  # tread depth (Morrison p. 107: 10 in)
    landing: bool = False  # top step as a landing platform (needed under a low loft ceiling)
    landing_depth: float = 20 * IN  # 18 to 22 in (NJ AQ104.2.1.4)
    landing_rise: float = 17 * IN  # platform to loft floor, 16 to 18 in
    ply: float = 18.0  # box sides, fronts and dividers
    tread_thickness: float = 1.0 * IN
    material: str = "spruce_plywood"
    tread_material: str = "hardwood"
    headroom: float = 74 * IN  # 6'2", measured up from the nosing line (AQ104.2.1.2)
    notch: tuple = None  # (x0, x1, y0, y1, height): room left under the boxes (a wheel well)
    name: str = "Stairs"

    def steps(self):
        """(riser count below the loft or platform, riser height, rise to
        climb with steps)."""
        climb = self.top - (self.landing_rise if self.landing else 0.0)
        n = max(1, math.ceil(climb / self.riser - 1e-9))
        return n, climb / n, climb

    @property
    def run(self):
        n, _r, _c = self.steps()
        return (n - 1) * self.tread + (self.landing_depth if self.landing else 0.0)


def build_stairs(p):
    m = PartModel(p.name)
    n, r, climb = p.steps()
    t, w, ply, tt = p.tread, p.width, p.ply, p.tread_thickness
    # Boxes: box k (1-based) has its tread top at k r; the last one is the
    # landing platform when there is one. Without a platform, the last
    # riser goes from the top tread up to the loft floor.
    boxes = []
    for k in range(1, n + (1 if p.landing else 0)):
        boxes.append(((k - 1) * t, k * t, k * r, f"Step {k}"))
    if p.landing:
        x0 = (n - 1) * t
        boxes[-1:] = []
        boxes.append((x0, x0 + p.landing_depth, climb, "Landing platform"))
    for x0, x1, z, label in boxes:
        # Two sides, a front (the riser and storage door), a tread on top.
        for y0, y1, side in ((0.0, ply, "left"), (w - ply, w, "right")):
            m.pieces.append(Piece(f"{label} side {side}", "stairs", p.material,
                                  G.rect(x0, 0.0, x1, z - tt), y0, y1))
        m.pieces.append(Piece(f"{label} front", "stairs", p.material,
                              G.rect(x0, 0.0, x0 + ply, z - tt), ply, w - ply))
        m.pieces.append(Piece(f"{label} tread", "stairs", p.tread_material,
                              G.rect(x0, 0.0, x1, w), z - tt, z, plane="xy"))
    if p.notch:
        m.pieces = _notch(m.pieces, p.notch)
    run = boxes[-1][1] if boxes else 0.0
    # Headroom zone over the line joining the nosings, up to the last
    # nosing (the landing's when there is one).
    if boxes:
        x_last, z_last = boxes[-1][0], boxes[-1][2]
        x_first, z_first = boxes[0][0], boxes[0][2]
        lift = 5.0
        zone = [(x_first, z_first + lift), (x_last, z_last + lift), (x_last, z_last + p.headroom),
                (x_first, z_first + p.headroom)]
        if x_last - x_first < 1:
            zone = G.rect(x_first, z_first + lift, boxes[-1][1], z_first + p.headroom)
        m.keepouts.append(Keepout(f"{p.name} headroom", Piece(f"{p.name} headroom", "keep-out", "", zone, 1.0,
                                                              w - 1.0), "stair headroom",
                                  f"{APPX}: AQ104.2.1.2 / BB104.2.1.2 / R327.3.1.1", WARN))
    # Checks.
    if w < 20 * IN - 1e-6:
        m.findings.append(_code(WARN, f"{p.name}: {w:.0f} mm wide; loft stairs need at least 20 in (508 mm) "
                                f"below the handrail and 17 in (432 mm) at and above it.", "stair width",
                                "AQ104.2.1.1 / BB104.2.1.1 / R327.3.1.2"))
    elif w < 24 * IN - 1e-6:
        m.findings.append(Finding(INFO, f"{p.name}: {w:.0f} mm wide; Morrison finds tiny house stairs much "
                                  f"narrower than 24 in hard to use.", "stair width", f"{MORRISON}, p. 251", "book"))
    if not 7 * IN - 1e-6 <= r <= 12 * IN + 1e-6:
        m.findings.append(_code(WARN, f"{p.name}: risers {r:.0f} mm; loft stairs need 7 to 12 in (178 to "
                                f"305 mm).", "stair riser", "AQ104.2.1.3 / BB104.2.1.3 / R327.3.1.3"))
    need = 20 * IN - 4 / 3 * r
    if t < need - 1e-6:
        m.findings.append(_code(WARN, f"{p.name}: treads {t:.0f} mm deep; with {r:.0f} mm risers they need "
                                f"20 in minus 4/3 of the riser = {need:.0f} mm.", "stair tread",
                                "AQ104.2.1.3 / BB104.2.1.3 / R327.3.1.3"))
    if p.landing:
        if not 18 * IN - 1e-6 <= p.landing_depth <= 22 * IN + 1e-6:
            m.findings.append(_code(WARN, f"{p.name}: landing platform {p.landing_depth:.0f} mm deep; 18 to "
                                    f"22 in (457 to 559 mm).", "landing platform", "AQ104.2.1.4"))
        if not 16 * IN - 1e-6 <= p.landing_rise <= 18 * IN + 1e-6:
            m.findings.append(_code(WARN, f"{p.name}: landing platform {p.landing_rise:.0f} mm below the loft "
                                    f"floor; 16 to 18 in (406 to 457 mm).", "landing platform",
                                    "AQ104.2.1.4 / BB104.2.1.5"))
        if w < 20 * IN - 1e-6:
            m.findings.append(_code(WARN, f"{p.name}: landing platform {w:.0f} mm wide; at least 20 in "
                                    f"(508 mm).", "landing platform", "BB104.2.1.5"))
    m.findings.append(_code(INFO, f"{p.name}: {n} risers of {r:.0f} mm, treads {t:.0f} mm, run {run:.0f} mm; "
                            f"a handrail is required (R311.7.8, not modelled).", "stairs",
                            "AQ104.2.1 / BB104.2.1"))
    for x0, x1, z, label in boxes:
        m.timber.append(Timber((tt, w), x1 - x0, p.tread_material, f"{p.name}: tread"))
    return m


def _notch(pieces, notch):
    """Cut a box (x0, x1, y0, y1, height from the floor) out of the
    upright rectangular pieces (xz plane): the stairs stand over a wheel
    well. Each piece is split across y where the notch ends."""
    nx0, nx1, ny0, ny1, h = notch
    out = []
    for pc in pieces:
        if pc.plane != "xz" or len(pc.poly) != 4:
            out.append(pc)
            continue
        x0, x1 = min(u for u, _ in pc.poly), max(u for u, _ in pc.poly)
        z0, z1 = min(v for _, v in pc.poly), max(v for _, v in pc.poly)
        a, b = max(pc.y0, ny0), min(pc.y1, ny1)
        if b - a <= 1e-6 or min(x1, nx1) - max(x0, nx0) <= 1e-6 or z0 >= h:
            out.append(pc)
            continue
        # outside the notch across y: unchanged
        for c, d in ((pc.y0, a), (b, pc.y1)):
            if d - c > 1e-6:
                out.append(Piece(pc.name if (c, d) == (pc.y0, a) else pc.name + " (inner)", pc.component,
                                 pc.material, pc.poly, c, d, plane="xz"))
        # inside: the rectangle less the notch, as up to three rectangles
        rects = []
        if nx0 > x0:
            rects.append(G.rect(x0, z0, min(nx0, x1), z1))
        if nx1 < x1:
            rects.append(G.rect(max(nx1, x0), z0, x1, z1))
        if z1 > h:
            rects.append(G.rect(max(nx0, x0), max(h, z0), min(nx1, x1), z1))
        for k, r in enumerate(rects):
            out.append(Piece(f"{pc.name} (over the well {k + 1})", pc.component, pc.material, r, a, b,
                             plane="xz"))
    return out


# ------------------------------------------------------------------ ladder


@dataclass
class LadderParams:
    top: float = 2100.0  # floor to the loft floor
    angle: float = 75.0  # degrees from the floor (70 to 80, AQ104.2.2.2)
    width: float = 16 * IN  # clear between the rails (at least 12 in)
    spacing: float = 12 * IN  # target rung spacing; the real one divides `top` evenly (10 to 14 in)
    rail: tuple = (1.5 * IN, 3.5 * IN)  # rail thickness across, depth square to its length
    rung: float = 1.25 * IN  # rung size
    extension: float = 0.0  # rails past the loft floor (Morrison p. 108 suggests some)
    material: str = "hardwood"
    name: str = "Ladder"

    def rungs(self):
        n = max(1, round(self.top / self.spacing))
        return n, self.top / n

    @property
    def run(self):
        return self.top / math.tan(math.radians(self.angle))


def build_ladder(p):
    m = PartModel(p.name)
    a = math.radians(p.angle)
    c, s = math.cos(a), math.sin(a)
    rt, rd = p.rail
    length = p.top / s + p.extension
    # Back face along (c, s) from the origin; the rail lies on its front side.
    nx, nz = -s, c  # unit normal pointing to the front (toward -x, up)
    back = [(0.0, 0.0), (length * c, length * s)]
    rail = [back[0], back[1], (back[1][0] + rd * nx, back[1][1] + rd * nz), (rd * nx, rd * nz)]
    # Cut the foot level with the floor.
    rail = G.clip_rect(rail, z0=0.0)
    for y0, side in ((0.0, "left"), (rt + p.width, "right")):
        m.pieces.append(Piece(f"Ladder rail {side}", "ladder", p.material, rail, y0, y0 + rt))
    n, sp = p.rungs()
    for k in range(1, n):
        z = k * sp
        # Rung centred in the rail's depth at height z.
        xb = z / math.tan(a)
        cx, cz = xb + rd / 2 * nx, z + rd / 2 * nz
        h = p.rung / 2
        m.pieces.append(Piece(f"Ladder rung {k}", "ladder", p.material, G.rect(cx - h, cz - h, cx + h, cz + h),
                              rt, rt + p.width))
    m.timber += [Timber(p.rail, length, p.material, f"{p.name}: rail")] * 2
    if p.width < 12 * IN - 1e-6:
        m.findings.append(_code(WARN, f"{p.name}: {p.width:.0f} mm between the rails; loft ladders need at "
                                f"least 12 in (305 mm).", "ladder width", "AQ104.2.2.1 / BB104.2.2.1 / R327.3.2.1"))
    if not 10 * IN - 1e-6 <= sp <= 14 * IN + 1e-6:
        m.findings.append(_code(WARN, f"{p.name}: rungs {sp:.0f} mm apart; 10 to 14 in (254 to 356 mm).",
                                "ladder rungs", "AQ104.2.2.1 / BB104.2.2.1 / R327.3.2.1"))
    if not 70 - 1e-6 <= p.angle <= 80 + 1e-6:
        m.findings.append(_code(WARN, f"{p.name}: {p.angle:.0f} degrees; loft ladders lean at 70 to 80 degrees.",
                                "ladder angle", "AQ104.2.2.2 / BB104.2.2.2 / R327.3.2.2"))
    if p.extension <= 0:
        m.findings.append(Finding(INFO, f"{p.name}: rails stop at the loft floor; Morrison suggests running them "
                                  f"past it as a handhold.", "ladder", f"{MORRISON}, p. 108", "book"))
    return m


# ------------------------------------------------------------------ ship's ladder


@dataclass
class ShipsLadderParams:
    top: float = 2100.0  # floor to the loft floor
    angle: float = 56.0  # nosing line from the floor (no code limit; 5 in treads need 62 degrees or less at 9.5 in risers, less at lower risers)
    width: float = 22 * IN  # clear between the stringers (at least 20 in)
    riser: float = 9 * IN  # target; the real one divides `top` evenly (at most 9.5 in)
    tread: float = 9.25 * IN  # tread board depth, front to back: going plus nosing (at least 8.5 in)
    tread_thickness: float = 1 * IN
    stringer: tuple = (1.5 * IN, 11.25 * IN)  # 2 x 12
    above: float = 1 * IN  # stringer's top edge above the nosing line
    handrail: float = 34 * IN  # rail top above the nosing line (estimate: not checked)
    rail: float = 1.5 * IN  # square handrail and posts
    material: str = "hardwood"
    name: str = "Ship's ladder"

    def steps(self):
        """(risers, riser height, going): the treads divide `top` evenly."""
        n = max(2, math.ceil(self.top / self.riser - 1e-9))
        r = self.top / n
        return n, r, r / math.tan(math.radians(self.angle))

    @property
    def lead(self):
        """Stringer foot ahead of the first nosing."""
        _n, r, _g = self.steps()
        return (r + self.above) / math.tan(math.radians(self.angle))

    @property
    def run(self):
        n, _r, g = self.steps()
        return self.lead + (n - 1) * g


def build_ships_ladder(p):
    m = PartModel(p.name)
    n, r, g = p.steps()
    t = math.tan(math.radians(p.angle))
    st, sd = p.stringer
    dv = sd / math.cos(math.radians(p.angle))  # stringer depth, measured plumb
    x0, run = p.lead, p.run  # first nosing, loft edge

    def nose(x):  # nosing line: through the first nosing (x0, r) and the loft edge (run, top)
        return r + (x - x0) * t

    up = [(-10.0, nose(-10.0) + p.above), (run, nose(run) + p.above)]
    lo = [(run, nose(run) + p.above - dv), (-10.0, nose(-10.0) + p.above - dv)]
    stringer = G.clip_rect(up + lo, x0=0.0, x1=run, z0=0.0)
    ys = [(0.0, "left"), (st + p.width, "right")]
    for y0, side in ys:
        m.pieces.append(Piece(f"Stringer {side}", "ladder", p.material, stringer, y0, y0 + st))
    m.timber += [Timber(p.stringer, G.length([(0.0, 0.0), (run, p.top)]) + sd, p.material,
                        f"{p.name}: stringer")] * 2
    for k in range(1, n):
        xn = x0 + (k - 1) * g
        z = k * r
        m.pieces.append(Piece(f"Tread {k}", "ladder", p.material,
                              G.rect(xn, z - p.tread_thickness, min(xn + p.tread, run), z), st, st + p.width))
    # Handrails over each stringer, on a post at the bottom and the top.
    ps = p.rail
    for y0, side in ys:
        ya = y0 + (st - ps) / 2
        xa, xb = x0, run - ps
        rail = [(xa, nose(xa) + p.handrail - ps), (run, nose(run) + p.handrail - ps),
                (run, nose(run) + p.handrail), (xa, nose(xa) + p.handrail)]
        m.pieces.append(Piece(f"Handrail {side}", "ladder", p.material, rail, ya, ya + ps))
        for xp, where in ((xa, "bottom"), (xb, "top")):
            z0 = nose(xp + ps) + p.above
            z1 = nose(xp) + p.handrail - ps
            if z1 - z0 > 1:
                m.pieces.append(Piece(f"Handrail post {side} {where}", "ladder", p.material,
                                      G.rect(xp, z0, xp + ps, z1), ya, ya + ps))
    sec = "R311.7.12 / CA R318.7.13"
    if p.width < 20 * IN - 1e-6:
        m.findings.append(Finding(WARN, f"{p.name}: {p.width:.0f} mm clear between the stringers; a ship's ladder "
                                  f"to a loft needs at least 20 in (508 mm) at and below the handrails.",
                                  "ship's ladder width", f"{APPX}: AQ104.2.4 / BB104.2.4 / R327.3.4", APPX_STATUS))
    if r > 9.5 * IN + 1e-6:
        m.findings.append(Finding(WARN, f"{p.name}: risers {r:.0f} mm; at most 9 1/2 in (241 mm).",
                                  "ship's ladder risers", f"{SHIP_SRC}: {sec}", APPX_STATUS))
    if g < 5 * IN - 1e-6:
        m.findings.append(Finding(WARN, f"{p.name}: treads {g:.0f} mm deep nosing to nosing at {p.angle:.0f} "
                                  f"degrees; at least 5 in (127 mm). Lower the angle.", "ship's ladder treads",
                                  f"{SHIP_SRC}: {sec}", APPX_STATUS))
    if p.tread < 8.5 * IN - 1e-6:
        m.findings.append(Finding(WARN, f"{p.name}: tread boards {p.tread:.0f} mm deep; the depth plus the nosing "
                                  f"needs at least 8 1/2 in (216 mm).", "ship's ladder treads",
                                  f"{SHIP_SRC}: {sec}", APPX_STATUS))
    if (n - 2) * g + p.tread > run - x0 + 1e-6:
        m.findings.append(Finding(INFO, f"{p.name}: the top tread is cut back to the loft edge.", "ship's ladder"))
    m.findings.append(Finding(INFO, f"{p.name}: {n} risers of {r:.0f} mm, treads {g:.0f} mm nosing to nosing, "
                              f"{run:.0f} mm of floor. Handrails on both sides (required); their height "
                              f"({p.handrail:.0f} mm above the nosings) is not checked here. California allows a "
                              f"ship's ladder as the way to a loft of 200 sq ft or less that is not the only way "
                              f"to a kitchen or bathroom.", "ship's ladder", f"{SHIP_SRC}: {sec}", APPX_STATUS))
    return m


# ------------------------------------------------------------------ counter


@dataclass
class CounterParams:
    length: float = 1800.0
    depth: float = 600.0  # carcass, wall to front
    height: float = 900.0  # floor to the worktop's top (estimate: common kitchen height)
    worktop: float = 38.0  # butcher block
    worktop_material: str = "hardwood"
    overhang: float = 25.0  # worktop past the fronts
    ply: float = 18.0
    material: str = "spruce_plywood"
    kick: float = 100.0  # toe kick height
    kick_depth: float = 75.0
    bay: float = 600.0  # widest carcass bay between dividers
    gaps: list = field(default_factory=list)  # [(x0, x1)]: no carcass (fridge, washer)
    sink: tuple = None  # (x0, x1, y0, y1) cut-out in the worktop
    name: str = "Counter"


def _bays(x0, x1, bay, ply):
    n = max(1, math.ceil((x1 - x0) / bay - 1e-9))
    xs = [x0 + (x1 - x0) * k / n for k in range(n + 1)]
    return xs


def build_counter(p):
    m = PartModel(p.name)
    L, D, ply = p.length, p.depth, p.ply
    zt = p.height - p.worktop
    hole = []
    if p.sink:
        sx0, sx1, sy0, sy1 = p.sink
        hole = [G.rect(sx0, sy0, sx1, sy1)]
    m.pieces.append(Piece("Worktop", "kitchen", p.worktop_material, G.rect(0.0, -p.overhang, L, D), zt,
                          p.height, plane="xy", holes=hole))
    # Carcass runs between the gaps.
    runs, x = [], 0.0
    for g0, g1 in sorted(p.gaps):
        if g0 - x > 2 * ply + 1:
            runs.append((x, g0))
        x = max(x, g1)
    if L - x > 2 * ply + 1:
        runs.append((x, L))
    k = 0
    for r0, r1 in runs:
        xs = _bays(r0, r1, p.bay, ply)
        spans = [(xs[0], xs[0] + ply)] + [(x - ply / 2, x + ply / 2) for x in xs[1:-1]] + [(xs[-1] - ply, xs[-1])]
        for a, b in spans:
            k += 1
            m.pieces.append(Piece(f"Counter panel {k}", "kitchen", p.material,
                                  G.rect(0.0, 0.0, D, zt), a, b, plane="yz"))
        for b, (a0, a1) in enumerate(zip(xs, xs[1:])):
            i0 = a0 + (ply if a0 == xs[0] else ply / 2)
            i1 = a1 - (ply if a1 == xs[-1] else ply / 2)
            m.pieces.append(Piece(f"Counter front {k}.{b + 1}", "kitchen", p.material,
                                  G.rect(i0, p.kick, i1, zt), 0.0, ply))
            m.pieces.append(Piece(f"Counter bottom {k}.{b + 1}", "kitchen", p.material,
                                  G.rect(i0, ply, i1, D), p.kick, p.kick + ply, plane="xy"))
            m.pieces.append(Piece(f"Counter kick {k}.{b + 1}", "kitchen", p.material,
                                  G.rect(i0, 0.0, i1, p.kick), p.kick_depth, p.kick_depth + ply))
    return m


# ------------------------------------------------------------------ box


@dataclass
class BoxParams:
    length: float = 1500.0
    depth: float = 500.0
    height: float = 450.0  # bench seat (estimate); a bed platform is often 300 to 600
    ply: float = 18.0
    material: str = "spruce_plywood"
    dividers: int = 1
    name: str = "Box"


def build_box(p):
    m = PartModel(p.name)
    L, D, H, t = p.length, p.depth, p.height, p.ply
    m.pieces.append(Piece("Box top", "furniture", p.material, G.rect(0.0, 0.0, L, D), H - t, H, plane="xy"))
    m.pieces.append(Piece("Box front", "furniture", p.material, G.rect(0.0, 0.0, L, H - t), 0.0, t))
    m.pieces.append(Piece("Box back", "furniture", p.material, G.rect(0.0, 0.0, L, H - t), D - t, D))
    xs = [0.0] + [L * (k + 1) / (p.dividers + 1) - t / 2 for k in range(max(0, p.dividers))] + [L - t]
    for k, x in enumerate(xs):
        nm = "Box end" if k in (0, len(xs) - 1) else f"Box divider {k}"
        m.pieces.append(Piece(f"{nm} {k + 1}", "furniture", p.material, G.rect(t, 0.0, D - t, H - t), x, x + t,
                              plane="yz"))
    return m


# ------------------------------------------------------------------ dispatch

PARAMS = {STAIRS: StairParams, LADDER: LadderParams, SHIPS_LADDER: ShipsLadderParams, COUNTER: CounterParams,
          BOX: BoxParams}


def build(p):
    if isinstance(p, StairParams):
        return build_stairs(p)
    if isinstance(p, LadderParams):
        return build_ladder(p)
    if isinstance(p, ShipsLadderParams):
        return build_ships_ladder(p)
    if isinstance(p, CounterParams):
        return build_counter(p)
    if isinstance(p, BoxParams):
        return build_box(p)
    raise TypeError(type(p))
