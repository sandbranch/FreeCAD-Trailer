"""Floor, wheel wells, roof and loft of a stud-framed house on a trailer
(construction type A10), pure Python. Each builds a PartModel on its own,
so it can be used alone or put together by tinyhouse.layout().

Local coordinates, shared by these parts when the house layout places
them: x along the house from the front face of the wall framing, y across
(0 on the centre line), z up from the top of the trailer deck. The roof
and the loft measure their heights from the top of the subfloor (where
the walls stand), so they take `floor_top`.

Defaults are from the Tiny House Design and Construction Guide (Louche,
docs/tiny-house-guide-sources.md) and Morrison's Idiot's Guide
(docs/morrison-sources.md); estimates are marked.
"""

import math
from dataclasses import dataclass, field, replace

from . import geom2d as G
from .pieces import FlatPart, PartModel, Piece, Timber
from .rules import INFO, WARN, Finding

IN = 25.4
FT = 12 * IN
LOUCHE = "Tiny House Design and Construction Guide (Louche, 2014)"
MORRISON = "Idiot's Guides: Tiny House (Morrison, 2017)"

GABLE = "Gable"
SHED = "Shed"
GAMBREL = "Gambrel"
ARCHED = "Arched"
LIFTING = "Lifting"  # a level pop-top (poptop.py)
ROOFS = [GABLE, SHED, GAMBREL, ARCHED, LIFTING]
#: Arched roof: rise at most this share of the half width, so the eaves
#: are no steeper than 2 in 1 (the circle's slope at the wall is
#: hw / (r - rise); 2 at rise = 0.618 hw).
ARCH_MAX = 0.6
#: Shortest dormer built (mm): room for both cheeks and a rafter between.
DORMER_MIN = 600.0
#: Roofs symmetric about the centre line (peak at y = 0).
SYMMETRIC = (GABLE, GAMBREL, ARCHED)


def plan_outline(x0, x1, half, notches=()):
    """Plan rectangle x0..x1, -half..half, with (xa, xb, inner) notches cut
    from both long sides (|y| > inner for xa < x < xb), as a polygon."""
    ns = sorted((max(x0, a), min(x1, b), c) for a, b, c in notches if b > a and c < half)
    left = [(x0, -half)]
    for a, b, c in ns:
        left += [(a, -half), (a, -c), (b, -c), (b, -half)]
    left.append((x1, -half))
    right = [(x1, half)]
    for a, b, c in reversed(ns):
        right += [(b, half), (b, c), (a, c), (a, half)]
    right.append((x0, half))
    return G.clean(left + right)


def _strips_x(outline, xs, w):
    """Strips w wide centred on each x, clipped to the outline: joists
    across the plan; a strip cut in two by a notch gives both parts."""
    out = []
    for x in xs:
        poly = G.clip_rect(outline, x - w / 2, x + w / 2)
        if len(poly) >= 3 and abs(G.area(poly)) > w * 10:
            out.append((x, poly))
    return out


def _cells(outline, edges, y_inner=None):
    """Plan cells of the outline between the members' x spans."""
    x0, _y0, x1, _y1 = G.bbox(outline)
    bounds = [x0] + [e for m in sorted(edges) for e in m] + [x1]
    out = []
    for k in range(0, len(bounds) - 1, 2):
        a, b = bounds[k], bounds[k + 1]
        if b - a < 1:
            continue
        c = G.clip_rect(outline, a, b)
        if len(c) >= 3 and abs(G.area(c)) > 1:
            out.append(c)
    return out


def layout_xs(x0, x1, spacing, member, avoid=(), first=None):
    """Member centres from x0 to x1 every `spacing`, one at each end, each
    moved off any (xa, xb) zone in avoid to the nearest clear place."""
    xs = [x0 + member / 2]
    x = (x0 + spacing) if first is None else first
    while x < x1 - member / 2 - spacing * 0.25:
        xs.append(x)
        x += spacing
    xs.append(x1 - member / 2)
    out = []
    for x in xs:
        for a, b in avoid:
            if x + member / 2 > a and x - member / 2 < b:
                lo, hi = a - member / 2, b + member / 2
                x = lo if abs(x - lo) <= abs(x - hi) or hi > x1 - member / 2 else hi
        x = min(max(x, x0 + member / 2), x1 - member / 2)
        if not any(abs(x - q) < member for q in out):
            out.append(x)
    return sorted(out)


# ----------------------------------------------------------------- floor


