# Sources: parts catalogue (masses and sizes of real products)

Real products behind the mass item presets of the trailer core: batteries,
fridges, tanks, gas, solar, windows, vents, bedding, toilets, heaters,
running gear, cooking and tiny house items. Collected 2026-12-11. Closes the
gap noted in [systems-sources.md](systems-sources.md) (battery, solar and
tank masses need data sheets).

Presets take the generic Key and Label; the maker and model are kept here
only as the source, never as the preset name.

Status meanings:

- **checked**: the number was read on the page or PDF at the Source URL on
  2026-12-11. "Shop" in the Note means the page is a retailer, not the maker.
- **search summary**: the number came only from a search result snippet;
  the page itself was not read (blocked, or the number was not on the
  fetched page). Treat as a lead, not a fact.
- **not found**: no source gave it; never guessed.

Dimensions are mm, L x W x H unless the Note gives another order. Imperial
values were converted at 25.4 mm/in and 0.4536 kg/lb; the Note keeps the
original. "Mass" is the empty product (no water, gas or fuel) unless the
Note says otherwise.

## 1. Batteries

| Key | Label | Example product | Mass kg | Dimensions mm (L x W x H) | Rating/capacity | Source URL | Status | Note |
|---|---|---|---|---|---|---|---|---|
| lifepo4_12v_100ah_a | LiFePO4 battery 12.8 V 100 Ah | Victron Energy LiFePO4 Battery 12,8V/100Ah Smart | 14 | 321 x 152 x 197 | 12.8 V, 100 Ah | https://www.victronenergy.com/upload/documents/Datasheet-12,8-&-25,6-Volt-Lithium-Iron-Phosphate-Batteries-Smart-EN.pdf | checked | Sheet gives H x W x D 197 x 321 x 152. The "EN" file served German text. Shops list 14 to 15.4 kg |
| lifepo4_12v_100ah_b | LiFePO4 battery 12 V 100 Ah, group 27/31 case | Battle Born BB10012 | 14.1 | 324 x 174 x 227 | 12 V, 100 Ah | https://battlebornbatteries.com/cdn/shop/files/BB10012_Data_Sheet.pdf | checked | 31 lb; 12.76 x 6.86 x 8.95 in |
| agm_12v_100ah_a | AGM battery 12 V 100 Ah, deep cycle | Victron AGM Super Cycle BAT412110081 | 26 | 260 x 168 x 215 | 12 V, 100 Ah (C20), 90 Ah (C10) | https://www.victronenergy.com/upload/documents/Datasheet-AGM-Super-Cycle-battery-EN.pdf | checked | Maker says smaller and lighter than its standard deep cycle AGM |
| agm_12v_110ah_b | AGM battery 12 V 110 Ah, deep cycle | Victron AGM Deep Cycle BAT412101084 | 32 | 330 x 171 x 220 | 12 V, 110 Ah (C20) | https://www.victronenergy.com/upload/documents/Datasheet-GEL-and-AGM-Batteries-EN.pdf | checked | No 100 Ah size in this range; the 90 Ah (BAT412800084) is 27 kg, 350 x 167 x 183 |

## 2. Compressor fridges and cool boxes, 12 V

| Key | Label | Example product | Mass kg | Dimensions mm (L x W x H) | Rating/capacity | Source URL | Status | Note |
|---|---|---|---|---|---|---|---|---|
| coolbox_compressor_45l_a | Portable compressor cool box, about 45 l | Dometic CFX3 45 (SKU 9620009573) | 19.4 | 694 x 398 x 476 | 46 l, 12/24 V DC, 100 to 240 V AC | https://www.dometic.com/en/product/dometic-cfx3-45-9620009573 | checked | Page gives W 398 x H 476 x D 694. Other Dometic SKUs of the same box are listed at 18.7 kg (search summary) |
| coolbox_compressor_40l_b | Portable compressor chest fridge/freezer, 40 l | Engel MT-V45F (MT45F-G4D-V) | 24 | 648 x 364 x 508 | 40 l | https://www.mygenerator.com.au/assets/images/resource/pdf/Engel_MT-V45F_Product_Card.pdf | checked | Engel product card hosted by an AU shop. Handles add 120 mm to the width |
| fridge_builtin_compressor_45l | Built-in compressor fridge with ice box, about 45 l | Dometic CoolMatic CRX 50 (CRX0050) | 17 | 500 x 380 x 534 | 45 l total (41.2 l + 4.4 l freezer), 12/24 V | https://media.dometic.com/externalassets/dometic-coolmatic-crx-50-s_76329.pdf | checked | Manual, technical data. Depth 500, width 380, height 534 from the dimension figure (fig. c) |

