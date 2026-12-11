"""Outside parts with a travel and a camp state, pure Python: a fold-down
porch and a rooftop deck with a guard that folds flat.

Both build in their own frame and are placed by the user (a FreeCAD
Placement), like the interior parts. Rule checks run on the travel state
(folded), so the folded porch counts in the width and the folded guard in
the height; the camp state is what the model shows when deployed.

- Porch: x along the wall from 0 to length; y = 0 is the wall's outside
  face, the porch reaches out along +y when down; z = 0 is the deck top
  (the hinge), the legs reach down to the ground at z = -height. Folded
  up, it stands against the wall: y from 0 outward by its thickness, z
  from 0 up to its depth.
- Roof deck: x 0..length, y 0..width, z = 0 the roof's top surface at
  y = 0; the roof rises `slope` per mm along +y (negative: falls). Sleepers
  follow the roof and carry a level deck; a guard round the edge folds
  flat onto the deck for travel.

Rules: guards from the IRC (2018 R312.1, New Jersey adoption, read in a
summary; California Residential Code R321.1, read verbatim): a guard
where a walking surface is more than 30 in above the floor or grade
below, at least 36 in high (California 42 in), no opening a 4 in sphere
passes. Live loads from R301.5 (read in summaries: decks 40 psf in the
2018 IRC, 60 psf in California). Sources: docs/interior-sources.md.
"""

import math
from dataclasses import dataclass

from . import geom2d as G
from .pieces import PartModel, Piece, Timber, box
from .rules import INFO, WARN, Finding

IN = 25.4
FT = 12 * IN
PORCH = "Porch"
ROOF_DECK = "Roof deck"
KINDS = [PORCH, ROOF_DECK]
GUARD_SRC = ("IRC R312.1 guards (2018, New Jersey adoption, read in a summary) and California Residential "
             "Code R321.1 (2025, read verbatim)")
LOAD_SRC = "IRC Table R301.5 (2018, New Jersey adoption) and California R301.5, both read in summaries"
STATUS = "code (US, where adopted)"
GUARD_ABOVE = 30 * IN  # a guard where the surface is more than this above the grade below
GUARD_HEIGHT = 36 * IN  # IRC 2018 R312.1.2 (California R321.1.2: 42 in)
SPHERE = 4 * IN  # R312.1.3


def _fold(b, axis_y, axis_z, sense=1):
    """A box (x0, x1, y0, y1, z0, z1) turned a quarter about the line
    along x through (axis_y, axis_z): sense 1 takes +y to +z."""
    x0, x1, y0, y1, z0, z1 = b
    if sense > 0:  # (y, z) -> (ay - (z - az), az + (y - ay))
        ys = sorted((axis_y - (z0 - axis_z), axis_y - (z1 - axis_z)))
        zs = sorted((axis_z + (y0 - axis_y), axis_z + (y1 - axis_y)))
    else:
        ys = sorted((axis_y + (z0 - axis_z), axis_y + (z1 - axis_z)))
        zs = sorted((axis_z - (y0 - axis_y), axis_z - (y1 - axis_y)))
    return (x0, x1, ys[0], ys[1], zs[0], zs[1])


def _boxes(m, items, comp, material):
    for name, b in items:
        x0, x1, y0, y1, z0, z1 = b
        if x1 - x0 > 0.5 and y1 - y0 > 0.5 and z1 - z0 > 0.5:
            m.pieces.append(box(name, comp, material, x0, y0, z0, x1, y1, z1))


# ------------------------------------------------------------------ porch


@dataclass
class PorchParams:
    length: float = 1800.0  # along the wall
    depth: float = 1200.0  # out from the wall when down
    height: float = 700.0  # deck top above the ground when down (estimate: about the door sill)
    joist: tuple = (1.5 * IN, 5.5 * IN)  # 2 x 6 frame
    spacing: float = 16 * IN
    board: tuple = (1.0 * IN, 5.5 * IN)  # deck boards: thickness, width
    board_gap: float = 5.0
    leg: float = 3.5 * IN  # square legs at the outer corners
    deployed: bool = False
    material: str = "larch"
    name: str = "Porch"

    @property
    def thickness(self):
        """Folded: deck boards and frame (the legs fold into the frame)."""
        return self.board[0] + self.joist[1]


