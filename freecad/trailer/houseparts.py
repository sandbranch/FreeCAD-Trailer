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
from dataclasses import dataclass, field

from . import geom2d as G
from .pieces import FlatPart, PartModel, Piece, Timber
from .rules import INFO, WARN, Finding

IN = 25.4
FT = 12 * IN
LOUCHE = "Tiny House Design and Construction Guide (Louche, 2014)"
MORRISON = "Idiot's Guides: Tiny House (Morrison, 2017)"

GABLE = "Gable"
SHED = "Shed"
ROOFS = [GABLE, SHED]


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

    @property
    def slope(self):
        run = self.width / 2 if self.kind == GABLE else self.width
        return self.rise / run if run > 0 else 0.0

    def bottom(self, y):
        """z of the rafters' underside at y (local, from the deck)."""
        hw = self.width / 2
        t = self.slope
        if self.kind == GABLE:
            return self.floor_top + self.eave + (hw - abs(y)) * t
        return self.floor_top + self.eave + (y + hw) * t

    @property
    def plumb(self):
        return self.depth * math.sqrt(1 + self.slope ** 2)

    def top(self, y):
        """z of the roof's top surface at y."""
        k = math.sqrt(1 + self.slope ** 2)
        return self.bottom(y) + (self.depth + self.sheathing + self.roofing) * k

    def high_wall(self, stud_depth):
        """Shed roof: height of the high wall (the side at +y) so its top
        meets the rafters at its inner face."""
        return self.eave + (self.width - stud_depth) * self.slope


def _slope_band(p, ya, yb, off0, off1):
    """yz polygon between offsets off0 and off1 (perpendicular, mm) above the
    rafter underside, from ya to yb (ya < yb, one slope)."""
    k = math.sqrt(1 + p.slope ** 2)
    return [(ya, p.bottom(ya) + off0 * k), (yb, p.bottom(yb) + off0 * k),
            (yb, p.bottom(yb) + off1 * k), (ya, p.bottom(ya) + off1 * k)]


def build_roof(p):
    m = PartModel(p.name)
    hw, s, L = p.width / 2, p.rafter, p.length
    ye = hw + p.overhang
    gable = p.kind == GABLE

    def yz(name, comp, mat, poly, x0, x1, **kw):
        m.pieces.append(Piece(name, comp, mat, poly, x0, x1, plane="yz", **kw))

    # Rafter positions: over the end walls, then every spacing (over the
    # studs), and barge rafters at the rake ends.
    xs = [s / 2]
    x = p.spacing
    while x < L - s * 1.5:
        xs.append(x)
        x += p.spacing
    xs.append(L - s / 2)
    barge = p.barge and p.rake >= s + p.min_barge + 1
    if barge:
        xs = [-p.rake + s / 2] + xs + [L + p.rake - s / 2]
    spans = [(-ye, -s / 2), (s / 2, ye)] if gable else [(-ye, ye)]
    for k, x in enumerate(xs):
        for j, (ya, yb) in enumerate(spans):
            poly = _slope_band(p, ya, yb, 0.0, p.depth)
            side = "" if not gable else (" left", " right")[j]
            yz(f"Rafter {k + 1}{side}", "roof framing", p.timber, poly, x - s / 2, x + s / 2)
        m.timber += [Timber((s, p.depth), math.hypot(yb - ya, p.bottom(yb) - p.bottom(ya)), p.timber,
                            f"{p.name}: rafter") for ya, yb in spans]
    x0r, x1r = (-p.rake, L + p.rake)
    if gable:
        # Ridge board between the rafter pairs, as deep as their plumb cut;
        # its underside follows the rafter lines so the gable ends fit under it.
        top = p.bottom(-s / 2) + p.plumb
        ridge = [(-s / 2, p.bottom(-s / 2)), (0.0, p.bottom(0.0)), (s / 2, p.bottom(s / 2)),
                 (s / 2, top), (-s / 2, top)]
        rx0, rx1 = (xs[0] - s / 2, xs[-1] + s / 2)
        yz("Ridge board", "roof framing", p.timber, ridge, rx0, rx1)
        m.timber.append(Timber((s, p.plumb), rx1 - rx0, p.timber, f"{p.name}: ridge"))
    # Insulation between rafters (over the walls' framing, inside the eaves).
    if p.insulation:
        cut = [(-hw, -s / 2), (s / 2, hw)] if gable else [(-hw, hw)]
        for k in range(len(xs) - 1):
            a, b = xs[k] + s / 2, xs[k + 1] - s / 2
            a, b = max(a, 0.0), min(b, L)
            if b - a < 1:
                continue
            for ya, yb in cut:
                yz(f"Roof insulation {k + 1}", "insulation", p.insulation,
                   _slope_band(p, ya, yb, 0.0, p.depth), a, b)
    # Sheathing and roofing over everything, one band per slope.
    slopes = [(-ye, 0.0), (0.0, ye)] if gable else [(-ye, ye)]
    for j, (ya, yb) in enumerate(slopes):
        side = "" if not gable else (" left", " right")[j]
        yz(f"Roof sheathing{side}", "roof", p.sheathing_material,
           _slope_band(p, ya, yb, p.depth, p.depth + p.sheathing), x0r, x1r)
        yz(f"Roofing{side}", "roofing", p.roofing_material,
           _slope_band(p, ya, yb, p.depth + p.sheathing, p.depth + p.sheathing + p.roofing), x0r, x1r,
           note="estimate: flat sheet thickness; ribs and laps not counted")
        if p.inside and p.ceiling > 0:
            cx0, cx1, ch = p.inside
            ca, cb = max(ya, -ch), min(yb, ch)
            if cb > ca:
                yz(f"Ceiling{side}", "lining", p.ceiling_material,
                   _slope_band(p, ca, cb, -p.ceiling, 0.0), cx0, cx1)
    if p.kind == GABLE and p.slope < 0.25:
        m.findings.append(Finding(WARN, f"{p.name}: a gable this flat ({math.degrees(math.atan(p.slope)):.0f} "
                                  f"degrees) sheds snow poorly; the guides use metal on a steeper pitch.",
                                  "roof pitch", f"{MORRISON}, pp. 160-161", "book"))
    return m


# ------------------------------------------------------------------ loft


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
    name: str = "Loft"

    @property
    def bottom(self):
        return self.floor_top + self.room_under

    @property
    def top(self):
        return self.bottom + self.depth + self.deck


def build_loft(p):
    m = PartModel(p.name)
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
    if p.room_under < 76 * IN - 1:
        m.findings.append(Finding(INFO, f"{p.name}: {p.room_under:.0f} mm under the loft; Morrison chose "
                                  f"6'4\" (1930 mm), 4 in over a 6 ft person.", "room under loft",
                                  f"{MORRISON}, p. 109", "book"))
    return m