## 3. Water tanks and containers

| Key | Label | Example product | Mass kg | Dimensions mm (L x W x H) | Rating/capacity | Source URL | Status | Note |
|---|---|---|---|---|---|---|---|---|
| water_tank_40l_flat | Fresh water tank, flat upright, 40 l, polyethylene | Front Runner Upright Water Tank Flat (CR0874) | 8.46 | 1260 x 65 x 550 | 40 l | https://www.dometic.com/en/product/front-runner-upright-water-tank-flat?geo-redirect=off | checked | Only 65 mm thick; heavy for its volume. Page does not say empty or with fittings |
| water_tank_60l_rigid | Fresh water tank, rigid, 60 l, mMPE | Vetus WTANK60C | not found | 682 x 362 x 364 | 60 l | https://webshop.vetus.com/en/product/wtank60c-fresh-water-tank | checked | Dimensions checked; mass not on the page nor in the manual (7 mm wall) |
| water_tank_60l_underbody | Fresh water tank, underbody, about 60 l, HDPE | Camec 59 litre water tank | 3.85 | 865 x 190 x 490 | 59 l | https://www.mygenerator.com.au/product/camec-59-litre-water-tank | checked | Shop (AU) |
| water_tank_100l | Fresh water tank, rigid, 100 l, plastic | Can rigid fresh water tank, 100 l high profile | 5.4 | 910 x 300 x 410 | 100 l | https://www.asap-supplies.com/products/can-rigid-fresh-water-tank-100-litre-high-profile-91-x-30-x-41cm-9-97026 | checked | Shop (UK) |
| jerrycan_20l | Jerrycan 20 l, rigid food grade plastic | ICRC relief item spec HCONJCANP20 | 1 | not found | 20 l | https://itemscatalogue.redcross.int/relief--4/household--8/household-equipment-kits-and-sets--53/jerrycan-plastic-rigid--HCONJCAN01.aspx | checked | Specification: 1 kg plus or minus 5 %. Not a single maker's product |

## 4. Gas cylinders (propane)

Diameter x height given as "D x H". Gas mass is the rated fill.

