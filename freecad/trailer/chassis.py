"""Trailer chassis: frame members, axles, wheels and coupling, as plain data.

A chassis is a rectangular box frame (two side rails, crossmembers) with a
drawbar to the coupling: an A-frame (two members meeting at the coupling) or
a single centre beam. Or, with a gooseneck coupling, a raised neck frame
over the truck bed: an upper deck from just ahead of the pin to the box
front, standing on risers at the box front, the pin's tube under it. Members are rectangular hollow sections. Everything
here is geometry and mass in numbers; features.py turns it into solids.

Default sizes are the teardrop book's 5 x 8 ft frame with a 4 ft tongue
(see docs/teardrop-book-sources.md). The section, the running gear mass and
the fittings mass are placeholders to be replaced by the real parts: the
report marks them as estimates.
"""

import math
from dataclasses import dataclass, field

from . import materials
from .massmodel import MassItem, UNLADEN

DRAWBAR_A = "A-frame"
DRAWBAR_SINGLE = "Single beam"
DRAWBAR_STYLES = [DRAWBAR_A, DRAWBAR_SINGLE]
BALL = "Ball"
GOOSENECK = "Gooseneck"
COUPLINGS = [BALL, GOOSENECK]

FT = 304.8


@dataclass
class ChassisParams:
    box_length: float = 8 * FT  # mm, frame box, front to rear
    box_width: float = 5 * FT  # mm, frame box, outside of the rails
    drawbar_length: float = 4 * FT  # mm, coupling point to the box front
    drawbar_style: str = DRAWBAR_A
    section_height: float = 60.0  # mm, rectangular hollow section
    section_width: float = 40.0
    section_wall: float = 3.0
    crossmember_spacing: float = 600.0  # mm, largest gap between crossmembers
    frame_material: str = "steel"
    frame_top: float = 480.0  # mm above the road, top of the frame
    axle_count: int = 1
    axle_spacing: float = 800.0  # mm between axles of a tandem or triple
    axle_x: float = 0.0  # mm, axle group centre from the coupling; 0 = automatic
    axle_rating: float = 750.0  # kg per axle
    running_gear_mass: float = 50.0  # kg per axle incl. hubs, wheels, tyres (estimate)
    wheel_diameter: float = 580.0  # mm, about 155/80 R13
    wheel_width: float = 155.0
    wheels_outside: bool = True  # wheels outside the frame (fenders), else under it
    wheel_clearance: float = 40.0  # mm, frame side to tyre side when outside
    coupling_height: float = 430.0  # mm, ball centre above the road
    fittings_mass: float = 20.0  # kg: coupling head, jockey wheel, lights (estimate)
    gross_rating: float = 750.0  # kg, the trailer's rated maximum mass (plate)
    coupling_rating: float = 100.0  # kg, the trailer coupling's rated vertical load
    brakes: str = "None"  # "None", "Overrun", "Electric"
    coupling: str = BALL  # or GOOSENECK: drawbar_length is then the pin to the box front
    neck_ahead: float = 300.0  # gooseneck: upper deck ahead of the pin (estimate)
    neck_rise: float = 1100.0  # gooseneck: upper deck frame top above the main frame top (estimate)

    @property
    def gooseneck(self):
        return self.coupling == GOOSENECK

    @property
    def neck_top(self):
        """Gooseneck: top of the upper deck's frame above the road."""
        return self.frame_top + self.neck_rise


@dataclass
class Member:
    name: str
    p0: tuple  # (x, y, z) centre line start, mm
    p1: tuple
    height: float
    width: float
    wall: float

    @property
    def length(self):
        return math.dist(self.p0, self.p1)

    @property
    def area(self):
        h, w, t = self.height, self.width, self.wall
        return h * w - max(0.0, h - 2 * t) * max(0.0, w - 2 * t)

    @property
    def volume(self):
        return self.area * self.length

    @property
    def centre(self):
        return tuple((a + b) / 2 for a, b in zip(self.p0, self.p1))


@dataclass
class Wheel:
    x: float
    y: float  # centre of the tyre width
    z: float  # wheel centre height
    diameter: float
    width: float


@dataclass
class ChassisModel:
    params: ChassisParams
    members: list
    wheels: list
    axle_xs: list
    axle_x: float  # group centre
    track: float
    mass_items: list = field(default_factory=list)
    warnings: list = field(default_factory=list)

    @property
    def frame_mass(self):
        return sum(i.mass for i in self.mass_items if i.group == "chassis frame")

    @property
    def rear_x(self):
        return self.params.drawbar_length + self.params.box_length

    @property
    def overall_width(self):
        w = self.params.box_width
        if self.wheels:
            w = max(w, max(abs(wh.y) + wh.width / 2 for wh in self.wheels) * 2)
        return w

    @property
    def overall_height(self):
        h = self.params.frame_top
        if self.wheels:
            h = max(h, max(wh.z + wh.diameter / 2 for wh in self.wheels))
        return h


