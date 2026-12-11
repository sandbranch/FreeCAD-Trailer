# Trailer rules: Canada and the United States

Research for the FreeCAD-Trailer rule checker (teardrops, home-built caravans,
tiny houses on wheels). Compiled 2026-12-11.

Status key:

- **checked**: the official page, legislation or official publication was
  fetched and read, and it states this value.
- **search summary**: taken from a search-engine summary, a snippet, or a
  secondary site (law mirrors, trade bodies). Treat as unverified.
- **not found**: looked for, no value found. No number is given.

Both countries set most road rules per province or state. Federal rules
mostly cover commercial vehicles and manufacturers; a private person towing
their own camper or THOW is mostly governed by provincial or state law.

## Quick comparison

Values for a private (non-commercial) car or pickup towing one trailer.
See the sections below for conditions and sources.

| Jurisdiction | Max width | Max height | Max combination length | Car licence tows up to | Trailer brakes required from |
|---|---|---|---|---|---|
| US federal (National Network) | 102 in (2.6 m) | no federal limit | no federal limit for car + trailer | CDL threshold: towed GVWR over 10,000 lb in a GCWR of 26,001 lb or more (commercial use only) | 3,000 lb (CMVs only, with 40 % axle-weight condition) |
| California | 102 in (8.5 ft) | 14 ft | 65 ft | Class C: trailer 10,000 lb GVWR or less; 5th-wheel travel trailer up to 15,000 lb with endorsement | 1,500 lb (trailer coach / camp trailer), 3,000 lb other trailers (search summary) |
| Texas | 8 ft for passenger-vehicle loads, 8 ft 6 in for other vehicles | 14 ft | 65 ft | Class C below the Class A trigger (search summary) | over 4,500 lb (search summary) |
| New York | 102 in | 13 ft 6 in | not researched | not researched | over 1,000 lb unladen or over 3,000 lb max gross |
| Ontario | 2.6 m | 4.15 m | 23 m | Class G: towed vehicles up to 4,600 kg | 1,360 kg |
| British Columbia | 2.6 m | 4.15 m (search summary) | 20.0 m (pickup + pony trailer) | Class 5: trailer up to 4,600 kg | over 1,400 kg |
| Quebec | 2.6 m (search summary) | 4.15 m (search summary) | not found | unresolved (4,500 kg mentioned) | 1,300 kg (search summary) |
| Alberta | 2.6 m | **4.0 m** | 20 m | Class 5: no weight cap stated (no air brakes) | over 910 kg, unless under half the tow vehicle's unladen weight |

Headline points for the checker:

- A 13 ft 6 in (4.11 m) THOW is within every height limit listed here
  except Alberta, whose non-commercial trailer limit is 4.0 m (13 ft 1.5 in).
  14 ft (4.27 m) breaks New York, Pennsylvania, Florida, Kentucky, Ontario,
  BC, Quebec and Alberta.
- 8 ft 6 in / 2.6 m is the width ceiling everywhere. Texas limits a
  *passenger vehicle* and its load to 8 ft.
- A heavy THOW (over 4,600 kg / about 10,000 lb) usually needs a higher
  licence class in Ontario and BC; in the US a private, non-commercial tow
  is set by each state.

---

## United States

### US federal