| Key | Label | Example product | Mass kg | Dimensions mm (L x W x H) | Rating/capacity | Source URL | Status | Note |
|---|---|---|---|---|---|---|---|---|
| propane_steel_11kg_a | Propane cylinder, steel, 11 kg (Sweden P11) | AGA P11 | 14.8 tare | D 300 x H 605 | 11 kg gas, 26.2 l; full about 25.8 kg | https://caravanclub.se/content/uploads/Information-fr%C3%A5n-AGA-L%C3%A4r-dig-hantera-Gasol.pdf | checked | AGA leaflet, table "Gasolflaskor, mått och vikt"; values marked "ca" |
| propane_steel_11kg_b | Propane cylinder, steel, 11 kg (Norway) | AGA Stål H-11 kg (Circle K Norway) | 14 tare | D 300 x H 590 | 11 kg gas; full 25 kg | https://circlek.no/media-assets/uploads/2025-04/Flaskeoversikt%20propan%202025_NO.pdf | checked | Linde Gas AS overview 03.2025, "approximate" |
| propane_steel_5kg | Propane cylinder, steel, 5 kg (Germany) | Westfalen 5 kg Pfandflasche | 8 tare | D 230 x H 480 | 5 kg gas | https://westfalen.com/fileadmin/user_upload/Westfalen_Din-lang_Volle-Kraft.pdf | search summary | PDF refused automated fetch (404). A shop lists a 5 kg cylinder at 12 kg full (toom.de), consistent with about 7 kg tare |
| propane_steel_6kg_uk | Propane cylinder, steel, 6 kg (UK) | Calor 6 kg propane | 7.3 to 10.9 tare | D 256 x H 495 | 6 kg gas; full 15 to 17 kg | https://shop.calor.co.uk/6kg-propane-gas-bottle.html | checked | Maker gives a range; the exact tare is on the valve disc |
| propane_composite_5kg_a | Propane cylinder, composite, 5 kg | AGA Komp. H-5 kg (Norway) | 3.8 tare | D 310 x H 390 | 5 kg gas; full 8.8 kg | https://circlek.no/media-assets/uploads/2025-04/Flaskeoversikt%20propan%202025_NO.pdf | checked | |
| propane_composite_5kg_b | Propane cylinder, composite, 5 kg (Sweden PC5) | AGA PC5 | 4.6 tare | D 305 x H 395 | 5 kg gas, 12.2 l; full 9.6 kg | https://caravanclub.se/content/uploads/Information-fr%C3%A5n-AGA-L%C3%A4r-dig-hantera-Gasol.pdf | checked | Older AGA leaflet; differs from the 3.8 kg in the 2025 Norwegian list |
| propane_composite_10kg_a | Propane cylinder, composite, 10 kg | AGA Komp. H-10 kg (Norway) | 5.3 tare | D 310 x H 590 | 10 kg gas; full 15.3 kg | https://circlek.no/media-assets/uploads/2025-04/Flaskeoversikt%20propan%202025_NO.pdf | checked | Swedish PC10 in the AGA leaflet: 6.7 kg tare, D 305 x H 590 |
| propane_composite_10kg_b | Propane cylinder, composite, 22 lb (10 kg) | Hexagon Ragasco 22 lb (Worthington) | 5.0 without valve; 5.44 with OPD valve | D 305 x H 571 | 22 lb (10 kg) propane | https://buildingproducts.worthingtonenterprises.com/docs/default-source/default-document-library/went_ragasco_specsheet_08142025.pdf | checked | 12 lb tare with valve. Metric table labels propane capacity "L" but the values are kg |
| propane_steel_20lb_us | Propane cylinder, steel, US 20 lb | Worthington steel portable 20 lb | 7.53 tare | D 312 x H 437 | 20 lb (9.07 kg) propane, 4.7 gal; DOT-4BA240 | https://buildingproducts.worthingtonenterprises.com/docs/default-source/default-document-library/went_portable_comp_sheet_03142025.pdf | checked | 16.6 lb tare, 17.2 in high, 12.3 in diameter |

## 5. Solar panels

| Key | Label | Example product | Mass kg | Dimensions mm (L x W x H) | Rating/capacity | Source URL | Status | Note |
|---|---|---|---|---|---|---|---|---|
| solar_rigid_100w_a | Solar panel, rigid glass and aluminium frame, 100 W | Renogy RNG-100D-SS (V2.1) | 6.5 | 1076 x 509 x 35 | 100 W | https://uk.renogy.com/cdn/shop/files/RNG-100D-SS_V2.1.pdf | checked | 14.3 lb. Other revisions: 6.4 to 6.6 kg (search summary) |
| solar_rigid_95w_b | Solar panel, rigid, 95 W | Victron BlueSolar 95W-30 cells Mono (SPM040953003) | 5.4 | 770 x 668 x 30 | 95 W | https://www.victronenergy.com/upload/documents/Datasheet-BlueSolar-Monocrystalline-Panels-current-models-EN.pdf | checked | No 100 W in the current range; the 130 W (SPM041303603) is 7.10 kg, 1020 x 668 x 30 |
| solar_flexible_100w | Solar panel, flexible, 100 W | Renogy RNG-100DB-H G3 | 2.4 | 1093 x 582 x 3 | 100 W | https://uk.renogy.com/cdn/shop/files/RNG-100DB-H-G3_20Datashhet.pdf | checked | 5.3 lb. An older revision lists 1.9 kg, 1219 x 549 x 2 (search summary) |

## 6. Windows and doors

Window dimensions are the outer frame; the depth through the wall is not
given (it depends on wall thickness).