@dataclass
class SubfloorParams:
    length: float = 20 * FT
    width: float = 8 * FT  # over the wall framing (the walls stand on its edge)
    joist: float = 1.5 * IN  # 2 x 4 (Louche pp. 47-48)
    depth: float = 3.5 * IN
    spacing: float = 16 * IN  # estimate (Louche gives the joist size, not the spacing)
    flashing: float = 0.5  # mm aluminium under the floor (Louche p. 47); thickness an estimate
    insulation: str = "xps"  # 3-1/2 in of foam between the joists (Louche p. 52)
    sheathing: float = 23 / 32 * IN  # tongue and groove plywood (Louche pp. 33, 55)
    sheathing_material: str = "spruce_plywood"
    timber: str = "spruce"
    wells: list = field(default_factory=list)  # (x0, x1, y_inner): notches for the wheel wells
    avoid: list = field(default_factory=list)  # (x0, x1): chassis crossmembers under the joists
    finish: float = 3 / 4 * IN  # finish floor inside the walls (Morrison p. 249; Louche p. 134 hardwood)
    finish_material: str = "hardwood"
    inside: tuple = None  # (x0, x1, half width) of the room, for the finish floor; None = no finish floor
    inside_wells: list = field(default_factory=list)  # (x0, x1, y_inner) the wells take from the room
    sheet: tuple = (4 * FT, 8 * FT)
    name: str = "Floor"

    @property
    def total(self):
        """Deck top to the top of the subfloor sheathing (where the walls stand)."""
        return self.flashing + self.depth + self.sheathing


def build_subfloor(p):
    m = PartModel(p.name)
    L, hw = p.length, p.width / 2
    outline = plan_outline(0.0, L, hw, p.wells)
    z0 = p.flashing
    z1 = z0 + p.depth
    z2 = z1 + p.sheathing

    def xy(name, comp, mat, poly, a, b, **kw):
        m.pieces.append(Piece(name, comp, mat, poly, a, b, plane="xy", **kw))

    if p.flashing > 0:
        xy("Flashing", "floor", "aluminium", outline, 0.0, z0)
    # Rim joists round the outline, joists across between them.
    s = p.joist
    inner = G.offset(outline, s, closed=True)
    if abs(G.area(inner)) >= abs(G.area(outline)):
        inner = G.offset(outline, -s, closed=True)
    xy("Rim joists", "floor framing", p.timber, outline, z0, z1, holes=[inner])
    ix0, _a, ix1, _b = G.bbox(inner)
    xs = layout_xs(ix0, ix1, p.spacing, s, p.avoid, first=ix0 + p.spacing)
    xs = [x for x in xs if ix0 + s / 2 + s <= x <= ix1 - s / 2 - s]
    joists = _strips_x(inner, xs, s)
    for k, (x, poly) in enumerate(joists):
        xy(f"Joist {k + 1}", "floor framing", p.timber, poly, z0, z1)
    if p.insulation:
        cells = _cells(inner, [(x - s / 2, x + s / 2) for x, _poly in joists])
        for k, c in enumerate(cells):
            xy(f"Floor insulation {k + 1}", "insulation", p.insulation, c, z0, z1)
    xy("Subfloor sheathing", "floor", p.sheathing_material, outline, z1, z2)
    if p.inside and p.finish > 0:
        x0, x1, ihw = p.inside
        fin = plan_outline(x0, x1, ihw, p.inside_wells)
        xy("Finish floor", "floor finish", p.finish_material, fin, z2, z2 + p.finish)

    # Checks: joists over crossmembers (Louche p. 48).
    hits = [x for x, _poly in joists if any(x + s / 2 > a and x - s / 2 < b for a, b in p.avoid)]
    if hits:
        m.findings.append(Finding(WARN, f"{p.name}: {len(hits)} joist(s) sit over a chassis crossmember, "
                                  f"where the lag screws from below cannot reach them.", "joists over frame",
                                  f"{LOUCHE}, p. 48", "book"))
    # Sheets: the subfloor in sheet widths across the house.
    sw, sl = p.sheet
    n = math.ceil(L / sw - 1e-9)
    for k in range(n):
        piece = G.clip_rect(outline, k * sw, min(L, (k + 1) * sw))
        if len(piece) >= 3:
            bx, by, _c, _d = G.bbox(piece)
            m.flat.append(FlatPart(f"{p.name} sheathing {k + 1}", p.sheathing_material, p.sheathing,
                                   [(x - bx, y - by) for x, y in piece]))
    for x, poly in joists:
        _x0, y0, _x1, y1 = G.bbox(poly)
        m.timber.append(Timber((s, p.depth), y1 - y0, p.timber, f"{p.name}: joist"))
    for k in range(len(outline)):
        a, b = outline[k], outline[(k + 1) % len(outline)]
        m.timber.append(Timber((s, p.depth), math.dist(a, b), p.timber, f"{p.name}: rim"))
    return m


# ------------------------------------------------------------ wheel wells


@dataclass
class WheelWellParams:
    """A plywood box over one side's wheels: top and inner side, two ends."""

    x0: float = 0.0
    x1: float = 1800.0
    y_outer: float = 4 * FT  # the house side (wall framing face)
    y_inner: float = 1000.0  # inner face of the box's inner panel (the room side)
    height: float = 260.0  # top of the box above the deck
    ply: float = 3 / 4 * IN
    material: str = "spruce_plywood"
    side: int = -1  # -1 left, +1 right
    name: str = "Wheel well"


