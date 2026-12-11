"""Teardrop body (construction type A1): profile, walls, roof, hatch, bed, galley.

Pure Python. The side profile is the master: a smooth curve through
control points (the batten the teardrop book bends to draw it, pp. 75-79)
from the front bottom, over the roof, to the rear bottom. Everything else
follows from it:

- roof shell (skin and sheathing) wrapping the curve, split at the hinge
  into the fixed roof and the galley hatch;
- side walls inside the shell, in the book's build-up (p. 95): inner
  plywood, 2 x 2 framing with an edge frame along the profile, posts at
  every other spar, insulation between them, sheathing and skin outside;
- roof spars every 5 in following the curve (p. 87), ceiling lining;
- doors in the walls, a bed box on the platform, a galley bulkhead and
  cabinet, hatch ribs, gas struts;
- the platform (floor) on the chassis.

Every part is a polygon in the side view (x rearward, z up) extruded
across the trailer between two y values, so areas give exact volumes and
FreeCAD builds the same solids. Masses come from materials.py.

Default numbers are the book's 5 x 8 ft trailer (see
docs/teardrop-book-sources.md); where the book gives none the field says
"estimate".
"""

import math
from dataclasses import dataclass, field

from . import geom2d as G
from . import materials
from .massmodel import MassItem, UNLADEN
from .rules import FAIL, INFO, OK, WARN, Finding

IN = 25.4
BOOK = "The Handmade Teardrop Trailer (Berger, 2019)"

#: Default profile: (fraction of body length from the front, fraction of
#: the height above the floor). A classic teardrop: steep rounded nose,
#: highest about 40 % back, a long fall to the galley.
CLASSIC = [(0.0, 0.12), (0.02, 0.40), (0.08, 0.68), (0.17, 0.88), (0.30, 0.98), (0.42, 1.0),
           (0.58, 0.96), (0.74, 0.82), (0.88, 0.58), (0.97, 0.30), (1.0, 0.10)]

WALL_FRAMED = "Framed"
WALL_SINGLE = "Single plywood"
WALLS = [WALL_FRAMED, WALL_SINGLE]

SKIN_AL_PLY = "Aluminium over plywood"
SKIN_AL = "Aluminium"
SKIN_ACM = "Aluminium composite panel"
SKIN_PLY = "Plywood"
SKINS = [SKIN_AL_PLY, SKIN_AL, SKIN_ACM, SKIN_PLY]

TRAVEL = "Travel"
CAMP = "Camp"
STATES = [TRAVEL, CAMP]

#: Sheet sizes for the cutting layout (width, length), mm.
SHEET_SIZES = {
    "4 x 8 ft": (4 * 12 * IN, 8 * 12 * IN),
    "1220 x 2440": (1220.0, 2440.0),
    "1250 x 2500": (1250.0, 2500.0),
    "1525 x 1525": (1525.0, 1525.0),
}


def _acm_density():
    s = materials.SHEETS["acm4"]
    return s.mass_per_m2 / (s.thickness / 1000.0)


def density(key):
    if key == "acm4":
        return _acm_density()
    return materials.density(key)


