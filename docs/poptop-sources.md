# Sources: the lifting roof (B1, level pop-top)

Used by `poptop.py`, the pop-top presets in `tinyhouse.py` and the canvas
in `materials.py`. Read 2026-12-12. "checked" = read on the page or data
sheet; "search summary" = seen only in a search result.

## What makers build (from the surveys in docs/makers/)

| Maker, model | Figures | Where |
|---|---|---|
| Van Shop Mikami CORO (Japan, kei class) | 3400 x 1470 x 1905 mm; inside 1425 mm, 1825 mm with the roof raised; horizontal-lift pop-top; 450 to 550 kg | japan-asia.md (camphack, JAF Mate; checked) |
| Hunter Nature NTR 4X (Turkey) | electric pop-up roof, scissors and pneumatic cylinders, +45 cm; 258 cm closed, 294 cm open | europe.md (Promobil; checked) |
| Crawler TRC 428 (Turkey) | 4.28 x 1.90 (or 2.50) x 2.18 m, riveted aluminium box, pop-top, 750 to 930 kg | europe.md (Promobil; checked) |
| Safari Condo Alto R (Canada) | rigid roof raised electrically, "a pair of electric linear actuators" (search summary); 82 in (2.08 m) inside raised (checked, safaricondo.com) | north-america.md |
| Lifestyle Iconn E4, Zone RV Expedition (Australia) | 2640 / 3040 mm and 2610 / 3160 mm travel / raised | australia-new-zealand.md |
| Lidu Aquila 360 (China) | 2245 mm, 2745 mm raised; electric, fabric walls | japan-asia.md |

So lifts of 400 to 550 mm; the presets use 450 mm.

## Parts

| What | Figure | Source | Status |
|---|---|---|---|
| Gas strut, 22 mm tube, 10 mm rod | stroke up to 495 mm; force 100 to 1200 N; extended length thread to thread 2 x stroke + 52 mm (98 to 248 mm stroke), + about 58 mm from 295 mm (e.g. 948 mm for 445 mm stroke) | Suspa type 16-4, https://suspa.com/global/products/gas-struts/gas-struts-type-16-4 | checked |
| Linear actuator, 12 V | built-in (retracted) length 200 mm + stroke under 300 mm, 250 mm + stroke from 300 mm; strokes 100 to 999 mm; push up to 500 to 10 000 N by spindle and gear | LINAK LA36 data sheet 2013.12, https://media.distrelec.com/Web/Downloads/_e/ng/linear_actuator_la36_data_sheet_eng.pdf | checked (another copy gives 188 / 238 mm: search summary) |
| Linear actuator, small | retracted stroke + 5.51 in; 35 to 150 lb dynamic | Progressive Automations PA-14P sheet | checked; not used |
| Acrylic canvas | 290 g/m2, 0.60 mm thick (+/-5 %), so 483 kg/m3 | Dickson Orchestra, https://dickson-constant.com/en/orchestra-lin-8904.html | checked |
| Polyester tent fabric | 180 to 240 g/m2 (walls 180 to 190, roofs 240); thickness not given | TenCate All Season Touring sheet (esvocampingshop.com PDF) | checked; not used |
| Van pop-up roof | fibreglass sheets on foam in a PVC frame; 141 mm closed, 1080 mm open; 100 % polyester canvas | Lippert Fiocco sell sheet (Lippert Europe) | checked |
| Van pop-up roof | 195 to 245 cm headroom open | Reimo VW T5/T6 superflat | checked |

## Not found (estimates in the model, marked)

- Roof panel build-up and mass of any caravan pop-top: the model uses a
  1 mm aluminium skin, 30 mm foam in a 30 mm timber edge frame and a 4 mm
  plywood ceiling (about 53 kg on the kei preset).
- Actuator cross-section and mass; strut and scissor masses.
- Scissor geometry (arm length, pivots); the model sets the arms to 60
  degrees raised.
- Skirt depth, seal gap, how the fabric folds for travel.
- Rules on pop-tops: none found. The standing height is a design target
  (StandingHeight), not a rule.