def build_wheel_well(p):
    m = PartModel(p.name)
    s, t = p.side, p.ply
    ya, yb = sorted((s * p.y_inner, s * p.y_outer))
    yi0, yi1 = sorted((s * p.y_inner, s * (p.y_inner - t)))
    m.pieces.append(Piece("Well top", "wheel wells", p.material, G.rect(p.x0, ya, p.x1, yb),
                          p.height - t, p.height, plane="xy"))
    m.pieces.append(Piece("Well side", "wheel wells", p.material,
                          G.rect(p.x0, 0.0, p.x1, p.height - t), *sorted((s * p.y_inner, s * (p.y_inner + t))),
                          plane="xz"))
    yo = s * (p.y_inner + t)
    e0, e1 = sorted((yo, s * p.y_outer))
    for name, x in (("Well front", p.x0), ("Well rear", p.x1 - t)):
        m.pieces.append(Piece(name, "wheel wells", p.material, G.rect(e0, 0.0, e1, p.height - t),
                              x, x + t, plane="yz"))
    return m


# ------------------------------------------------------------------ roof


@dataclass
class RoofParams:
    kind: str = GABLE
    length: float = 20 * FT  # over the end wall framing
    width: float = 8 * FT  # over the side wall framing
    floor_top: float = 0.0  # z of the walls' bottom (top of the subfloor)
    eave: float = 2400.0  # rafter seat above floor_top: the low wall's top (estimate)
    rise: float = 700.0  # mm from the eave line to the ridge (gable) or across (shed) (estimate)
    rafter: float = 1.5 * IN  # 2 x 4 (Louche p. 32)
    depth: float = 3.5 * IN
    spacing: float = 24 * IN  # over the studs (Louche p. 12)
    overhang: float = 50.0  # eaves: rafter ends past the wall framing, across (estimate; counts in the width)
    rake: float = 100.0  # gable ends: roof past the end wall framing (estimate)
    barge: bool = True  # rafters at the rake ends when the rake is deep enough
    min_barge: float = 0.0  # end walls' facing layers: a barge rafter only past this
    sheathing: float = 15 / 32 * IN  # Louche pp. 33, 79
    sheathing_material: str = "spruce_plywood"
    roofing: float = 0.45  # mm steel sheet (estimate: 26 gauge; profile ribs not counted) (Louche p. 96)
    roofing_material: str = "steel"
    insulation: str = "xps"  # between the rafters, full depth
    ceiling: float = 3 / 8 * IN  # paneling under the rafters (estimate)
    ceiling_material: str = "pine"
    inside: tuple = None  # (x0, x1, half width) of the room, for the ceiling; None = no ceiling
    timber: str = "spruce"
    name: str = "Roof"

    knee: float = 0.45  # gambrel: the knee this fraction of the half width in from the wall (estimate)
    knee_rise: float = 0.7  # gambrel: share of the rise reached at the knee (estimate)
    segments: int = 8  # arched: straight rafter segments per side between the wall and the crown
    # Shed dormers on a gable roof: [(side, x0, x1, eave)], side "left" (-y)
    # or "right" (+y), x0..x1 along the roof (local x), eave the raised
    # side wall's height above floor_top. The dormer roof runs from the
    # ridge down to the raised wall.
    dormers: list = None
    dormer: dict = None  # side -> eave in one segment (set by segments())
    cheek: tuple = (15 / 32 * IN, 3.5 * IN, 3 / 8 * IN)  # dormer cheek: sheathing, framing, lining

    # Lifting roof (kind LIFTING, poptop.py): a flat panel that rises level.
    lift: float = 450.0  # mm the panel rises (makers: 400 to 550)
    raised: bool = False  # camp state
    seal: float = 10.0  # gap for the seal between the wall tops and the panel lowered (estimate)
    mechanism: str = "Gas struts"  # poptop.MECHANISMS
    units: int = 0  # struts or actuators, in pairs; 0 = 4 struts or 2 actuators
    stroke: float = 0.0  # 0 = the lift
    unit_force: float = 0.0  # N a unit (0 = not given)
    unit_mass: float = 0.0  # kg a unit (0 = estimate)
    unit_body: float = 0.0  # body section (0 = poptop.SECTION), rod section below
    unit_rod: float = 0.0
    arm: float = 0.0  # scissor arm, pivot to pivot (0 = 60 degrees raised)
    skin_out: float = 1.0  # panel: aluminium outer skin (estimate)
    core: float = 30.0  # panel: foam core in an edge frame (estimate)
    skin_in: float = 4.0  # panel: plywood inner skin, the ceiling (estimate)
    edge: float = 30.0  # panel edge frame width (estimate)
    skirt: float = 60.0  # skirt down past the wall tops, outside the facing (estimate)
    skirt_t: float = 1.5  # (estimate)
    skirt_gap: float = 5.0  # skirt to the wall facing (estimate)
    facing: float = 0.0  # wall sheathing and cladding outside the framing
    wall: float = 3.5 * IN  # wall framing depth
    lining: float = 3 / 8 * IN  # wall lining
    floor_finish: float = 0.0  # z of the finished floor (standing height)
    standing: float = 1900.0  # standing height wanted with the roof raised (design target)
    fabric: str = "acrylic_canvas"
    fabric_t: float = 0.6  # Dickson Orchestra data sheet
    bundle: float = 80.0  # folded fabric band's height under the panel (estimate)

    @property
    def slope(self):
        """Gable and shed: the one slope. Other roofs: the slope at the eaves."""
        if self.kind in (GABLE, SHED):
            run = self.width / 2 if self.kind == GABLE else self.width
            return self.rise / run if run > 0 else 0.0
        return self.slope_at(self.width / 2 + 1.0)

    def profile(self):
        """The rafters' underside across the house: [(y, z)] from the left
        eave end to the right one (local, z from the deck)."""
        hw, ye = self.width / 2, self.width / 2 + self.overhang
        z0 = self.floor_top + self.eave
        if self.kind == LIFTING:
            ye = hw + self.facing + self.skirt_gap + self.skirt_t
            z = z0 + self.seal + (self.lift if self.raised else 0.0)
            return [(-ye, z), (ye, z)]
        if self.kind == SHED:
            t = self.rise / self.width if self.width > 0 else 0.0
            return [(-ye, z0 + (hw - ye) * t), (ye, z0 + (ye + hw) * t)]
        if self.kind == GABLE:
            t = self.rise / hw if hw > 0 else 0.0
            half = [(0.0, z0 + self.rise), (ye, z0 - (ye - hw) * t)]
            if self.dormer:
                def side(eave):
                    dz = min(eave - self.eave, self.rise * 0.98)
                    td = (self.rise - dz) / hw if hw > 0 else 0.0
                    return [(0.0, z0 + self.rise), (ye, z0 + dz - (ye - hw) * td)]
                left = side(self.dormer["left"]) if "left" in self.dormer else half
                right = side(self.dormer["right"]) if "right" in self.dormer else half
                return [(-y, z) for y, z in reversed(left[1:])] + right
        elif self.kind == GAMBREL:
            ak = hw * (1 - self.knee)
            zk = z0 + self.rise * self.knee_rise
            t = (zk - z0) / (hw - ak) if hw > ak else 0.0
            half = [(0.0, z0 + self.rise), (ak, zk), (ye, z0 - (ye - hw) * t)]
        else:  # ARCHED: a circle through both eaves and the crown
            rise = min(self.rise, ARCH_MAX * hw)
            r = (hw * hw + rise * rise) / (2 * rise)
            zc = z0 + rise - r
            a_hw = math.asin(min(1.0, hw / r))
            n = max(2, int(self.segments))
            half = [(r * math.sin(a_hw * i / n), zc + r * math.cos(a_hw * i / n)) for i in range(n + 1)]
            if self.overhang > 0:
                a_e = math.asin(min(1.0, ye / r))
                half.append((r * math.sin(a_e), zc + r * math.cos(a_e)))
        return [(-y, z) for y, z in reversed(half[1:])] + half

    def sections(self):
        """[(x0, x1, params)] along the roof: the plain roof and each dormer
        span, with `dormer` set and `dormers` cleared in each. (`segments` is the arch's count.)"""
        L = self.length
        ds = [(sd, max(0.0, a), min(L, b), e) for sd, a, b, e in (self.dormers or [])
              if self.kind == GABLE and min(L, b) - max(0.0, a) >= DORMER_MIN and e > self.eave]
        cuts = sorted({0.0, L} | {a for _s, a, _b, _e in ds} | {b for _s, _a, b, _e in ds})
        out = []
        for a, b in zip(cuts, cuts[1:]):
            dm = {sd: e for sd, x0, x1, e in ds if x0 <= a + 1e-6 and x1 >= b - 1e-6}
            pp = replace(self, dormers=None, dormer=dm or None)
            if out and out[-1][2].dormer == pp.dormer:
                out[-1] = (out[-1][0], b, out[-1][2])
            else:
                out.append((a, b, pp))
        return out

    def at_x(self, x):
        """The roof's params at x along it (a dormer's or the plain roof's)."""
        for a, b, pp in self.sections():
            if x <= b + 1e-6:
                return pp
        return self.sections()[-1][2]

    def points(self, ya, yb):
        """Profile vertices from ya to yb, ends included."""
        pts = self.profile()
        out = [(ya, self.bottom(ya))]
        out += [(y, z) for y, z in pts if ya + 1e-6 < y < yb - 1e-6]
        out.append((yb, self.bottom(yb)))
        return out

    def bottom(self, y):
        """z of the rafters' underside at y (local, from the deck)."""
        return _z_on(self.profile(), y)

    def slope_at(self, y):
        """Steepness (rise per run, unsigned) of the profile at y."""
        pts = self.profile()
        for (ya, za), (yb, zb) in zip(pts, pts[1:]):
            if y <= yb or (yb, zb) == pts[-1]:
                return abs(zb - za) / (yb - ya) if yb > ya else 0.0
        return 0.0

    @property
    def plumb(self):
        return self.depth * math.sqrt(1 + self.slope ** 2)

    def at(self, y, off):
        """z at y of the line `off` mm square off the rafters' underside
        (positive up through the roof, negative down into the room)."""
        return _z_on(_offset_profile(self.profile(), off), y)

    def top(self, y):
        """z of the roof's top surface at y."""
        if self.kind == LIFTING:
            return self.bottom(y) + self.skin_in + self.core + self.skin_out
        return self.at(y, self.depth + self.sheathing + self.roofing)

    def high_wall(self, stud_depth):
        """Shed roof: height of the high wall (the side at +y) so its top
        meets the rafters at its inner face."""
        return self.eave + (self.width - stud_depth) * self.slope


