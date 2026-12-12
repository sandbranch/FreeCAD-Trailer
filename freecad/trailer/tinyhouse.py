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
from dataclasses import dataclass, replace

from . import framing as Fr
from . import houseparts as H
from . import studwall as W
from .pieces import Pose
from .rules import FAIL, INFO, WARN, Finding

IN = 25.4
FT = 12 * IN
MORRISON = H.MORRISON
LOUCHE = H.LOUCHE
HABITABLE = 80 * IN  # 6'8": habitable space and hallways (AQ103.1)
KITCHEN = 76 * IN  # 6'4": bathrooms, toilet rooms and kitchens (AQ103.1)
LOFT_AREA = 35 * FT * FT  # AQ104.1.1
LIFTING_ROOF = H.LIFTING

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

#: Box caravans under a lifting roof, as (chassis, house) property values.
#: Sizes from the makers' figures (docs/makers/): a kei-class trailer of
#: 3400 x 1470 x 1905 mm, 1425 mm inside, 1825 raised (CORO, Japan); a
#: 4.28 x 1.90 x 2.18 m aluminium box with a pop-top (Crawler TRC 428,
#: Promobil), raised 450 mm as Hunter Nature's. Frames, wall build-up
#: (battens, foam, thin plywood, aluminium skin) and running gear are
#: estimates.
CARAVAN_WALLS = {
    "RoofType": LIFTING_ROOF, "Stud": 25.0, "StudDepth": 30.0, "StudSpacing": 400.0, "Header": 60.0,
    "WallSheathing": 3.0, "Cladding": 1.0, "CladdingMaterial": "aluminium", "Lining": 4.0,
    "LiningMaterial": "birch_plywood", "JoistDepth": 30.0, "JoistSpacing": 400.0, "FloorSheathing": 12.0,
    "FinishFloor": 0.0, "LoftLength": 0.0, "RafterDepth": 30.0, "Overhang": 0.0, "Rake": 0.0, "Rise": 0.0,
    "Caravan": True,
}
POPTOPS = {
    "Kei-size pop-top, 3.4 x 1.47 m": (
        {"BoxLength": 2600.0, "BoxWidth": 1000.0, "DrawbarLength": 900.0, "FrameTop": 450.0,
         "WheelDiameter": 580.0, "AxleCount": 1, "AxleRating": 750.0, "GrossRating": 750.0,
         "CouplingRating": 100.0, "Brakes": "None"},
        {**CARAVAN_WALLS, "Width": 1440.0, "EaveHeight": 1370.0, "Lift": 450.0, "LiftMechanism": "Gas struts",
         "StandingHeight": 1800.0}),
    "Pop-top caravan, 4.3 x 1.9 m": (
        {"BoxLength": 3100.0, "BoxWidth": 1400.0, "DrawbarLength": 1150.0, "FrameTop": 550.0,
         "WheelDiameter": 680.0, "WheelWidth": 205.0, "AxleCount": 1, "AxleRating": 1600.0,
         "GrossRating": 1600.0, "CouplingRating": 150.0, "Brakes": "Overrun", "RunningGearMass": 80.0},
        {**CARAVAN_WALLS, "Width": 1880.0, "EaveHeight": 1540.0, "Lift": 450.0, "LiftMechanism": "Actuators",
         "StandingHeight": 1950.0}),
}

ROLES = ["Floor", "Floor upper", "Wheel well left", "Wheel well right", "Wall left", "Wall right", "Wall front",
         "Wall rear", "Roof", "Loft", "Upper guard"]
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
    dormers: list = None  # shed dormers on a gable: [(side, x0, x1, eave)] (see houseparts.RoofParams)
    # One dormer (or a pair) from the house object's properties, used when
    # `dormers` is None: side "left", "right", "both" or "" for none.
    dormer_side: str = ""
    dormer_start: float = 0.0  # along the house from its front (wall framing)
    dormer_end: float = 0.0
    dormer_eave: float = 3000.0  # raised wall's height above the subfloor
    # Lifting roof (roof "Lifting", poptop.py)
    lift: float = 450.0
    roof_raised: bool = False  # camp state; the trailer check always uses travel
    lift_mechanism: str = "Gas struts"
    lift_units: int = 0  # 0 = 4 struts or 2 actuators
    lift_force: float = 0.0  # N a unit; 0 = not given
    standing: float = 1900.0  # standing height wanted, roof raised (design target)
    caravan: bool = False  # a box caravan: the tiny house books' checks are left out
    openings: dict = None  # role -> [framing.Opening]; None = default_openings()


