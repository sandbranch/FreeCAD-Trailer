"""Plane geometry in the side view (x rearward, z up), pure Python.

Bodies are built from polygons in this plane extruded across the trailer
(along y). Areas, centroids, offsets and clipping here are exact for the
polygons, so the mass the core computes equals the volume of the solids
FreeCAD makes from the same polygons.

Polygons are lists of (x, z) tuples, not closed (the last point does not
repeat the first). The outlines used for bodies run clockwise in the
x-z view (front up, over the top, down the rear, back along the floor),
so the inside is on the right-hand side of every edge.
"""

import math


def area(poly):
    """Signed area (shoelace); negative for clockwise in (x, z)."""
    s = 0.0
    n = len(poly)
    for i in range(n):
        x0, z0 = poly[i]
        x1, z1 = poly[(i + 1) % n]
        s += x0 * z1 - x1 * z0
    return s / 2


def centroid(poly):
    """Area centroid (x, z) of a simple polygon."""
    a = area(poly)
    if abs(a) < 1e-12:
        xs = [p[0] for p in poly]
        zs = [p[1] for p in poly]
        return (sum(xs) / len(xs), sum(zs) / len(zs)) if poly else (0.0, 0.0)
    cx = cz = 0.0
    n = len(poly)
    for i in range(n):
        x0, z0 = poly[i]
        x1, z1 = poly[(i + 1) % n]
        c = x0 * z1 - x1 * z0
        cx += (x0 + x1) * c
        cz += (z0 + z1) * c
    return cx / (6 * a), cz / (6 * a)


def clean(poly, tol=1e-6):
    """Drop consecutive duplicate points (and a closing duplicate)."""
    out = []
    for p in poly:
        if not out or math.dist(p, out[-1]) > tol:
            out.append(p)
    while len(out) > 1 and math.dist(out[0], out[-1]) <= tol:
        out.pop()
    return out


def length(pts):
    return sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))


def bbox(poly):
    xs = [p[0] for p in poly]
    zs = [p[1] for p in poly]
    return min(xs), min(zs), max(xs), max(zs)


def catmull_rom(points, samples=16):
    """Centripetal Catmull-Rom spline through points, sampled.

    The curve passes through every point (like a batten bent through
    marks); the end tangents point along the first and last chord.
    """
    pts = [tuple(p) for p in points]
    if len(pts) < 3:
        return pts
    first = (2 * pts[0][0] - pts[1][0], 2 * pts[0][1] - pts[1][1])
    last = (2 * pts[-1][0] - pts[-2][0], 2 * pts[-1][1] - pts[-2][1])
    P = [first] + pts + [last]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]

        def tj(ti, a, b):
            return ti + max(math.dist(a, b), 1e-9) ** 0.5

        t0 = 0.0
        t1 = tj(t0, p0, p1)
        t2 = tj(t1, p1, p2)
        t3 = tj(t2, p2, p3)
        for k in range(samples):
            t = t1 + (t2 - t1) * k / samples

            def lerp(a, b, ta, tb):
                if tb - ta == 0:
                    return a
                return tuple(((tb - t) * a[j] + (t - ta) * b[j]) / (tb - ta) for j in range(2))

            a1 = lerp(p0, p1, t0, t1)
            a2 = lerp(p1, p2, t1, t2)
            a3 = lerp(p2, p3, t2, t3)
            b1 = lerp(a1, a2, t0, t2)
            b2 = lerp(a2, a3, t1, t3)
            out.append(lerp(b1, b2, t1, t2))
    out.append(pts[-1])
    return out


def _line_intersect(p, d, q, e):
    """Intersection of lines p + s d and q + t e, or None if parallel."""
    den = d[0] * e[1] - d[1] * e[0]
    if abs(den) < 1e-12:
        return None
    s = ((q[0] - p[0]) * e[1] - (q[1] - p[1]) * e[0]) / den
    return (p[0] + s * d[0], p[1] + s * d[1])


def _right_normal(a, b):
    dx, dz = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dz) or 1.0
    return dz / L, -dx / L


def offset(pts, dist, closed=False):
    """Offset a polyline to its right-hand side with mitred corners.

    dist is one number or one per edge (an open polyline of n points has
    n - 1 edges, a closed one n). For the clockwise body outlines the
    right-hand side is the inside.
    """
    pts = clean(pts)
    n = len(pts)
    ne = n if closed else n - 1
    ds = list(dist) if isinstance(dist, (list, tuple)) else [dist] * ne
    lines = []
    for i in range(ne):
        a, b = pts[i], pts[(i + 1) % n]
        nx, nz = _right_normal(a, b)
        d = ds[i]
        lines.append(((a[0] + nx * d, a[1] + nz * d), (b[0] - a[0], b[1] - a[1])))
    def corner(i):
        """Mitre point of edges i - 1 and i; a bevel (two points) where the
        mitre would reach far out at a sharp corner."""
        p, d = lines[i - 1]
        q, e = lines[i]
        x = _line_intersect(p, d, q, e)
        lim = 4 * max(abs(ds[i - 1]), abs(ds[i]), 1e-9)
        end_prev = (p[0] + d[0], p[1] + d[1])
        if x is None:
            return [q]
        if math.dist(x, end_prev) > lim and math.dist(x, q) > lim:
            return [end_prev, q]
        return [x]

    out = []
    if closed:
        for i in range(ne):
            out += corner(i)
    else:
        out.append(lines[0][0])
        for i in range(1, ne):
            out += corner(i)
        q, e = lines[-1]
        out.append((q[0] + e[0], q[1] + e[1]))
    return remove_loops(clean(out), closed)