@dataclass
class TeardropParams:
    # Size and place. 0 = take from the chassis.
    length: float = 106 * IN  # mm, profile length (p. 48 sections: 14 + 48 + 44 in); 0 = box length
    width: float = 0.0  # mm, over the wall framing; 0 = chassis box width
    height: float = 56 * IN  # mm, highest point of the profile above the floor
    rear_flush: bool = True  # profile rear at the frame rear; else placed by x_offset
    x_offset: float = 0.0  # mm, profile front behind the box front (negative: overhangs)
    profile: list = field(default_factory=lambda: list(CLASSIC))
    curve: list = None  # absolute (x, z) points of the top curve, front to rear: overrides the above
    # Walls (book p. 95: 1/2 in plywood + 2 x 2 framing = 2 in).
    wall: str = WALL_FRAMED
    inner_ply: float = 0.5 * IN
    frame_depth: float = 1.5 * IN  # across the wall (2 x 2 stock is 1-1/2 in)
    frame_width: float = 1.5 * IN  # in the wall plane
    post_spacing: float = 10 * IN  # every other spar (p. 87)
    insulation: bool = True  # 1-1/2 in rigid foam in the cavities (p. 115)
    single_ply: float = 0.75 * IN  # the lighter single-wall alternative (p. 39)
    # Skin (pp. 143-151).
    skin: str = SKIN_AL_PLY
    aluminium: float = 0.032 * IN
    sheathing: float = 0.25 * IN
    # Roof.
    spar_size: float = 1.5 * IN
    spar_spacing: float = 5 * IN  # p. 87
    lining: float = 3 / 16 * IN  # ceiling strips (pp. 99-100); 0 = none
    # Floor (platform) on the chassis, 3/4 in exterior plywood (p. 64).
    floor: float = 0.75 * IN
    # Doors (p. 48: 27-1/2 x 42 in).
    door_width: float = 27.5 * IN
    door_height: float = 42 * IN
    door_x: float = 24.25 * IN  # opening centred in the 48 in door section behind the 14 in front one
    door_sill: float = 50.0  # mm above the floor (estimate)
    doors_both_sides: bool = True
    door_gap: float = 3.0  # p. 122: about 1/8 in once framed
    # Galley hatch (pp. 171-172, 188-191).
    hatch_length: float = 44 * IN  # horizontal, hinge to the rear (galley section, p. 48)
    rib_depth: float = 2.5 * IN
    rib_thickness: float = 0.75 * IN
    rib_count: int = 4  # a rib at each side plus an extra rib each side (p. 172)
    open_angle: float = 80.0  # degrees, camp state (estimate)
    state: str = TRAVEL
    strut_body: tuple = (320.0, -380.0)  # body mount from the hinge (dx, dz), mm (estimate)
    strut_hatch: tuple = (100.0, -120.0)  # hatch mount from the hinge when closed (estimate)
    # Bed box (pp. 46, 63, 66): 2 x 4 frame, 81 in long, deck on top.
    bed_length: float = 81 * IN
    bed_frame: float = 3.5 * IN  # 2 x 4 on edge
    bed_board: float = 1.5 * IN
    bed_deck: float = 0.75 * IN
    # Galley (p. 80: cabinets at least 3 in inside the hatch line).
    bulkhead: float = 0.5 * IN
    counter_height: float = 450.0  # mm above the floor (estimate)
    counter_depth: float = 18 * IN  # (estimate)
    upper_height: float = 1000.0  # mm above the floor, top of the upper shelf; 0 = none (estimate)
    upper_depth: float = 12 * IN  # (estimate)
    # Materials (keys of materials.MATERIALS).
    ply_material: str = "birch_plywood"
    sheathing_material: str = "spruce_plywood"
    floor_material: str = "spruce_plywood"
    timber: str = "softwood"
    sheet: str = "4 x 8 ft"


@dataclass
class Piece:
    """A prism: polygon in (x, z), from y0 to y1, minus holes."""

    name: str
    component: str
    material: str  # materials key, or "" for display only
    poly: list
    y0: float
    y1: float
    holes: list = field(default_factory=list)
    moves: bool = False  # part of the hatch

    @property
    def area(self):
        return abs(G.area(self.poly)) - sum(abs(G.area(h)) for h in self.holes)

    @property
    def volume(self):
        return self.area * (self.y1 - self.y0)

    @property
    def mass(self):
        return self.volume * density(self.material) * 1e-9 if self.material else 0.0

    def centre(self):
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
            return cx, (self.y0 + self.y1) / 2, cz
        return mx / a, (self.y0 + self.y1) / 2, mz / a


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
class TeardropModel:
    params: TeardropParams
    outline: list  # outer profile, closed polygon
    wall: list  # wall outline inside the roof shell
    hinge: tuple
    pieces: list
    flat: list
    findings: list
    strut_closed: float
    strut_open: float
    spar_count: int
    post_count: int
    wall_seams: list

    def mass_items(self, state_independent=True):
        """MassItems by component, in the travel state."""
        groups = {}
        for p in self.pieces:
            if not p.material:
                continue
            g = groups.setdefault(p.component, [0.0, 0.0, 0.0, 0.0, set()])
            m = p.mass
            x, y, z = p.centre() if not p.moves or self.params.state == TRAVEL else travel_centre(self, p)
            g[0] += m
            g[1] += m * x
            g[2] += m * y
            g[3] += m * z
            g[4].add(p.material)
        out = []
        for comp, (m, mx, my, mz, mats) in groups.items():
            if m <= 0:
                continue
            note = "from geometry: " + ", ".join(materials.MATERIALS[k].label if k in materials.MATERIALS
                                                 else materials.SHEETS[k].label for k in sorted(mats))
            out.append(MassItem("Body: " + comp, m, mx / m, my / m, mz / m, UNLADEN, "body", note))
        return out

    @property
    def mass(self):
        return sum(p.mass for p in self.pieces)

    def extent(self):
        """(xmin, xmax, half width, zmax) in the travel state."""
        xs, zs, ys = [], [], []
        for p in self.pieces:
            if not p.material:
                continue  # struts: drawn in the current state, always inside
            poly = p.poly
            if p.moves and self.params.state == CAMP:
                poly = G.rotate(poly, self.hinge, -math.radians(self.params.open_angle))
            for x, z in poly:
                xs.append(x)
                zs.append(z)
            ys += [abs(p.y0), abs(p.y1)]
        return min(xs), max(xs), max(ys), max(zs)