def default_openings(L, Wd, eave, front_loft=0.0, wells=(), front_step=0.0, upper=0.0):
    """A door in the right wall (the kerb side where traffic keeps right),
    windows in every wall. Positions in each wall's own u (see layout).
    The door is in the front quarter, ahead of the wheel wells, or just
    behind a loft over the front (a door is taller than the room under a
    loft) or a gooseneck's raised floor. That floor stands front_step
    higher (over the first `upper` mm), so the front wall's window comes
    down with it and side windows over it sit 300 mm above it."""
    dw = 36 * IN if L >= 4000 else 24 * IN  # a caravan's narrower door in a short box
    door_x = max(L * 0.28 - dw, front_loft + 150.0)
    for a, b in wells:  # (x0, x1) of the wheel wells: go behind them, or ahead when there is no room
        if door_x < b + 150.0 and door_x + dw > a - 150.0:
            door_x = b + 150.0
            if door_x + dw > L - 150.0 and a - 150.0 - dw >= max(150.0, front_loft + 150.0):
                door_x = a - 150.0 - dw
    # The right wall's window: near the rear, or near the front when the
    # door is there (u runs from the rear on the right wall).
    door_u = L - door_x - dw
    win_u = L * 0.15
    if win_u < door_u + dw + 300 and win_u + 30 * IN > door_u - 300:
        win_u = L - 300 - 30 * IN - 150
        if win_u < door_u + dw + 300 and win_u + 30 * IN > door_u - 300:
            win_u = max(300.0, door_u - 300 - 30 * IN)
    right = [Fr.Opening(door_u, 0.0, dw, 80 * IN, "door", 5.5 * IN, "Door")]
    if win_u + 30 * IN <= door_u - 300 or win_u >= door_u + dw + 300:  # a short wall: no room beside the door
        right.append(Fr.Opening(win_u, 900.0, 30 * IN, 42 * IN, "window", 5.5 * IN, "Window R1"))
    out = {
        "Wall right": right,
        "Wall left": [Fr.Opening(L * 0.25, 900.0, 30 * IN, 42 * IN, "window", 5.5 * IN, "Window L1"),
                      Fr.Opening(L * 0.6, 900.0, 30 * IN, 42 * IN, "window", 5.5 * IN, "Window L2")],
        "Wall front": [Fr.Opening(Wd / 2 - 12 * IN, max(300.0, 1000.0 - front_step), 24 * IN, 36 * IN, "window",
                                  5.5 * IN,
                                  "Window F1")],
    }
    if upper > 0 and front_step > 0:
        for role in ("Wall left", "Wall right"):
            for o in out[role]:
                x0 = o.u if role == "Wall left" else L - o.u1
                if o.kind == "window" and x0 < upper + 150.0:
                    o.v = front_step + 300.0
                    o.height = min(o.height, max(300.0, eave - o.v - o.header - 3 * 1.5 * IN - 50.0))
    # Low walls (a box caravan under a lifting roof): every opening under
    # the header and plates, windows from under half the wall's height.
    for ops in out.values():
        for o in ops:
            room = eave - o.header - 3 * 1.5 * IN - 50.0
            if o.v + o.height <= room:
                continue
            if o.kind == "window" and upper <= 0:
                o.v = min(o.v, max(300.0, eave * 0.45))
            o.height = max(300.0, min(o.height, room - o.v))
    return out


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
    upper: float = 0.0  # gooseneck: the raised floor reaches this far from the house front
    step: float = 0.0  # ... and stands this much higher

    @property
    def well_spans(self):
        """(x0, x1) of the wheel wells in house x (the main floor starts at `upper`)."""
        return [(a + self.upper, b + self.upper) for a, b, _y in self.parts["Floor"].params.wells]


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


