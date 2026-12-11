"""Mass items, centre of gravity, and the static loads on coupling and axles.

The trailer stands on two supports: the coupling at x = 0 and the axle
group. For a tandem or triple axle the group acts at its centre and the
load is shared equally between the axles: true for a load-equalising
(rocker) suspension, an assumption for independent torsion axles, whose
share depends on the hitch height (stated in the report).
"""

from dataclasses import dataclass, field

#: Mass categories. "unladen" items make up the mass in running order;
#: "payload" items (water, gear, food) come on top and make the laden mass.
UNLADEN = "unladen"
PAYLOAD = "payload"


@dataclass
class MassItem:
    name: str
    mass: float  # kg
    x: float  # mm, centre of gravity
    y: float = 0.0
    z: float = 0.0
    category: str = UNLADEN
    group: str = ""  # e.g. "chassis", "body", "systems", "payload"
    note: str = ""


@dataclass
class MassSummary:
    mass: float
    x: float
    y: float
    z: float
    items: list = field(default_factory=list)


def summarize(items):
    """Total mass and centre of gravity of a list of MassItem."""
    m = sum(i.mass for i in items)
    if m <= 0:
        return MassSummary(0.0, 0.0, 0.0, 0.0, list(items))
    x = sum(i.mass * i.x for i in items) / m
    y = sum(i.mass * i.y for i in items) / m
    z = sum(i.mass * i.z for i in items) / m
    return MassSummary(m, x, y, z, list(items))


def by_group(items):
    """{group: total mass}, in first-seen order."""
    out = {}
    for i in items:
        out[i.group or "other"] = out.get(i.group or "other", 0.0) + i.mass
    return out


@dataclass
class Loads:
    mass: float  # kg, total
    nose: float  # kg, vertical load on the coupling (negative = lifting)
    axle_group: float  # kg, on all axles together
    per_axle: list  # kg per axle (equal share)
    left: float  # kg on the left wheels (all axles)
    right: float  # kg on the right wheels
    nose_fraction: float  # nose / mass
    cg: tuple


def static_loads(summary, axle_x, axle_count, track):
    """Static loads with the trailer level and coupled.

    axle_x: x of the axle group centre (mm); track: wheel centre to wheel
    centre across (mm). Moments about the axle group give the coupling load.
    """
    if axle_x <= 0:
        raise ValueError("axle group must be behind the coupling (axle_x > 0)")
    m = summary.mass
    nose = m * (axle_x - summary.x) / axle_x
    axles = m - nose
    n = max(1, int(axle_count))
    per = [axles / n] * n
    # Side split of the axle load from the lateral centre of gravity.
    # (The coupling load sits on the centre line.)
    right = axles * (0.5 + summary.y / track) if track > 0 else axles / 2
    left = axles - right
    frac = nose / m if m > 0 else 0.0
    return Loads(m, nose, axles, per, left, right, frac, (summary.x, summary.y, summary.z))


def axle_x_for_nose_fraction(summary, fraction):
    """Axle group position that gives a wanted nose load fraction.

    From nose = m (a - xg) / a = f m:  a = xg / (1 - f).
    """
    if not 0 <= fraction < 1:
        raise ValueError("fraction must be in [0, 1)")
    return summary.x / (1.0 - fraction)