def default_axle_x(p):
    """Axle group centre when none is given: 60 % of the box ahead of it.

    The teardrop book's 60/40 rule puts 60 % of the weight in front of the
    axle; with the weight spread evenly over the box that is 60 % of the
    box length. It is only a starting point: the report computes the real
    nose load from the centre of gravity.
    """
    return p.drawbar_length + 0.6 * p.box_length


def build(p):
    """Compute the chassis model from parameters."""
    warnings = []
    h, w, t = p.section_height, p.section_width, p.section_wall
    zc = p.frame_top - h / 2  # member centre line height
    L, W, D = p.box_length, p.box_width, p.drawbar_length
    yr = W / 2 - w / 2  # rail centre lines
    members = [
        Member("Rail left", (D, -yr, zc), (D + L, -yr, zc), h, w, t),
        Member("Rail right", (D, yr, zc), (D + L, yr, zc), h, w, t),
    ]
    # Crossmembers between the rails: one at each end, more so that no gap
    # between neighbours is larger than crossmember_spacing.
    inner = W - 2 * w
    x0, x1 = D + w / 2, D + L - w / 2
    gaps = max(1, math.ceil((x1 - x0) / max(1.0, p.crossmember_spacing)))
    for k in range(gaps + 1):
        x = x0 + (x1 - x0) * k / gaps
        members.append(Member(f"Crossmember {k + 1}", (x, -inner / 2, zc), (x, inner / 2, zc), h, w, t))
    if p.gooseneck:
        # Neck: rails from ahead of the pin to the box front, on risers
        # standing on the main rails; crossmembers, one over the pin.
        zn = zc + p.neck_rise
        xa = -p.neck_ahead
        for sd, nm in ((-1, "left"), (1, "right")):
            members.append(Member(f"Neck rail {nm}", (xa, sd * yr, zn), (D, sd * yr, zn), h, w, t))
            # Risers ahead of the box, welded to the rail ends.
            members.append(Member(f"Neck riser {nm}", (D - w / 2, sd * yr, p.frame_top - h),
                                  (D - w / 2, sd * yr, zn - h / 2), w, w, t))
        n0, n1 = xa + w / 2, D - w / 2
        gaps_n = max(1, math.ceil((n1 - n0) / max(1.0, p.crossmember_spacing)))
        xs = [n0 + (n1 - n0) * k / gaps_n for k in range(gaps_n + 1)]
        if min(abs(x) for x in xs) > w:
            xs.append(0.0)
        for k, x in enumerate(sorted(xs)):
            members.append(Member(f"Neck crossmember {k + 1}", (x, -inner / 2, zn), (x, inner / 2, zn), h, w, t))
        if p.coupling_height < zn - h / 2 - 1:
            members.append(Member("Gooseneck tube", (0.0, 0.0, p.coupling_height), (0.0, 0.0, zn - h / 2),
                                  max(h, w), max(h, w), t))
        else:
            warnings.append("The gooseneck pin is at or above the upper deck: lower the coupling height or "
                            "raise the neck.")
    elif p.drawbar_style == DRAWBAR_SINGLE:
        members.append(Member("Drawbar", (0.0, 0.0, zc), (D + L * 0.25, 0.0, zc), h, w, t))
    else:
        members.append(Member("Drawbar left", (0.0, 0.0, zc), (D, -yr, zc), h, w, t))
        members.append(Member("Drawbar right", (0.0, 0.0, zc), (D, yr, zc), h, w, t))

    # Axles and wheels.
    n = max(1, int(p.axle_count))
    ax = p.axle_x if p.axle_x > 0 else default_axle_x(p)
    axle_xs = [ax + (k - (n - 1) / 2) * p.axle_spacing for k in range(n)]
    r = p.wheel_diameter / 2
    if p.wheels_outside:
        track = W + 2 * p.wheel_clearance + p.wheel_width
    else:
        track = W - p.wheel_width
        if r > p.frame_top - h:
            warnings.append("Wheels under the frame reach above the frame bottom: raise the frame "
                            "or put the wheels outside.")
    wheels = []
    for x in axle_xs:
        for side in (-1, 1):
            wheels.append(Wheel(x, side * track / 2, r, p.wheel_diameter, p.wheel_width))
    if axle_xs[0] - r < D:
        warnings.append("The front wheels reach ahead of the frame box.")
    if axle_xs[-1] + r > D + L:
        warnings.append("The rear wheels reach behind the frame box.")

    dens = materials.density_per_mm3(p.frame_material)
    items = [MassItem(m.name, m.volume * dens, *m.centre, category=UNLADEN, group="chassis frame")
             for m in members]
    for k, x in enumerate(axle_xs):
        items.append(MassItem(f"Axle {k + 1} with wheels", p.running_gear_mass, x, 0.0, r,
                              UNLADEN, "running gear", "estimate: replace with the axle maker's mass"))
    items.append(MassItem("Coupling, jockey wheel, lights" if not p.gooseneck else "Coupler, jacks, lights",
                          p.fittings_mass, 150.0 if not p.gooseneck else 0.0, 0.0,
                          p.coupling_height, UNLADEN, "fittings",
                          "estimate: replace with the real parts"))
    return ChassisModel(p, members, wheels, axle_xs, ax, track, items, warnings)