def dormer_list(hp):
    """[(side, x0, x1, eave)]: as given, or from the dormer_* fields."""
    if hp.dormers is not None:
        return hp.dormers
    sides = {"left": ["left"], "right": ["right"], "both": ["left", "right"]}.get(hp.dormer_side, [])
    return [(sd, hp.dormer_start, hp.dormer_end, hp.dormer_eave) for sd in sides]


def access_side(hp):
    """Side of the loft guard's gap: as asked, or a shed roof's high side."""
    if hp.loft_access_side in ("left", "right", "middle"):
        return hp.loft_access_side
    return "right" if hp.roof == H.SHED else "left"


def layout(hp, cm):
    """Place every part of the house on chassis model cm."""
    cp = cm.params
    goose = cp.gooseneck
    L = hp.length or (cp.box_length + (cp.drawbar_length + cp.neck_ahead if goose else 0.0))
    xf = hp.x_front if hp.x_front >= 0 else (-cp.neck_ahead if goose else cp.drawbar_length)
    # Gooseneck: a raised floor over the neck, from the house front to the box front.
    xu = min(L, max(0.0, cp.drawbar_length - xf)) if goose else 0.0
    step = cp.neck_rise if xu > 0 else 0.0
    Wd, hw = hp.width, hp.width / 2
    d, s, ts, tc, tl = hp.stud_depth, hp.stud, hp.wall_sheathing, hp.cladding, hp.lining
    findings, stack = [], []
    front_loft = d + tl + hp.loft_length if hp.loft_length > 0 and hp.loft_at_front else 0.0
    front_loft = max(front_loft, xu)
    ft0 = hp.joist_depth + hp.floor_sheathing + 0.5
    w0 = wells_from_chassis(cm, xf, Wd, ft0, hp.well_clearance)
    openings = hp.openings if hp.openings is not None else \
        default_openings(L, Wd - 2 * d, hp.eave, front_loft, [(w0[0], w0[1])] if w0 else (), step, xu)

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
    placed = set()
    if xu > 0:
        # Main floor behind the step; the raised floor on the neck frame.
        floor.length = L - xu
        floor.wells = [(a - xu, b - xu, c) for a, b, c in floor.wells]
        floor.inside_wells = [(a - xu, b - xu, c) for a, b, c in floor.inside_wells]
        floor.avoid = [(a - xu, b - xu) for a, b in floor.avoid]
        floor.inside = (max(0.0, inside[0] - xu), inside[1] - xu, inside[2])
        upper = H.SubfloorParams(length=xu, width=Wd, joist=s, depth=hp.joist_depth, spacing=hp.joist_spacing,
                                 insulation=hp.insulation, sheathing=hp.floor_sheathing, timber=hp.timber,
                                 finish=hp.finish, inside=(inside[0], xu, inside[2]), name="Floor upper")
        upper.avoid = [(mb.p0[0] - mb.width / 2 - xf, mb.p0[0] + mb.width / 2 - xf)
                       for mb in cm.members if mb.name.startswith("Neck crossmember")]
        parts["Floor upper"] = PlacedPart("Floor upper", upper, Pose(xf, 0.0, cp.neck_top, 0.0))
        parts["Floor"] = PlacedPart("Floor", floor, Pose(xf + xu, 0.0, cp.frame_top, 0.0))
        placed |= {"Floor", "Floor upper"}
    else:
        parts["Floor"] = PlacedPart("Floor", floor, Pose())
    finish_top = ft + (hp.finish if hp.finish > 0 else 0.0)

    roof = H.RoofParams(kind=hp.roof, length=L, width=Wd, floor_top=ft, eave=hp.eave, rise=hp.rise,
                        rafter=s, depth=hp.rafter_depth, spacing=hp.stud_spacing, overhang=hp.overhang,
                        rake=hp.rake, min_barge=ts + tc, roofing=hp.roofing, insulation=hp.insulation,
                        ceiling=tl, ceiling_material=hp.lining_material, inside=inside, timber=hp.timber,
                        dormers=dormer_list(hp), cheek=(ts, d, tl))
    lifting = hp.roof == H.LIFTING
    if lifting:
        roof = replace(roof, lift=hp.lift, raised=hp.roof_raised, mechanism=hp.lift_mechanism,
                       units=int(hp.lift_units), unit_force=hp.lift_force, standing=hp.standing,
                       facing=ts + tc, wall=d, lining=tl, floor_finish=finish_top,
                       ceiling_material="birch_plywood" if hp.lining_material.endswith("plywood") else
                       hp.lining_material)
    t = roof.slope
    parts["Roof"] = PlacedPart("Roof", roof, Pose())
    if hp.overhang < ts + tc + 1 and not lifting:
        findings.append(Finding(WARN, "The eaves overhang is less than the wall's sheathing and cladding: the "
                                "rafter ends stop inside the facing.", "eaves"))

    common = dict(stud=s, depth=d, spacing=hp.stud_spacing, header=hp.header, sheathing=ts,
                  sheathing_drop=ft, cladding=tc, lining=tl, insulation=hp.insulation, timber=hp.timber,
                  cladding_material=hp.cladding_material, lining_material=hp.lining_material,
                  house_checks=not hp.caravan)
    Le = Wd - 2 * d
    hi = roof.high_wall(d) if hp.roof == H.SHED else hp.eave
    if wells:
        wx0, wx1 = wells[0], wells[1]
        notch_l = [(wx0, wx1, notch_v)] if notch_v > 0 else []
        notch_r = [(L - wx1, L - wx0, notch_v)] if notch_v > 0 else []
    else:
        notch_l, notch_r = [], []
    if xu > 0:
        notch_l = notch_l + [(0.0, xu, step)]
        notch_r = notch_r + [(L - xu, L, step)]
    first_r = L - math.floor((L - 1e-6) / hp.stud_spacing) * hp.stud_spacing

    def end_top(u_of_y, x):
        """End wall top line along the wall (u) from the roof profile at x."""
        if lifting:
            return sorted([(u_of_y(-(hw - d)), hp.eave), (u_of_y(hw - d), hp.eave)])
        pts = [(u_of_y(y), z - ft) for y, z in roof.at_x(x).points(-(hw - d), hw - d)]
        return sorted(pts)

    def side_top(sd, h):
        """Side wall top line from its start (u): raised under a dormer."""
        pts = []
        for xa, xb, pp in roof.sections():
            e = (pp.dormer or {}).get(sd, h)
            pts += [(xa, e), (xb, e)]
        if sd == "right":
            pts = [(L - x, e) for x, e in reversed(pts)]
        out = []
        for u, v in pts:  # drop repeated points, keep steps
            if not out or abs(out[-1][0] - u) > 1e-6 or abs(out[-1][1] - v) > 1e-6:
                out.append((u, v))
        return out

    walls = {
        "Wall left": (W.StudWallParams(length=L, top_points=side_top("left", hp.eave), notches=notch_l,
                                       lining_inset=d, slope_out=t, name="Wall left", **common),
                      Pose(xf, -hw, cp.frame_top + ft, 0.0)),
        "Wall right": (W.StudWallParams(length=L, top_points=side_top("right", hi), notches=notch_r,
                                        lining_inset=d, first=first_r,
                                        slope_out=t if hp.roof != H.SHED else 0.0,
                                        slope_in=t if hp.roof == H.SHED else 0.0, name="Wall right", **common),
                       Pose(xf + L, hw, cp.frame_top + ft, 180.0)),
        "Wall front": (W.StudWallParams(length=Le, top_points=[(u, v - step) for u, v in
                                                               end_top(lambda y: hw - d - y, 0.0)],
                                        sheathing_ext=d + ts, cladding_ext=d + ts + tc, lining_inset=tl,
                                        name="Wall front", **common),
                       Pose(xf, hw - d, cp.frame_top + ft + step, -90.0)),
        "Wall rear": (W.StudWallParams(length=Le, top_points=end_top(lambda y: y + hw - d, L),
                                       sheathing_ext=d + ts, cladding_ext=d + ts + tc, lining_inset=tl,
                                       name="Wall rear", **common),
                      Pose(xf + L, -(hw - d), cp.frame_top + ft, 90.0)),
    }
    for role, (wp, pose) in walls.items():
        wp.openings = list(openings.get(role, []))
        parts[role] = PlacedPart(role, wp, pose)

    loft = None
    if lifting and hp.loft_length > 0:
        findings.append(Finding(WARN, "No loft under a lifting roof (a pop-up bed is not modelled yet): the loft "
                                "is left out.", "loft"))
    if hp.loft_length > 0 and not lifting:
        x1 = L - d - tl
        x0 = max(d + tl, x1 - hp.loft_length)
        if hp.loft_at_front:
            x0, x1 = d + tl, min(L - d - tl, d + tl + hp.loft_length)
        half = hw - d - tl
        side = access_side(hp)
        gap = {"left": (-half, -half + hp.loft_access), "right": (half - hp.loft_access, half),
               "middle": (-hp.loft_access / 2, hp.loft_access / 2)}[side]
        loft = H.LoftParams(x0=x0, x1=x1, half=half,
                            floor_top=finish_top + (step if hp.loft_at_front and x0 < xu else 0.0),
                            room_under=hp.room_under,
                            timber=hp.timber, open_end="x1" if hp.loft_at_front else "x0",
                            gap=gap if hp.loft_access > 0 else None,
                            ceiling=H._offset_profile(roof.at_x(x1 if hp.loft_at_front else x0).profile(), -tl),
                            name="Loft")
        parts["Loft"] = PlacedPart("Loft", loft, Pose())

    # Gooseneck: a guard along the raised floor's edge when it stands more
    # than 30 in above the main floor (R312.1.1; the appendix's loft guard
    # when its ceiling is under 6'8").
    upper_findings = []
    if xu > 0:
        half = hw - d - tl
        uf = finish_top + step
        ceil_u = H._offset_profile(roof.at_x(xu).profile(), -tl)
        head_u = max(z for _y, z in ceil_u) - uf
        if step > 30 * IN:
            need = 36 * IN if head_u >= HABITABLE else min(36 * IN, head_u / 2)
            side = access_side(hp)
            gap = {"left": (-half, -half + hp.loft_access), "right": (half - hp.loft_access, half),
                   "middle": (-hp.loft_access / 2, hp.loft_access / 2)}[side]
            g = H.LoftParams(x0=inside[0], x1=xu, half=half, floor_top=uf, room_under=0.0, timber=hp.timber,
                             open_end="x1", gap=gap if hp.loft_access > 0 else None, ceiling=ceil_u,
                             guard=math.ceil(need / 5) * 5 if hp.loft_guard < 0 else hp.loft_guard,
                             guard_only=True, name="Upper guard")
            if g.guard > 0:
                parts["Upper guard"] = PlacedPart("Upper guard", g, Pose())
            if g.guard < need - 1e-6:
                from . import interior as I
                upper_findings.append(Finding(WARN, f"Guard at the raised floor's edge {g.guard:.0f} mm high; it "
                                              f"needs at least {need:.0f} mm.", "upper guard",
                                              f"{I.APPX}: AQ104.2.5; IRC R312.1.2", I.APPX_STATUS))
        upper_findings += upper_floor_findings(roof, hp, inside[0], xu, half, uf, tl, step)

    # Every part in trailer coordinates: house parts at the house origin.
    for role, pp in parts.items():
        if role not in walls and role not in placed:
            pp.pose = Pose(xf, 0.0, cp.frame_top, 0.0)

    # Height stack-up (Morrison p. 109 gives the pieces; the envelope
    # check sees the real highest point from the solids).
    sym = hp.roof in H.SYMMETRIC
    peak_y = 0.0 if sym else hw
    peak = roof.top(peak_y + (roof.overhang if hp.roof == H.SHED else 0.0))
    if xu > 0:
        stack.append(("Gooseneck: raised floor over the neck, above the main floor", step))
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
        findings += loft_area_findings(roof, loft, tl)
    if not lifting:
        findings += ceiling_findings(roof, loft, finish_top, (max(d + tl, xu), L - d - tl), hw - d - tl, tl)
    findings += upper_findings
    if lifting:
        down = replace(roof, raised=False)
        stack.append(("Floor to the roof panel, lowered", down.bottom(0.0) - finish_top))
        stack.append(("Roof panel", down.top(0.0) - down.bottom(0.0)))
        stack.append(("Highest point above the road, roof lowered (travel)", down.top(0.0) + cp.frame_top))
        stack.append(("Lift", hp.lift))
        peak = down.top(0.0) + hp.lift
    elif not loft:
        stack.append(("Floor to the ceiling at its highest", roof.at(peak_y, -tl) - finish_top))
        stack.append(("Ceiling to the roof top", peak - roof.at(peak_y, -tl)))
    stack.append(("Highest point above the road, roof raised" if lifting else "Highest point above the road",
                  peak + cp.frame_top))

    # Wheels sticking out past the walls (fenders outside the house).
    tyre_out = cm.track / 2 + cp.wheel_width / 2
    if tyre_out > hw + ts + tc:
        findings.append(Finding(INFO, f"The tyres reach {tyre_out - hw - ts - tc:.0f} mm past the walls each "
                                f"side: fenders outside the house; they count in the width.", "wheels"))
    if (not cp.brakes or cp.brakes == "None") and not hp.caravan:
        findings.append(Finding(WARN, "No brakes: Morrison asks for brakes on every tiny house on wheels.",
                                "brakes", f"{MORRISON}, pp. 79-80", "book"))
    return HouseLayout(hp, L, (xf, cp.frame_top), ft, finish_top, parts, findings, stack, xu, step)


