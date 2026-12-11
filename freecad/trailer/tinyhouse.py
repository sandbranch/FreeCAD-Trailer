"""A stud-framed tiny house on a trailer (construction type A10): the
layout that puts the parts together, pure Python.

The house is made of separate parts (houseparts.py, studwall.py): the
subfloor, a wheel well box each side, four stud walls, the roof and a
loft. Each part builds on its own; layout() works out where each goes and
how they meet, so that nothing overlaps:

- the subfloor sits on the trailer deck, notched round the wheel wells;
  the walls stand on its edge and their sheathing runs down over it
  (Louche p. 63);
- the side walls run the full length, the end walls stand between them,
  and the end walls' sheathing and cladding wrap the side walls' ends;
- rafters sit on the side walls' top plates over the studs (Louche
  p. 12); the end walls' tops follow the rafters' underside; the side
  walls' facing layers stop under the eaves;
- the loft spans between the wall linings at the rear.

House coordinates: x from the front face of the wall framing, y across
(centre line 0), z up from the top of the trailer deck. `origin` gives the
house's place on the trailer (x of its front, z of the deck top).
"""

import math
from dataclasses import dataclass

from . import framing as Fr
from . import houseparts as H
from . import studwall as W
from .pieces import Pose
from .rules import FAIL, INFO, WARN, Finding

IN = 25.4
FT = 12 * IN
MORRISON = H.MORRISON
LOUCHE = H.LOUCHE

#: A deck-between-the-wheels trailer for a 20 ft house (Morrison pp. 138-139
#: "car hauler"; Louche p. 42 axles of 5000 to 5200 lb each), as chassis
#: property values. Section, deck height, tyre and spring figures are
#: estimates until a trailer maker's drawing replaces them.
CHASSIS_PRESET = {
    "BoxLength": 20 * FT, "BoxWidth": 82 * IN, "DrawbarLength": 5 * FT,
    "SectionHeight": 127.0, "SectionWidth": 51.0, "SectionWall": 4.0, "FrameTop": 560.0,
    "AxleCount": 2, "AxleSpacing": 889.0, "AxleRating": 2360.0, "RunningGearMass": 120.0,
    "WheelDiameter": 719.0, "WheelWidth": 225.0, "WheelClearance": 25.0, "CouplingHeight": 480.0,
    "FittingsMass": 40.0, "CouplingRating": 600.0, "GrossRating": 4720.0, "Brakes": "Electric",
}

ROLES = ["Floor", "Wheel well left", "Wheel well right", "Wall left", "Wall right", "Wall front",
         "Wall rear", "Roof", "Loft"]
WALLS = ["Wall left", "Wall right", "Wall front", "Wall rear"]


@dataclass
class TinyHouseParams:
    length: float = 0.0  # over the wall framing; 0 = the chassis box length
    width: float = 8 * FT  # over the wall framing (2438 mm; with the facing about 8'2")
    x_front: float = -1.0  # house front from the coupling; < 0 = the box front
    roof: str = H.GABLE
    eave: float = 2400.0  # wall height above the subfloor, low side (estimate)
    rise: float = 700.0  # gable: eave to ridge; shed: low to high side (estimate)
    overhang: float = 50.0  # eaves, past the wall framing (estimate)
    rake: float = 100.0  # gable ends (estimate)
    stud: float = 1.5 * IN
    stud_depth: float = 3.5 * IN
    stud_spacing: float = 24 * IN
    rafter_depth: float = 3.5 * IN
    header: float = 5.5 * IN
    wall_sheathing: float = 15 / 32 * IN
    cladding: float = 16.0
    lining: float = 3 / 8 * IN
    cladding_material: str = "cedar"
    lining_material: str = "pine"
    insulation: str = "xps"
    joist_depth: float = 3.5 * IN
    joist_spacing: float = 16 * IN
    floor_sheathing: float = 23 / 32 * IN
    finish: float = 3 / 4 * IN
    roofing: float = 0.45
    loft_length: float = 10 * FT  # 0 = no loft
    loft_at_front: bool = False
    loft_guard: float = -1.0  # guard rail height; < 0 = the least the appendix asks; 0 = none
    loft_access: float = 24 * IN  # gap in the guard for the stairs or ladder
    loft_access_side: str = "auto"  # gap at the "left" (-y) or "right" (+y) wall or in the "middle"; auto: a shed roof's high side
    room_under: float = 76 * IN
    well_clearance: float = 75.0  # tyre to well box, all round (estimate: spring travel)
    timber: str = "spruce"
    openings: dict = None  # role -> [framing.Opening]; None = default_openings()