| Rule | Value | Status | Source |
|---|---|---|---|
| Width on the National Network | States may impose neither more nor less than 102 in (2.6 m = 102.36 in); Hawaii 108 in | checked | https://www.ecfr.gov/current/title-23/chapter-I/subchapter-G/part-658/section-658.15 (23 CFR 658.15(a)) |
| Width permits | States may grant special use permits to vehicles, "including manufactured housing", over 102 in | checked | 23 CFR 658.15(c), same page |
| Width exclusions | Mirrors, turn signal lamps, handholds, splash and spray devices, load-induced tire bulge; non-property-carrying devices not more than 3 in per side | checked (658.16 text; 3 in figure from FHWA report) | https://www.ecfr.gov/current/title-23/chapter-I/subchapter-G/part-658/section-658.16 ; https://ops.fhwa.dot.gov/freight/publications/size_regs_final_rpt/index.htm |
| Height | "There is no Federal vehicle height requirement for CMVs." Most state limits 13 ft 6 in (4.11 m) to 14 ft (4.27 m) | checked | https://ops.fhwa.dot.gov/freight/publications/size_regs_final_rpt/index.htm |
| Length | Federal length rules cover only truck tractor-semitrailer(-trailer) combinations on the National Network (semitrailer at least 48 ft; twin trailers at least 28 ft). No federal length limit for a car or pickup towing a trailer | checked | https://www.ecfr.gov/current/title-23/chapter-I/subchapter-G/part-658/section-658.13 |
| RVs and federal size rules | "Recreational vehicles are not CMVs subject to Federal size regulations." | checked | https://ops.fhwa.dot.gov/freight/publications/size_regs_final_rpt/index.htm |
| CDL Group A | GCWR 26,001 lb (11,794 kg) or more, where the towed unit's GVWR is over 10,000 lb (4,536 kg) | checked | https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-383/subpart-F/section-383.91 |
| CDL Group B | Single vehicle GVWR 26,001 lb or more, towing not over 10,000 lb | checked | 49 CFR 383.91, same page |
| CDL scope | A CMV for CDL purposes is a vehicle "used in commerce". Private recreational towing is not covered by Part 383; states set non-commercial classes | checked | https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-383/subpart-A/section-383.5 |
| FMCSR "CMV" threshold | Interstate commerce, GVWR/GCWR 10,001 lb (4,536 kg) or more | checked | https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-390/subpart-A/section-390.5 |
| Trailer brakes (CMVs) | Brakes on all wheels; exemption for a trailer of 3,000 lb (1,361 kg) gross or less if its axle weight does not exceed 40 % of the towing vehicle's axle weights | checked | https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-393/subpart-C/section-393.42 |
| Breakaway (CMVs) | Every trailer required to have brakes: brakes apply automatically on breakaway and stay applied at least 15 minutes | checked | https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-393/subpart-C/section-393.43 (393.43(d)) |
| Safety chains (CMVs, full trailers) | Two chains/cables or a bridle; ultimate strength not less than the gross weight of the towed vehicle(s); only enough slack to turn; must keep the tow-bar off the ground | checked | https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-393/subpart-C/section-393.70 (393.70(d)) |
| Cargo securement performance | Withstand 0.8 g forward deceleration, 0.5 g rearward, 0.5 g lateral; downward force at least 20 % of article weight if not fully contained | checked | https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-393/subpart-I (393.102) |
| Aggregate working load limit | At least one-half the weight of the article(s) | checked | 49 CFR 393.106(d), same page |
| Minimum number of tiedowns | 1 for articles 5 ft or less and 1,100 lb or less; 2 for 5 ft or less and over 1,100 lb, or 5 to 10 ft; over 10 ft: 2 plus 1 per extra 10 ft or fraction | checked | 49 CFR 393.110, same page |
| Manufacturer identification | Every manufacturer of motor vehicles (trailers included) must register with NHTSA (vPIC) within 30 days of starting manufacture | checked | https://www.ecfr.gov/current/title-49/subtitle-B/chapter-V/part-566 |
| HUD manufactured home definition | 8 body ft or more wide, or 40 body ft or more long in traveling mode, or 320 sq ft or more erected; on a permanent chassis; designed as a dwelling | checked | https://www.ecfr.gov/current/title-24/subtitle-B/chapter-XX/part-3280/subpart-A/section-3280.2 |
| HUD RV exemption | Exempt from HUD code if not certified as a manufactured home, designed only for recreational use (not primary residence or permanent occupancy), and built and certified to NFPA 1192 or ANSI A119.5 (or self-propelled). ANSI A119.5 park models need a prescribed "MANUFACTURER'S NOTICE" | checked | https://www.ecfr.gov/current/title-24/subtitle-B/chapter-XX/part-3282/subpart-A/section-3282.15 |
| Tongue weight | No federal tongue-weight percentage found | not found | |
| Towing speed limit | None federal (speed limits are state law) | not found | |

### California

