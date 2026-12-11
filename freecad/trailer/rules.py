"""Jurisdiction profiles and the design checks.

A profile is a JSON file in profiles/: one country or state, a list of rules,
each with its value, the source URL, its status (checked / search summary)
and the research file it came from. The checks here know rule *kinds*; the
numbers live only in the profiles, so a rule change is a data edit.

Every finding carries the rule's source. The checks are design aids, not a
certification: approval stays with each country's inspection.
"""

import glob
import json
import os
from dataclasses import dataclass, field

PROFILE_DIR = os.path.join(os.path.dirname(__file__), "profiles")

OK, INFO, WARN, FAIL = "ok", "info", "warn", "fail"
LEVEL_ORDER = {FAIL: 0, WARN: 1, INFO: 2, OK: 3}


@dataclass
class TowVehicle:
    kerb_mass: float = 1500.0  # kg, in running order
    gross_mass: float = 2000.0  # kg, its maximum permitted mass
    max_braked: float = 1500.0  # kg, registration document O.1
    max_unbraked: float = 750.0  # kg, O.2
    max_nose: float = 75.0  # kg, the car's rated coupling load
    width: float = 1800.0  # mm, body width (mirrors excluded)
    length_to_ball: float = 4600.0  # mm, front of the car to the ball centre
    cab_to_pin: float = 0.0  # mm, gooseneck ball to the back of the cab; 0 = not given
    bed_rail_height: float = 0.0  # mm above the road, the truck bed's side rails; 0 = not given
    label: str = "Tow vehicle"


@dataclass
class Design:
    """What the checks need from a trailer design (built by features.py)."""

    unladen_mass: float
    laden_mass: float
    nose_laden: float  # kg
    nose_unladen: float
    axle_loads: list  # kg per axle, laden
    left: float  # kg, laden, left wheels
    right: float
    gross_rating: float
    axle_rating: float
    axle_count: int
    coupling_rating: float
    brakes: str  # "None", "Overrun", "Electric"
    width: float  # mm overall
    height: float  # mm overall, travel state
    length: float  # mm, coupling point to rear
    length_excl_drawbar: float  # mm, box/body front to rear
    coupling_to_axle: float  # mm, to the axle group centre
    rear_overhang: float  # mm, axle group centre to rear
    body_mass: float = 0.0  # kg, everything above the chassis (for securing)
    coupling: str = "Ball"  # or "Gooseneck"
    swing: float = 0.0  # mm, gooseneck: the farthest point at or ahead of the pin from the pin, in plan
    neck_underside: float = 0.0  # mm above the road, gooseneck: under the neck frame


@dataclass
class Finding:
    level: str
    text: str
    rule: str = ""
    source: str = ""
    status: str = ""


@dataclass
class Profile:
    id: str
    name: str
    researched: str
    research_file: str
    rules: list = field(default_factory=list)
    notes: list = field(default_factory=list)


def load_profile(path):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    return Profile(d["id"], d["name"], d.get("researched", ""), d.get("research_file", ""),
                   d.get("rules", []), d.get("notes", []))


def profiles():
    """{id: Profile} for every profile shipped."""
    out = {}
    for path in sorted(glob.glob(os.path.join(PROFILE_DIR, "*.json"))):
        p = load_profile(path)
        out[p.id] = p
    return out


def _kg(x):
    return f"{x:,.0f} kg".replace(",", " ")


def _m(x):
    return f"{x / 1000:.2f} m"


DIMENSIONS = {
    "width": ("width", "Width"),
    "height": ("height", "Height"),
    "trailer_length": ("length", "Trailer length (coupling to rear)"),
    "trailer_length_excl_drawbar": ("length_excl_drawbar", "Trailer length without the drawbar"),
    "coupling_to_axle": ("coupling_to_axle", "Coupling to axle group centre"),
    "rear_overhang": ("rear_overhang", "Rear overhang (axle group centre to rear)"),
}


def _mass_basis(d, basis):
    """Mass used by a rule: the plated gross rating, the laden design mass,
    or the gross trailer mass on the axles (GTM, Australia)."""
    if basis == "gtm":
        return d.gross_rating - max(0.0, d.nose_laden) * d.gross_rating / max(d.laden_mass, 1e-9), "GTM"
    if basis == "laden":
        return d.laden_mass, "laden mass"
    if basis == "unladen":
        return d.unladen_mass, "unladen mass"
    return d.gross_rating, "gross rating"


def _cite(rule):
    return rule.get("source", ""), rule.get("status", "")


