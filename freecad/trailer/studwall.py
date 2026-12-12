"""A straight stud wall (construction type A10, also the walls of a box
caravan), pure Python.

Local coordinates: the wall runs along x from 0 to length; y = 0 is the
outer face of the framing and y grows inward; z = 0 is the bottom of the
wall (the top of the subfloor). Place it with a Pose: yaw 0 for a wall on
the left side (y = -W/2, inside toward +y), 180 for the right side, -90
and 90 for the front and rear ends (see tinyhouse.py).

Layers from the outside in: cladding, sheathing (it runs down over the
floor edge, the wall to floor tie, Louche p. 63), framing with insulation
in the cavities, interior lining. Defaults are the Tiny House Design and
Construction Guide's (docs/tiny-house-guide-sources.md) and Morrison's
(docs/morrison-sources.md); estimates are marked.
"""

import math
from dataclasses import dataclass, field

from . import framing as Fr
from . import geom2d as G
from .pieces import FlatPart, Keepout, PartModel, Piece, Timber
from .rules import FAIL, WARN, Finding

IN = 25.4
LOUCHE = "Tiny House Design and Construction Guide (Louche, 2014)"
MORRISON = "Idiot's Guides: Tiny House (Morrison, 2017)"

TOP_FLAT = "Flat"
TOP_GABLE = "Gable"
TOP_SHED = "Shed"
TOPS = [TOP_FLAT, TOP_GABLE, TOP_SHED]


@dataclass
class StudWallParams:
    length: float = 6096.0  # mm (20 ft, Louche p. 116)
    height: float = 2400.0  # mm, at the eaves (estimate)
    top: str = TOP_FLAT
    rise: float = 0.0  # mm above height at the peak (gable) or the high end (shed)
    stud: float = 1.5 * IN  # 2 x 4: 1-1/2 x 3-1/2 in (Louche p. 32)
    depth: float = 3.5 * IN
    spacing: float = 24 * IN  # Louche p. 12; Morrison p. 216 (16 or 24)
    header: float = 5.5 * IN  # 2 x 6 header (Louche p. 61: two 2x with plywood between)
    sheathing: float = 15 / 32 * IN  # Louche p. 33
    sheathing_drop: float = 0.0  # how far the sheathing runs down over the floor edge
    cladding: float = 16.0  # mm, lap siding as an even layer (estimate)
    lining: float = 3 / 8 * IN  # wood paneling (estimate)
    insulation: str = "xps"  # materials key, or "" for none
    timber: str = "spruce"
    sheathing_material: str = "spruce_plywood"
    cladding_material: str = "cedar"
    lining_material: str = "pine"
    openings: list = field(default_factory=list)  # framing.Opening
    notches: list = field(default_factory=list)  # (u0, u1, height): wheel wells under the wall
    sheet: tuple = (4 * 12 * IN, 8 * 12 * IN)
    name: str = "Wall"
    house_checks: bool = True  # the tiny house guide's checks (door width); off for a caravan
    # Joining other parts (set by the house layout, 0 for a lone wall):
    first: float = 0.0  # u of the first grid stud; 0 = one spacing from the start
    sheathing_ext: float = 0.0  # sheathing runs on past each end (covers the side walls)
    cladding_ext: float = 0.0
    lining_inset: float = 0.0  # lining stops short of each end (the end walls stand there)
    slope_out: float = 0.0  # outer layers' top drops this much per mm outward (eaves above)
    slope_in: float = 0.0  # lining's top drops this much per mm inward (a shed roof's high wall)
    door_swing: float = 1000.0  # keep-out depth inside a door (its width, at most this); 0 = none
    top_points: list = None  # [(u, v), ...] overrides height/top/rise (the house layout sets it)

    @property
    def thickness(self):
        return self.cladding + self.sheathing + self.depth + self.lining


def top_points(p):
    if p.top_points:
        return sorted(p.top_points, key=lambda t: t[0])  # stable: a step keeps its order
    L, H, R = p.length, p.height, p.rise
    if p.top == TOP_GABLE and R > 0:
        return [(0.0, H), (L / 2, H + R), (L, H)]
    if p.top == TOP_SHED and R > 0:
        return [(0.0, H), (L, H + R)]
    return [(0.0, H), (L, H)]


