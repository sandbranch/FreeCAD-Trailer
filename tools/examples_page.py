"""Write the examples page from tests/out/examples/examples.json.

Crops the FreeCAD renders, draws each example's sheet layout, and writes
tests/out/examples/site/index.html with its pictures beside it.
"""
import html
import re
import json
import os
import sys

from PIL import Image, ImageChops

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
SRC = os.path.join(ROOT, "tests", "out", "examples")
OUT = os.path.join(SRC, "site")
os.makedirs(OUT, exist_ok=True)

from freecad.trailer import chassis as C  # noqa: E402
from freecad.trailer import sheets as S  # noqa: E402
from freecad.trailer import teardrop as T  # noqa: E402

E = html.escape
data = json.load(open(os.path.join(SRC, "examples.json")))


def crop(name, pad=30):
    im = Image.open(os.path.join(SRC, name)).convert("RGB")
    bg = Image.new("RGB", im.size, (255, 255, 255))
    box = ImageChops.difference(im, bg).getbbox()
    if box:
        im = im.crop((max(0, box[0] - pad), max(0, box[1] - pad),
                      min(im.width, box[2] + pad), min(im.height, box[3] + pad)))
    out = name.replace(".png", ".webp")
    im.save(os.path.join(OUT, out), "WEBP", quality=88)
    return out, im.width, im.height


def layout_svg(m, size):
    sw, sl = T.SHEET_SIZES[size]
    sh, _big = S.nest(m.flat, sw, sl)
    rows = {}
    for s in sh:
        rows.setdefault((s.material, s.thickness), []).append(s)
    gap, rowgap, head = 120, 420, 260
    width = max(len(r) for r in rows.values()) * (sw + gap)
    height = len(rows) * (sl + rowgap + head)
    parts = []
    y = 0
    fills = {"birch_plywood": "var(--birch)", "spruce_plywood": "var(--spruce)"}
    for (mat, t), row in rows.items():
        parts.append(f'<text x="0" y="{y + 190}" class="sl">{E(mat.replace("_", " "))}, {t:g} mm: '
                     f'{len(row)} sheet{"s" if len(row) > 1 else ""}</text>')
        y += head
        for k, s in enumerate(row):
            x = k * (sw + gap)
            parts.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{sw:.0f}" height="{sl:.0f}" class="sheet"/>')
            for p in s.parts:
                pts = " ".join(f"{x + a:.0f},{y + sl - b:.0f}" for a, b in p.outline)
                d = f"M{pts}Z"
                for h in p.holes:
                    d += " M" + " ".join(f"{x + a:.0f},{y + sl - b:.0f}" for a, b in h) + "Z"
                d = d.replace(" ", " L").replace("ML", "M").replace("Z L", "Z ")
                parts.append(f'<path d="{d}" fill="{fills.get(mat, "var(--birch)")}" '
                             f'fill-rule="evenodd" class="part"><title>{E(p.name)}</title></path>')
        y += sl + rowgap
    return (f'<svg viewBox="-20 0 {width + 40:.0f} {height:.0f}" class="layout" role="img" '
            f'aria-label="Sheet layout">{"".join(parts)}</svg>')


# Rebuild the pure models for the layouts (same values as examples_gui.py).
spec_globals = {}
src = open(os.path.join(ROOT, "tools", "examples_gui.py")).read()
start = src.index("IN = 25.4")
end = src.index("try:\n    sys.path.insert")
exec(src[start:end], spec_globals)
EXAMPLES = {e["id"]: e for e in spec_globals["EXAMPLES"]}

CH_MAP = {"BoxLength": "box_length", "BoxWidth": "box_width", "AxleRating": "axle_rating",
          "GrossRating": "gross_rating", "Brakes": "brakes", "WheelDiameter": "wheel_diameter",
          "WheelWidth": "wheel_width"}


def pure_model(ex_id):
    ex = EXAMPLES[ex_id]
    cp = C.ChassisParams(**{CH_MAP[k]: v for k, v in ex["chassis"].items()})
    p = T.TeardropParams()
    fields = {prop: f for prop, f, *_ in TD_PROPS if f}
    enums = {prop: f for prop, f, *_ in TD_ENUMS}
    for k, v in ex["body"].items():
        if k == "ProfilePoints":
            p.profile = list(v)
        elif k in fields:
            setattr(p, fields[k], v)
        elif k in enums:
            setattr(p, enums[k], v)
    return T.build(p, cp, C.build(cp).wheels), p