| Key | Label | Example product | Mass kg | Dimensions mm (L x W x H) | Rating/capacity | Source URL | Status | Note |
|---|---|---|---|---|---|---|---|---|
| window_hinged_700x450 | Caravan window, top-hung, acrylic double glazed, 700 x 450 | Dometic S4 (SKU 9104115558) | 6.5 | 745 x not found x 481 | ordered size 700 x 450 | https://www.dometic.com/en/product/dometic-s4-9104115558 | checked | Page lists every S4 size; 700 x 500 is 7.0 kg |
| window_hinged_900x500 | Caravan window, top-hung, acrylic double glazed, 900 x 500 | Dometic S4 (SKU 9104115570) | 8.4 | 948 x not found x 531 | ordered size 900 x 500 | https://www.dometic.com/en/product/dometic-s4-9104115558 | checked | Same page, variant list. 500 x 450 is 4.8 kg; 1450 x 600 is 14.9 kg |
| door_caravan_light | Caravan entry door, light | Dometic CaraD 400F (9104115743) | 12.5 | 620 x not found x 1806 | | https://www.dometic.com/en/product/dometic-carad-400f-door-9104115743 | checked | Width 619.5, height 1805.5 |
| door_caravan_framed | Caravan entry door, aluminium, 1850 | Dometic CaraD 1850 LH (9104114672) | 24.5 | 653 x not found x 1870 | | https://www.dometic.com/en/product/dometic-carad-door-9104114672 | checked | |
| door_teardrop_26x36in | Teardrop entry door with window, 26 x 36 in | Lippert Challenger 805 | 18.1 shipping | 991 x 737 x 51 | opening 660 x 914 (26 x 36 in) | https://www.lippert.com/challenger-805-teardrop-trailer-entry-door-with-window-26in-x-36in-left-hinge-black-v000759543 | checked | Only a 40 lb shipping weight is given; net mass not found. Item 39 x 29 x 2 in |

## 7. Roof vents and hatches

| Key | Label | Example product | Mass kg | Dimensions mm (L x W x H) | Rating/capacity | Source URL | Status | Note |
|---|---|---|---|---|---|---|---|---|
| roof_hatch_400x400_a | Roof skylight hatch 400 x 400, no fan | Dometic Mini Heki FL (43 to 60 mm roof) | 3.3 | 535 x 520 x not found | 400 x 400 opening | https://www.dometic.com/en/product/dometic-mini-heki-fl-9620008618 | checked | |
| roof_hatch_400x400_b | Roof vent 40 x 40 cm, manual | Fiamma Vent 40 | 2.8 | 455 x 455 x not found | 400 x 400 opening, roof 30 to 50 mm | https://fiamma.it/virtual-tour/wp-content/uploads/2023/02/Vent_EN.pdf | checked | Outer size from the drawing |
| roof_fan_14in_a | Roof fan vent 14 x 14 in | Dometic Fan-Tastic Model 3350 (9108879210) | 5.13 | 419 x 419 x 241 | 14 x 14 in (356 mm) opening | https://www.dometic.com/en/product/fan-tastic-model-3350-vent-fan-9108879210 | checked | |
| roof_fan_14in_b | Roof fan vent 14 x 14 in with cover | MaxxAir MaxxFan Deluxe 00-07500K | about 8.0 shipping | not found | 14 x 14 in opening | https://www.etrailer.com/question-811892.html | search summary | 17.7 lb shipping weight from a shop Q&A; maker page gives no mass |

## 8. Mattresses

IKEA lists the weight of the roll-packed parcel, not the bare mattress.

| Key | Label | Example product | Mass kg | Dimensions mm (L x W x H) | Rating/capacity | Source URL | Status | Note |
|---|---|---|---|---|---|---|---|---|
| mattress_foam_140x200_12cm | Foam mattress 140 x 200, 12 cm | IKEA ÅFJÄLL firm | 11.6 packed | 2000 x 1400 x 120 | | https://www.ikea.com/se/en/p/afjaell-foam-mattress-firm-white-10568638/ | checked | Parcel weight |
| mattress_foam_140x200_16cm | Memory foam mattress 140 x 200, 16 cm | IKEA ÅBYGDA firm | 17.9 packed | 2000 x 1400 x 160 | | https://www.ikea.com/cz/en/p/abygda-foam-mattress-firm-white-00481462/ | checked | Parcel weight |
| mattress_foam_queen_10in | Memory foam mattress, US queen, 10 in | Zinus Green Tea 10 in | 24.0 | 2032 x 1524 x 254 | | https://www.shopabunda.com/products/zinus-10-inch-green-tea-memory-foam-mattress-new-version-fiberglass-free-medium-firm-feel-zoned-pressure-relief-certified-safe-foams-fabric-bed-in-a-box-queen | search summary | 53 lb, 80 x 60 x 10 in, from a shop listing snippet |