def _z_on(pts, y):
    """Linear interpolation on a polyline [(y, z)] sorted by y; extended
    straight past its ends."""
    if y <= pts[0][0]:
        (ya, za), (yb, zb) = pts[0], pts[1]
    elif y >= pts[-1][0]:
        (ya, za), (yb, zb) = pts[-2], pts[-1]
    else:
        for (ya, za), (yb, zb) in zip(pts, pts[1:]):
            if y <= yb:
                break
    return za + (zb - za) * (y - ya) / (yb - ya) if yb > ya else za


def _offset_profile(pts, off):
    """The polyline moved `off` mm square to its segments (up for off > 0),
    corners mitred, then cut plumb (vertical) at the first and last y."""
    lines = []
    for (ya, za), (yb, zb) in zip(pts, pts[1:]):
        t = (zb - za) / (yb - ya) if yb > ya else 0.0
        k = math.sqrt(1 + t * t)
        # The line through the moved segment: a point on it and its slope.
        lines.append((ya - off * t / k, za + off / k, t))
    full = [lines[0][:2]]
    for (y0, z0, t0), (y1, z1, t1) in zip(lines, lines[1:]):
        if abs(t0 - t1) < 1e-12:
            continue
        y = (z1 - t1 * y1 - z0 + t0 * y0) / (t0 - t1)
        full.append((y, z0 + t0 * (y - y0)))
    (yb, zb), (y0, z0, t0) = pts[-1], lines[-1]
    t = t0
    k = math.sqrt(1 + t * t)
    full.append((yb - off * t / k, zb + off / k))
    ya, yb = pts[0][0], pts[-1][0]
    inner = [(y, z) for y, z in full if ya + 1e-6 < y < yb - 1e-6]
    return [(ya, _z_on(full, ya))] + inner + [(yb, _z_on(full, yb))]


