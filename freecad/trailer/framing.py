"""Light timber framing of a wall in its own plane (pure Python).

Shared by every framed wall: the teardrop's curved side walls and the stud
walls of a tiny house or a box caravan. The wall is an outline polygon in
(u, v): u along the wall, v up. Its framing:

- an edge frame: the band between the outline and the outline offset
  inward by the stud width. For a stud wall that is the bottom plate, the
  top plate (raked on a gable end) and the end studs; on a curved outline
  it is the bent edge strip;
- studs (posts) every `spacing`, clipped to the inside of the edge frame,
  plus studs forced at given places (panel seams);
- openings. A door reaching the bottom is a notch in the outline itself,
  so the plate stops at it, the jambs are the edge frame round the notch and
  its header is the deeper offset of the notch's top edge. A window (any
  opening clear of the bottom) gets a frame of studs round it, deeper at
  the head, with king studs beside it and cripples above and below;
- insulation: the cells between the members.

Every member is a polygon clipped from the inside region, so members never
overlap and their areas give exact volumes.
"""

import math
from dataclasses import dataclass, field

from . import geom2d as G


@dataclass
class Opening:
    """A door or window in wall coordinates: u from the wall start, v up
    from the bottom of the wall."""

    u: float
    v: float
    width: float
    height: float
    kind: str = "window"  # "door" or "window"
    header: float = 0.0  # header depth; 0 = the stud width
    name: str = ""
    mass: float = None  # kg of the door leaf or window unit, None = from the wall build-up

    @property
    def u1(self):
        return self.u + self.width

    @property
    def v1(self):
        return self.v + self.height

    def rect(self):
        return G.rect(self.u, self.v, self.u1, self.v1)


def merge_notches(notches):
    """Overlapping or touching (u0, u1, v) rises become steps of one
    profile: the highest rise wins where they overlap."""
    if not notches:
        return []
    cuts = sorted({u for a, b, _h in notches for u in (a, b)})
    out = []
    for a, b in zip(cuts, cuts[1:]):
        h = max((n[2] for n in notches if n[0] <= a + 1e-9 and n[1] >= b - 1e-9), default=0.0)
        if h <= 0:
            continue
        if out and abs(out[-1][1] - a) < 1e-9 and abs(out[-1][2] - h) < 1e-9:
            out[-1] = (out[-1][0], b, h)
        else:
            out.append((a, b, h))
    return out


def wall_outline(length, top, notches=()):
    """Clockwise outline: top is [(u, v), ...] from u = 0 to u = length
    (heights of the top edge), notches are (u0, u1, v) rises of the bottom
    (doors, wheel wells), bottom otherwise at v = 0."""
    top = sorted(top, key=lambda t: t[0])  # stable: a vertical step keeps its order
    if top[0][0] > 0:
        top.insert(0, (0.0, top[0][1]))
    if top[-1][0] < length:
        top.append((length, top[-1][1]))
    steps = merge_notches([(max(0.0, a), min(length, b), h) for a, b, h in notches if b > a])
    bottom = []  # from u = length back to 0
    u = length
    for a, b, h in reversed(steps):
        if b < u:
            bottom.append((u, 0.0))
            bottom.append((b, 0.0))
        bottom.append((b, h))
        bottom.append((a, h))
        u = a
    if u > 1e-9:  # a notch from u = 0 already ends the bottom at the start
        bottom.append((u, 0.0))
        bottom.append((0.0, 0.0))
    pts = [(0.0, bottom[-1][1])] + top + bottom
    return G.clean(pts)


@dataclass
class FramedWall:
    outline: list
    inner: list
    members: list = field(default_factory=list)  # (name, poly)
    cells: list = field(default_factory=list)  # (name, poly)
    frames: list = field(default_factory=list)  # (name, poly, holes)
    stud_us: list = field(default_factory=list)
    timber: list = field(default_factory=list)  # (name, length)