## 9. Toilets

| Key | Label | Example product | Mass kg | Dimensions mm (L x W x H) | Rating/capacity | Source URL | Status | Note |
|---|---|---|---|---|---|---|---|---|
| toilet_separating_a | Urine-separating dry toilet with fan | Separett Tiny (urine container) | 8.5 | 497 x 398 x 470 | solids 14.5 l, urine 7.1 l; user up to 150 kg | https://cdn.shopify.com/s/files/1/0260/2755/6927/files/O127001_Tiny_with_urine_container_EN.pdf | checked | Dimensions from the maker sheet (its mass cell is blank); 8.5 kg read at https://www.waterlesstoilets.co.uk/toilets/separett-tiny-with-urine-container/ (shop) |
| toilet_composting_b | Self-contained composting toilet, separating | Nature's Head | 10.4 | 483 x 508 x 533 | | https://natureshead.net/nature-s-head-composting-toilet/ | checked | 23 lb, 21 H x 20 W x 19 D in. Shops list 28 lb |
| toilet_cassette_portable | Portable flushing cassette toilet | Thetford Porta Potti 565P | 4.9 | 450 x 388 x 448 | waste 21 l, flush water 15 l | https://www.thetford.com/au/products-and-support/porta-potti-565p-piston-flush-portable-toilet/ | checked | H x W x D 448 x 388 x 450, seat 443. Shops list 5.3 kg |

## 10. Heaters and water heaters

| Key | Label | Example product | Mass kg | Dimensions mm (L x W x H) | Rating/capacity | Source URL | Status | Note |
|---|---|---|---|---|---|---|---|---|
| heater_diesel_air_2kw_a | Diesel air heater, 2 kW, heater unit | Webasto Air Top 2000 STC | 2.6 | 311 x 120 x 121 | 0.9 to 2.0 kW | https://cdn.shopify.com/s/files/1/0033/6262/files/909477_AT2000STC_DIESEL_SpecSheet.pdf | checked | Webasto sheet 909477 hosted on a shop CDN. Webasto says production stopped, successor Air Top Pro 25 (search summary) |
| heater_diesel_air_2kw_b | Diesel air heater, 2 kW, heater unit | Autoterm Air 2D | 3.0 | 310 x 119 x 120 | 0.8 to 2.0 kW | https://cdn.shopify.com/s/files/1/0510/2800/0922/files/Air-heaters-flyer-rev.5.pdf | checked | Autoterm flyer rev. 5 on a shop CDN. Kits are 6 to 7 kg |
| water_heater_230v_5l | Water heater, 230 V, 5 l, caravan | Truma Therme (230 V, 300 W) | 2 | 370 x 220 x 230 | 5 l, 300 W | https://www.jacksonsleisure.com/content/pdf/truma/Therme/truma-watersystems-therme-operating-en.pdf | checked | Truma manual hosted by a UK shop; empty, with drain and vent valves. Full adds 5 kg |

## 11. Running gear

Maker catalogues (AL-KO, Knott) did not serve automated downloads, so axle
masses are leads only.