def default_openings(L, Wd, eave, front_loft=0.0, wells=()):
    """A door in the right wall (the kerb side where traffic keeps right),
    windows in every wall. Positions in each wall's own u (see layout).
    The door is in the front quarter, ahead of the wheel wells, or just
    behind a loft over the front (a door is taller than the room under a
    loft)."""
    door_x = max(L * 0.28 - 36 * IN, front_loft + 150.0)
    for a, b in wells:  # (x0, x1) of the wheel wells: go behind them
        if door_x < b + 150.0 and door_x + 36 * IN > a - 150.0:
            door_x = b + 150.0
    # The right wall's window: near the rear, or near the front when the
    # door is there (u runs from the rear on the right wall).
    door_u = L - door_x - 36 * IN
    win_u = L * 0.15
    if win_u < door_u + 36 * IN + 300 and win_u + 30 * IN > door_u - 300:
        win_u = L - 300 - 30 * IN - 150
        if win_u < door_u + 36 * IN + 300 and win_u + 30 * IN > door_u - 300:
            win_u = max(300.0, door_u - 300 - 30 * IN)
    return {
        "Wall right": [Fr.Opening(door_u, 0.0, 36 * IN, 80 * IN, "door", 5.5 * IN, "Door"),
                       Fr.Opening(win_u, 900.0, 30 * IN, 42 * IN, "window", 5.5 * IN, "Window R1")],
        "Wall left": [Fr.Opening(L * 0.25, 900.0, 30 * IN, 42 * IN, "window", 5.5 * IN, "Window L1"),
                      Fr.Opening(L * 0.6, 900.0, 30 * IN, 42 * IN, "window", 5.5 * IN, "Window L2")],
        "Wall front": [Fr.Opening(Wd / 2 - 12 * IN, 1000.0, 24 * IN, 36 * IN, "window", 5.5 * IN,
                                  "Window F1")],
    }


@dataclass
class PlacedPart:
    role: str
    params: object
    pose: Pose
    model: object = None


@dataclass
class HouseLayout:
    params: TinyHouseParams
    length: float
    origin: tuple  # (x of the house front, deck top z)
    floor_top: float  # z of the subfloor top (walls stand here), house coordinates
    finish_top: float
    parts: dict  # role -> PlacedPart
    findings: list
    stack: list  # (label, mm) rows of the height stack-up


def wells_from_chassis(cm, x_front, width, floor_total, clearance, ply=3 / 4 * IN):
    """(x0, x1, y_inner, height) of the wheel wells in house coordinates,
    or None when the wheels are clear of the house (outside it, or under
    the deck)."""
    p = cm.params
    if not cm.wheels:
        return None
    r = p.wheel_diameter / 2
    tyre_in = cm.track / 2 - p.wheel_width / 2
    if tyre_in - clearance >= width / 2:
        return None
    top = p.wheel_diameter + clearance - p.frame_top  # above the deck
    if top <= 0:
        return None
    x0 = min(cm.axle_xs) - r - clearance - ply - x_front
    x1 = max(cm.axle_xs) + r + clearance + ply - x_front
    y_inner = tyre_in - clearance - ply
    return x0, x1, y_inner, top + ply


def access_side(hp):
    """Side of the loft guard's gap: as asked, or a shed roof's high side."""
    if hp.loft_access_side in ("left", "right", "middle"):
        return hp.loft_access_side
    return "right" if hp.roof == H.SHED else "left"