def _slope_band(p, ya, yb, off0, off1):
    """yz polygon between offsets off0 and off1 (square to the rafters,
    mm) above the rafter underside, from ya to yb (ya < yb)."""
    pts = p.points(ya, yb)
    lo, hi = _offset_profile(pts, off0), _offset_profile(pts, off1)
    return G.clean(lo + list(reversed(hi)))


def _cheek_sides(a, b):
    """Sides where segment b's dormer stands higher than segment a's roof."""
    out = []
    for sd in ("left", "right"):
        ea = (a.dormer or {}).get(sd, a.eave)
        eb = (b.dormer or {}).get(sd, b.eave)
        if eb > ea + 1e-6:
            out.append(sd)
    return out


def _cheek(p, m, low, high, sd, x_out, x_in, name):
    """A dormer cheek: the framed triangle closing the gap between the
    lower roof's ceiling line and the dormer's rafter tops, on side sd,
    sheathed on its outer face (at x_out) and lined inside."""
    ts, d, tl = p.cheek
    yc = p.inside[2] if p.inside else p.width / 2 - 3.5 * IN
    ya, yb = (0.0, yc) if sd == "right" else (-yc, 0.0)
    lower = _offset_profile(low.points(ya, yb), -p.ceiling)
    upper = _offset_profile(high.points(ya, yb), p.depth)
    poly = G.clean(lower + list(reversed(upper)))
    if len(poly) < 3 or abs(G.area(poly)) < 100.0:
        return
    sg = 1 if x_in > x_out else -1
    layers = [(x_out, x_out + sg * ts, "sheathing"), (x_out + sg * ts, x_out + sg * (ts + d), "frame"),
              (x_out + sg * (ts + d), x_out + sg * (ts + d + tl), "lining")]

    def yz(nm, comp, mat, pl, a, b):
        if len(pl) >= 3 and abs(G.area(pl)) > 1.0:
            m.pieces.append(Piece(nm, comp, mat, pl, min(a, b), max(a, b), plane="yz"))

    for a, b, kind in layers:
        if kind == "sheathing":
            yz(f"{name} sheathing", "roof", p.sheathing_material, poly, a, b)
        elif kind == "lining":
            yz(f"{name} lining", "lining", p.ceiling_material, poly, a, b)
        else:
            # Studs from the outer (wall) end every spacing toward the ridge.
            s = p.rafter
            outer = yb if sd == "right" else ya
            sg_y = -1 if sd == "right" else 1
            cuts, u = [], outer
            while (u - ya) * (yb - u) >= -1e-6:
                cuts.append(sorted((u, u + sg_y * s)))
                u += sg_y * p.spacing
            k = 0
            edges = sorted([ya] + [c for st in cuts for c in st] + [yb])
            for u0, u1 in zip(edges, edges[1:]):
                u0, u1 = max(u0, ya), min(u1, yb)
                if u1 - u0 < 1.0:
                    continue
                stud = any(abs(u0 - c[0]) < 1e-6 and abs(u1 - c[1]) < 1e-6 for c in cuts) or \
                    any(c[0] <= u0 + 1e-6 and c[1] >= u1 - 1e-6 for c in cuts)
                pl = G.clip_rect(poly, u0, u1)
                if stud:
                    k += 1
                    yz(f"{name} stud {k}", "roof framing", p.timber, pl, a, b)
                elif p.insulation:
                    yz(f"{name} insulation", "insulation", p.insulation, pl, a, b)