# The property tables, without importing FreeCAD.
tsrc = open(os.path.join(ROOT, "freecad", "trailer", "teardrop_feature.py")).read()
g = {"T": T}
exec(tsrc[tsrc.index("TD_PROPS = ["):tsrc.index("COLOURS = {")], g)
TD_PROPS, TD_ENUMS = g["TD_PROPS"], g["ENUMS"]

LEVEL = {"fail": "Fail", "warn": "Warning"}
COUNTRY = {"SE": "Sweden", "DE": "Germany", "GB": "Great Britain", "AU-NSW": "New South Wales",
           "US-CA": "California"}


def bar_rows(items, unit="kg", total=None, accent=None):
    top = max(v for _n, v in items) or 1
    out = []
    for n, v in items:
        cls = ' class="acc"' if accent and n in accent else ""
        out.append(f'<div class="br"><span class="bn">{E(n)}</span><span class="bt"><i{cls} '
                   f'style="width:{v / top * 100:.1f}%"></i></span><span class="bv">{v:.0f} {unit}</span></div>')
    return "".join(out)


cards = []
for ex in data:
    imgs = {k: crop(f"{ex['id']}_{k}.png") for k in ("3d", "xray", "camp", "side")}
    m, p = pure_model(ex["id"])
    body_items = sorted(ex["body_items"], key=lambda r: -r[1])
    findings = [f for f in ex["body_findings"] if f[0] in ("ok",)]
    chips = []
    for c in ex["countries"]:
        lvl = "fail" if c["fail"] else ("warn" if c["warn"] else "ok")
        word = {"fail": "fails", "warn": "warning", "ok": "passes"}[lvl]
        note = "".join(f"<li>{E(n.split(': ', 1)[1])}</li>" for n in c["notes"])
        chips.append(f'<div class="cc {lvl}"><b>{E(COUNTRY.get(c["id"], c["name"]))}</b>'
                     f'<span>{word}</span>{"<ul>" + note + "</ul>" if note else ""}</div>')
    sheets = ", ".join(f"{n} of {mat.replace('_', ' ')} {t:g} mm" for mat, t, n in ex["sheets"])
    book = "".join(f"<li>{E(t)}</li>" for _l, t, _s in findings)
    figs = [
        ("Empty", f"{ex['unladen']:.0f} kg"),
        ("Loaded", f"{ex['laden']:.0f} kg"),
        ("Nose load", f"{ex['nose']:.0f} kg"),
        ("Size", f"{ex['length'] / 1000:.2f} x {ex['width'] / 1000:.2f} x {ex['height'] / 1000:.2f} m"),
    ]
    fig_html = "".join(f'<div class="fg"><span>{E(a)}</span><b>{E(b)}</b></div>' for a, b in figs)
    pics = "".join(
        f'<figure><img src="{f}" width="{w}" height="{h}" alt="{E(cap)}" loading="lazy">'
        f'<figcaption>{E(cap)}</figcaption></figure>'
        for (f, w, h), cap in [(imgs["3d"], "Travel"), (imgs["camp"], "Camp: hatch open on its gas struts"),
                               (imgs["xray"], "X-ray: framing through the left side"),
                               (imgs["side"], "Side view")])
    payload = ", ".join(f"{n.split(',')[0][:1].lower()}{n.split(',')[0][1:]} {kg} kg" for n, kg in ex["payload"])
    cards.append(f'''
<section class="ex band" id="{E(ex['id'])}">
 <div class="wrap">
  <h2>{E(ex['title'])}</h2>
  <p class="lede">{E(ex['text'])}</p>
  <div class="figs">{fig_html}</div>
  <div class="pics">{pics}</div>
  <div class="cols">
   <div>
    <h3>Body {ex['body_mass']:.0f} kg, by part</h3>
    {bar_rows(body_items)}
    <p class="small">Chassis frame {ex['groups']['chassis frame']:.0f} kg, axle and wheels
    {ex['groups']['running gear']:.0f} kg and fittings {ex['groups']['fittings']:.0f} kg come on top
    (the last two are placeholders). Payload: {E(payload)}.</p>
   </div>
   <div>
    <h3>Axle placed for an 8 % nose load</h3>
    <p>{ex['axle_x']:.0f} mm behind the ball; {ex['axle_load']:.0f} kg on the axle, rated
    {ex['gross']:.0f} kg{', overrun brakes' if ex['brakes'] != 'None' else ', no brakes'}.</p>
    <h3>The book's own checks</h3>
    <ul class="ok">{book}</ul>
    <h3>Cutting plan</h3>
    <p>{E(sheets)}, on {E(ex['sheet_size'])} sheets. {ex['spars']} spars, {ex['posts']} posts a wall.</p>
   </div>
  </div>
  <h3>Checked against five rule sets</h3>
  <div class="cgrid">{''.join(chips)}</div>
  <details><summary>Sheet layout</summary>{layout_svg(m, ex['sheet_size'])}</details>
  <details><summary>Full report from the check</summary><pre>{E(ex['report'])}</pre></details>
 </div>
</section>''')