def layout(hp, cm):
    """Place every part of the house on chassis model cm."""
    cp = cm.params
    L = hp.length or cp.box_length
    xf = hp.x_front if hp.x_front >= 0 else cp.drawbar_length
    Wd, hw = hp.width, hp.width / 2
    d, s, ts, tc, tl = hp.stud_depth, hp.stud, hp.wall_sheathing, hp.cladding, hp.lining
    findings, stack = [], []
    front_loft = d + tl + hp.loft_length if hp.loft_length > 0 and hp.loft_at_front else 0.0
    ft0 = hp.joist_depth + hp.floor_sheathing + 0.5
    w0 = wells_from_chassis(cm, xf, Wd, ft0, hp.well_clearance)
    openings = hp.openings if hp.openings is not None else \
        default_openings(L, Wd - 2 * d, hp.eave, front_loft, [(w0[0], w0[1])] if w0 else ())

    floor = H.SubfloorParams(length=L, width=Wd, joist=s, depth=hp.joist_depth, spacing=hp.joist_spacing,
                             insulation=hp.insulation, sheathing=hp.floor_sheathing, timber=hp.timber,
                             finish=hp.finish, name="Floor")
    ft = floor.total
    ply = 3 / 4 * IN
    wells = wells_from_chassis(cm, xf, Wd, ft, hp.well_clearance, ply)
    # Chassis crossmembers under the floor (house x), so no joist sits on one.
    floor.avoid = [(mb.p0[0] - mb.width / 2 - xf, mb.p0[0] + mb.width / 2 - xf)
                   for mb in cm.members if mb.name.startswith("Crossmember")]
    inside = (d + tl, L - d - tl, hw - d - tl)
    floor.inside = inside
    parts = {}
    notch_v = 0.0
    if wells:
        wx0, wx1, wyi, wh = wells
        floor.wells = [(wx0, wx1, wyi)]
        floor.inside_wells = [(wx0, wx1, wyi)]
        notch_v = wh - ft
        for side, role in ((-1, "Wheel well left"), (1, "Wheel well right")):
            parts[role] = PlacedPart(role, H.WheelWellParams(wx0, wx1, hw, wyi, wh, ply, side=side, name=role),
                                     Pose())
        if wyi + ply > hw - d - tl - 1 and notch_v > 0:
            pass
        if wx0 < d or wx1 > L - d:
            findings.append(Finding(WARN, "The wheel wells reach into an end wall: move the axles or "
                                    "lengthen the house.", "wheel wells"))
    parts["Floor"] = PlacedPart("Floor", floor, Pose())
    finish_top = ft + (hp.finish if hp.finish > 0 else 0.0)

    roof = H.RoofParams(kind=hp.roof, length=L, width=Wd, floor_top=ft, eave=hp.eave, rise=hp.rise,
                        rafter=s, depth=hp.rafter_depth, spacing=hp.stud_spacing, overhang=hp.overhang,
                        rake=hp.rake, min_barge=ts + tc, roofing=hp.roofing, insulation=hp.insulation,
                        ceiling=tl, ceiling_material=hp.lining_material, inside=inside, timber=hp.timber)
    t = roof.slope
    parts["Roof"] = PlacedPart("Roof", roof, Pose())
    if hp.overhang < ts + tc + 1:
        findings.append(Finding(WARN, "The eaves overhang is less than the wall's sheathing and cladding: the "
                                "rafter ends stop inside the facing.", "eaves"))

    common = dict(stud=s, depth=d, spacing=hp.stud_spacing, header=hp.header, sheathing=ts,
                  sheathing_drop=ft, cladding=tc, lining=tl, insulation=hp.insulation, timber=hp.timber,
                  cladding_material=hp.cladding_material, lining_material=hp.lining_material)
    Le = Wd - 2 * d
    hi = roof.high_wall(d) if hp.roof == H.SHED else hp.eave
    if wells:
        wx0, wx1 = wells[0], wells[1]
        notch_l = [(wx0, wx1, notch_v)] if notch_v > 0 else []
        notch_r = [(L - wx1, L - wx0, notch_v)] if notch_v > 0 else []
    else:
        notch_l = notch_r = []
    first_r = L - math.floor((L - 1e-6) / hp.stud_spacing) * hp.stud_spacing

    def end_top(u_of_y):
        """End wall top line along the wall (u) from the roof profile."""
        pts = [(u_of_y(y), z - ft) for y, z in roof.points(-(hw - d), hw - d)]
        return sorted(pts)

    walls = {
        "Wall left": (W.StudWallParams(length=L, top_points=[(0.0, hp.eave), (L, hp.eave)], notches=notch_l,
                                       lining_inset=d, slope_out=t, name="Wall left", **common),
                      Pose(xf, -hw, cp.frame_top + ft, 0.0)),
        "Wall right": (W.StudWallParams(length=L, top_points=[(0.0, hi), (L, hi)], notches=notch_r,
                                        lining_inset=d, first=first_r,
                                        slope_out=t if hp.roof != H.SHED else 0.0,
                                        slope_in=t if hp.roof == H.SHED else 0.0, name="Wall right", **common),
                       Pose(xf + L, hw, cp.frame_top + ft, 180.0)),
        "Wall front": (W.StudWallParams(length=Le, top_points=end_top(lambda y: hw - d - y),
                                        sheathing_ext=d + ts, cladding_ext=d + ts + tc, lining_inset=tl,
                                        name="Wall front", **common),
                       Pose(xf, hw - d, cp.frame_top + ft, -90.0)),
        "Wall rear": (W.StudWallParams(length=Le, top_points=end_top(lambda y: y + hw - d),
                                       sheathing_ext=d + ts, cladding_ext=d + ts + tc, lining_inset=tl,
                                       name="Wall rear", **common),
                      Pose(xf + L, -(hw - d), cp.frame_top + ft, 90.0)),
    }
    for role, (wp, pose) in walls.items():
        wp.openings = list(openings.get(role, []))
        parts[role] = PlacedPart(role, wp, pose)

    loft = None
    if hp.loft_length > 0:
        x1 = L - d - tl
        x0 = max(d + tl, x1 - hp.loft_length)
        if hp.loft_at_front:
            x0, x1 = d + tl, min(L - d - tl, d + tl + hp.loft_length)
        half = hw - d - tl
        side = access_side(hp)
        gap = {"left": (-half, -half + hp.loft_access), "right": (half - hp.loft_access, half),
               "middle": (-hp.loft_access / 2, hp.loft_access / 2)}[side]
        loft = H.LoftParams(x0=x0, x1=x1, half=half, floor_top=finish_top, room_under=hp.room_under,
                            timber=hp.timber, open_end="x1" if hp.loft_at_front else "x0",
                            gap=gap if hp.loft_access > 0 else None,
                            ceiling=H._offset_profile(roof.profile(), -tl), name="Loft")
        parts["Loft"] = PlacedPart("Loft", loft, Pose())

    # Every part in trailer coordinates: house parts at the house origin.
    for role, pp in parts.items():
        if role not in walls:
            pp.pose = Pose(xf, 0.0, cp.frame_top, 0.0)

    # Height stack-up (Morrison p. 109 gives the pieces; the envelope
    # check sees the real highest point from the solids).
    sym = hp.roof in H.SYMMETRIC
    peak_y = 0.0 if sym else hw
    peak = roof.top(peak_y + (roof.overhang if hp.roof == H.SHED else 0.0))
    stack += [("Trailer deck above the road", cp.frame_top),
              ("Subfloor (flashing, joists, sheathing)", ft),
              ("Finish floor", finish_top - ft)]
    if loft:
        stack += [("Room under the loft", loft.room_under), ("Loft joists and deck", loft.depth + loft.deck)]
        ceil_peak = roof.at(peak_y, -tl)
        stack.append(("Loft deck to the ceiling at its highest", ceil_peak - loft.top))
        stack.append(("Ceiling to the roof top", peak - ceil_peak))
        ceil_side = roof.at(-loft.half, -tl)
        if loft.top > ceil_side - 1e-6:
            findings.append(Finding(FAIL, f"The loft deck ({loft.top + cp.frame_top:.0f} mm above the road) is "
                                    f"above the ceiling at the walls: lower the room under the loft or raise "
                                    f"the walls.", "loft"))
        head = ceil_peak - loft.top
        # Loft guard: at least 36 in or half the clear height, whichever is
        # less (IRC tiny house appendix AQ104.2.5, BB104.2.5, R327.4).
        need = min(36 * IN, head / 2)
        if hp.loft_guard < 0:
            loft.guard = math.ceil(need / 5) * 5
        else:
            loft.guard = hp.loft_guard
        if loft.guard < need - 1e-6:
            from . import interior as I
            findings.append(Finding(WARN, f"Loft guard {loft.guard:.0f} mm high; the open side needs at least "
                                    f"{need:.0f} mm (36 in or half the clear height of {head:.0f} mm, whichever "
                                    f"is less).", "loft guard", f"{I.APPX}: AQ104.2.5 / BB104.2.5 / R327.4",
                                    I.APPX_STATUS))
        findings.append(Finding(INFO, f"Loft headroom {head:.0f} mm at its highest, "
                                f"{max(0.0, ceil_side - loft.top):.0f} mm at the "
                                f"{'walls' if sym else 'low wall'}.", "loft headroom"))
        # Loft egress window: sill at most 44 in above the loft floor (Morrison p. 110).
        for role in ("Wall rear",) if not hp.loft_at_front else ("Wall front",):
            for o in walls[role][0].openings:
                if o.kind == "window" and o.v1 + ft > loft.top:
                    sill = o.v + ft - loft.top
                    if sill > 44 * IN:
                        findings.append(Finding(WARN, f"{o.name}: sill {sill:.0f} mm above the loft floor; an "
                                                f"escape window needs at most 44 in (1118 mm).", "loft egress",
                                                f"{MORRISON}, p. 110", "book"))
    else:
        stack.append(("Floor to the ceiling at its highest", roof.at(peak_y, -tl) - finish_top))
        stack.append(("Ceiling to the roof top", peak - roof.at(peak_y, -tl)))
    stack.append(("Highest point above the road", peak + cp.frame_top))

    # Wheels sticking out past the walls (fenders outside the house).
    tyre_out = cm.track / 2 + cp.wheel_width / 2
    if tyre_out > hw + ts + tc:
        findings.append(Finding(INFO, f"The tyres reach {tyre_out - hw - ts - tc:.0f} mm past the walls each "
                                f"side: fenders outside the house; they count in the width.", "wheels"))
    if not cp.brakes or cp.brakes == "None":
        findings.append(Finding(WARN, "No brakes: Morrison asks for brakes on every tiny house on wheels.",
                                "brakes", f"{MORRISON}, pp. 79-80", "book"))
    return HouseLayout(hp, L, (xf, cp.frame_top), ft, finish_top, parts, findings, stack)