def build_roof(p):
    if p.kind == LIFTING:
        from . import poptop
        return poptop.build(p)
    m = PartModel(p.name)
    hw, s, L = p.width / 2, p.rafter, p.length
    ye = hw + p.overhang
    gable = p.kind == GABLE
    sym = p.kind in SYMMETRIC
    segs = p.sections()
    ct = sum(p.cheek)

    def yz(name, comp, mat, poly, x0, x1, **kw):
        m.pieces.append(Piece(name, comp, mat, poly, x0, x1, plane="yz", **kw))

    barge = p.barge and p.rake >= s + p.min_barge + 1
    spans = [(-ye, -s / 2), (s / 2, ye)] if gable else [(-ye, ye)]
    slopes = [(-ye, 0.0), (0.0, ye)] if sym else [(-ye, ye)]
    k = 0
    insul = 0
    for i, (xa, xb, pp) in enumerate(segs):
        first, last = i == 0, i == len(segs) - 1
        c_start = [] if first else _cheek_sides(segs[i - 1][2], pp)
        c_end = [] if last else _cheek_sides(segs[i + 1][2], pp)
        lo = xa + (ct if c_start else 0.0)
        hi = xb - (ct if c_end else 0.0)
        # Rafters: at each end of the segment (over the end walls, or
        # beside a dormer's cheek), every spacing between (over the studs),
        # and barge rafters at the rake ends.
        xs = [lo + s / 2]
        xs += [g for g in (n * p.spacing for n in range(1, int(L / p.spacing) + 2)) if lo + s * 1.5 < g < hi - s * 1.5]
        xs.append(hi - s / 2)
        if barge and first:
            xs = [-p.rake + s / 2] + xs
        if barge and last:
            xs = xs + [L + p.rake - s / 2]
        for x in xs:
            k += 1
            for j, (ya, yb) in enumerate(spans):
                poly = _slope_band(pp, ya, yb, 0.0, p.depth)
                side = "" if not gable else (" left", " right")[j]
                yz(f"Rafter {k}{side}", "roof framing", p.timber, poly, x - s / 2, x + s / 2)
            m.timber += [Timber((s, p.depth), G.length(pp.points(ya, yb)), p.timber,
                                f"{p.name}: {'rafter' if p.kind in (GABLE, SHED) else 'rib (cut or laminated to shape)'}")
                         for ya, yb in spans]
        if gable:
            # Ridge board between the rafter pairs, as deep as their plumb cut;
            # its underside follows the rafter lines so the gable ends fit under it.
            top = min(pp.at(-s / 2, p.depth), pp.at(s / 2, p.depth))
            ridge = [(-s / 2, pp.bottom(-s / 2)), (0.0, pp.bottom(0.0)), (s / 2, pp.bottom(s / 2)),
                     (s / 2, top), (-s / 2, top)]
            rx0, rx1 = (xs[0] - s / 2, xs[-1] + s / 2)
            yz("Ridge board" + (f" {i + 1}" if len(segs) > 1 else ""), "roof framing", p.timber, ridge, rx0, rx1)
            m.timber.append(Timber((s, p.plumb), rx1 - rx0, p.timber, f"{p.name}: ridge"))
        # Insulation between rafters (over the walls' framing, inside the eaves).
        if p.insulation:
            cut = [(-hw, -s / 2), (s / 2, hw)] if gable else [(-hw, hw)]
            for x_a, x_b in zip(xs, xs[1:]):
                a, b = max(x_a + s / 2, 0.0), min(x_b - s / 2, L)
                if b - a < 1:
                    continue
                insul += 1
                for ya, yb in cut:
                    yz(f"Roof insulation {insul}", "insulation", p.insulation,
                       _slope_band(pp, ya, yb, 0.0, p.depth), a, b)
        # Sheathing and roofing over everything, one band per slope.
        x0r = -p.rake if first else xa
        x1r = L + p.rake if last else xb
        tag = f" {i + 1}" if len(segs) > 1 else ""
        for j, (ya, yb) in enumerate(slopes):
            side = "" if not sym else (" left", " right")[j]
            yz(f"Roof sheathing{side}{tag}", "roof", p.sheathing_material,
               _slope_band(pp, ya, yb, p.depth, p.depth + p.sheathing), x0r, x1r)
            yz(f"Roofing{side}{tag}", "roofing", p.roofing_material,
               _slope_band(pp, ya, yb, p.depth + p.sheathing, p.depth + p.sheathing + p.roofing), x0r, x1r,
               note="estimate: flat sheet thickness; ribs and laps not counted")
            if p.inside and p.ceiling > 0:
                cx0, cx1, ch = p.inside
                sd = ("left", "right")[j] if sym else None
                ca, cb = max(ya, -ch), min(yb, ch)
                c0 = max(cx0, xa + (ct if sd in c_start else 0.0))
                c1 = min(cx1, xb - (ct if sd in c_end else 0.0))
                if cb > ca and c1 > c0:
                    yz(f"Ceiling{side}{tag}", "lining", p.ceiling_material,
                       _slope_band(pp, ca, cb, -p.ceiling, 0.0), c0, c1)
        for sd in c_start:
            _cheek(p, m, segs[i - 1][2], pp, sd, xa, xa + ct, f"Dormer cheek {sd} {i}")
        for sd in c_end:
            _cheek(p, m, segs[i + 1][2], pp, sd, xb, xb - ct, f"Dormer cheek {sd} {i + 1}")
        for sd, e in (pp.dormer or {}).items():
            dz = e - p.eave
            td = (p.rise - min(dz, p.rise * 0.98)) / hw
            if dz >= p.rise * 0.98:
                m.findings.append(Finding(WARN, f"{p.name}: the {sd} dormer's wall ({e:.0f} mm) reaches the ridge; "
                                          f"built with its roof sloping 2 % of the rise.", "dormer"))
            elif td < 0.25:
                m.findings.append(Finding(WARN, f"{p.name}: the {sd} dormer's roof is this flat "
                                          f"({math.degrees(math.atan(td)):.0f} degrees); the guides use metal on a "
                                          f"steeper pitch, or use a low-slope roofing.", "roof pitch",
                                          f"{MORRISON}, pp. 160-161", "book"))
    seen = set()
    m.findings = [f for f in m.findings if not (f.text in seen or seen.add(f.text))]
    for sd, a, b, e in (p.dormers or []):
        if p.kind == GABLE and (min(L, b) - max(0.0, a) < DORMER_MIN or e <= p.eave):
            m.findings.append(Finding(WARN, f"{p.name}: {sd} dormer from {a:.0f} to {b:.0f} mm with its wall "
                                      f"{e:.0f} mm high is not built: it needs at least {DORMER_MIN:.0f} mm of "
                                      f"length and a wall higher than the eaves ({p.eave:.0f} mm).", "dormer"))
    if p.dormers and p.kind != GABLE:
        m.findings.append(Finding(WARN, f"{p.name}: dormers are built on gable roofs only; ignored on a "
                                  f"{p.kind.lower()} roof.", "dormer"))
    if p.kind == ARCHED and p.rise > ARCH_MAX * p.width / 2 + 1e-6:
        m.findings.append(Finding(WARN, f"{p.name}: arch rise {p.rise:.0f} mm is more than {ARCH_MAX:.0%} of the "
                                  f"half width; built with {ARCH_MAX * p.width / 2:.0f} mm so the eaves stay "
                                  f"no steeper than 2 in 1.", "roof shape"))
    if p.kind == GABLE and p.slope < 0.25:
        m.findings.append(Finding(WARN, f"{p.name}: a gable this flat ({math.degrees(math.atan(p.slope)):.0f} "
                                  f"degrees) sheds snow poorly; the guides use metal on a steeper pitch.",
                                  "roof pitch", f"{MORRISON}, pp. 160-161", "book"))
    return m