| Key | Label | Example product | Mass kg | Dimensions mm (L x W x H) | Rating/capacity | Source URL | Status | Note |
|---|---|---|---|---|---|---|---|---|
| axle_torsion_750_unbraked | Rubber torsion axle, unbraked, 750 kg | AL-KO Optima unbraked 750 kg, 1070 mm mounting | 26 | not found | 750 kg | https://unitrailer.ie/product-eng-91--Unbraked-axle-for-trailers-AL-KO-optima-1070-mm-750-kg-100x4.html | search summary | Page fetched later showed no mass, only the 750 kg rating |
| axle_torsion_1000_braked | Rubber torsion axle, braked, 1000 kg | | not found | not found | 1000 kg | | not found | |
| axle_torsion_1350_braked_a | Rubber torsion axle, braked, 1350 kg | AL-KO Compact braked 1350 kg (boat trailer) | 51 | not found | 1350 kg | https://unitrailer.co.uk/product-eng-2471-AL-KO-braked-axle-for-boat-trailer-1350kg-1700mm-2200mm-5x112.html | search summary | Mass not on the fetched page |
| axle_torsion_1350_braked_b | Rubber torsion axle, braked, 1350 kg | Knott VGB13, 1400 mm mounting | 45 | not found | 1350 kg | https://unitrailer.co.uk/product-eng-198-Braked-axle-for-KNOTT-trailer-1400-mm-1350-kg-5x112.html | search summary | Another Knott VGB13 listing says 57 kg (search summary) |
| axle_torsion_3500lb_braked_us | Rubber torsion axle, braked, 3500 lb (US) | Dexter Torflex #10 D10TA35-550H-ZL | 81.6 | not found | 3500 lb (1588 kg), 10 x 2.25 in hydraulic brakes | https://www.theoempartsstore.com/D10TA35-550H-ZL.html | checked | Shop; 180 lb |
| wheel_13in_complete | Trailer wheel with tyre, 13 in | Carlstar ST175/80R13, 5-bolt | 13.5 | not found | | https://www.princessauto.com/en/product/PA0008941361 | checked | Shop (CA); 29.7 lb, listed with parcel size, may be shipping weight. EU 155/80 R13 complete wheel: not found |
| wheel_14in_complete | Trailer wheel with tyre, 14 in | Gallant ST205/75R14, 5-bolt | 18.3 | not found | | https://www.princessauto.com/en/product/PA0009085390 | checked | Shop (CA); 40.4 lb, may be shipping weight. EU 185 R14C complete wheel: not found |
| coupling_head_ball_1600 | Ball coupling head, up to 1600 kg | AL-KO AK 161 with Soft-Dock (1 730 219) | 1.9 | not found | 1600 kg, nose load 120 kg | https://ep.alko-tech.com/en_gb/get-download-file-data/13603 | search summary | From an AL-KO ordering list snippet. The AL-KO product page "Weight" column is the trailer mass rating, not the part |
| jockey_wheel_48mm | Jockey wheel, 48 mm tube, 200 x 50 solid | Knott TK48 Standard | 4.55 | not found | 150 kg static | https://www.berger-camping.com/item/knott-tk48-support-wheel-200-x-50-mm-solid-rubber-464401 | checked | Shop. AL-KO Compact 200 x 50: 4.8 kg (search summary) |

Overrun coupling (complete, with damper) mass: not found.

## 12. Cooking: two-burner gas

| Key | Label | Example product | Mass kg | Dimensions mm (L x W x H) | Rating/capacity | Source URL | Status | Note |
|---|---|---|---|---|---|---|---|---|
| hob_gas_2burner_builtin_a | Built-in two-burner gas hob with glass lid | Dometic PI8022 | 3.7 | 480 x 370 x 83 | 2 burners | https://www.dometic.com/en/product/dometic-pi8022-9600027604 | checked | |
| hob_gas_2burner_builtin_b | Built-in two-burner gas hob with glass lid | Dometic HBG 2335 | 3.5 | 460 x 335 x 76 | 2 burners | https://www.dometic.com/en/product/dometic-hbg-2335-9620017481 | checked | |
| stove_gas_2burner_portable_a | Portable two-burner camping stove | Campingaz Camping Kitchen 2 | 3.5 | 490 x 350 x 100 (closed) | 2 burners | https://www.campingaz.com/Iberia/p-27770-camping-kitchen-2.aspx | search summary | Maker pages refuse automated fetch (403). UK page says 3 kg; CV variant 3.8 kg |
| stove_gas_2burner_portable_b | Portable two-burner propane camp stove (US) | Coleman Classic propane stove | 5.3 | 533 x 343 x 142 | 20,000 BTU/h total | https://www.coleman.com/stoves/camp-stoves/coleman-classic-propane-stove/SAP_2000020943.html | search summary | 11.65 lb, 21 x 13.5 x 5.6 in; page refuses fetch (403). Shops list 4.4 kg |