def _seg_hit(a, b, c, d):
    """Intersection point of segments ab and cd (proper crossing), or None."""
    r = (b[0] - a[0], b[1] - a[1])
    s = (d[0] - c[0], d[1] - c[1])
    den = r[0] * s[1] - r[1] * s[0]
    if abs(den) < 1e-12:
        return None
    t = ((c[0] - a[0]) * s[1] - (c[1] - a[1]) * s[0]) / den
    u = ((c[0] - a[0]) * r[1] - (c[1] - a[1]) * r[0]) / den
    if 1e-9 < t < 1 - 1e-9 and 1e-9 < u < 1 - 1e-9:
        return (a[0] + t * r[0], a[1] + t * r[1])
    return None


def remove_loops(pts, closed=False):
    """Cut the small loops an offset makes where it crosses itself (the
    swallowtail at a concave corner or a bend tighter than the offset)."""
    pts = list(pts)
    for _guard in range(len(pts)):
        n = len(pts)
        ne = n if closed else n - 1
        boxes = []
        for i in range(ne):
            a, b = pts[i], pts[(i + 1) % n]
            boxes.append((min(a[0], b[0]), max(a[0], b[0]), min(a[1], b[1]), max(a[1], b[1])))
        hit = None
        for i in range(ne):
            bi = boxes[i]
            for j in range(i + 2, ne):
                if closed and i == 0 and j == ne - 1:
                    continue
                bj = boxes[j]
                if bi[1] < bj[0] or bj[1] < bi[0] or bi[3] < bj[2] or bj[3] < bi[2]:
                    continue
                x = _seg_hit(pts[i], pts[(i + 1) % n], pts[j], pts[(j + 1) % n])
                if x is not None:
                    hit = (i, j, x)
                    break
            if hit:
                break
        if not hit:
            return pts
        i, j, x = hit
        inside_loop = j - i  # points i+1 .. j
        if closed and inside_loop > n - inside_loop:
            # The short way round is the wrap: keep i+1 .. j.
            pts = [x] + pts[i + 1: j + 1]
        else:
            pts = pts[: i + 1] + [x] + pts[j + 1:]
    return pts


def clip_halfplane(poly, a, b, c):
    """Part of poly where a x + b z + c >= 0 (Sutherland-Hodgman)."""
    out = []
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]
        fp = a * p[0] + b * p[1] + c
        fq = a * q[0] + b * q[1] + c
        if fp >= 0:
            out.append(p)
        if (fp >= 0) != (fq >= 0):
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return clean(out)


def despike(poly, tol=1e-6):
    """Drop points that turn straight back along their line (the zero-width
    spikes Sutherland-Hodgman leaves when it clips a non-convex polygon)."""
    pts = clean(poly)
    changed = True
    while changed and len(pts) > 3:
        changed = False
        n = len(pts)
        for i in range(n):
            a, b, c = pts[i - 1], pts[i], pts[(i + 1) % n]
            ux, uz = b[0] - a[0], b[1] - a[1]
            vx, vz = c[0] - b[0], c[1] - b[1]
            lu, lv = math.hypot(ux, uz), math.hypot(vx, vz)
            if lu < tol or lv < tol:
                del pts[i]
                changed = True
                break
            if abs(ux * vz - uz * vx) <= tol * lu * lv and ux * vx + uz * vz < 0:
                del pts[i]
                pts = clean(pts)
                changed = True
                break
    return pts


def clip_rect(poly, x0=-1e12, x1=1e12, z0=-1e12, z1=1e12):
    """Part of poly inside an axis-aligned rectangle."""
    clipped = False
    for a, b, c in ((1, 0, -x0), (-1, 0, x1), (0, 1, -z0), (0, -1, z1)):
        if not poly:
            break
        if abs(c) < 1e11:
            poly = clip_halfplane(poly, a, b, c)
            clipped = True
    return despike(poly) if clipped and len(poly) > 3 else poly


def rect(x0, z0, x1, z1):
    """Clockwise rectangle in (x, z)."""
    return [(x0, z0), (x0, z1), (x1, z1), (x1, z0)]


def band(curve, depth):
    """Polygon between an open polyline and its offset by depth (right side)."""
    inner = offset(curve, depth)
    return clean(list(curve) + list(reversed(inner)))