def _clear_widths(pp, z_from, half, tl, n=200):
    """Ceiling height above z_from at n + 1 points across the room."""
    ys = [-half + 2 * half * k / n for k in range(n + 1)]
    return [pp.at(y, -tl) - z_from for y in ys]


def ceiling_findings(roof, loft, finish_top, room_x, half, tl):
    """Ceiling heights in the room (US tiny house appendix AQ103.1):
    6'8" in habitable space, 6'4" in kitchens and bathrooms, lofts lower.
    The room is everything outside the loft; under the loft the room
    below it counts."""
    from . import interior as I
    src = f"{I.APPX}: AQ103.1"
    out = []
    xa, xb = room_x
    spans = [(xa, xb)]
    if loft:
        spans = [(a, b) for a, b in ((xa, loft.x0), (loft.x1, xb)) if b - a > 1.0]
    lows, share = [], []
    for a, b in spans:
        for x0, x1, pp in roof.sections():
            if min(b, x1) - max(a, x0) < 1.0:
                continue
            c = _clear_widths(pp, finish_top, half, tl)
            lows.append(min(c))
            share.append((min(b, x1) - max(a, x0), sum(1 for v in c if v >= HABITABLE - 1e-6) / len(c)))
    if lows:
        low = min(lows)
        full = sum(w * f for w, f in share) / sum(w for w, _f in share)
        if low < KITCHEN - 1e-6:
            out.append(Finding(WARN, f"The ceiling over the main floor comes down to {low:.0f} mm; habitable "
                               f"space needs 6'8\" ({HABITABLE:.0f} mm), kitchens and bathrooms 6'4\" "
                               f"({KITCHEN:.0f} mm). {full:.0%} of the floor has 6'8\".", "ceiling height", src,
                               I.APPX_STATUS))
        else:
            ok = low >= HABITABLE - 1e-6
            what = "6'8\" or more" if ok else "enough for a kitchen or bathroom, under 6'8\" for other rooms"
            out.append(Finding(INFO if ok else WARN, f"Ceiling over the main floor at least {low:.0f} mm ({what}); "
                               f"{full:.0%} of the floor has 6'8\".", "ceiling height", src, I.APPX_STATUS))
    if loft:
        r = loft.room_under
        if r < KITCHEN - 1e-6:
            out.append(Finding(WARN, f"{r:.0f} mm under the loft: less than 6'4\" ({KITCHEN:.0f} mm), the least "
                               f"for a kitchen or bathroom; 6'8\" for other rooms.", "ceiling height", src,
                               I.APPX_STATUS))
        elif r < HABITABLE - 1e-6:
            out.append(Finding(INFO, f"{r:.0f} mm under the loft: enough for a kitchen or bathroom (6'4\"), "
                               f"not for a living or sleeping room (6'8\").", "ceiling height", src,
                               I.APPX_STATUS))
    return out