# ------------------------------------------------------------ tiny houses
houses = []
hpath = os.path.join(SRC, "houses.json")
if os.path.exists(hpath):
    houses = json.load(open(hpath))
LV = {"fail": "fail", "warn": "warn", "info": "info", "ok": "ok"}
house_cards = []
for ex in houses:
    imgs = {k: crop(f"{ex['id']}_{k}.png") for k in ("3d", "right", "xray", "side")
            if os.path.exists(os.path.join(SRC, f"{ex['id']}_{k}.png"))}
    if ex.get("camp") and os.path.exists(os.path.join(SRC, f"{ex['id']}_camp.png")):
        imgs["camp"] = crop(f"{ex['id']}_camp.png")
    goose = ex.get("coupling") == "Gooseneck"
    pin = "Pin weight" if goose else "Nose load"
    comps = sorted(((k, v) for k, v in ex["components"].items() if v >= 1), key=lambda r: -r[1])
    eq = [(re.sub(r"\d{3}$", "", n), m) for n, m, _c, _s in ex["equipment"]]  # FreeCAD's label suffix
    holds = sum(c for _n, _m, c, _s in ex["equipment"])
    inside = [(re.sub(r"\d{3}$", "", n), m) for n, _k, m, _f in ex.get("interior", [])]
    inside_html = (f"<h3>Fitted parts</h3>{bar_rows(inside)}" if inside else "")
    zones = [ln.strip() for ln in ex["report"].splitlines() if " zone of " in ln]
    if zones:
        clear_txt = ("The interference check found no overlaps. The clearance check found: "
                     + "; ".join(zones) + ".")
    else:
        clear_txt = "The interference and clearance checks found nothing in anything."
    chips = []
    for c in ex["countries"]:
        lvl = "fail" if c["fail"] else ("warn" if c["warn"] else "ok")
        word = {"fail": "fails", "warn": "warning", "ok": "passes"}[lvl]
        note = "".join(f"<li>{E(n.split(': ', 1)[1])}</li>" for n in c["notes"])
        chips.append(f'<div class="cc {lvl}"><b>{E(COUNTRY.get(c["id"], c["name"]))}</b>'
                     f'<span>{word}</span>{"<ul>" + note + "</ul>" if note else ""}</div>')
    stack = "".join(f"<li><span>{E(ln.split(': ')[0])}</span><b>{E(ln.split(': ')[1])}</b></li>"
                    for ln in ex["stack"].splitlines())
    finds = "".join(f'<li class="{LV.get(lv, "info")}">{E(t)}</li>' for lv, t, _src in ex["findings"])
    figs = [("Empty", f"{ex['unladen']:.0f} kg"), ("Loaded", f"{ex['laden']:.0f} kg"),
            (pin, f"{ex['nose']:.0f} kg"),
            ("Size", f"{ex['length'] / 1000:.2f} x {ex['width'] / 1000:.2f} x {ex['height'] / 1000:.2f} m")]
    fig_html = "".join(f'<div class="fg"><span>{E(a)}</span><b>{E(b)}</b></div>' for a, b in figs)
    pics = "".join(
        f'<figure><img src="{f}" width="{w}" height="{h}" alt="{E(cap)}" loading="lazy">'
        f'<figcaption>{E(cap)}</figcaption></figure>'
        for (f, w, h), cap in [(imgs[k], c) for k, c in
                               (("3d", "Front and left side"), ("right", "Rear and the door side"),
                                ("camp", "Camp: roof raised, folded parts down or up"),
                                ("xray", "X-ray: framing, loft and equipment"), ("side", "Side view"))
                               if k in imgs])
    house_cards.append(f'''
<section class="ex band" id="{E(ex['id'])}">
 <div class="wrap">
  <h2>{E(ex['title'])}</h2>
  <p class="lede">{E(ex['text'])}</p>
  <div class="figs">{fig_html}</div>
  <div class="pics">{pics}</div>
  <div class="cols">
   <div>
    <h3>House {ex['house_mass']:.0f} kg, by layer</h3>
    {bar_rows([(c.capitalize(), v) for c, v in comps])}
    <h3>Equipment from the catalogue</h3>
    {bar_rows(eq)}
    {inside_html}
    <p class="small">Empty masses from makers' data (docs/catalogue-sources.md); water counts as
    payload ({holds:.0f} kg here). Chassis frame {ex['groups'].get('chassis frame', 0):.0f} kg; running gear and
    fittings are placeholders.</p>
   </div>
   <div>
    <h3>Height stack-up</h3>
    <ul class="stack">{stack}</ul>
    <h3>Axles placed for a {ex.get('nose_target', 12):.0f} % {pin.lower()}</h3>
    <p>{ex['axles']} axles centred {ex['axle_x']:.0f} mm behind the {'pin' if goose else 'ball'}, {ex['axle_load']:.0f} kg each
    (rated {ex['axle_rating']:.0f} kg). The wheel wells, the door and the equipment were placed after the
    axles. {E(clear_txt)}</p>
    <h3>The house's own checks</h3>
    <ul class="fl">{finds}</ul>
   </div>
  </div>
  <h3>Checked against five rule sets</h3>
  <div class="cgrid">{''.join(chips)}</div>
  <details><summary>Bill of materials</summary><pre>{E(chr(10).join(ex['bill']))}</pre></details>
  <details><summary>Full report from the check</summary><pre>{E(ex['report'])}</pre></details>
 </div>
</section>''')