def rotate(poly, centre, angle):
    """Rotate points counter-clockwise in (x, z) by angle (radians):
    a point behind and below the centre moves up."""
    c, s = math.cos(angle), math.sin(angle)
    cx, cz = centre
    return [(cx + (x - cx) * c - (z - cz) * s, cz + (x - cx) * s + (z - cz) * c) for x, z in poly]


def point_at_length(pts, s):
    """(point, unit tangent) at arc length s along a polyline."""
    acc = 0.0
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]
        L = math.dist(a, b)
        if L == 0:
            continue
        if acc + L >= s or i == len(pts) - 2:
            t = min(max((s - acc) / L, 0.0), 1.0)
            return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])), ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
        acc += L
    return pts[-1], (1.0, 0.0)


def length_to_line(pts, p, d):
    """Arc length along pts to its first crossing of the line through p
    perpendicular to d (where (q - p) . d changes sign), or None."""
    acc = 0.0
    prev = None
    for i in range(len(pts)):
        q = pts[i]
        f = (q[0] - p[0]) * d[0] + (q[1] - p[1]) * d[1]
        if i > 0:
            L = math.dist(pts[i - 1], q)
            if (prev < 0) != (f < 0):
                return acc + L * prev / (prev - f)
            acc += L
        prev = f
    return None


def distance_to_polyline(p, pts):
    best = float("inf")
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]
        dx, dz = b[0] - a[0], b[1] - a[1]
        L2 = dx * dx + dz * dz
        t = 0.0 if L2 == 0 else max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dz) / L2))
        best = min(best, math.dist(p, (a[0] + t * dx, a[1] + t * dz)))
    return best


def inside(p, poly):
    """Point in polygon (even-odd)."""
    x, z = p
    res = False
    n = len(poly)
    for i in range(n):
        x0, z0 = poly[i]
        x1, z1 = poly[(i + 1) % n]
        if (z0 > z) != (z1 > z):
            xi = x0 + (z - z0) * (x1 - x0) / (z1 - z0)
            if xi > x:
                res = not res
    return res


def x_span_at(poly, z):
    """(xmin, xmax) where the horizontal line at z crosses poly, or None."""
    xs = []
    n = len(poly)
    for i in range(n):
        x0, z0 = poly[i]
        x1, z1 = poly[(i + 1) % n]
        if (z0 > z) != (z1 > z):
            xs.append(x0 + (z - z0) * (x1 - x0) / (z1 - z0))
    return (min(xs), max(xs)) if xs else None


def z_top_at(pts, x):
    """Highest z where the polyline crosses the vertical at x, or None."""
    best = None
    for i in range(len(pts) - 1):
        (x0, z0), (x1, z1) = pts[i], pts[i + 1]
        if (x0 <= x <= x1) or (x1 <= x <= x0):
            z = z0 if x1 == x0 else z0 + (x - x0) * (z1 - z0) / (x1 - x0)
            best = z if best is None else max(best, z)
    return best


def is_convex(poly):
    sign = 0
    n = len(poly)
    for i in range(n):
        a, b, c = poly[i], poly[(i + 1) % n], poly[(i + 2) % n]
        cr = (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])
        if abs(cr) < 1e-9:
            continue
        if sign == 0:
            sign = 1 if cr > 0 else -1
        elif (cr > 0) != (sign > 0):
            return False
    return True


def clip_convex(poly, convex):
    """Part of poly inside a convex polygon (either orientation)."""
    ccw = area(convex) > 0
    n = len(convex)
    for i in range(n):
        if not poly:
            break
        (ax, az), (bx, bz) = convex[i], convex[(i + 1) % n]
        dx, dz = bx - ax, bz - az
        a, b = (-dz, dx) if ccw else (dz, -dx)
        poly = clip_halfplane(poly, a, b, -(a * ax + b * az))
    return poly


def simplify(poly, tol):
    """Douglas-Peucker on a closed polygon: drop points within tol of the
    line through their neighbours."""
    if len(poly) < 4:
        return list(poly)

    def dp(pts):
        a, b = pts[0], pts[-1]
        dx, dz = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dz)
        best, idx = -1.0, 0
        for i in range(1, len(pts) - 1):
            p = pts[i]
            d = (abs(dz * (p[0] - a[0]) - dx * (p[1] - a[1])) / L) if L > 0 else math.dist(p, a)
            if d > best:
                best, idx = d, i
        if best <= tol:
            return [a, b]
        left = dp(pts[: idx + 1])
        return left[:-1] + dp(pts[idx:])

    # Split at the point farthest from the first, simplify both halves.
    far = max(range(len(poly)), key=lambda i: math.dist(poly[0], poly[i]))
    ring = list(poly) + [poly[0]]
    out = dp(ring[: far + 1])[:-1] + dp(ring[far:])[:-1]
    return out