## 13. Tiny house items

| Key | Label | Example product | Mass kg | Dimensions mm (L x W x H) | Rating/capacity | Source URL | Status | Note |
|---|---|---|---|---|---|---|---|---|
| hob_induction_2zone | Induction hob, 2 zones, 30 cm domino | Bosch PIB375FB1E | 6.8 | 527 x 306 x 51 | 3.7 kW, 220 to 240 V | https://media3.bsh-group.com/Documents/specsheet/en-GB/PIB375FB1E.pdf | checked | Sheet gives H x W x D 51 x 306 x 527 |
| fridge_compressor_12v_84l | Built-in 12 V compressor fridge, tall | Thetford T2090 | 21.1 | 486 x 418 x 975 | 84 l total | https://www.thetford.com/app/uploads/2024/07/Thetford_12V-Refrigerators_2024_EN.pdf | checked | Brochure gives H x W x D 975 x 418 x 486. Shops sell it as 90 l |
| fridge_230v_97l | Freestanding 230 V fridge with freezer box, 97/16 l | IKEA LAGAN 305.788.01 | 30 | 570 x 550 x 832 | 97 l + 16 l | https://www.ikea.com/se/en/p/lagan-fridge-with-freezer-compartment-freestanding-white-30578801/ | checked | Product weight; parcel 32.5 kg. Width 550, depth 570 |
| stove_wood_small_cast | Small cast iron wood stove | Morsø 1442 | 80 | 368 x 388 x 715 | 5.9 kW rated, heats 45 to 75 m2 | https://morsoe.com/other/product/indoor/wood-burning-stove/p1442_int | checked | Width 388, depth 368. Far heavier than the tiny stoves below |
| stove_wood_tiny_a | Tiny wood stove, about 3 kW | Tiny Wood Stove Dwarf 3kW | 34.0 | 216 x 260 x 432 | 3 kW | https://fireandsaw.com/cubic-mini-vs-dwarf-tiny-wood-stove | search summary | 75 lb, H 17 x W 10.25 x D 8.5 in, from a review site; "Lite" model about 20 lb lighter. Maker says not certified for residential heating |
| stove_wood_tiny_b | Tiny wood stove, mini | Cubic Mini Cub (CB-1008) | 11.3 to 12.2 | 267 x 279 x 305 | 6,000 to 14,000 BTU/h | https://fireandsaw.com/product/cub-cubic-mini-wood-stove/ | search summary | 25 to 27 lb, 11 W x 12 H x 10.5 D in, review sites disagree; maker site rate-limited |

## Not found

- Mass of a rigid 60 l Vetus tank (dimensions found, mass in neither page nor manual).
- Outer dimensions of a 20 l jerrycan from a maker.
- Net mass of a teardrop entry door (only a 40 lb shipping weight).
- Depth of the hinged windows and doors through the wall; height of the
  400 x 400 roof hatches.
- Net mass of the MaxxFan Deluxe from its maker.
- Axle masses from AL-KO or Knott documents (their download portal refused
  automated fetches); any mass for a 1000 kg braked torsion axle.
- Mass of a European 13 in (155/80 R13) or 14 in (185 R14C) complete
  trailer wheel; tyre-only masses exist in search snippets.
- Mass of a complete overrun coupling (with damper and brake linkage).
- A Victron rigid panel of exactly 100 W (current range jumps 95 to 130 W).
- Maker data sheets for the Dwarf and Cubic tiny wood stoves.
- A 12 V water heater mass (only the 230 V Truma Therme was checked).

## Things to know

- Maker pages disagree with themselves: the Dometic CFX3 45 is 19.4 kg on
  one SKU page and 18.7 kg on others; AGA's composite 5 kg cylinder is
  4.6 kg tare in the older Swedish leaflet and 3.8 kg in the 2025
  Norwegian list.
- The Thetford T2090 is sold as "90 l" but the maker's 2024 brochure
  says 84 l total.
- The Morsø 1442 page says 5.9 kW rated output; a shop says 5.3 kW.
- Steel 11 kg propane cylinders weigh about 14 kg empty, composite 10 kg
  ones about 5 kg: on a trailer, two steel bottles carry nearly 18 kg of
  extra steel.