def travel_centre(model, piece):
    poly = G.rotate(piece.poly, model.hinge, -math.radians(model.params.open_angle))
    holes = [G.rotate(h, model.hinge, -math.radians(model.params.open_angle)) for h in piece.holes]
    return Piece(piece.name, piece.component, piece.material, poly, piece.y0, piece.y1, holes).centre()


def _skin_layers(p):
    """Roof and side skin layers, outermost first: (name, material, thickness)."""
    if p.skin == SKIN_AL_PLY:
        return [("aluminium", "aluminium", p.aluminium), ("sheathing", p.sheathing_material, p.sheathing)]
    if p.skin == SKIN_AL:
        return [("aluminium", "aluminium", p.aluminium)]
    if p.skin == SKIN_ACM:
        return [("composite panel", "acm4", materials.SHEETS["acm4"].thickness)]
    return [("plywood", p.sheathing_material, p.sheathing)]


def _hinge(curve, x):
    """Point on the curve at x on its upper part, and the unit tangent there."""
    best = None
    for i in range(len(curve) - 1):
        (x0, z0), (x1, z1) = curve[i], curve[i + 1]
        if (x0 <= x <= x1) and x1 > x0:
            z = z0 + (x - x0) * (z1 - z0) / (x1 - x0)
            if best is None or z > best[0][1]:
                L = math.dist(curve[i], curve[i + 1])
                best = ((x, z), ((x1 - x0) / L, (z1 - z0) / L))
    if best is None:
        raise ValueError("the hinge is outside the profile")
    return best


def _min_radius(curve):
    r = float("inf")
    for i in range(1, len(curve) - 1):
        a, b, c = curve[i - 1], curve[i], curve[i + 1]
        ab, bc, ca = math.dist(a, b), math.dist(b, c), math.dist(c, a)
        cross = abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))
        if cross > 1e-9 and min(ab, bc) > 1.0:
            r = min(r, ab * bc * ca / (2 * cross))
    return r


def _split_rect(w, h, sw, sh):
    """Split a w x h rectangle into pieces that each fit a sw x sh sheet."""
    best = None
    for a, b in ((sw, sh), (sh, sw)):
        nx, nz = math.ceil(w / a - 1e-9), math.ceil(h / b - 1e-9)
        if best is None or nx * nz < best[0] * best[1]:
            best = (nx, nz, a, b)
    nx, nz, a, b = best
    out = []
    for i in range(nx):
        for j in range(nz):
            pw = min(a, w - i * a)
            ph = min(b, h - j * b)
            out.append(G.rect(0, 0, pw, ph))
    return out