def build_part(pp):
    """Build one placed part's model."""
    p = pp.params
    if isinstance(p, W.StudWallParams):
        return W.build(p)
    if isinstance(p, H.SubfloorParams):
        return H.build_subfloor(p)
    if isinstance(p, H.WheelWellParams):
        return H.build_wheel_well(p)
    if isinstance(p, H.RoofParams):
        return H.build_roof(p)
    if isinstance(p, H.LoftParams):
        return H.build_loft(p)
    raise TypeError(type(p))


def build(hp, cm):
    """Layout with every part built."""
    lay = layout(hp, cm)
    for pp in lay.parts.values():
        pp.model = build_part(pp)
    return lay


def mass_per_length_finding(total_kg, length_mm):
    """Morrison's early estimate: 400 to 600 lb per foot with the trailer
    (p. 163). Outside it, check what is (or is not) in the model."""
    per_m = total_kg / (length_mm / 1000.0)
    lo, hi = 400 * 0.45359237 / 0.3048, 600 * 0.45359237 / 0.3048
    level = INFO if lo <= per_m <= hi else WARN
    return Finding(level, f"{per_m:.0f} kg per metre with the trailer; Morrison's guide for a wood framed "
                   f"house is {lo:.0f} to {hi:.0f} kg/m (400 to 600 lb/ft).", "mass per length",
                   f"{MORRISON}, p. 163", "book")