| Rule | Value | Status | Source |
|---|---|---|---|
| Width | 8.5 ft (102 in) | checked | https://dot.ca.gov/programs/traffic-operations/legal-truck-access/legal-basis-truck-restrictions |
| Height | 14 ft | checked | same page; also GAO-15-235SP: https://files.gao.gov/special.pubs/gao-15-235sp/ca.htm |
| Single vehicle length (includes a trailer) | 40 ft (CVC 35400(a)) | checked | https://www.dot.ca.gov/programs/traffic-operations/legal-truck-access/vehicle-lengths |
| Combination length | 65 ft (CVC 35401(a)); cities/counties may post 60 ft | checked | same page; DMV Recreational Vehicles and Trailers Handbook (DL 648, rev. 11/2011) p. 28: https://www.dmv.ca.gov/portal/file/recreational-vehicles-trailers-handbook-pdf |
| Number of trailers | Only one vehicle may be towed on a non-commercial Class A, B or C licence | checked | DL 648 p. 28 |
| Licence, Class C | May tow a single vehicle of 10,000 lb GVWR or less; with tow vehicle 4,000 lb or more unladen: trailer coach not over 9,000 lb gross, or trailer coach / 5th-wheel under 10,000 lb GVWR not for compensation; 5th-wheel travel trailer over 10,000 up to 15,000 lb GVWR not for compensation (endorsement) | checked | DL 648 pp. 2-3 (2011 edition; check current DMV text) |
| Licence, non-commercial Class A | Travel trailers over 10,000 lb GVWR, 5th-wheel travel trailers over 15,000 lb, not for hire | checked | DL 648 p. 2 |
| Trailer coach / camp trailer brakes | 1,500 lb or more: brakes on at least two wheels (CVC 26303) | search summary | https://california.public.law/codes/vehicle_code_section_26303 (official leginfo site blocked automated fetches) |
| Other trailer brakes | 3,000 lb gross or more (made and first registered after 1 Jan 1966): brakes on at least two wheels; 6,000 lb or more operated at 20 mph or over: brakes (CVC 26302) | search summary | https://california.public.law/codes/vehicle_code_section_26302 |
| Breakaway | Power brakes on trailers made after 31 Dec 1955 that must have brakes: automatic on breakaway, hold at least 15 minutes (CVC 26304(a)) | search summary | https://california.public.law/codes/vehicle_code_section_26304 |
| Breakaway (DMV handbook wording) | Breakaway switches required for any trailer of 1,500 lb gross or more made after 31 Dec 1955 | checked | DL 648 p. 34 |
| Safety chains | Required for travel trailers (crossed in an X); not required for fifth-wheel trailers | checked | DL 648 p. 34 |
| Hitch weight guidance | "approximately 10-15 percent" of trailer gross weight; fifth wheel "usually around 20 percent" (guidance, not a legal limit) | checked | DL 648 pp. 30, 32 |
| Towing speed | 55 mph for vehicles towing trailers, unless otherwise posted | checked | https://www.dmv.ca.gov/portal/handbook/california-driver-handbook/safe-driving-cont2/ |
| Passengers | Not allowed in a trailer coach while towed (CVC 21712(d)); allowed in a fifth-wheel trailer coach (21712(f),(i)) | checked | DL 648 p. 32 |
| Home-built trailer: classification | "Specially constructed vehicle" (SPCNS): built for private use, not for resale, not by a licensed manufacturer (VC 580, 4153) | checked | https://www.dmv.ca.gov/portal/vehicle-registration/specially-constructed-vehicles/ (Vehicle Industry Registration Procedures Manual 7.090) |
| Home-built trailer: VIN | SPCNS trailers 6,001 lb or more unladen: CHP inspection and VIN; under 6,001 lb: DMV assigns VIN | checked | same page |
| Home-built trailer: documents | REG 343, REG 5036 Statement of Construction, receipts for major components, possibly a surety bond (REG 5057) | checked | same page |
| Home-built trailer: safety inspection | Electronic Vehicle Safety Systems Inspection (VSSI) certificate required; not required for trailers under 3,000 lb GVW. BAR referee is for smog (motor vehicles), not trailers | checked | same page |
| Oversize permits | Caltrans issues permits; GAO lists "super load" thresholds 15 ft wide, 17 ft high, 135 ft long | checked (GAO, 2015 data) | https://files.gao.gov/special.pubs/gao-15-235sp/ca.htm |
| Tiny homes (HCD) | HCD Information Bulletin 2016-01: tiny homes 80-400 sq ft may be occupied legally only if they qualify as an RV, park trailer, manufactured home or factory-built housing; RVs built on or after 14 July 2005 to NFPA 1192; park trailer (H&SC 18009.3) 400 sq ft or less, not over 14 ft wide in setup | search summary | https://www.hcd.ca.gov/sites/default/files/docs/building-standards/ib-2016-01.pdf (403 to automated fetch) |

### Texas