def build(p, chassis_params, wheels=()):
    """The teardrop body on a chassis (chassis.ChassisParams), as pieces.

    wheels: chassis.Wheel list, for the fender clearance check.
    """
    cp = chassis_params
    findings = []
    L = p.length if p.length > 0 else cp.box_length
    Wb = p.width if p.width > 0 else cp.box_width
    hw = Wb / 2
    if p.rear_flush:
        x0 = cp.drawbar_length + cp.box_length - L
    else:
        x0 = cp.drawbar_length + p.x_offset
    zb = cp.frame_top
    zf = zb + p.floor
    H = p.height
    if p.curve:
        # A drawn curve (a sketch): its own place and size.
        pts = [tuple(q) for q in p.curve]
        if pts[0][0] > pts[-1][0]:
            pts.reverse()
        ctrl = [pts[0], pts[-1]]
        spline = pts
        x0, x1 = min(q[0] for q in pts), max(q[0] for q in pts)
        L = x1 - x0
        H = max(q[1] for q in pts) - zf
        if min(q[1] for q in pts) < zf - 1:
            findings.append(Finding(WARN, "The drawn profile dips below the floor; it is cut there.",
                                    "profile"))
            spline = [(x, max(z, zf)) for x, z in pts]
    else:
        ctrl = sorted(((x0 + u * L, zf + v * H) for u, v in p.profile), key=lambda q: q[0])
        spline = G.catmull_rom(ctrl, 16)
    x1 = x0 + L
    curve = G.clean([(ctrl[0][0], zf)] + spline + [(ctrl[-1][0], zf)])
    outline = G.clean(curve)  # closed by the floor
    pieces = []

    # Roof shell: layers from the outside in, split at the hinge.
    hinge, tan = _hinge(curve, x1 - p.hatch_length)
    hx, hz = hinge
    ht = tan[0] * hx + tan[1] * hz
    rear = (tan[0], tan[1], -ht)  # a x + b z + c >= 0 behind the hinge line
    front = (-tan[0], -tan[1], ht)
    layers = _skin_layers(p)
    cur = curve
    roof_layers = []
    for name, mat, t in layers:
        nxt = G.offset(cur, t)
        poly = G.clean(list(cur) + list(reversed(nxt)))
        roof_layers.append((name, mat, t, cur, nxt))
        side = hw + sum(tt for _n, _m, tt in layers)
        fixed = G.clip_halfplane(poly, *front)
        hatch = G.clip_halfplane(poly, *rear)
        pieces.append(Piece(f"Roof {name}", f"roof {name}", mat, fixed, -side, side))
        pieces.append(Piece(f"Hatch {name}", f"hatch {name}", mat, hatch, -side, side, moves=True))
        cur = nxt
    c_in = cur
    t_roof = sum(t for _n, _m, t in layers)
    if _min_radius(curve) < max(p.frame_width, p.rib_depth, p.spar_size) + t_roof:
        findings.append(Finding(WARN, "The profile bends tighter than the framing is deep: offsets "
                                "of the curve may cross. Smooth the profile.", "profile"))

    # Wall outline: inside the roof shell, closed along the floor.
    wall = G.clean(list(c_in))
    wall_area = abs(G.area(wall))

    # Door opening (x from the profile front, z from the floor).
    dx0 = x0 + p.door_x
    dx1 = dx0 + p.door_width
    dz0 = zf + p.door_sill
    dz1 = dz0 + p.door_height
    door = G.rect(dx0, dz0, dx1, dz1)
    has_door = p.door_width > 0 and p.door_height > 0
    door_sides = ([-1, 1] if p.doors_both_sides else [-1]) if has_door else []

    def wall_holes(s):
        return [door] if s in door_sides else []

    # Side skins outside the wall body.
    yy = hw
    for name, mat, t in reversed(layers):
        for s in (-1, 1):
            a, b = sorted((s * yy, s * (yy + t)))
            pieces.append(Piece(f"Side {name} {'left' if s < 0 else 'right'}", f"side {name}", mat,
                                wall, a, b, wall_holes(s)))
        yy += t

    post_xs = []
    seams = []
    sw, sh = SHEET_SIZES.get(p.sheet, SHEET_SIZES["4 x 8 ft"])
    # Panel seams (book p. 48: front, door and galley sections). A door
    # section one sheet wide centred on the door, the rest in sheet widths.
    if has_door:
        m = max(0.0, (sw - p.door_width) / 2)
        a, b = max(x0, dx0 - m), min(x1, dx1 + m)
        seams = [a, b]
        x = a
        while x - x0 > sw:
            x -= sw
            seams.insert(0, x)
        x = b
        while x1 - x > sw:
            x += sw
            seams.append(x)
    else:
        n = math.ceil(L / sw)
        seams = [x0 + L * k / n for k in range(1, n)]
    seams = [s for s in seams if x0 + 1 < s < x1 - 1]

    if p.wall == WALL_SINGLE:
        hi = hw - p.single_ply
        for s in (-1, 1):
            a, b = sorted((s * hi, s * hw))
            pieces.append(Piece(f"Wall {'left' if s < 0 else 'right'}", "walls", p.ply_material, wall,
                                a, b, wall_holes(s)))
    else:
        fd, fw = p.frame_depth, p.frame_width
        hi = hw - fd - p.inner_ply
        inner = G.offset(wall, fw, closed=True)
        # Door frame inside the edge frame: where the opening is near the
        # floor, the sill plate is the bottom of the door frame.
        ring = G.clip_rect(inner, dx0 - fw, dx1 + fw, dz0 - fw, dz1 + fw)
        rx0, rx1 = dx0 - fw, dx1 + fw
        # Posts: every post_spacing, at the seams, none in the door frame.
        ix0, _z0, ix1, _z1 = G.bbox(inner)
        cand = [s for s in seams]
        x = ix0 + fw / 2
        while x <= ix1 - fw / 2:
            cand.append(x)
            x += p.post_spacing
        cand.append(ix1 - fw / 2)
        for x in sorted(cand):
            if has_door and x + fw / 2 > rx0 - 1 and x - fw / 2 < rx1 + 1:
                continue
            if any(abs(x - q) < fw + 1 for q in post_xs):
                if x in seams:
                    post_xs = [q for q in post_xs if abs(x - q) >= fw + 1]
                else:
                    continue
            post_xs.append(x)
        post_xs.sort()
        members = [(x - fw / 2, x + fw / 2) for x in post_xs]
        if has_door:
            members.append((rx0, rx1))
        members.sort()
        for s in (-1, 1):
            side = "left" if s < 0 else "right"
            ya, yb = sorted((s * (hw - fd), s * hw))
            pieces.append(Piece(f"Edge frame {side}", "wall framing", p.timber, wall, ya, yb, [inner]))
            for k, x in enumerate(post_xs):
                poly = G.clip_rect(inner, x - fw / 2, x + fw / 2)
                if len(poly) >= 3 and abs(G.area(poly)) > fw * 20:
                    pieces.append(Piece(f"Post {side} {k + 1}", "wall framing", p.timber, poly, ya, yb))
            door_here = s in door_sides
            if door_here:
                pieces.append(Piece(f"Door frame {side}", "wall framing", p.timber, ring, ya, yb, [door]))
            if p.insulation:
                edges = [ix0] + [e for m_ in members for e in m_] + [ix1]
                for k in range(0, len(edges) - 1, 2):
                    a, b = edges[k], edges[k + 1]
                    if b - a < 1:
                        continue
                    cell = G.clip_rect(inner, a, b)
                    if len(cell) >= 3:
                        pieces.append(Piece(f"Insulation {side} {k // 2 + 1}", "insulation", "xps", cell, ya, yb))
                if has_door and door_here:
                    for zlo, zhi, where in ((-1e12, min(dz0 - fw, G.bbox(ring)[1]), "below"),
                                            (dz1 + fw, 1e12, "above")):
                        cell = G.clip_rect(inner, rx0, rx1, zlo, zhi)
                        if len(cell) >= 3:
                            pieces.append(Piece(f"Insulation {side} door {where}", "insulation", "xps",
                                                cell, ya, yb))
                elif has_door:
                    # No door on this side: insulate the whole door zone.
                    cell = G.clip_rect(inner, rx0, rx1)
                    if len(cell) >= 3:
                        pieces.append(Piece(f"Insulation {side} door zone", "insulation", "xps", cell, ya, yb))
            ya, yb = sorted((s * hi, s * (hw - fd)))
            pieces.append(Piece(f"Inner wall {side}", "walls", p.ply_material, wall, ya, yb, wall_holes(s)))

    # Doors: the opening less the gap, in the wall's own build-up.
    if has_door:
        leaf = G.rect(dx0 + p.door_gap, dz0 + p.door_gap, dx1 - p.door_gap, dz1 - p.door_gap)
        for s in door_sides:
            side = "left" if s < 0 else "right"
            yy = hw
            for name, mat, t in reversed(layers):
                a, b = sorted((s * yy, s * (yy + t)))
                pieces.append(Piece(f"Door {side} {name}", "doors", mat, leaf, a, b))
                yy += t
            if p.wall == WALL_SINGLE:
                a, b = sorted((s * hi, s * hw))
                pieces.append(Piece(f"Door {side} plywood", "doors", p.ply_material, leaf, a, b))
            else:
                a, b = sorted((s * (hw - p.frame_depth), s * hw))
                if p.insulation:
                    pieces.append(Piece(f"Door {side} core", "doors", "xps", leaf, a, b))
                else:
                    pieces.append(Piece(f"Door {side} frame", "doors", p.timber, leaf, a, b,
                                        [G.rect(dx0 + 50, dz0 + 50, dx1 - 50, dz1 - 50)]))
                a, b = sorted((s * hi, s * (hw - p.frame_depth)))
                pieces.append(Piece(f"Door {side} inner", "doors", p.ply_material, leaf, a, b))

    # Spars along the inside of the fixed roof, ending at the hinge.
    a = p.spar_size
    s_h = G.length_to_line(c_in, hinge, tan) or G.length(c_in)
    spar_s = []
    s = p.spar_spacing / 2
    while s + a / 2 <= s_h - 1.5 * a:
        spar_s.append(s)
        s += p.spar_spacing
    spar_s.append(s_h - a / 2 - 3.0)  # the hinge spar, clear of the hatch line
    sag = 0.0
    for k, s in enumerate(spar_s):
        q, t = G.point_at_length(c_in, s)
        n = (t[1], -t[0])
        # On a convex curve the outer corners of a tangent square stick out
        # by the sagitta: move the spar in until they are under the curve.
        for _ in range(40):
            sq = [(q[0] - t[0] * a / 2, q[1] - t[1] * a / 2), (q[0] + t[0] * a / 2, q[1] + t[1] * a / 2),
                  (q[0] + t[0] * a / 2 + n[0] * a, q[1] + t[1] * a / 2 + n[1] * a),
                  (q[0] - t[0] * a / 2 + n[0] * a, q[1] - t[1] * a / 2 + n[1] * a)]
            if all(G.inside(c, wall) for c in sq[:2]):
                break
            q = (q[0] + n[0] * 0.25, q[1] + n[1] * 0.25)
            sag = max(sag, 0.25 * (_ + 1))
        pieces.append(Piece(f"Spar {k + 1}", "spars", p.timber, sq, -hi, hi))
    under_spars = G.offset(c_in, a + sag)
    deep = a + sag
    if p.lining > 0:
        lin = G.clip_halfplane(G.band(under_spars, p.lining), *front)
        if len(lin) >= 3:
            pieces.append(Piece("Ceiling lining", "ceiling lining", p.timber, lin, -hi, hi))
        deep = a + sag + p.lining
    n_w = len(wall)
    cabin = G.offset(wall, [deep] * (n_w - 1) + [0.0], closed=True)

    # Hatch ribs under the hatch skin.
    rib_band = G.clip_halfplane(G.band(c_in, p.rib_depth), *rear)
    nr = max(2, int(p.rib_count))
    for k in range(nr):
        yc = -(hi - p.rib_thickness / 2) + 2 * (hi - p.rib_thickness / 2) * k / (nr - 1)
        pieces.append(Piece(f"Hatch rib {k + 1}", "hatch ribs", p.ply_material, rib_band,
                            yc - p.rib_thickness / 2, yc + p.rib_thickness / 2, moves=True))
    galley_space = G.offset(wall, [p.rib_depth] * (n_w - 1) + [0.0], closed=True)

    # Floor (platform) on the chassis box.
    fx0 = cp.drawbar_length
    pieces.append(Piece("Floor", "floor", p.floor_material, G.rect(fx0, zb, fx0 + cp.box_length, zf),
                        -cp.box_width / 2, cp.box_width / 2))

    # Bed box on the floor, from the front of the cabin.
    bt, bh, bd = p.bed_board, p.bed_frame, p.bed_deck
    bed_top = zf + bh + bd
    spans = [G.x_span_at(cabin, z) for z in (zf + 1, zf + bh / 2, zf + bh, bed_top - 1)]
    spans = [s_ for s_ in spans if s_]
    bed_x0 = max(s_[0] for s_ in spans) + 1
    bed_x1 = min(bed_x0 + p.bed_length, min(s_[1] for s_ in spans) - 1)
    hb = hi
    if bed_x1 - bed_x0 < p.bed_length - 1:
        findings.append(Finding(WARN, f"Bed box shortened to {bed_x1 - bed_x0:.0f} mm to fit the cabin "
                                f"({p.bed_length:.0f} wanted).", "bed"))
    for s in (-1, 1):
        a_, b_ = sorted((s * hb, s * (hb - bt)))
        pieces.append(Piece(f"Bed side {'left' if s < 0 else 'right'}", "bed box", p.timber,
                            G.rect(bed_x0, zf, bed_x1, zf + bh), a_, b_))
    for k, xa in enumerate((bed_x0, bed_x1 - bt)):
        pieces.append(Piece(f"Bed end {k + 1}", "bed box", p.timber, G.rect(xa, zf, xa + bt, zf + bh),
                            -hb + bt, hb - bt))
    pieces.append(Piece("Bed deck", "bed box", p.ply_material, G.rect(bed_x0, zf + bh, bed_x1, bed_top),
                        -hb, hb))

    # Galley bulkhead in front of the hinge, from the bed (or floor) up.
    xg = hx
    base = bed_top if bed_x1 >= xg else zf
    # Up to the deeper of spars and hatch ribs, so the hatch closes past it.
    bulk_space = G.offset(wall, [max(deep, p.rib_depth)] * (n_w - 1) + [0.0], closed=True)
    bulk = G.clip_rect(bulk_space, xg - p.bulkhead, xg, base)
    if len(bulk) >= 3:
        pieces.append(Piece("Galley bulkhead", "galley", p.ply_material, bulk, -hi, hi))

    # Galley cabinet behind it: bottom, counter, two dividers, upper shelf.
    t3 = 0.75 * IN
    gbase = bed_top if bed_x1 >= xg + p.counter_depth / 2 else zf
    zc = zf + p.counter_height
    cab = []
    if p.counter_height > 0 and zc - t3 > gbase + t3:
        cab.append(("Galley bottom", G.rect(xg, gbase, xg + p.counter_depth, gbase + t3), -hi, hi))
        cab.append(("Galley counter", G.rect(xg, zc - t3, xg + p.counter_depth, zc), -hi, hi))
        for k in (1, 2):
            yc = -hi + 2 * hi * k / 3
            cab.append((f"Galley divider {k}", G.rect(xg, gbase + t3, xg + p.counter_depth, zc - t3),
                        yc - t3 / 2, yc + t3 / 2))
    if p.upper_height > 0:
        zu = zf + p.upper_height
        cab.append(("Galley upper shelf", G.rect(xg, zu - t3, xg + p.upper_depth, zu), -hi, hi))
    for name, poly, ya, yb in cab:
        pieces.append(Piece(name, "galley", p.ply_material, poly, ya, yb))

    # Hatch clearance (book pp. 80, 171): cabinet tops at least 3 in inside
    # the wall edge under the hatch.
    need = 3 * IN
    corners = []
    if p.counter_height > 0:
        corners.append(("counter", (xg + p.counter_depth, zc)))
    if p.upper_height > 0:
        corners.append(("upper shelf", (xg + p.upper_depth, zf + p.upper_height)))
    for name, c in corners:
        d = G.distance_to_polyline(c, c_in) if G.inside(c, wall) else -1.0
        if d < need:
            findings.append(Finding(FAIL if d < p.rib_depth else WARN,
                                    f"Galley {name}: its rear top corner is {max(d, 0):.0f} mm inside the "
                                    f"hatch line; the book asks at least {need:.0f} mm (3 in) so the closed "
                                    f"hatch and its ribs clear it.",
                                    "hatch clearance", f"{BOOK}, pp. 80, 171", "book"))
        else:
            findings.append(Finding(OK, f"Galley {name} clears the hatch line by {d:.0f} mm "
                                    f"(at least {need:.0f}).", "hatch clearance", f"{BOOK}, pp. 80, 171",
                                    "book"))

    # Gas struts: body mount fixed, hatch mount turns with the hatch.
    B = (hx + p.strut_body[0], hz + p.strut_body[1])
    Mc = (hx + p.strut_hatch[0], hz + p.strut_hatch[1])
    Mo = G.rotate([Mc], hinge, math.radians(p.open_angle))[0]
    lc, lo = math.dist(B, Mc), math.dist(B, Mo)
    lo_ok = 12 * IN <= lc and lo <= 20 * IN and lo > lc
    findings.append(Finding(OK if lo_ok else WARN,
                            f"Gas strut: {lc:.0f} mm between mounts closed, {lo:.0f} mm open "
                            f"(the book's struts: no shorter than 12 in = 305 mm closed, about 20 in = "
                            f"508 mm extended).", "gas struts", f"{BOOK}, pp. 190-191", "book"))
    M = Mo if p.state == CAMP else Mc
    for s in (-1, 1):
        ys = s * (hi - p.rib_thickness - 15)
        dxs, dzs = M[0] - B[0], M[1] - B[1]
        Ls = math.hypot(dxs, dzs) or 1.0
        nx_, nz_ = -dzs / Ls * 10, dxs / Ls * 10
        rod = [(B[0] + nx_, B[1] + nz_), (M[0] + nx_, M[1] + nz_), (M[0] - nx_, M[1] - nz_),
               (B[0] - nx_, B[1] - nz_)]
        pieces.append(Piece(f"Gas strut {'left' if s < 0 else 'right'}", "struts", "", rod, ys - 10, ys + 10))

    # Door margin (book p. 84): at least 7 in of wall round the opening.
    if has_door and p.wall == WALL_FRAMED and dz0 < zf + p.frame_width:
        findings.append(Finding(WARN, f"Door: the opening starts {dz0 - zf:.0f} mm above the floor, inside "
                                f"the {p.frame_width:.0f} mm sill plate of the wall frame.", "door sill"))
    if has_door:
        pts = [(dx0, dz1), (dx1, dz1), ((dx0 + dx1) / 2, dz1), (dx0, (dz0 + dz1) / 2), (dx1, (dz0 + dz1) / 2)]
        dmin = min(G.distance_to_polyline(q, c_in) if G.inside(q, wall) else -1.0 for q in pts)
        lvl = OK if dmin >= 7 * IN else (FAIL if dmin < 0 else WARN)
        findings.append(Finding(lvl, f"Door: {max(dmin, 0):.0f} mm of wall between the opening and the "
                                f"profile (the book leaves at least 7 in = 178 mm).", "door margin",
                                f"{BOOK}, p. 84", "book"))

    # Wheels and fenders against the body's sides.
    side_out = hw + t_roof
    for w in wheels:
        inner_y = abs(w.y) - w.width / 2
        if w.z + w.diameter / 2 > zb and inner_y < side_out and x0 < w.x < x1:
            findings.append(Finding(FAIL, f"A wheel (inner side {inner_y:.0f} mm from the centre line) "
                                    f"reaches into the body side ({side_out:.0f} mm): widen the track or "
                                    f"narrow the body.", "wheels"))
            break

    # Profile beyond the frame.
    if x0 < cp.drawbar_length - 1:
        findings.append(Finding(INFO, f"The body overhangs the frame front by {cp.drawbar_length - x0:.0f} mm: "
                                "check the clearance to the car when turning (a long nose needs a long "
                                "drawbar).", "overhang", f"{BOOK}, p. 28", "book"))

    # Hatch states.
    if p.state == CAMP:
        ang = math.radians(p.open_angle)
        for pc in pieces:
            if pc.moves:
                pc.poly = G.rotate(pc.poly, hinge, ang)
                pc.holes = [G.rotate(h, hinge, ang) for h in pc.holes]

    flat = _flat_parts(p, pieces, wall, door, door_sides, seams, x0, x1, hw, hi, layers, roof_layers,
                       front, rear, cp, sw, sh)
    findings.append(Finding(INFO, f"Each side wall is cut from {len(seams) + 1} panels "
                            f"({', '.join(f'{b - a:.0f}' for a, b in zip([x0] + seams, seams + [x1]))} mm long); "
                            f"the book's 5 x 8 ft trailer uses three per side.", "wall panels",
                            f"{BOOK}, pp. 48, 74-75", "book"))
    return TeardropModel(p, outline, wall, hinge, pieces, flat, findings, lc, lo, len(spar_s),
                         len(post_xs), seams)