def check_rule(rule, d, tow):
    """Findings for one profile rule."""
    kind = rule["kind"]
    src, st = _cite(rule)
    rid = rule.get("id", kind)
    text = rule.get("text", "")
    out = []

    def add(level, msg):
        out.append(Finding(level, msg, rid, src, st))

    if kind == "max_dimension":
        if rule["dimension"] == "combination_length":
            val = tow.length_to_ball + d.length
            label = "Combination length (car to ball + trailer)"
        else:
            attr, label = DIMENSIONS[rule["dimension"]]
            val = getattr(d, attr)
        lim = rule["value_mm"]
        add(FAIL if val > lim else OK, f"{label} {_m(val)}: limit {_m(lim)}. {text}".strip())
    elif kind == "no_limit":
        add(INFO, text or f"No general {rule['dimension']} limit.")
    elif kind == "max_wider_than_vehicle":
        over = (d.width - tow.width) / 2
        lim = rule["per_side_mm"]
        add(FAIL if over > lim else OK,
            f"Trailer {over:.0f} mm wider than the car on each side: limit {lim:.0f} mm. {text}".strip())
    elif kind == "min_axles_over_length":
        val = getattr(d, DIMENSIONS[rule.get("dimension", "trailer_length_excl_drawbar")][0])
        if val > rule["length_mm"] and d.axle_count < rule["axles"]:
            add(FAIL, f"{_m(val)} long with {d.axle_count} axle(s): over {_m(rule['length_mm'])} needs "
                      f"{rule['axles']} axles. {text}".strip())
        else:
            add(OK, f"Axle count {d.axle_count} for {_m(val)}. {text}".strip())
    elif kind == "brake_required_above":
        m, what = _mass_basis(d, rule.get("basis", "gross"))
        if m > rule["kg"]:
            add(FAIL if d.brakes == "None" else OK,
                f"{what} {_kg(m)} is over {_kg(rule['kg'])}: brakes required"
                f"{'' if d.brakes == 'None' else ' (has ' + d.brakes.lower() + ' brakes)'}. {text}".strip())
        else:
            add(OK, f"{what} {_kg(m)}: no brakes required up to {_kg(rule['kg'])}.")
    elif kind == "overrun_max":
        m, what = _mass_basis(d, rule.get("basis", "gross"))
        if d.brakes == "Overrun" and m > rule["kg"]:
            add(FAIL, f"Overrun brakes allowed only up to {_kg(rule['kg'])} ({what} is {_kg(m)}). {text}".strip())
        elif d.brakes == "Overrun":
            add(OK, f"Overrun brakes: allowed up to {_kg(rule['kg'])} {what}.")
    elif kind == "requirement_above":
        m, what = _mass_basis(d, rule.get("basis", "gross"))
        if m > rule["kg"]:
            add(INFO, f"{what} {_kg(m)} over {_kg(rule['kg'])}: {text}")
    elif kind == "unbraked_vs_tow":
        if d.brakes == "None":
            m, what = _mass_basis(d, rule.get("basis", "gross"))
            lim = min(rule.get("cap_kg", 1e12),
                      rule["fraction"] * (tow.kerb_mass + rule.get("plus_kg", 0.0)))
            if rule.get("single_axle_only") and d.axle_count > 1:
                add(FAIL, f"An unbraked trailer must have a single axle. {text}".strip())
            add(FAIL if m > lim else OK,
                f"Unbraked {what} {_kg(m)}: limit {_kg(lim)} from the car's kerb mass "
                f"{_kg(tow.kerb_mass)}. {text}".strip())
    elif kind == "nose_min":
        need = rule["fraction"] * d.laden_mass
        if "cap_kg" in rule:
            need = min(need, rule["cap_kg"])
        add(FAIL if d.nose_laden < need else OK,
            f"Nose load {_kg(d.nose_laden)}: legal minimum {_kg(need)}. {text}".strip())
    elif kind == "nose_max":
        lim = rule["fraction"] * d.laden_mass
        if "max_kg" in rule:
            lim = min(lim, rule["max_kg"])
        add(FAIL if d.nose_laden > lim else OK,
            f"Nose load {_kg(d.nose_laden)}: legal maximum {_kg(lim)}. {text}".strip())
    elif kind == "nose_guidance" and d.coupling == "Gooseneck":
        add(INFO, "The profile's nose load guidance is for ball couplings; a gooseneck's pin weight is checked "
                  "separately.")
    elif kind == "nose_guidance":
        f = d.nose_laden / d.laden_mass if d.laden_mass else 0.0
        lo, hi = rule["min_fraction"], rule["max_fraction"]
        ok = lo <= f <= hi
        add(OK if ok else WARN,
            f"Nose load {f * 100:.1f} % of the laden mass: guidance {lo * 100:.0f} to {hi * 100:.0f} %. "
            f"{text}".strip())
    elif kind == "nose_above_note":
        if d.nose_laden > rule["kg"]:
            add(INFO, f"Nose load over {_kg(rule['kg'])}: {text}")
    elif kind == "licence":
        comb = tow.gross_mass + d.gross_rating
        for lic in rule["licences"]:
            for cond in lic["any_of"]:
                ok = True
                if "trailer_max_kg" in cond and d.gross_rating > cond["trailer_max_kg"]:
                    ok = False
                if "combination_max_kg" in cond and comb > cond["combination_max_kg"]:
                    ok = False
                if "combination_min_kg" in cond and comb <= cond["combination_min_kg"]:
                    ok = False
                if ok:
                    add(INFO, f"Licence needed: {lic['name']} (trailer {_kg(d.gross_rating)}, car and "
                              f"trailer together {_kg(comb)}). {lic.get('text', '')}".strip())
                    return out
        add(WARN, f"Trailer {_kg(d.gross_rating)}, together {_kg(comb)}: beyond the car licences "
                  f"listed. {rule.get('beyond', '')}".strip())
    elif kind == "securing":
        g = 9.81
        m = d.body_mass
        parts = [f"{k} {rule[k + '_g']} g = {m * g * rule[k + '_g'] / 1000:.1f} kN"
                 for k in ("forward", "sideways", "rearward") if k + "_g" in rule]
        add(INFO, f"Securing the body and its load ({_kg(m)}) to the chassis: " + ", ".join(parts) + f". {text}".strip())
    elif kind in ("note", "speed"):
        add(INFO, text)
    else:
        add(WARN, f"Unknown rule kind '{kind}' in the profile.")
    return out