# ------------------------------------------------------------------ loft


def _guard_runs(y0, y1, gap):
    if not gap:
        return [(y0, y1)]
    g0, g1 = max(y0, gap[0]), min(y1, gap[1])
    out = [(y0, g0), (g1, y1)] if g1 > g0 else [(y0, y1)]
    return [(a, b) for a, b in out if b - a > 1.0]


def _loft_guard(p, m, zd):
    """Posts and a top rail along the loft's open edge, standing on the
    deck, with the access gap left open."""
    ps, (ra, rh) = p.post, p.rail
    xe = p.x0 if p.open_end == "x0" else p.x1
    xa, xb = (xe, xe + ps) if p.open_end == "x0" else (xe - ps, xe)
    zt = zd + p.guard
    lo, hi = -p.half, p.half
    if p.ceiling:
        free = [y for y in (lo + (hi - lo) * k / 400 for k in range(401)) if _z_on(p.ceiling, y) >= zt + 5.0]
        if not free:
            return
        lo, hi = free[0], free[-1]
    for j, (y0, y1) in enumerate(_guard_runs(lo, hi, p.gap)):
        n = max(1, math.ceil((y1 - y0 - ps) / p.post_spacing - 1e-9))
        for k in range(n + 1):
            yc = y0 + ps / 2 + (y1 - y0 - ps) * k / n
            m.pieces.append(Piece(f"Loft guard post {j + 1}.{k + 1}", "loft guard", p.timber,
                                  G.rect(xa, yc - ps / 2, xb, yc + ps / 2), zd, zt - rh, plane="xy"))
        m.pieces.append(Piece(f"Loft guard rail {j + 1}", "loft guard", p.timber,
                              G.rect(y0, zt - rh, y1, zt), xa, xa + ra, plane="yz"))
        m.timber.append(Timber((ra, rh), y1 - y0, p.timber, f"{p.name}: guard rail"))
        m.timber += [Timber((ps, ps), p.guard - rh, p.timber, f"{p.name}: guard post")] * (n + 1)