def _flat_parts(p, pieces, wall, door, door_sides, seams, x0, x1, hw, hi, layers, roof_layers,
                front, rear, cp, sw, sh):
    """Sheet parts to cut: wall panels, sheathing, floor, decks, bulkhead,
    galley panels, roof sheathing (developed) and hatch ribs."""
    out = []
    edges = [x0] + list(seams) + [x1]
    zf = G.bbox(wall)[1]

    def panels(name, mat, t, count_door, count_plain):
        for k in range(len(edges) - 1):
            poly = G.clip_rect(wall, edges[k], edges[k + 1])
            if len(poly) < 3:
                continue
            bx0, bz0, _bx1, _bz1 = G.bbox(poly)
            shifted = [(x - bx0, z - bz0) for x, z in poly]
            hole = G.clip_rect(door, edges[k], edges[k + 1])
            hole_sh = [[(x - bx0, z - bz0) for x, z in hole]] if len(hole) >= 3 and abs(G.area(hole)) > 1 else []
            if hole_sh and count_door:
                out.append(FlatPart(f"{name} panel {k + 1}, door side", mat, t, shifted, count_door, hole_sh))
                if count_plain:
                    out.append(FlatPart(f"{name} panel {k + 1}", mat, t, shifted, count_plain))
            else:
                out.append(FlatPart(f"{name} panel {k + 1}", mat, t, shifted, count_door + count_plain))

    nd = len(door_sides)
    if p.wall == WALL_SINGLE:
        panels("Wall", p.ply_material, p.single_ply, nd, 2 - nd)
    else:
        panels("Inner wall", p.ply_material, p.inner_ply, nd, 2 - nd)
    for name, mat, t in layers:
        if mat != "aluminium":
            panels(f"Side {name}", mat, t, nd, 2 - nd)
    for r in _split_rect(cp.box_length, cp.box_width, sw, sh):
        out.append(FlatPart("Floor", p.floor_material, round(p.floor, 2), r))
    for pc in pieces:
        if pc.name == "Bed deck" or pc.component == "galley":
            bx0, bz0, bx1, bz1 = G.bbox(pc.poly)
            dx, dz = bx1 - bx0, bz1 - bz0
            span = pc.y1 - pc.y0
            if pc.name.startswith("Galley divider"):
                w_, h_, t = dx, dz, pc.y1 - pc.y0
            elif pc.name == "Galley bulkhead":
                w_, h_, t = span, dz, dx
            else:
                w_, h_, t = dx, span, dz
            for r in _split_rect(w_, h_, sw, sh):
                out.append(FlatPart(pc.name, pc.material, t, r))
    # Roof and hatch sheathing, developed flat: arc length x width.
    side = hw + sum(t for _n, _m, t in layers)
    for name, mat, t, outer, inner in roof_layers:
        if mat == "aluminium":
            continue
        mid = [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(outer, inner)]
        for part, hp in (("Roof", front), ("Hatch", rear)):
            pts = [q for q in mid if hp[0] * q[0] + hp[1] * q[1] + hp[2] >= 0]
            Ld = G.length(pts)
            if Ld > 1:
                for r in _split_rect(Ld, 2 * side, sw, sh):
                    out.append(FlatPart(f"{part} {name} (bent)", mat, round(t, 2), r))
    ribs = [pc for pc in pieces if pc.component == "hatch ribs"]
    if ribs:
        poly = ribs[0].poly
        bx0, bz0, _a, _b = G.bbox(poly)
        out.append(FlatPart("Hatch rib", p.ply_material, p.rib_thickness,
                            [(x - bx0, z - bz0) for x, z in poly], len(ribs)))
    return out


def aluminium_area(model):
    """Aluminium skin area in m2 (sold in coil, not sheets)."""
    a = 0.0
    for pc in model.pieces:
        if pc.material == "aluminium":
            t = model.params.aluminium
            a += pc.volume / t
    return a / 1e6
