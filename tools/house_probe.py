"""Build the default tiny house in pure Python and print masses, the
stack-up, findings and any overlapping pieces (a quick check while
developing; the FreeCAD test does the exact solid check)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from freecad.trailer import chassis as C, geom2d as G, tinyhouse as TH  # noqa: E402
from freecad.trailer.pieces import to3d  # noqa: E402


def house_chassis(**kw):
    cp = C.ChassisParams()
    names = {"BoxLength": "box_length", "BoxWidth": "box_width", "DrawbarLength": "drawbar_length",
             "SectionHeight": "section_height", "SectionWidth": "section_width", "SectionWall": "section_wall",
             "FrameTop": "frame_top", "AxleCount": "axle_count", "AxleSpacing": "axle_spacing",
             "AxleRating": "axle_rating", "RunningGearMass": "running_gear_mass",
             "WheelDiameter": "wheel_diameter", "WheelWidth": "wheel_width", "WheelClearance": "wheel_clearance",
             "CouplingHeight": "coupling_height", "FittingsMass": "fittings_mass",
             "CouplingRating": "coupling_rating", "GrossRating": "gross_rating", "Brakes": "brakes"}
    for k, v in TH.CHASSIS_PRESET.items():
        setattr(cp, names[k], v)
    for k, v in kw.items():
        setattr(cp, k, v)
    return C.build(cp)


def world_boxes(lay):
    out = []
    for role, pp in lay.parts.items():
        for pc in pp.model.pieces:
            pts = []
            for u, v in pc.poly:
                for w in (pc.y0, pc.y1):
                    pts.append(pp.pose.apply(to3d(pc.plane, u, v, w)))
            out.append((role, pc, pp.pose, pts))
    return out


def overlaps(lay, samples=6):
    """Sample points inside each piece; report pieces of other parts or
    the same part that contain them (strictly inside)."""
    items = world_boxes(lay)
    import math

    def inv(pose, q):
        x, y, z = q[0] - pose.x, q[1] - pose.y, q[2] - pose.z
        c, s = math.cos(math.radians(-pose.yaw)), math.sin(math.radians(-pose.yaw))
        return (c * x - s * y, s * x + c * y, z)

    def local2(pc, q):
        x, y, z = q
        if pc.plane == "xz":
            return (x, z), y
        if pc.plane == "yz":
            return (y, z), x
        return (x, y), z

    def strictly_in(pc, pose, q, eps=0.3):
        (u, v), w = local2(pc, inv(pose, q))
        if not (pc.y0 + eps < w < pc.y1 - eps):
            return False
        if not G.inside((u, v), pc.poly) or any(G.inside((u, v), h) for h in pc.holes):
            return False
        return G.distance_to_polyline((u, v), pc.poly + [pc.poly[0]]) > eps

    bad = set()
    for role, pc, pose, pts in items:
        # sample points: centroid of the polygon at a few depths, and points
        # near each vertex pulled toward the centroid
        cu, cv = G.centroid(pc.poly)
        cand = []
        for u, v in pc.poly + [(cu, cv)]:
            for f in (0.02, 0.5):
                uu, vv = u + (cu - u) * f, v + (cv - v) * f
                if G.inside((uu, vv), pc.poly) and not any(G.inside((uu, vv), h) for h in pc.holes):
                    for g in (0.1, 0.5, 0.9):
                        w = pc.y0 + (pc.y1 - pc.y0) * g
                        cand.append(pose.apply(to3d(pc.plane, uu, vv, w)))
        for q in cand:
            for role2, pc2, pose2, _p in items:
                if pc2 is pc:
                    continue
                if strictly_in(pc2, pose2, q):
                    key = tuple(sorted([f"{role}/{pc.name}", f"{role2}/{pc2.name}"]))
                    bad.add(key)
    return sorted(bad)


if __name__ == "__main__":
    roof = sys.argv[1] if len(sys.argv) > 1 else "Gable"
    cm = house_chassis()
    lay = TH.build(TH.TinyHouseParams(roof=roof), cm)
    tot = 0.0
    for role, pp in lay.parts.items():
        m = pp.model.mass
        tot += m
        print(f"{role:18s} {m:8.1f} kg  {len(pp.model.pieces):3d} pieces")
    print(f"house {tot:.0f} kg, chassis frame {cm.frame_mass:.0f} kg")
    for label, v in lay.stack:
        print(f"  {label}: {v:.0f}")
    for pp in lay.parts.values():
        for f in pp.model.findings:
            print("  ", f.level, f.text)
    for f in lay.findings:
        print("  ", f.level, f.text)
    bad = overlaps(lay)
    print("overlaps", len(bad))
    for b in bad[:40]:
        print("   ", b)