def porch_boxes(p):
    """[(name, component, box)] with the porch down; z = 0 the deck top."""
    t, (jw, jd), L, D = p.board[0], p.joist, p.length, p.depth
    out = []
    # Deck boards along the wall.
    n = max(1, int((D + p.board_gap) // (p.board[1] + p.board_gap)))
    bw = (D - (n - 1) * p.board_gap) / n
    for k in range(n):
        y0 = k * (bw + p.board_gap)
        out.append((f"Deck board {k + 1}", "porch deck", (0.0, L, y0, y0 + bw, -t, 0.0)))
    # Frame: rim joists along the wall and the edge, joists out between.
    z0, z1 = -t - jd, -t
    out.append(("Rim joist wall", "porch frame", (0.0, L, 0.0, jw, z0, z1)))
    out.append(("Rim joist edge", "porch frame", (0.0, L, D - jw, D, z0, z1)))
    lg = p.leg
    xs = [0.0] + [k * p.spacing - jw / 2 for k in range(1, int(L / p.spacing) + 1)
                  if jw + lg + 5 < k * p.spacing - jw / 2 and k * p.spacing + jw / 2 < L - jw - lg - 5] + [L - jw]
    for k, x in enumerate(xs):
        out.append((f"Joist {k + 1}", "porch frame", (x, x + jw, jw, D - jw, z0, z1)))
    # Legs in the end bays at the outer edge, hinged at the top: down to
    # the ground, or folded up into the frame's depth along the bay.
    ll = p.height - t - jd
    for k, x in enumerate((jw, L - jw - lg)):
        if p.deployed:
            out.append((f"Leg {k + 1}", "porch frame", (x, x + lg, D - jw - lg, D - jw, -p.height, z0)))
        else:
            out.append((f"Leg {k + 1}", "porch frame", (x, x + lg, max(jw, D - jw - ll), D - jw, z0, z0 + lg)))
    return out


def build_porch(p):
    m = PartModel(p.name)
    for name, comp, b in porch_boxes(p):
        if not p.deployed:
            b = _fold(b, 0.0, 0.0)
        _boxes(m, [(name, b)], comp, p.material)
    m.timber += [Timber(p.joist, p.length, p.material, f"{p.name}: rim joist")] * 2
    if p.height > GUARD_ABOVE + 1e-6:
        m.findings.append(Finding(WARN, f"{p.name}: deck {p.height:.0f} mm above the ground; over 30 in (762 mm) "
                                  f"an open side needs a guard.", "porch guard", f"{GUARD_SRC}: R312.1.1 / "
                                  f"R321.1.1", STATUS))
    else:
        m.findings.append(Finding(INFO, f"{p.name}: deck {p.height:.0f} mm above the ground, under 30 in "
                                  f"(762 mm): no guard needed.", "porch guard", f"{GUARD_SRC}: R312.1.1 / "
                                  f"R321.1.1", STATUS))
    m.findings.append(Finding(INFO, f"{p.name}: folded {p.thickness:.0f} mm thick against the wall; that counts "
                              f"in the travel width. Down, it reaches {p.depth:.0f} mm out.", "porch"))
    return m


# ------------------------------------------------------------------ roof deck


@dataclass
class RoofDeckParams:
    length: float = 2400.0
    width: float = 2000.0
    slope: float = 0.0  # the roof's rise per mm along +y
    sleeper: tuple = (1.5 * IN, 1.5 * IN)  # width, least height (over the roof's high point)
    spacing: float = 16 * IN
    board: tuple = (1.0 * IN, 5.5 * IN)
    board_gap: float = 5.0
    guard: float = GUARD_HEIGHT  # top rail above the deck
    post: float = 1.5 * IN
    post_spacing: float = 1200.0
    rail: tuple = (1.5 * IN, 1.5 * IN)  # top and bottom rails (thick, high)
    baluster: float = 1.0 * IN  # square
    baluster_gap: float = 3.5 * IN  # clear between balusters
    gap: tuple = None  # (x0, x1) left open on the y = 0 side (the way up); None = closed
    deployed: bool = False
    material: str = "larch"
    name: str = "Roof deck"

    @property
    def deck_top(self):
        hi = max(0.0, self.slope * self.width)
        return hi + self.sleeper[1] + self.board[0]


def _guard_side(p, x0, x1, name):
    """Posts, rails and balusters of one side lying along x from x0 to x1,
    at y 0..post (to be turned into place); z from 0 (the deck) up.
    Returns the boxes and the widest gap between balusters."""
    ps, (rt, rh), b = p.post, p.rail, p.baluster
    out = []
    n = max(1, math.ceil((x1 - x0 - ps) / p.post_spacing - 1e-9))
    posts = [x0 + (x1 - x0 - ps) * k / n for k in range(n + 1)]
    for k, x in enumerate(posts):
        out.append((f"{name} post {k + 1}", (x, x + ps, 0.0, ps, 0.0, p.guard - rh)))
    out.append((f"{name} top rail", (x0, x1, 0.0, rt, p.guard - rh, p.guard)))
    zb0 = 2 * IN  # bottom rail just off the deck (a 4 in sphere cannot pass under it)
    widest, k = 0.0, 0
    for j, (a, c) in enumerate(zip(posts, posts[1:])):
        out.append((f"{name} bottom rail {j + 1}", (a + ps, c, 0.0, rt, zb0, zb0 + rh)))
        span = c - (a + ps)
        nb = max(0, math.ceil((span - p.baluster_gap) / (b + p.baluster_gap) - 1e-9))
        g = (span - nb * b) / (nb + 1)
        widest = max(widest, g)
        for i in range(nb):
            k += 1
            xb = a + ps + g + i * (b + g)
            out.append((f"{name} baluster {k}", (xb, xb + b, (rt - b) / 2, (rt + b) / 2, zb0 + rh, p.guard - rh)))
    return out, widest


def build_roof_deck(p):
    m = PartModel(p.name)
    L, W, sw = p.length, p.width, p.sleeper[0]
    zt = p.deck_top
    zb = zt - p.board[0]  # sleepers' tops
    # Sleepers across (along y), every spacing, following the roof.
    xs = [0.0] + [k * p.spacing - sw / 2 for k in range(1, int(L / p.spacing) + 1)
                  if sw < k * p.spacing - sw / 2 and k * p.spacing + sw / 2 < L - sw] + [L - sw]
    poly = G.clean([(0.0, 0.0), (W, p.slope * W), (W, zb), (0.0, zb)])
    for k, x in enumerate(xs):
        m.pieces.append(Piece(f"Sleeper {k + 1}", "roof deck", p.material, poly, x, x + sw, plane="yz"))
    n = max(1, int((W + p.board_gap) // (p.board[1] + p.board_gap)))
    bw = (W - (n - 1) * p.board_gap) / n
    _boxes(m, [(f"Deck board {k + 1}", (0.0, L, k * (bw + p.board_gap), k * (bw + p.board_gap) + bw, zb, zt))
               for k in range(n)], "roof deck", p.material)
    # Guard: one panel per side, each turned into place; folded, they lie
    # flat on the deck one above the other.
    ps = p.post
    sides = [("Guard front", 0.0, L, "y0"), ("Guard back", 0.0, L, "y1"),
             ("Guard left", ps, W - ps, "x0"), ("Guard right", ps, W - ps, "x1")]
    widest = 0.0
    for layer, (name, a, b, edge) in enumerate(sides):
        runs = [(a, b)]
        if edge == "y0" and p.gap:
            runs = [(a, max(a, p.gap[0])), (min(b, p.gap[1]), b)]
            runs = [r for r in runs if r[1] - r[0] > ps * 2]
        for j, (ra, rb) in enumerate(runs):
            items, g = _guard_side(p, ra, rb, name + (f" {j + 1}" if len(runs) > 1 else ""))
            widest = max(widest, g)
            for nm, (x0, x1, y0, y1, z0, z1) in items:
                if p.deployed:
                    # Stand it up at its edge (outer face flush with the deck's edge).
                    if edge == "y0":
                        bx = (x0, x1, y0, y1, zt + z0, zt + z1)
                    elif edge == "y1":
                        bx = (x0, x1, W - y1, W - y0, zt + z0, zt + z1)
                    elif edge == "x0":
                        bx = (y0, y1, x0, x1, zt + z0, zt + z1)
                    else:
                        bx = (L - y1, L - y0, x0, x1, zt + z0, zt + z1)
                else:
                    # Lying flat, posts pointing inward, one layer per side.
                    zl = zt + layer * p.rail[0]
                    if edge == "y0":
                        bx = (x0, x1, z0, z1, zl + y0, zl + y1)
                    elif edge == "y1":
                        bx = (x0, x1, W - z1, W - z0, zl + y0, zl + y1)
                    elif edge == "x0":
                        bx = (z0, z1, x0, x1, zl + y0, zl + y1)
                    else:
                        bx = (L - z1, L - z0, x0, x1, zl + y0, zl + y1)
                _boxes(m, [(nm, bx)], "roof deck guard", p.material)
    src = f"{GUARD_SRC}: R312.1.2 / R321.1.2"
    if p.guard < GUARD_HEIGHT - 1e-6:
        m.findings.append(Finding(WARN, f"{p.name}: guard {p.guard:.0f} mm high; at least 36 in (914 mm), "
                                  f"California 42 in (1067 mm).", "roof deck guard", src, STATUS))
    else:
        m.findings.append(Finding(INFO, f"{p.name}: guard {p.guard:.0f} mm high (36 in in the IRC; California asks "
                                  f"42 in, 1067 mm).", "roof deck guard", src, STATUS))
    if widest >= SPHERE - 1e-6:
        m.findings.append(Finding(WARN, f"{p.name}: {widest:.0f} mm between balusters; a 4 in (102 mm) sphere "
                                  f"must not pass.", "roof deck guard", f"{GUARD_SRC}: R312.1.3 / R321.1.3",
                                  STATUS))
    m.findings.append(Finding(INFO, f"{p.name}: decks are designed for 40 psf (1.9 kN/m2) live load, 60 psf in "
                              f"California; the roof under it is not checked for that here. The guard folds flat "
                              f"for travel ({p.deck_top + len(sides) * p.rail[0]:.0f} mm over the roof).",
                              "roof deck load", LOAD_SRC, STATUS))
    return m


PARAMS = {PORCH: PorchParams, ROOF_DECK: RoofDeckParams}


def build(p):
    if isinstance(p, PorchParams):
        return build_porch(p)
    if isinstance(p, RoofDeckParams):
        return build_roof_deck(p)
    raise TypeError(type(p))