| Rule | Value | Status | Source |
|---|---|---|---|
| Width | Passenger vehicle and its load: 8 ft; all other vehicles: 8 ft 6 in | checked | https://www.txdmv.gov/motor-carriers/oversize-overweight-permits/texas-size-weight-limits |
| Height | 14 ft, all vehicles | checked | same page |
| Single motor vehicle length | 45 ft | checked | same page |
| Two-vehicle combination (not truck-tractor) | 65 ft | checked | same page |
| Semitrailer in two-vehicle combination | 59 ft | checked | same page |
| Overhang | Front 3 ft, rear 4 ft | checked | same page |
| Permit maxima | Width 14 ft on holidays, 16 ft on Interstates (manufactured housing excepted), 20 ft without route inspection; height 16 ft on holidays, 18 ft 11 in without route inspection | checked | same page |
| Licence, non-CDL Class A | GCWR 26,001 lb or more where towed GVWR over 10,000 lb; RV drivers for personal use are CDL-exempt but may need non-commercial Class A or B | search summary | https://www.dps.texas.gov/section/driver-license/classes-driver-licenses (site did not respond to fetches) |
| Trailer brakes | Required over 4,500 lb gross (Transp. Code 547.401 exemption for 4,500 lb or less) | search summary | https://codes.findlaw.com/tx/transportation-code/transp-sect-547-401/ |
| Breakaway | Trailer with air/vacuum brakes or gross weight over 4,500 lb (raised from 3,000 lb by HB 3651, effective 1 Sept 2017): brakes on breakaway, applied at least 15 minutes (547.405(d)) | checked (bill text, engrossed version) | https://capitol.texas.gov/tlodocs/85R/billtext/html/HB03651E.htm |
| Safety chains | Passenger car or light truck towing a trailer: two separate safety chains (37 TAC 21.5) | search summary | https://www.law.cornell.edu/regulations/texas/37-Tex-Admin-Code-SS-21-5 |
| Towing speed | No trailer-specific limit found | not found | |

### Height across states (13 ft 6 in vs 14 ft)

From GAO-15-235SP (February 2015, data as reported by states). Width is
102 in in every state listed.

| State | Max legal height | Status | Source |
|---|---|---|---|
| California | 14 ft 0 in | checked | https://files.gao.gov/special.pubs/gao-15-235sp/ca.htm |
| Texas | 14 ft 0 in | checked | https://files.gao.gov/special.pubs/gao-15-235sp/tx.htm |
| Oregon | 14 ft 0 in | checked | https://files.gao.gov/special.pubs/gao-15-235sp/or.htm |
| Washington | 14 ft 0 in | checked | https://files.gao.gov/special.pubs/gao-15-235sp/wa.htm |
| Colorado | 14 ft 6 in | checked | https://files.gao.gov/special.pubs/gao-15-235sp/co.htm |
| New York | 13 ft 6 in | checked | https://files.gao.gov/special.pubs/gao-15-235sp/ny.htm |
| Pennsylvania | 13 ft 6 in | checked | https://files.gao.gov/special.pubs/gao-15-235sp/pa.htm |
| Florida | 13 ft 6 in | checked | https://files.gao.gov/special.pubs/gao-15-235sp/fl.htm |
| Kentucky | 13 ft 6 in | checked | https://files.gao.gov/special.pubs/gao-15-235sp/ky.htm |

This is why tiny-house books use 13 ft 6 in: it is the lowest common state
limit among these, so a 13 ft 6 in build is legal in all of them.

### New York (trailer equipment)

| Rule | Value | Status | Source |
|---|---|---|---|
| Trailer brakes | Over 1,000 lb unladen, or maximum gross weight over 3,000 lb | checked | DMV form MV-529C (6/18), "Equipment Required for Trailers": https://dmv.ny.gov/forms/mv529c.pdf |
| Breakaway | Commercially used trailers: emergency breakaway holding at least 15 minutes | checked | same |
| Attachment | Wheels may not deflect more than 6 in from the towing vehicle's path; safety chains of an approved type (not semi-trailers) | checked | same |
| Clearance and identification lamps | Required on trailers 80 in or more wide (incl. wheels); side markers and reflectors at the middle on trailers 30 ft or longer | checked | same |
| Height | 13 ft 6 in | checked | GAO, see table above |

### US notes

- **Tongue weight** is not law anywhere that was found. California's DMV
  handbook gives 10-15 % as guidance (checked). New York regulation 15
  NYCRR 57 refers to manufacturer tongue-weight ratings of hitches (search
  summary). A search for a state percentage requirement found none; not
  every state code was checked.
- **SAE J2807** is a tow-vehicle rating standard (how manufacturers derive
  GCWR and trailer weight rating for vehicles up to 13,000 lb GVWR), not a
  trailer design rule or law. Its conventional-tow test assumes 10 % tongue
  weight (search summary; the standard is paywalled). Useful to the
  checker only as "use the tow vehicle's J2807-based rating".
- **Weight-distribution hitches**: no legal requirement found. They are
  recommended by vehicle and hitch makers; the CA handbook describes
  spring bars as load-leveling equipment (checked).