def top_at(pts, u):
    """Height of the top line at u, extended straight past its ends."""
    pts = sorted(pts, key=lambda t: t[0])
    if len(pts) == 1:
        return pts[0][1]
    if u <= pts[0][0]:
        (a, b), (c, e) = pts[0], pts[1]
    elif u >= pts[-1][0]:
        (a, b), (c, e) = pts[-2], pts[-1]
    else:
        for (a, b), (c, e) in zip(pts, pts[1:]):
            if a <= u <= c:
                break
    return b + (e - b) * (u - a) / (c - a) if c != a else b


def layer_outline(p, ext, bottom, drop):
    """Outline of a facing layer: the wall outline run past each end by ext
    (negative: stopped short), its bottom at `bottom` where the wall's is 0
    (notches kept), its top lowered by drop."""
    tops = top_points(p)
    u0, u1 = -ext, p.length + ext
    top = [(u0, top_at(tops, u0) - drop)] + [(u, v - drop) for u, v in tops if u0 < u < u1] + \
        [(u1, top_at(tops, u1) - drop)]
    doors = [o for o in p.openings if o.kind == "door" or o.v <= 1e-6]
    notches = list(p.notches) + [(o.u, o.u1, o.v1) for o in doors]
    pts = Fr.wall_outline(u1 - u0, [(u - u0, v) for u, v in top],
                          [(a - u0, b - u0, h) for a, b, h in notches])
    return G.clean([(u + u0, v if v > 1e-6 else bottom) for u, v in pts])