def upper_floor_findings(roof, hp, x0, x1, half, z, tl, step):
    """The raised floor over a gooseneck: its ceiling, and when it stands
    more than 30 in up with less than 6'8" over it, the loft rules
    (AQ102.1 defines such a floor as a loft)."""
    from types import SimpleNamespace
    from . import interior as I
    hi = max(max(_clear_widths(pp, z, half, tl)) for a, b, pp in roof.sections() if min(b, x1) > max(a, x0))
    out = [Finding(INFO, f"Raised floor over the gooseneck, {step:.0f} mm up: {hi:.0f} mm to the ceiling at its "
                   f"highest.", "raised floor")]
    if step > 30 * IN and hi < HABITABLE:
        out.append(Finding(INFO, "The raised floor is more than 30 in above the main floor with under 6'8\" over "
                           "it: the appendix counts it as a loft (stairs, ladder, guard and area rules).",
                           "raised floor", f"{I.APPX}: AQ102.1", I.APPX_STATUS))
        out += loft_area_findings(roof, SimpleNamespace(x0=x0, x1=x1, half=half, top=z), tl)
    return out


def loft_area_findings(roof, loft, tl):
    """Loft floor area and size (AQ104.1): at least 35 sq ft and 5 ft in
    every direction, counting only where the ceiling is at least 3 ft
    above the loft floor (16 in under a gable of 6:12 or steeper)."""
    from . import interior as I
    steep = roof.kind == H.GABLE and roof.slope >= 0.5 - 1e-9
    need = 16 * IN if steep else 3 * FT
    area, widths = 0.0, []
    for x0, x1, pp in roof.sections():
        a, b = max(x0, loft.x0), min(x1, loft.x1)
        if b - a < 1.0:
            continue
        c = _clear_widths(pp, loft.top, loft.half, tl)
        w = 2 * loft.half * sum(1 for v in c if v >= need - 1e-6) / len(c)
        widths.append(w)
        area += w * (b - a)
    length = loft.x1 - loft.x0
    w = min(widths) if widths else 0.0
    src = f"{I.APPX}: AQ104.1 / BB104.1 / R327.2"
    out = [Finding(INFO, f"Loft floor {area / 1e6:.2f} m2 ({area / (FT * FT):.0f} sq ft) where the ceiling is at "
                   f"least {need:.0f} mm above it, {w:.0f} x {length:.0f} mm.", "loft area", src, I.APPX_STATUS)]
    if area < LOFT_AREA - 1e-6:
        out.append(Finding(WARN, f"Loft area {area / 1e6:.2f} m2 counted: the appendix asks for at least "
                           f"35 sq ft ({LOFT_AREA / 1e6:.2f} m2).", "loft area", src, I.APPX_STATUS))
    if min(w, length) < 5 * FT - 1e-6:
        out.append(Finding(WARN, f"Loft {min(w, length):.0f} mm across where it counts: the appendix asks for at "
                           f"least 5 ft (1524 mm) in every direction.", "loft area", src, I.APPX_STATUS))
    if area >= 70 * FT * FT:
        out.append(Finding(INFO, "Washington's version (WAC 51-51-0327, R327.2.1) also wants a sleeping loft "
                           "of less than 70 sq ft.", "loft area",
                           f"{I.APPX}: R327.2.1 (WA)", I.APPX_STATUS))
    return out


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