def frame_wall(outline, openings=(), stud=38.1, spacing=610.0, first=None, forced=(),
               edge_depth=None, header=None):
    """Frame a wall outline.

    openings: Opening list; doors must already be notches of the outline
    (pass them anyway, so the header and studs are placed). first: u of the
    first grid stud centre (default: half a stud in from the inner edge).
    edge_depth: per-edge offsets for the edge frame (default: stud width,
    and header depth on the top edge of a door notch).
    """
    s = stud
    outline = G.clean(outline)
    n = len(outline)
    doors = [o for o in openings if o.kind == "door" or o.v <= 1e-6]
    windows = [o for o in openings if o not in doors]
    if edge_depth is None:
        edge_depth = []
        for i in range(n):
            a, b = outline[i], outline[(i + 1) % n]
            d = s
            for o in doors:
                hd = max(o.header or s, s)
                if abs(a[1] - b[1]) < 1e-6 and abs(a[1] - o.v1) < 1.0 and \
                        min(a[0], b[0]) >= o.u - 1.0 and max(a[0], b[0]) <= o.u1 + 1.0:
                    d = hd
            edge_depth.append(d)
    inner = G.offset(outline, edge_depth, closed=True)
    fw = FramedWall(outline, inner)
    ix0, _iz0, ix1, _iz1 = G.bbox(inner)

    # Zones studs may not cross: door jambs and window frames.
    jambs = []
    for o in doors:
        jambs += [(o.u - s, o.u), (o.u1, o.u1 + s)]
    wzones = [(o.u - s, o.u1 + s) for o in windows]
    blocked = jambs + wzones

    def hits(u, zones, pad=0.5):
        return any(u + s / 2 > a + pad and u - s / 2 < b - pad for a, b in zones)

    # King studs beside every opening, studs at forced places, then the grid.
    kings = []
    for o in openings:
        kings += [o.u - s - s / 2, o.u1 + s + s / 2]
    us = []
    for u in sorted(kings) + sorted(forced):
        if ix0 + s / 2 - 1 <= u <= ix1 - s / 2 + 1 and not hits(u, blocked) and \
                not any(abs(u - q) < s for q in us):
            us.append(u)
    u = ix0 + s / 2 if first is None else first
    while u <= ix1 - s / 2 + 1e-6:
        if not hits(u, jambs) and not any(abs(u - q) < s for q in us):
            # A grid stud over a window becomes cripples; one that would
            # touch the window's jambs is left out (the king studs stand there).
            if not any(u + s / 2 > o.u - s and u - s / 2 < o.u1 + s and
                       not (o.u + s / 2 <= u <= o.u1 - s / 2) for o in windows):
                us.append(u)
        u += spacing
    us.sort()
    fw.stud_us = us

    for k, u in enumerate(us):
        win = [o for o in windows if o.u + s / 2 <= u <= o.u1 - s / 2]
        if win:
            o = win[0]
            hd = max(o.header or s, s)
            parts = [G.clip_rect(inner, u - s / 2, u + s / 2, -1e12, o.v - s),
                     G.clip_rect(inner, u - s / 2, u + s / 2, o.v1 + hd, 1e12)]
            for j, poly in enumerate(parts):
                if len(poly) >= 3 and abs(G.area(poly)) > s * 5:
                    fw.members.append((f"Cripple {k + 1}{'ab'[j]}", poly))
        else:
            poly = G.clip_rect(inner, u - s / 2, u + s / 2)
            if len(poly) >= 3 and abs(G.area(poly)) > s * 20:
                fw.members.append((f"Stud {k + 1}", poly))

    for o in windows:
        hd = max(o.header or s, s)
        ring = G.clip_rect(inner, o.u - s, o.u1 + s, o.v - s, o.v1 + hd)
        fw.frames.append((f"{o.name or 'Window'} frame", ring, [o.rect()]))

    # Insulation cells between vertical members.
    def in_window(u):
        return any(o.u <= u <= o.u1 for o in windows)

    edges = sorted([(u - s / 2, u + s / 2) for u in us]
                   + [(o.u - s, o.u1 + s) for o in windows])
    # (Door jambs are part of the edge frame, which inner already excludes.)
    outer = sorted([(u - s / 2, u + s / 2) for u in us if not in_window(u)]
                   + [(o.u - s, o.u1 + s) for o in windows])
    bounds = [ix0] + [e for m in outer for e in m] + [ix1]
    for k in range(0, len(bounds) - 1, 2):
        a, b = bounds[k], bounds[k + 1]
        if b - a < 1:
            continue
        cell = G.clip_rect(inner, a, b)
        if len(cell) >= 3 and abs(G.area(cell)) > 1:
            fw.cells.append((f"Cavity {k // 2 + 1}", cell))
    for o in windows:
        hd = max(o.header or s, s)
        inside = [e for e in edges if e[0] >= o.u - 1e-6 and e[1] <= o.u1 + 1e-6]
        cuts = [o.u - s] + [e for m in inside for e in m] + [o.u1 + s]
        for k in range(0, len(cuts) - 1, 2):
            a, b = cuts[k], cuts[k + 1]
            if b - a < 1:
                continue
            for j, (lo, hi) in enumerate(((-1e12, o.v - s), (o.v1 + hd, 1e12))):
                cell = G.clip_rect(inner, a, b, lo, hi)
                if len(cell) >= 3 and abs(G.area(cell)) > 1:
                    fw.cells.append((f"Cavity {o.name or 'window'} {'below' if j == 0 else 'above'} {k // 2 + 1}",
                                     cell))

    # Timber lengths: each straight run of the edge frame, studs, frames.
    for i in range(n):
        a, b = outline[i], outline[(i + 1) % n]
        L = math.dist(a, b)
        if L > 1:
            fw.timber.append(("edge", L))
    for name, poly in fw.members:
        x0, z0, x1, z1 = G.bbox(poly)
        fw.timber.append((name, z1 - z0))
    for o in windows:
        hd = max(o.header or s, s)
        fw.timber += [("window jamb", o.height + s + hd)] * 2 + [("window head", o.width + 2 * s),
                                                               ("window sill", o.width)]
    return fw


def curved(outline, tol=0.02):
    """True if the outline has runs of short edges (a curve to bend strips to)."""
    short = sum(1 for i in range(len(outline)) if math.dist(outline[i], outline[(i + 1) % len(outline)]) < 100)
    return short > len(outline) * tol + 4