def build(p):
    """PartModel of the wall in its own coordinates."""
    m = PartModel(p.name)
    doors = [o for o in p.openings if o.kind == "door" or o.v <= 1e-6]
    notches = list(p.notches) + [(o.u, o.u1, o.v1) for o in doors]
    outline = Fr.wall_outline(p.length, top_points(p), notches)
    fw = Fr.frame_wall(outline, p.openings, p.stud, p.spacing, first=p.first or p.spacing)
    windows = [o for o in p.openings if o not in doors]
    holes = [o.rect() for o in windows]

    def xz(name, comp, mat, poly, y0, y1, hl=(), **kw):
        if len(poly) < 3 or abs(G.area(poly)) < 1.0:
            return
        m.pieces.append(Piece(name, comp, mat, poly, y0, y1, list(hl), plane="xz", **kw))

    d = p.depth
    # Framing and insulation.
    xz("Plates and end studs", "framing", p.timber, outline, 0, d, [fw.inner])
    for name, poly in fw.members:
        xz(name, "framing", p.timber, poly, 0, d)
    for name, poly, hl in fw.frames:
        xz(name, "framing", p.timber, poly, 0, d, hl)
    if p.insulation:
        for name, poly in fw.cells:
            xz(f"Insulation {name}", "insulation", p.insulation, poly, 0, d)
    # Sheathing (down over the floor edge), cladding, lining.
    y = 0.0
    if p.sheathing > 0:
        sheath = layer_outline(p, p.sheathing_ext, -p.sheathing_drop, p.slope_out * p.sheathing)
        xz("Sheathing", "sheathing", p.sheathing_material, sheath, -p.sheathing, 0, holes)
        y = -p.sheathing
    if p.cladding > 0:
        clad = layer_outline(p, p.cladding_ext, -p.sheathing_drop, p.slope_out * (p.sheathing + p.cladding))
        comp = "metal skin" if p.cladding_material in ("aluminium", "steel") else "cladding"
        xz("Cladding", comp, p.cladding_material, clad, y - p.cladding, y, holes)
    if p.lining > 0:
        lin = layer_outline(p, -p.lining_inset, 0.0, p.slope_in * p.lining)
        xz("Lining", "lining", p.lining_material, lin, d, d + p.lining, holes)

    # Doors and windows: a leaf or unit in the opening, mass as given or
    # from the build-up.
    for o in p.openings:
        r = G.rect(o.u + 3, o.v + 3, o.u1 - 3, o.v1 - 3)
        comp = "doors" if o.kind == "door" else "windows"
        if o.mass is not None:
            xz(o.name or o.kind.title(), comp, "", r, 0, d, mass_kg=o.mass,
               note=f"{o.name or o.kind}: given mass")
        elif o.kind == "door":
            xz(o.name or "Door", comp, p.timber, r, d / 2 - 22, d / 2 + 22,
               note="estimate: door leaf as 44 mm solid timber; replace with the door's mass")
        else:
            xz(o.name or "Window", comp, "acrylic", r, d / 2 - 4, d / 2 + 4,
               note="estimate: window as 8 mm acrylic; replace with the unit's mass")

    # Keep-out: an inward-opening door sweeps a square its own width deep
    # inside the lining; nothing may stand there.
    for o in doors:
        if p.door_swing > 0:
            y0 = d + p.lining
            zone = Piece(f"{o.name or 'Door'} swing", "keep-out", "", G.rect(o.u, o.v + 30.0, o.u1, o.v1),
                         y0, y0 + min(o.width, p.door_swing))
            m.keepouts.append(Keepout(zone.name, zone, "door swing", "", WARN))

    # Checks.
    for o in doors:
        if o.width < 32 * IN - 1 and p.house_checks:
            m.findings.append(Finding(WARN, f"{p.name}: door {o.width:.0f} mm wide; the guide asks for a "
                                      f"standard width so furniture and appliances get in.", "door width",
                                      f"{LOUCHE}, p. 34", "book"))
    for o in doors:
        for a, b, h in p.notches:
            if o.u < b and o.u1 > a:
                m.findings.append(Finding(FAIL, f"{p.name}: {o.name or 'door'} over a notch in the wall's "
                                          f"bottom (a wheel well): move it.", "door over a wheel well"))
    for o in p.openings:
        if o.kind == "door" or o.v <= 1e-6:
            continue
        for a, b, h in p.notches:
            if o.u < b + p.stud and o.u1 > a - p.stud and o.v < h + 2 * p.stud - 1e-6:
                m.findings.append(Finding(FAIL, f"{p.name}: {o.name or 'window'} reaches down into the wall's "
                                          f"raised bottom (a wheel well or a raised floor): raise it above "
                                          f"{h + 2 * p.stud:.0f} mm or move it.", "opening over a notch"))
    ops = sorted(p.openings, key=lambda o: o.u)
    for i, a in enumerate(ops):
        for b in ops[i + 1:]:
            gap = 2 * p.stud  # jamb, king stud between neighbours
            if b.u < a.u1 + gap and a.u < b.u1 + gap and b.v < a.v1 + max(a.header, p.stud) + p.stud and \
                    a.v < b.v1 + max(b.header, p.stud) + p.stud:
                m.findings.append(Finding(FAIL, f"{p.name}: {a.name or a.kind} and {b.name or b.kind} overlap or "
                                          f"leave no room for their framing between them.", "openings overlap"))
    tops = top_points(p)
    for o in p.openings:
        if o.u < p.stud * 2 or o.u1 > p.length - p.stud * 2 or o.v1 + max(o.header, p.stud) > \
                min(top_at(tops, o.u - p.stud), top_at(tops, o.u1 + p.stud)) - p.stud + 1e-6:
            m.findings.append(Finding(WARN, f"{p.name}: {o.name or o.kind} reaches into the wall's edge "
                                      f"framing (plates or end studs).", "opening fit"))
    if p.spacing > 24 * IN + 1:
        m.findings.append(Finding(WARN, f"{p.name}: studs {p.spacing:.0f} mm apart; the guides use 16 or "
                                  f"24 in.", "stud spacing", f"{MORRISON}, p. 216", "book"))

    # Sheets: sheathing and lining panels, vertical, a seam every sheet width.
    sw, sh = p.sheet
    for name, mat, t, poly in (("Sheathing", p.sheathing_material, p.sheathing,
                                layer_outline(p, p.sheathing_ext, -p.sheathing_drop, p.slope_out * p.sheathing)),
                               ("Lining", p.lining_material, p.lining,
                                layer_outline(p, -p.lining_inset, 0.0, p.slope_in * p.lining))):
        if t <= 0 or mat not in ("spruce_plywood", "birch_plywood"):
            continue
        ua, _za, ub, _zb = G.bbox(poly)
        n = math.ceil((ub - ua) / sw - 1e-9)
        for k in range(n):
            piece = G.clip_rect(poly, ua + k * sw, min(ub, ua + (k + 1) * sw))
            if len(piece) < 3:
                continue
            bx0, bz0, _b, _c = G.bbox(piece)
            hl = []
            for h in holes:
                c = G.clip_rect(h, ua + k * sw, ua + (k + 1) * sw)
                if len(c) >= 3:
                    hl.append([(x - bx0, z - bz0) for x, z in c])
            m.flat.append(FlatPart(f"{p.name} {name.lower()} {k + 1}", mat, t,
                                   [(x - bx0, z - bz0) for x, z in piece], 1, hl))

    for name, L in fw.timber:
        m.timber.append(Timber((p.stud, p.depth), L, p.timber, f"{p.name}: {name}"))
    return m
