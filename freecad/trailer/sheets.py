"""Sheet layout: nest flat parts on sheets, and write the result as DXF.

Pure Python. Parts are nested by their bounding rectangles (shelf
packing, largest first, turned when that fits better), one layout per
material and thickness; copies of a thin curved part (hatch ribs) are
first nested inside each other by their true outlines. It is a cutting plan to count sheets and mark
them out, not an optimiser: real offcuts may hold more.

The DXF is plain R12 (LINE and TEXT only), which every CAD program and
most CNC software read: each sheet is drawn as a rectangle, each part as
its true outline (curved wall panels and hatch ribs included) with its
name, and sheets of one material in one row.
"""

import math
from dataclasses import dataclass, field

from . import geom2d as G


@dataclass
class Placed:
    name: str
    outline: list  # on the sheet, mm
    holes: list = field(default_factory=list)


@dataclass
class Sheet:
    material: str
    thickness: float
    width: float
    length: float
    parts: list = field(default_factory=list)


def _segments_cross(a, b, c, d):
    def orient(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    o1, o2, o3, o4 = orient(a, b, c), orient(a, b, d), orient(c, d, a), orient(c, d, b)
    return (o1 > 0) != (o2 > 0) and (o3 > 0) != (o4 > 0)


def overlaps(p, q):
    """True if two simple polygons overlap (edges cross or one holds the other)."""
    px0, pz0, px1, pz1 = G.bbox(p)
    qx0, qz0, qx1, qz1 = G.bbox(q)
    if px1 < qx0 or qx1 < px0 or pz1 < qz0 or qz1 < pz0:
        return False
    # Only edges inside the common box can cross.
    cx0, cz0, cx1, cz1 = max(px0, qx0), max(pz0, qz0), min(px1, qx1), min(pz1, qz1)

    def edges(poly):
        out = []
        for i in range(len(poly)):
            a, b = poly[i], poly[(i + 1) % len(poly)]
            if max(a[0], b[0]) >= cx0 and min(a[0], b[0]) <= cx1 and \
                    max(a[1], b[1]) >= cz0 and min(a[1], b[1]) <= cz1:
                out.append((a, b, min(a[0], b[0]), max(a[0], b[0]), min(a[1], b[1]), max(a[1], b[1])))
        return out

    eq = edges(q)
    for a, b, ax0, ax1, az0, az1 in edges(p):
        for c, d, bx0, bx1, bz0, bz1 in eq:
            if ax1 < bx0 or bx1 < ax0 or az1 < bz0 or bz1 < az0:
                continue
            if _segments_cross(a, b, c, d):
                return True
    return G.inside(p[0], q) or G.inside(q[0], p)


def _shift(poly, dx, dz):
    return [(x + dx, z + dz) for x, z in poly]


_STACK_CACHE = {}


def stack(poly, n, kerf=4.0):
    """n copies of a part placed next to each other in the direction that
    packs them tightest (curved ribs nest inside each other). Returns the
    offsets (dx, dz) of each copy."""
    key = (tuple((round(x, 3), round(z, 3)) for x, z in poly), n, kerf)
    if key not in _STACK_CACHE:
        _STACK_CACHE[key] = _stack(poly, n, kerf)
    return _STACK_CACHE[key]


def _stack(poly, n, kerf):
    # Search on an outline simplified to 0.5 mm; the kerf covers the rest.
    full = poly
    poly = G.simplify(poly, 0.5)
    best = None
    for k in range(16):
        ang = math.pi * 2 * k / 16
        d = (math.cos(ang), math.sin(ang))
        lo, hi = 0.0, 4000.0
        if overlaps(poly, _shift(poly, d[0] * hi, d[1] * hi)):
            continue
        for _ in range(15):
            mid = (lo + hi) / 2
            if overlaps(poly, _shift(poly, d[0] * mid, d[1] * mid)):
                lo = mid
            else:
                hi = mid
        step = hi + kerf + 0.5
        offs = [(d[0] * step * i, d[1] * step * i) for i in range(n)]
        pts = [q for o in offs for q in _shift(full, *o)]
        x0, z0, x1, z1 = G.bbox(pts)
        score = (x1 - x0) * (z1 - z0)
        if best is None or score < best[0]:
            best = (score, offs)
    return best[1]


def nest(flat_parts, sheet_w, sheet_l, kerf=4.0):
    """Shelf packing of FlatParts (teardrop.FlatPart) on sheet_w x sheet_l
    sheets (sheet_w across, sheet_l along). Returns (sheets, too_big)."""
    groups = {}
    for fp in flat_parts:
        n = max(1, fp.count)
        names = [fp.name] if n == 1 else [f"{fp.name} ({k + 1}/{n})" for k in range(n)]
        x0, z0, x1, z1 = G.bbox(fp.outline)
        fill = abs(G.area(fp.outline)) / max(1.0, (x1 - x0) * (z1 - z0))
        if n > 1 and fill < 0.5 and not fp.holes:
            # Thin curved parts: nest the copies inside each other as one item.
            # Copies per group: as many as still fit on one sheet.
            for k in range(n, 0, -1):
                offs = stack(fp.outline, k, kerf)
                bx0, bz0, bx1, bz1 = G.bbox([q for o in offs for q in _shift(fp.outline, *o)])
                a, b = sorted((bx1 - bx0, bz1 - bz0))
                if a <= min(sheet_w, sheet_l) + 1e-6 and b <= max(sheet_w, sheet_l) + 1e-6:
                    break
            for i in range(0, n, k):
                sub = [(nm, _shift(fp.outline, *o), []) for nm, o in zip(names[i:i + k], offs)]
                groups.setdefault((fp.material, fp.thickness), []).append(sub)
        else:
            for nm in names:
                groups.setdefault((fp.material, fp.thickness), []).append([(nm, fp.outline, fp.holes)])
    sheets, too_big = [], []
    for (mat, t), items in groups.items():
        prepared = []
        for sub in items:
            x0, z0, x1, z1 = G.bbox([q for _n, poly, _h in sub for q in poly])
            sub = [(nm, _shift(poly, -x0, -z0), [_shift(h, -x0, -z0) for h in holes])
                   for nm, poly, holes in sub]
            w, h = x1 - x0, z1 - z0
            # Stand parts with their long side along the sheet.
            if w > h:
                sub = [(nm, _turn_by(poly, h), [_turn_by(hh, h) for hh in holes]) for nm, poly, holes in sub]
                w, h = h, w
            if w > sheet_w + 1e-6 or h > sheet_l + 1e-6:
                too_big.append((", ".join(nm for nm, _p, _h in sub), mat, t, w, h))
                continue
            prepared.append((h, w, sub))
        prepared.sort(key=lambda r: (-r[0], -r[1]))
        open_sheets = []  # [sheet, shelves: [y, height, x_used]]
        for h, w, sub in prepared:
            placed = False
            for sh, shelves in open_sheets:
                for shelf in shelves:
                    y, hh, xu = shelf
                    if h <= hh + 1e-6 and xu + w <= sheet_w + 1e-6:
                        _place(sh, sub, xu, y)
                        shelf[2] = xu + w + kerf
                        placed = True
                        break
                if placed:
                    break
                top = shelves[-1][0] + shelves[-1][1] + kerf if shelves else 0.0
                if top + h <= sheet_l + 1e-6:
                    shelves.append([top, h, w + kerf])
                    _place(sh, sub, 0.0, top)
                    placed = True
                    break
            if not placed:
                sh = Sheet(mat, t, sheet_w, sheet_l)
                sheets.append(sh)
                open_sheets.append((sh, [[0.0, h, w + kerf]]))
                _place(sh, sub, 0.0, 0.0)
    return sheets, too_big


def _turn_by(poly, h):
    """Turn 90 degrees inside a bounding box of height h (x' = h - z, z' = x)."""
    return [(h - z, x) for x, z in poly]


def _place(sheet, sub, dx, dy):
    for name, poly, holes in sub:
        sheet.parts.append(Placed(name, _shift(poly, dx, dy), [_shift(h, dx, dy) for h in holes]))


def summary(sheets):
    """{(material, thickness): sheet count}."""
    out = {}
    for s in sheets:
        out[(s.material, s.thickness)] = out.get((s.material, s.thickness), 0) + 1
    return out


def _fmt(v):
    return f"{v:.4f}".rstrip("0").rstrip(".") if not float(v).is_integer() else str(int(v))


def dxf(sheets, gap=300.0):
    """R12 DXF text of the layout, mm. Each material and thickness in a row."""
    out = ["0", "SECTION", "2", "HEADER", "9", "$INSUNITS", "70", "4", "0", "ENDSEC",
           "0", "SECTION", "2", "ENTITIES"]

    def line(a, b, layer):
        out.extend(["0", "LINE", "8", layer, "10", _fmt(a[0]), "20", _fmt(a[1]), "30", "0",
                    "11", _fmt(b[0]), "21", _fmt(b[1]), "31", "0"])

    def poly(pts, layer):
        for i in range(len(pts)):
            line(pts[i], pts[(i + 1) % len(pts)], layer)

    def text(p, h, s, layer="TEXT"):
        s = s.replace("\n", " ")
        out.extend(["0", "TEXT", "8", layer, "10", _fmt(p[0]), "20", _fmt(p[1]), "30", "0",
                    "40", _fmt(h), "1", s])

    rows = {}
    for s in sheets:
        rows.setdefault((s.material, s.thickness), []).append(s)
    y = 0.0
    for (mat, t), row in rows.items():
        x = 0.0
        hmax = max(s.length for s in row)
        text((0, y + hmax + 80), 60, f"{mat}, {_fmt(t)} mm: {len(row)} sheet(s)")
        for k, s in enumerate(row):
            poly(G.rect(x, y, x + s.width, y + s.length), "SHEET")
            text((x, y - 70), 40, f"{mat} {_fmt(t)} mm, sheet {k + 1}")
            for p in s.parts:
                pts = [(px + x, pz + y) for px, pz in p.outline]
                poly(pts, "CUT")
                for h in p.holes:
                    poly([(px + x, pz + y) for px, pz in h], "CUT")
                cx, cz = G.centroid(pts)
                text((cx - 100, cz), 25, p.name)
            x += s.width + gap
        y += hmax + gap + 200
    out.extend(["0", "ENDSEC", "0", "EOF"])
    return "\n".join(out) + "\n"


def report_lines(sheets, too_big, sheet_name=""):
    lines = [f"Sheet layout{(' on ' + sheet_name) if sheet_name else ''} (shelf nesting; "
             "offcuts may hold more):"]
    for (mat, t), n in summary(sheets).items():
        used = sum(abs(G.area(p.outline)) - sum(abs(G.area(h)) for h in p.holes)
                   for s in sheets if (s.material, s.thickness) == (mat, t) for p in s.parts)
        total = sum(s.width * s.length for s in sheets if (s.material, s.thickness) == (mat, t))
        lines.append(f"  {mat} {t:g} mm: {n} sheet(s), {used / total * 100:.0f} % used")
    for name, mat, t, w, h in too_big:
        lines.append(f"  does not fit a sheet: {name} ({mat} {t:g} mm, {w:.0f} x {h:.0f} mm)")
    return lines