mass_rows = bar_rows([(e["title"], e["unladen"]) for e in data])
house_rows = bar_rows([(e["title"], e["unladen"]) for e in houses]) if houses else ""
nav = "".join(f'<a href="#{E(e["id"])}">{E(e["title"])}</a>' for e in data + houses)
hero, hw, hh = crop("book_camp.png", 10)

page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Trailer examples: teardrops, pop-tops and tiny houses</title>
<meta name="claude:search" content="A gallery of four example teardrop trailers, two pop-top caravans and eight tiny houses on wheels designed in the FreeCAD Trailer workbench, each rendered in 3D with the hatch open, an X-ray of the framing and a side view. Every example lists its mass by part, nose and axle loads, the plywood cutting plan and how it fares against trailer rules in Sweden, Germany, Great Britain, New South Wales and California. Like a product catalogue page or a build log.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Barlow:wght@400;600&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#12161f);--ink:light-dark(#17202e,#e9edf3);--mute:light-dark(#566173,#a6b0bf);
--blue:#2e3d5c;--birch:light-dark(#e2c48f,#b8955a);--spruce:light-dark(#c9d7a8,#7f9460);--acc:#e8692c;--line:light-dark(#dfe3ea,#2a3242);
--card:light-dark(#f4f6f9,#1a2030);--ok:light-dark(#1f7a4d,#5fd39a);--warn:light-dark(#a05a00,#f0b45a);--fail:light-dark(#b3261e,#ff8a80)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Barlow,system-ui,sans-serif;overflow-x:clip}}
h1,h2,h3{{font-family:"Barlow Condensed",Barlow,sans-serif;line-height:1.05;margin:0}}
h1{{font-size:clamp(36px,6vw,56px)}}h2{{font-size:clamp(30px,4.4vw,44px)}}h3{{font-size:21px;margin:22px 0 8px}}
.band{{padding:clamp(28px,4vw,60px) max(5vw,16px)}}.wrap{{max-width:1240px;margin:0 auto}}
.hero{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);gap:clamp(20px,4vw,56px);align-items:center}}
.hero img{{width:100%;height:auto;mix-blend-mode:multiply}}
@media(prefers-color-scheme:dark){{:root:not([data-theme=light]) .pics img,:root:not([data-theme=light]) .hero img{{background:#fff;border-radius:10px;mix-blend-mode:normal}}}}
:root[data-theme=dark] .pics img,:root[data-theme=dark] .hero img{{background:#fff;border-radius:10px;mix-blend-mode:normal}}
.lede{{font-size:18px;max-width:68ch;color:var(--mute)}}
.hero p{{font-size:18px;max-width:52ch}}
nav{{display:flex;gap:8px 18px;flex-wrap:wrap;margin-top:18px}}nav a{{color:var(--ink);font-weight:600;text-decoration-color:var(--acc);text-underline-offset:4px;min-height:44px;display:inline-flex;align-items:center}}
.cmp{{background:var(--blue);color:#fff}}.cmp h2{{color:#fff}}.cmp .bn,.cmp .bv{{color:#fff}}.cmp .bt{{background:rgba(255,255,255,.14)}}.cmp .bt i{{background:#fff}}
.cmp p{{color:#d5dceb;max-width:70ch}}
.br{{display:grid;grid-template-columns:minmax(0,14em) minmax(0,1fr) 5.5em;gap:10px;align-items:center;margin:5px 0}}
.bn{{font-size:15px}}.bv{{text-align:right;font-variant-numeric:tabular-nums;font-weight:600}}
.bt{{height:14px;background:var(--line);border-radius:7px;overflow:hidden}}.bt i{{display:block;height:100%;background:var(--birch);border-radius:7px}}
.ex{{border-top:1px solid var(--line)}}
.figs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:22px 0}}
.fg span{{display:block;color:var(--mute);font-size:14px}}.fg b{{font-family:"Barlow Condensed",sans-serif;font-size:clamp(26px,3.4vw,36px);font-weight:700}}
.pics{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}}
figure{{margin:0;background:#fff;border-radius:10px;padding:8px;display:flex;flex-direction:column;justify-content:space-between}}
figure img{{width:100%;height:auto;max-height:340px;object-fit:contain}}figcaption{{color:#566173;font-size:14px;padding:4px 6px}}
.cols{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(20px,4vw,48px)}}
.small{{font-size:14px;color:var(--mute)}}ul.ok{{padding-left:1.1em;margin:0}}ul.ok li::marker{{color:var(--ok)}}
.cgrid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:10px}}
.cc{{background:var(--card);border-radius:10px;padding:12px 14px}}.cc b{{display:block;font-size:17px}}
.cc span{{font-weight:600}}.cc.ok span{{color:var(--ok)}}.cc.warn span{{color:var(--warn)}}.cc.fail span{{color:var(--fail)}}
.cc ul{{margin:6px 0 0;padding-left:1.1em;font-size:14px}}
details{{margin-top:16px;border-top:1px solid var(--line);padding-top:10px}}summary{{cursor:pointer;font-weight:600;min-height:44px;display:flex;align-items:center}}
pre{{overflow-x:auto;font-size:13px;background:var(--card);padding:14px;border-radius:10px}}
.layout{{width:100%;height:auto;display:block;margin-top:8px}}.sheet{{fill:none;stroke:var(--mute);stroke-width:6}}.part{{stroke:var(--ink);stroke-width:4}}.sl{{font:600 150px Barlow,sans-serif;fill:var(--ink)}}
footer{{color:var(--mute);font-size:14px}}
ul.stack{{list-style:none;padding:0;margin:0}}ul.stack li{{display:flex;justify-content:space-between;gap:12px;border-bottom:1px solid var(--line);padding:4px 0}}ul.stack b{{font-variant-numeric:tabular-nums}}
ul.fl{{padding-left:1.1em;margin:0}}ul.fl li.ok::marker,ul.fl li.info::marker{{color:var(--ok)}}ul.fl li.warn::marker{{color:var(--warn)}}ul.fl li.fail::marker{{color:var(--fail)}}
.cmp a{{color:#fff}}
@media(max-width:760px){{.hero,.cols{{grid-template-columns:minmax(0,1fr)}}.pics{{grid-template-columns:minmax(0,1fr)}}.br{{grid-template-columns:minmax(0,9em) minmax(0,1fr) 4.6em}}}}
</style></head><body>
<header class="band"><div class="wrap hero">
 <div>
  <h1>Teardrops, pop-tops and tiny houses, drawn, weighed and checked</h1>
  <p>Four teardrops, each a single profile curve on a chassis, and {len(houses)} houses and box caravans built from separate parts, all in the FreeCAD Trailer workbench. It weighs every part, places the axles and checks the result against the rules of five countries and states.</p>
  <nav>{nav}</nav>
 </div>
 <img src="{hero}" width="{hw}" height="{hh}" alt="The book's teardrop with its galley hatch open">
</div></header>
<section class="band cmp"><div class="wrap">
 <h2>Empty weight, chassis included</h2>
 <p>The single-plywood build saves about 50 kg on the same frame; the 10 ft standing-room trailer is the only one rated over 750 kg, so it carries brakes. For comparison, the book's author estimates his own finished trailer at about 635 kg dry, with battery, mattress and hardware these models leave out.</p>
 {mass_rows}
</div></section>
{''.join(cards)}
<section class="band cmp" id="houses"><div class="wrap">
 <h2>Tiny houses and pop-tops, built from parts</h2>
 <p>Each house is a subfloor, two wheel well boxes, four stud walls, a roof (gable, shed, arched or gambrel, with shed dormers on a gable) and a loft with its guard rail, each its own object on a deck trailer or over a gooseneck. They are fitted out from the fitted parts (ladder, ship's ladder or stairs, counters, benches, a fold-down porch, a roof deck) and equipment from a catalogue of real products. The checks include the appendix's ceiling heights and loft area. The same parts with thin walls (battens, foam, an aluminium skin) and a lifting roof make the two box caravans at the end: the roof panel rises level on gas struts or actuators with fabric between, and the check counts it lowered. Empty weight, trailer included:</p>
 {house_rows}
 <p>These are lighter than Morrison's rule of thumb (400 to 600 lb per foot with the trailer, 595 to 893 kg/m), and the check says so: interior walls, most of the furniture, the deck boards and the plumbing are not drawn yet. The tow vehicle is an example heavy pickup (6 800 kg braked towing), not a real model's figures; the caravans are checked behind example small cars, first against Sweden's rules. At 2.58 m over the tyres the houses suit the US 8'6" limit, not Europe's 2.50 to 2.55 m.</p>
</div></section>
{''.join(house_cards)}
<footer class="band"><div class="wrap">
 <p>Built and rendered with FreeCAD 26.3 by <code>tools/make_examples.sh</code> in the FreeCAD-Trailer repository, 2026-12-12. Teardrop defaults and body checks from The Handmade Teardrop Trailer (Berger, 2019); house defaults and checks from the Tiny House Design and Construction Guide (Louche, 2014) and Idiot's Guides: Tiny House (Morrison, 2017); stair, ladder, loft guard, ceiling height and loft area checks from the IRC tiny house appendix (as adopted in New Jersey, California and Washington), ship's ladder and guard rules from IRC R311.7.12 and R312.1 (California R318.7.13 and R321.1), gooseneck pin weight and bed rail guidance from etrailer.com, gas strut and actuator lengths from Suspa's and LINAK's data sheets, pop-top sizes from the makers' figures in the surveys, and stove clearances from NFPA 211 as published by the Maine Fire Marshal; rules from the researched profiles, each with its source in the full report. The checks are a design aid, not an approval: that stays with the inspection in each country. Running gear and fittings are placeholders: 50 kg an axle and 20 kg on the teardrops, 120 kg an axle and 40 kg on the houses, 50 to 80 kg an axle on the caravans.</p>
</div></footer>
</body></html>
'''
open(os.path.join(OUT, "index.html"), "w").write(page)
print("wrote", os.path.join(OUT, "index.html"), len(page))
