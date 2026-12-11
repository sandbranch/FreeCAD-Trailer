"""Interference check: solids of the trailer's parts that overlap (FreeCAD).

Every linked part's solids are tested pairwise (within a part and between
parts, the chassis included) with OCC's boolean common; touching faces do
not count. Pieces that are only drawn (gas struts) are left out.
"""

import FreeCAD as App  # noqa: F401  (FreeCAD must be loaded for Part)

from . import features as F


def solids_of(obj):
    """(name, solid) of an object's real solids, and whether to test them
    against each other."""
    shape = getattr(obj, "Shape", None)
    if shape is None or shape.isNull():
        return [], False
    sols = list(shape.Solids)
    prox = getattr(obj, "Proxy", None)
    model = None
    if prox is not None and hasattr(prox, "model"):
        try:
            model = prox.model(obj)
        except Exception:
            model = None
    pieces = getattr(model, "pieces", None)
    if pieces is not None and len(pieces) == len(sols):
        return [(f"{obj.Label}/{pc.name}", s) for pc, s in zip(pieces, sols)
                if pc.material or getattr(pc, "mass_kg", None) is not None], True
    return [(f"{obj.Label}/{k + 1}" if len(sols) > 1 else obj.Label, s) for k, s in enumerate(sols)], False


def interference(objs, tol=1.0):
    """[(name a, name b, volume mm3)] of overlapping solid pairs."""
    items = []
    for k, o in enumerate(objs):
        if F.is_type(o, F.TYPE_POINT):
            continue
        sols, self_test = solids_of(o)
        items += [(name, s, k, self_test) for name, s in sols]
    out = []
    for i in range(len(items)):
        na, a, oa, ta = items[i]
        ba = a.BoundBox
        for j in range(i + 1, len(items)):
            nb, b, ob, _tb = items[j]
            if oa == ob and not ta:
                continue
            if not ba.intersect(b.BoundBox):
                continue
            v = a.common(b).Volume
            if v > tol:
                out.append((na, nb, v))
    return out


def check_lines(check_obj):
    objs = [check_obj.Chassis] + list(check_obj.Parts)
    hits = interference([o for o in objs if o is not None])
    if not hits:
        return ["No solids overlap."]
    lines = [f"{len(hits)} overlapping pair(s):"]
    for a, b, v in sorted(hits, key=lambda h: -h[2]):
        lines.append(f"  {a}  x  {b}: {v / 1000:.1f} cm3")
    return lines
