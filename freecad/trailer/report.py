"""Put a chassis, its body and its payload together into a checked design.

analyse() is the single entry point the FreeCAD objects and the tests use:
it sums the masses, finds the centre of gravity laden and unladen, the
coupling and axle loads, the overall size, and runs the profile's checks.
"""

import math
from dataclasses import dataclass, field

from . import rules
from .massmodel import UNLADEN, by_group, static_loads, summarize


@dataclass
class Extent:
    """Bounding box of everything on the trailer, mm."""

    xmin: float
    xmax: float
    half_width: float  # largest |y|
    zmax: float


@dataclass
class Analysis:
    design: rules.Design
    unladen: object
    laden: object
    loads_unladen: object
    loads_laden: object
    findings: list = field(default_factory=list)
    groups: dict = field(default_factory=dict)
    estimates: list = field(default_factory=list)


def analyse(chassis_model, items=(), extent=None, profile=None, tow=None):
    """chassis_model: chassis.build(); items: extra MassItem (body, systems,
    payload); extent: Extent of the body (None if no body)."""
    p = chassis_model.params
    all_items = list(chassis_model.mass_items) + list(items)
    unladen_items = [i for i in all_items if i.category == UNLADEN]
    un = summarize(unladen_items)
    la = summarize(all_items)
    ax = chassis_model.axle_x
    lu = static_loads(un, ax, p.axle_count, chassis_model.track)
    ll = static_loads(la, ax, p.axle_count, chassis_model.track)

    width = chassis_model.overall_width
    height = chassis_model.overall_height
    rear = chassis_model.rear_x
    front = p.drawbar_length
    if extent is not None:
        width = max(width, 2 * extent.half_width)
        height = max(height, extent.zmax)
        rear = max(rear, extent.xmax)
        front = min(front, max(0.0, extent.xmin))
    ahead = 0.0
    if p.gooseneck:
        ahead = max(p.neck_ahead, -extent.xmin if extent is not None else 0.0)
        front = 0.0
    body_mass = sum(i.mass for i in all_items
                    if i.group not in ("chassis frame", "running gear", "fittings"))
    d = rules.Design(
        unladen_mass=un.mass, laden_mass=la.mass,
        nose_laden=ll.nose, nose_unladen=lu.nose,
        axle_loads=ll.per_axle, left=ll.left, right=ll.right,
        gross_rating=p.gross_rating, axle_rating=p.axle_rating, axle_count=p.axle_count,
        coupling_rating=p.coupling_rating, brakes=p.brakes,
        width=width, height=height, length=rear, length_excl_drawbar=rear - front,
        coupling_to_axle=ax, rear_overhang=rear - ax, body_mass=body_mass,
        coupling=p.coupling,
        swing=math.hypot(ahead, width / 2) if p.gooseneck else 0.0,
        neck_underside=p.neck_top - p.section_height if p.gooseneck else 0.0,
    )
    if p.gooseneck:  # the length counts from the trailer's front, ahead of the pin
        d.length = rear + ahead
        d.length_excl_drawbar = rear + ahead
    findings = []
    if profile is not None:
        findings = rules.evaluate(profile, d, tow or rules.TowVehicle())
    estimates = [i for i in all_items if i.note.startswith("estimate")]
    return Analysis(d, un, la, lu, ll, findings, by_group(all_items), estimates)


MARK = {rules.FAIL: "FAIL", rules.WARN: "WARN", rules.INFO: "note", rules.OK: "ok"}


def text(a, profile=None, tow=None):
    """A plain-text report."""
    d = a.design
    L = []
    L.append("Trailer design report")
    L.append("")
    L.append(f"Unladen mass {a.unladen.mass:.0f} kg, laden {a.laden.mass:.0f} kg "
             f"(rated {d.gross_rating:.0f} kg)")
    L.append(f"Centre of gravity, laden: x {a.laden.x:.0f}, y {a.laden.y:.0f}, z {a.laden.z:.0f} mm")
    L.append(f"Axle group centre {d.coupling_to_axle:.0f} mm behind the coupling, "
             f"{d.axle_count} axle(s)")
    L.append(f"Nose load: laden {d.nose_laden:.0f} kg ({a.loads_laden.nose_fraction * 100:.1f} %), "
             f"unladen {d.nose_unladen:.0f} kg ({a.loads_unladen.nose_fraction * 100:.1f} %)")
    L.append("Axle loads, laden: " + ", ".join(f"{x:.0f} kg" for x in d.axle_loads))
    L.append(f"Size: {d.length / 1000:.2f} m from the coupling, {d.length_excl_drawbar / 1000:.2f} m "
             f"without the drawbar, {d.width / 1000:.2f} m wide, {d.height / 1000:.2f} m high")
    L.append("")
    L.append("Mass by group:")
    for g, m in a.groups.items():
        L.append(f"  {g}: {m:.1f} kg")
    if a.estimates:
        L.append("")
        L.append("Estimates still in the model (replace with real parts):")
        for i in a.estimates:
            L.append(f"  {i.name}: {i.mass:.0f} kg ({i.note})")
    if profile is not None:
        L.append("")
        L.append(f"Checks for {profile.name} (researched {profile.researched}, "
                 f"see {profile.research_file}):")
        if tow is not None:
            L.append(f"  Tow vehicle: kerb {tow.kerb_mass:.0f} kg, gross {tow.gross_mass:.0f} kg, "
                     f"tows {tow.max_braked:.0f} kg braked / {tow.max_unbraked:.0f} kg unbraked, "
                     f"nose {tow.max_nose:.0f} kg")
        for f in a.findings:
            L.append(f"  [{MARK.get(f.level, f.level)}] {f.text}")
            if f.source and f.level != rules.OK:
                L.append(f"         source: {f.source}" + (f" ({f.status})" if f.status else ""))
        L.append("")
        L.append("These checks are a design aid, not an approval. Approval stays with the "
                 "inspection in your country.")
    L.append("")
    L.append("Axle loads assume the axles of a group share equally (load-equalising "
             "suspension); independent axles share by hitch height.")
    return "\n".join(L)


def other_profile_lines(design, profile, tow):
    """Short report section for an extra country: only what fails or warns."""
    findings = rules.evaluate(profile, design, tow)
    bad = [f for f in findings if f.level in (rules.FAIL, rules.WARN)]
    head = f"Also checked, {profile.name}: " + ("no failures or warnings" if not bad else
                                                 f"{sum(f.level == rules.FAIL for f in bad)} fail, "
                                                 f"{sum(f.level == rules.WARN for f in bad)} warning")
    lines = [head]
    for f in bad:
        lines.append(f"  [{MARK[f.level]}] {f.text}")
        if f.source:
            lines.append(f"         source: {f.source}" + (f" ({f.status})" if f.status else ""))
    return lines


def finding_lines(findings):
    """Report lines for a list of findings, with sources."""
    lines = []
    for f in findings:
        lines.append(f"  [{MARK.get(f.level, f.level)}] {f.text}")
        if f.source and f.level != rules.OK:
            lines.append(f"         source: {f.source}" + (f" ({f.status})" if f.status else ""))
    return lines
