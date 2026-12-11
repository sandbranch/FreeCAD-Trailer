"""Pieces: the one building block every part is made of (pure Python).

A Piece is a flat polygon in one of three planes, extruded straight across
the third direction between two values:

- "xz": side view, polygon (x, z), extruded along y (walls along the
  trailer, teardrop profile parts, rafters of a shed roof seen from the side);
- "yz": end view, polygon (y, z), extruded along x (end walls, gable roof
  rafters and sheathing, bulkheads);
- "xy": plan, polygon (x, y), extruded along z (floors, decks, shelves).

Areas from the shoelace formula give exact volumes, so a part's mass in
the pure model equals the volume of the solid FreeCAD builds from it.

A part's builder returns a PartModel: its pieces in the part's own
coordinates, its findings, flat parts for the sheet layout, keep-out zones
other parts must stay clear of, and timber lengths for the bill of
materials. Pose places a part (translation and a turn about z), the same
as a FreeCAD Placement with only a yaw.
"""

import math
from dataclasses import dataclass, field

from . import geom2d as G
from . import materials
from .massmodel import UNLADEN, MassItem

PLANES = ("xz", "yz", "xy")


def density(key):
    """kg/m3 of a material key; "acm4" is the composite panel sheet."""
    if key == "acm4":
        s = materials.SHEETS["acm4"]
        return s.mass_per_m2 / (s.thickness / 1000.0)
    return materials.density(key)


def label(key):
    if key in materials.MATERIALS:
        return materials.MATERIALS[key].label
    if key in materials.SHEETS:
        return materials.SHEETS[key].label
    return key


def to3d(plane, u, v, w):
    """A point of a piece (in-plane u, v and depth w) in x, y, z."""
    if plane == "xz":
        return u, w, v
    if plane == "yz":
        return w, u, v
    return u, v, w


@dataclass
class Piece:
    """A prism: polygon in its plane, from w0 to w1 across it, minus holes."""

    name: str
    component: str
    material: str  # materials key, or "" for display only (or mass given)
    poly: list
    y0: float  # w0: start of the extrusion (y for "xz", kept as y0/y1 for history)
    y1: float
    holes: list = field(default_factory=list)
    moves: bool = False  # moves between travel and camp (a hatch, a roof)
    plane: str = "xz"
    mass_kg: float = None  # fixed mass instead of volume x density (bought items)
    note: str = ""

    @property
    def w0(self):
        return self.y0

    @property
    def w1(self):
        return self.y1

    @property
    def area(self):
        return abs(G.area(self.poly)) - sum(abs(G.area(h)) for h in self.holes)

    @property
    def volume(self):
        return self.area * (self.y1 - self.y0)

    @property
    def mass(self):
        if self.mass_kg is not None:
            return self.mass_kg
        return self.volume * density(self.material) * 1e-9 if self.material else 0.0

    def centre2d(self):
        a0 = abs(G.area(self.poly))
        cx, cz = G.centroid(self.poly)
        mx, mz = a0 * cx, a0 * cz
        for h in self.holes:
            ah = abs(G.area(h))
            hx, hz = G.centroid(h)
            mx -= ah * hx
            mz -= ah * hz
        a = self.area
        if a <= 0:
            return cx, cz
        return mx / a, mz / a

    def centre(self):
        u, v = self.centre2d()
        return to3d(self.plane, u, v, (self.y0 + self.y1) / 2)

    def bounds(self):
        """(xmin, ymin, zmin, xmax, ymax, zmax)."""
        u0, v0, u1, v1 = G.bbox(self.poly)
        a = to3d(self.plane, u0, v0, self.y0)
        b = to3d(self.plane, u1, v1, self.y1)
        return (min(a[0], b[0]), min(a[1], b[1]), min(a[2], b[2]),
                max(a[0], b[0]), max(a[1], b[1]), max(a[2], b[2]))


@dataclass
class FlatPart:
    """A part to cut from sheet stock: outline in its own plane."""

    name: str
    material: str
    thickness: float
    outline: list
    count: int = 1
    holes: list = field(default_factory=list)

    def __post_init__(self):
        self.thickness = round(self.thickness, 2)


@dataclass
class Keepout:
    """A zone other parts must stay out of, with the rule that asks it."""

    name: str
    piece: Piece
    rule: str
    source: str = ""
    level: str = "warn"


@dataclass
class Timber:
    """A length of sawn timber for the bill of materials."""

    section: tuple  # (a, b) mm
    length: float
    material: str
    name: str = ""


@dataclass
class PartModel:
    name: str
    pieces: list = field(default_factory=list)
    findings: list = field(default_factory=list)
    flat: list = field(default_factory=list)
    keepouts: list = field(default_factory=list)
    timber: list = field(default_factory=list)

    @property
    def mass(self):
        return sum(p.mass for p in self.pieces)


@dataclass
class Pose:
    """Translation and a turn about z (degrees), like a FreeCAD Placement."""

    x: float = 0.0
    y: float = 0.0
    z: float = 0.0
    yaw: float = 0.0

    def apply(self, p):
        c, s = math.cos(math.radians(self.yaw)), math.sin(math.radians(self.yaw))
        x, y, z = p
        return (self.x + c * x - s * y, self.y + s * x + c * y, self.z + z)


def mass_items(pieces, prefix="", group="body", pose=None, transform=None, category=UNLADEN,
               skip_moves_state=None):
    """MassItems, one per component, at each component's centre of mass.

    transform: a function (x, y, z) -> (x, y, z) (a FreeCAD Placement's
    multVec) or pose: a Pose; neither: the part's own coordinates.
    """
    groups = {}
    order = []
    for p in pieces:
        m = p.mass
        if m <= 0:
            continue
        c = p.centre()
        if transform is not None:
            c = transform(c)
        elif pose is not None:
            c = pose.apply(c)
        if p.component not in groups:
            groups[p.component] = [0.0, 0.0, 0.0, 0.0, set(), set()]
            order.append(p.component)
        g = groups[p.component]
        g[0] += m
        g[1] += m * c[0]
        g[2] += m * c[1]
        g[3] += m * c[2]
        g[4].add(p.material if p.mass_kg is None else "")
        if p.note:
            g[5].add(p.note)
    out = []
    for comp in order:
        m, mx, my, mz, mats, notes = groups[comp]
        mats.discard("")
        bits = []
        if mats:
            bits.append("from geometry: " + ", ".join(label(k) for k in sorted(mats)))
        bits += sorted(notes)
        out.append(MassItem(prefix + comp, m, mx / m, my / m, mz / m, category, group, "; ".join(bits)))
    return out


def extent(pieces, pose=None, transform=None):
    """(xmin, xmax, half width, zmax) of solid pieces."""
    xs, ys, zs = [], [], []
    for p in pieces:
        if not p.material and p.mass_kg is None:
            continue
        b = p.bounds()
        corners = [(x, y, z) for x in (b[0], b[3]) for y in (b[1], b[4]) for z in (b[2], b[5])]
        for c in corners:
            if transform is not None:
                c = transform(c)
            elif pose is not None:
                c = pose.apply(c)
            xs.append(c[0])
            ys.append(abs(c[1]))
            zs.append(c[2])
    if not xs:
        return None
    return min(xs), max(xs), max(ys), max(zs)


def box(name, component, material, x0, y0, z0, x1, y1, z1, **kw):
    """An axis-aligned box as a plan piece."""
    return Piece(name, component, material, G.rect(x0, y0, x1, y1), z0, z1, plane="xy", **kw)