- **Home-built titling**: California's SPCNS route is the clearest
  official example. Other states have similar "homemade trailer" routes
  but were not researched.
- **Builders who sell**: a business that builds trailers (THOWs included)
  is a vehicle manufacturer under federal law: NHTSA registration (49 CFR
  566, checked), and certification to applicable FMVS standards (49 CFR
  567, not read). A home-built unit for your own use is handled by state
  titling rules instead.
- **Lighting**: trailers 80 in (2.03 m) or wider need clearance and
  identification lamps (NY sheet, checked; this mirrors federal FMVSS 108,
  which was not read). Every THOW at 8 ft 6 in falls in this group.

### THOW classification (US)

| Category | Key numbers | Status | Source |
|---|---|---|---|
| RV (travel trailer), NFPA 1192 | Required standard for an RV to be exempt from HUD code | checked | 24 CFR 3282.15 |
| Park model RV, ANSI A119.5 | 400 sq ft or less gross trailer area in setup mode; units under 320 sq ft qualify only if wider than 8.5 ft (needing a movement permit); recreational, not permanent occupancy | search summary (RVIA) | https://www.rvia.org/advocacy/policies/park-model-rvs |
| RVIA seal | Industry certification that a unit meets NFPA 1192 / ANSI A119.5 | search summary | https://www.rvia.org/standards-regulations |
| NOAH | Third-party inspection of tiny homes on wheels against NFPA 1192 and ANSI A119.5 plus NFPA 70; accredited through ANAB | search summary | https://search.anab.org/public/organization_files/NOAH-Certified-Inc-Cert-and-Scope-File-07-24-2023_1690219843.pdf |
| HUD manufactured home | 8 body ft wide or more, or 40 body ft long, or 320 sq ft erected, on a permanent chassis, designed as a dwelling | checked | 24 CFR 3280.2 |
| IRC 2018 Appendix Q | Optional appendix unless adopted. Applies to "tiny houses used as single dwelling units"; tiny house = dwelling unit 400 sq ft (37 m2) or less excluding lofts; ceiling height 6 ft 8 in habitable, 6 ft 4 in baths and kitchens. It is a building code for houses, i.e. on foundations, not for trailers | checked (Seattle's adopted 2018 copy, which edits the definition to "sleeping lofts") | https://www.seattle.gov/documents/Departments/SDCI/Codes/SeattleResidentialCode/2018SRCAppendixQ.pdf |
| ICC/THIA 1215 (in development) | Standard for small residential units and tiny houses for permanent occupancy, explicitly including "those with wheels and a permanent chassis". First draft public review closed 24 Nov 2025; committee still adjudicating comments in autumn 2026 | checked | https://www.iccsafe.org/committees/is-osmth/ |

Consequence: an 8 ft 6 in wide THOW meets the HUD size test (8 body ft
or more). It escapes the HUD code only by being an RV certified to NFPA
1192 or ANSI A119.5 and not designed for permanent occupancy. A
self-certified home build has no such certification.

### Oversize permits (US, brief)

Any dimension over the state legal limit (normally over 8 ft 6 in wide, or
over the state's 13 ft 6 in to 14 ft 6 in height) needs a state permit,
issued per state (23 CFR 658.15(c) allows width permits, including for
manufactured housing: checked). Texas maxima are in the Texas table.
Per-state permit fees, escort and signage rules were not researched.

### Load securing (US, brief)

49 CFR 393 Subpart I applies to commercial motor vehicles (10,001 lb or
more in interstate commerce, checked). A privately towed THOW is the trailer
itself, not cargo, so it does not apply to the house; it would apply to a
contractor hauling a THOW shell or building materials. Numbers are in the
federal table.

### Zoning and building status of a parked THOW (US)

A THOW certified as an RV (NFPA 1192) or park model RV (ANSI A119.5) is
usually treated as an RV by local zoning, so it can be stored or used in
RV parks but often not lived in full-time on a residential lot. California
HCD says tiny homes are legal to occupy only if they fit one of the
recognised categories (search summary), and some cities (San Luis Obispo,
for example) allow THOWs as movable ADUs by local ordinance (search
summary: https://slocity.org/government/department-directory/community-development/housing/tiny-home-on-wheels).
A THOW on a foundation becomes a building under the local building code,
where IRC Appendix Q may apply if adopted. All of this varies by
municipality and should be a "check locally" note in the workbench, not a
pass/fail rule.

---

## Canada

Canada has no federal dimension law for provincial highways. The 1988
Federal-Provincial-Territorial Memorandum of Understanding on Interprovincial
Weights and Dimensions sets common heavy-truck limits; each province keeps
authority over its own roads.

### Canada federal / national

| Rule | Value | Status | Source |
|---|---|---|---|
| MOU width | 2.6 m including load (mirrors, lamps, securing devices excluded) | checked (Task Force summary, Jan 2019, hosted by the Ontario Trucking Association, not a government domain) | https://ontruck.org/wp-content/uploads/MOU_public.pdf |
| MOU height | 4.15 m including load | checked (same caveat) | same |
| MOU lengths | Tractor-semitrailer 23 m; straight truck 12.5 m; truck + pony trailer 23 m; truck + full trailer 23 m; intercity bus and recreational vehicles 14 m | checked (same caveat) | same |
| Provincial authority | Each jurisdiction keeps authority over limits and issues its own special permits | checked | https://comt.ca/english/programs/trucking/VWD%20National%20Guidelines%20-%20October%202025.pdf |
| Motor Vehicle Safety Act | A company (business manufacturing vehicles in Canada) may not apply the national safety mark to, sell, or ship interprovincially a prescribed-class vehicle unless it meets the standards (ss. 4, 5) | checked | https://laws-lois.justice.gc.ca/eng/acts/m-10.01/FullText.html |
| "Trailer" (MVSR) | Vehicle designed to carry persons or property, drawn behind another vehicle; excludes a mobile home, converter dolly, farm implement | checked | https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._1038/FullText.html |
| "Mobile home" (MVSR) | More than 102 in overall width, drawn behind another vehicle, used as living or working accommodation | checked | same |
| NSC Standard 10 scope | Vehicles or combinations carrying cargo with registered GVW over 4,500 kg | checked | https://www.ccmta.ca/web/default/files/PDF/NSC_Standard_10-_June_2013.pdf |
| NSC Standard 10 performance | 0.8 g forward, 0.5 g rearward, 0.5 g sideways; downward force at least 20 % of article weight if not fully contained; aggregate WLL at least 50 % of article weight | checked | same |
| Small-builder manufacturer registration steps | Transport Canada procedure for a small trailer builder to get National Safety Mark authorization | not found | |

Note on the "mobile home" definition: a THOW exactly 102 in (2.59 m) wide
is not "more than 102 in", so it stays a federal "trailer"; 2.6 m is
102.36 in, which is technically over. This boundary matters for a
commercial builder and should be confirmed with Transport Canada.

### Ontario

| Rule | Value | Status | Source |
|---|---|---|---|
| Width | 2.6 m including load; mirrors up to 30 cm and non-load devices up to 10 cm excluded (HTA s.109(1)-(4)) | checked | https://www.ontario.ca/laws/statute/90h08 |
| Height | 4.15 m (s.109(14)); 4.3 m only for prescribed combinations | checked | same |
| Full trailer length | 12.5 m unless a prescribed configuration (s.109(6.2)) | checked | same |
| Semi-trailer length | 14.65 m (s.109(10)) | checked | same |
| Combination length | 23 m (s.109(7)) | checked | same |
| "Mobile home" (HTA) | Non-motor vehicle used as residence or working accommodation exceeding 2.6 m wide or 11 m long | checked | same |
| Licence, Class G | Vehicle up to 11,000 kg, or combination up to 11,000 kg where towed vehicles do not exceed 4,600 kg | checked | https://www.ontario.ca/laws/regulation/940340 (O. Reg. 340/94) |
| Licence, Class A | Any combination where towed vehicles exceed 4,600 kg | checked | same |
| House-trailer exception | Pickup towing one house trailer over 4,600 kg counts as Class G only if: personal use, fifth-wheel, pickup max 2 axles and GVWR 6,500 kg, no air brakes, trailer has CMVSS national safety mark label AND a CSA Z240 RV / NFPA 1192 / ANSI A119.2 label (s.4(2)) | checked | same |
| Trailer brakes | Gross weight 1,360 kg or more (HTA s.64(5)) | checked | HTA, same URL as above |
| Breakaway / safety chains | No requirement found in the HTA or Reg. 587 | not found | |
| Towing speed | No trailer-specific limit found | not found | |
| Home-built trailer | Register in person at ServiceOntario (form SR-LV-006); over 900 kg empty needs a weight slip and a signed letter describing the trailer and declaring it homemade | search summary | https://www.ontario.ca/page/register-trailer |
| Oversize permit | MTO special permit (HTA s.110) when over HTA limits; online via PRIO | checked (s.110) / search summary (process) | https://www.ontario.ca/page/get-oversizeoverweight-permit |
| Tiny homes (MMAH guide, 2022) | Tiny home = year-round dwelling, minimum 17.5 m2 (188 sq ft) under the Building Code; RVs used seasonally are not tiny homes; a structure on wheels can be a building if it stays on a site, is serviced, or is anchored | checked | https://files.ontario.ca/pdf1/mmah-build-or-buy-a-tiny-home-en-2022-05-12.pdf |

### British Columbia

Most values are from the CVSE fact sheet MV3230 "Recreational Vehicle
Towing in British Columbia" (2007, amended 2022), which says the Act and
Regulations prevail. The regulations themselves (bclaws.gov.bc.ca) could
not be fetched.

| Rule | Value | Status | Source |
|---|---|---|---|
| Width | 2.6 m (8 ft 6 in); mirrors may extend 20 cm per side | checked | https://www.cvse.ca/vehicle_inspections/PDF/MV3230.pdf |
| Height | 4.15 m from the road surface | search summary | BC MoT pilot-car guideline: https://www2.gov.bc.ca/assets/gov/driving-and-transportation/transportation-infrastructure/engineering-standards-and-guidelines/traffic-engineering-and-safety/traffic-engineering/traffic-management-and-traffic-control/tcm-work-on-roadways/tcm_appendix_g-pilotcar.pdf |
| Bumper-pull (pony) RV trailer length | 12.5 m (41 ft) | checked | MV3230 |
| Pickup + pony trailer combination | 20.0 m (65.6 ft) | checked | MV3230 |
| Fifth-wheel RV under 10,000 kg | 14.65 m (48 ft); pickup + fifth wheel 19.0 m (62.3 ft) | checked | MV3230 |
| Trailers per tow vehicle | 1 | checked | MV3230 |
| Trailer brakes | On all wheels when GVW (trailer + load) exceeds 1,400 kg (3,086 lb) | checked | MV3230 |
| Breakaway | Every trailer with brakes | checked | MV3230 |
| Surge brakes | Allowed up to and including 2,800 kg (6,173 lb) towed GVW; above that the driver must be able to apply the trailer brakes | checked | MV3230 |
| Safety chains | Required for ball-hitch towing; not for fifth-wheel | checked | MV3230 |
| Licence, Class 5 / 7 | Trailer up to 4,600 kg GVW (as loaded) | checked | https://www.icbc.com/driver-licensing/Documents/licensing-recreational.pdf |
| Over 4,600 kg | House trailer endorsement (code 07, recreational house trailers, no air brakes), heavy trailer endorsement (code 20, any trailer, no air brakes), or Class 1/2/3; Class 7 cannot be endorsed | checked | same |
| Home-built ("ubilt") trailer | Over 1,400 kg: BC-assigned VIN (ICBC form MV1325) and a pass from a Designated Inspection Facility; most under 1,400 kg need neither | checked | https://icbc.com/vehicle-registration/specialty-vehicles/Ubilt-vehicles-and-trailers |
| Oversize permits | CVSE Provincial Permit Centre / onRouteBC; general term permit limits 3.8 m wide, 4.3 m high (5.33 m in Peace River area) | checked | https://www2.gov.bc.ca/assets/gov/driving-and-transportation/cvse/commercial-transportation-manual/chapter-3.pdf |
| Towing speed | | not found | |

### Quebec

saaq.gouv.qc.ca and legisquebec.gouv.qc.ca refused automated fetches, so
every Quebec value is a search summary.

| Rule | Value | Status | Source |
|---|---|---|---|
| Width | 2.5 m, or 2.6 m when track width (tires included) is 2.5 m or more | search summary | https://saaq.gouv.qc.ca/blob/saaq/documents/publications/remorques-fabrication-artisanale.pdf |
| Height | 4.15 m including load | search summary | same |
| Trailer length | 12.5 m | search summary | same |
| Combination length | | not found | |
| Trailer brakes | Loaded mass 1,300 kg or more, or more than half the tow vehicle's mass (wording of the two conditions inconsistent between SAAQ pages) | search summary | https://saaq.gouv.qc.ca/en/transportation-goods/individual/trailer |
| Safety chain | Required unless the trailer has an independent brake that stops it on separation | search summary | same |
| Licence | Class 5 limits around 4,500 kg mentioned; how it applies to a car or light pickup with a heavy trailer is unresolved | search summary | https://saaq.gouv.qc.ca/blob/saaq/documents/publications/guide-route.pdf |
| Home-built trailer ("fabrication artisanale") | Over 900 kg: registration at SAAQ with weight certificate, VIN plate and a mechanical inspection certificate; SAAQ recommends design approval before building | search summary | https://saaq.gouv.qc.ca/en/vehicle-registration/registering-vehicle/trailer/hand-crafted-trailer-weighing-more-than-900-kg |
| Oversize permit | "Permis spécial de circulation" exists; thresholds not found | not found | |
| Towing speed | | not found | |

### Alberta

| Rule | Value | Status | Source |
|---|---|---|---|
| Width (non-commercial trailer) | 2.6 m; mobile home up to 3.05 m (Vehicle Equipment Regulation AR 122/2009 s.97) | checked | https://kings-printer.alberta.ca/documents/Regs/2009_122.pdf |
| Height (non-commercial trailer) | **4.0 m** from level ground (s.97(1)) | checked | same |
| Combination length | 20 m (s.97(3)) | checked | same |
| Commercial limits (for comparison) | 2.6 m, 4.15 m, 12.5 m pony/full trailer; regulation applies only to commercial vehicles | checked | https://kings-printer.alberta.ca/documents/Regs/2002_315.pdf |
| Wide-load permit | Above 2.6 m (trailer) or 3.05 m (mobile home): permit under Traffic Safety Act s.62 | checked | AR 122/2009 s.66 |
| Trailer brakes | Required unless, behind a private passenger vehicle, max gross weight is not more than 910 kg OR less than half the tow vehicle's unladen weight (s.56(4)) | checked | AR 122/2009 |
| Breakaway | Brakes apply automatically on breakaway and stay on at least 15 minutes (s.56(2)) | checked | same |
| Attachment | Two separate means of attachment, each able to pull the whole towed weight; second not needed for fifth wheel (s.98) | checked | same |
| RV construction standard | Nobody may construct or manufacture an RV unless it complies with CSA Z240 RV; must carry a CSA or RVIA mark (s.102) | checked | same |
| Licence, Class 5 | 2-axle vehicle towing a trailer, if the trailer has no air brakes; no trailer weight cap stated (AR 320/2002 s.25) | checked | https://kings-printer.alberta.ca/documents/Regs/2002_320.pdf |
| Home-built trailer | Alberta-assigned VIN via VIN Verification Services (fee $262.50 incl. GST, single-axle) | search summary | https://www.alberta.ca/vehicle-identification-number-vin-assignment |
| Towing speed | No trailer limit found in AR 304/2002 | not found | |

### THOW classification (Canada)

| Category | Notes | Status | Source |
|---|---|---|---|
| CSA Z240 RV | Required for RVs in Alberta (VER s.102) and named in Ontario's house-trailer licence exception | checked | AR 122/2009; O. Reg. 340/94 |
| CSA Z240 MH | Defines "mobile home" in Alberta's VER | checked | AR 122/2009 s.1 |
| CSA Z241 (park model trailers), CSA A277 (factory-built) | Referenced by the Ontario Building Code 2024 compendium | search summary | https://www.ontario.ca/document/2024-building-code-compendium/part-9-housing-and-small-buildings |

### Canada notes

- Alberta s.102 is the sharpest rule for this workbench: a home-built
  caravan or THOW that counts as a "recreational vehicle" must comply with
  CSA Z240 RV and carry a CSA or RVIA mark. How Alberta enforces this
  against one-off home builds was not found.
- Ontario's licence exception for heavy house trailers needs a CSA Z240 RV
  (or NFPA 1192 / ANSI A119.2) label and a fifth-wheel hitch, so a
  home-built bumper-pull THOW over 4,600 kg needs a Class A licence.
- NSC Standard 10 (cargo securement) only applies over 4,500 kg registered
  GVW and to cargo; the provinces' adoption of it was not checked.
- Zoning of a parked THOW in Canada: Ontario's MMAH guide (checked) says a
  structure on wheels can become a "building" needing a permit once it is
  serviced, anchored or left on one spot; year-round tiny homes must meet
  the Building Code and zoning. BC and Alberta tiny-home guidance was not
  researched. As in the US, treat this as a "check with the municipality"
  note.

## Unresolved

- Official leginfo (California), statutes.capitol.texas.gov, DPS Texas,
  SAAQ, LegisQuebec and BC Laws blocked automated fetches; those rows are
  search summaries.
- Quebec licence class for a car towing a heavy trailer.
- Towing speed limits: only California's 55 mph was found; none found for
  TX, ON, BC, QC, AB. Other US states (several have trailer speed limits)
  were not researched.
- CA DMV RV handbook is the 2011 edition (DL 648 rev. 11/2011); licence
  thresholds should be re-checked against the current handbook.
- GAO height table is 2015 data.