@dataclass
class LoftParams:
    x0: float = 0.0  # loft from x0 to x1 (local x)
    x1: float = 10 * FT  # Morrison's 7'6" x 10 ft loft (p. 103): 10 ft along the house
    half: float = 1100.0  # half width between the wall linings
    floor_top: float = 0.0  # finished floor height (local z), the room under the loft starts here
    room_under: float = 76 * IN  # 6'4" under the loft (Morrison p. 109)
    joist: float = 1.5 * IN
    depth: float = 5.5 * IN  # 2 x 6 (Louche p. 18)
    spacing: float = 16 * IN  # estimate
    deck: float = 3 / 4 * IN  # plywood decking (Louche p. 33)
    deck_material: str = "spruce_plywood"
    timber: str = "spruce"
    open_end: str = "x0"  # the loft's open edge, toward the room: "x0" or "x1"
    guard: float = 0.0  # guard rail height above the deck; 0 = none
    gap: tuple = None  # (y0, y1) left open in the guard for the stairs or ladder
    post: float = 1.5 * IN  # guard posts, square
    rail: tuple = (1.5 * IN, 2.5 * IN)  # top rail (across, high)
    post_spacing: float = 1200.0  # estimate
    ceiling: list = None  # [(y, z)] underside of the ceiling: the guard stops where it comes lower
    guard_only: bool = False  # just the guard, standing on floor_top (a raised floor's edge)
    name: str = "Loft"

    @property
    def bottom(self):
        return self.floor_top + self.room_under

    @property
    def top(self):
        return self.bottom + self.depth + self.deck


def build_loft(p):
    m = PartModel(p.name)
    if p.guard_only:
        if p.guard > 0:
            _loft_guard(p, m, p.floor_top)
        return m
    s = p.joist
    z0, z1 = p.bottom, p.bottom + p.depth
    # Joists across the house, a rim joist along each open end.
    ys = (-p.half, p.half)
    xs = layout_xs(p.x0, p.x1, p.spacing, s)
    for k, x in enumerate(xs):
        m.pieces.append(Piece(f"Loft joist {k + 1}", "loft", p.timber,
                              G.rect(x - s / 2, ys[0], x + s / 2, ys[1]), z0, z1, plane="xy"))
        m.timber.append(Timber((s, p.depth), 2 * p.half, p.timber, f"{p.name}: joist"))
    m.pieces.append(Piece("Loft deck", "loft", p.deck_material, G.rect(p.x0, ys[0], p.x1, ys[1]),
                          z1, z1 + p.deck, plane="xy"))
    if p.guard > 0:
        _loft_guard(p, m, z1 + p.deck)
    if p.room_under < 76 * IN - 1:
        m.findings.append(Finding(INFO, f"{p.name}: {p.room_under:.0f} mm under the loft; Morrison chose "
                                  f"6'4\" (1930 mm), 4 in over a 6 ft person.", "room under loft",
                                  f"{MORRISON}, p. 109", "book"))
    return m