def general_checks(d, tow):
    """Checks that hold everywhere: ratings of the trailer, its axles and the car."""
    out = []
    src = "the trailer's and car's own ratings"
    out.append(Finding(FAIL if d.laden_mass > d.gross_rating else OK,
                       f"Laden mass {_kg(d.laden_mass)}: trailer rated {_kg(d.gross_rating)}.",
                       "gross", src))
    for k, a in enumerate(d.axle_loads):
        out.append(Finding(FAIL if a > d.axle_rating else OK,
                           f"Axle {k + 1} load {_kg(a)}: rated {_kg(d.axle_rating)}.", "axle", src))
    if d.nose_laden < 0 or d.nose_unladen < 0:
        out.append(Finding(FAIL, f"The coupling is lifted (nose load laden {_kg(d.nose_laden)}, unladen "
                                 f"{_kg(d.nose_unladen)}): the centre of gravity is behind the axles. "
                                 f"Move the axles back or the weight forward.", "nose_sign", src))
    lim = min(d.coupling_rating, tow.max_nose)
    out.append(Finding(FAIL if d.nose_laden > lim else OK,
                       f"Nose load {_kg(d.nose_laden)}: coupling rated {_kg(d.coupling_rating)}, car "
                       f"rated {_kg(tow.max_nose)}.", "nose_rating", src))
    if d.coupling == "Gooseneck":
        out += gooseneck_checks(d, tow)
    cap = tow.max_unbraked if d.brakes == "None" else tow.max_braked
    out.append(Finding(FAIL if d.gross_rating > cap else OK,
                       f"Trailer {_kg(d.gross_rating)}: the car may tow {_kg(cap)} "
                       f"{'unbraked' if d.brakes == 'None' else 'braked'}.", "towing_limit", src))
    total = d.left + d.right
    if total > 0:
        diff = abs(d.right - d.left) / total * 100
        out.append(Finding(INFO, f"Side balance: left {_kg(d.left)}, right {_kg(d.right)} "
                                 f"({diff:.1f} % difference).", "side", "mass model"))
    return out


#: Gooseneck and fifth-wheel pin weight, share of the trailer's weight.
PIN_SHARE = (0.15, 0.25)
PIN_SRC = ("etrailer.com expert answer, https://www.etrailer.com/question-851939.html (read 2026-12-11): "
           "pin weight 15 to 25 % of the trailer's GVWR")
RAIL_CLEAR = 6 * 25.4
RAIL_SRC = ("etrailer.com expert answer, https://www.etrailer.com/question-765928.html (read 2026-12-11): "
            "6 in between the bed rails and the trailer's nose")


def gooseneck_checks(d, tow):
    """Pin weight share, the neck over the bed rails, the swing past the cab."""
    out = []
    f = d.nose_laden / d.laden_mass if d.laden_mass else 0.0
    lo, hi = PIN_SHARE
    out.append(Finding(OK if lo <= f <= hi else WARN,
                       f"Pin weight {f * 100:.1f} % of the laden mass: guidance {lo * 100:.0f} to {hi * 100:.0f} % "
                       f"for goosenecks.", "pin_share", PIN_SRC, "retailer guidance"))
    if tow.bed_rail_height > 0 and d.neck_underside > 0:
        gap = d.neck_underside - tow.bed_rail_height
        out.append(Finding(OK if gap >= RAIL_CLEAR else WARN,
                           f"Neck {gap:.0f} mm over the truck's bed rails; about 6 in (152 mm) advised, more when "
                           f"the road or the hitch tilts.", "bed_rails", RAIL_SRC, "retailer guidance"))
    if tow.cab_to_pin > 0 and d.swing > 0:
        out.append(Finding(OK if d.swing < tow.cab_to_pin else WARN,
                           f"In a sharp turn the trailer's front corners swing {d.swing:.0f} mm from the pin; the "
                           f"cab is {tow.cab_to_pin:.0f} mm from it.", "cab_swing", "geometry (a 90 degree turn)",
                           "computed"))
    return out


def evaluate(profile, d, tow):
    """All findings for a design under a profile, worst first."""
    out = general_checks(d, tow)
    for rule in profile.rules:
        out.extend(check_rule(rule, d, tow))
    out.sort(key=lambda f: LEVEL_ORDER.get(f.level, 9))
    return out
