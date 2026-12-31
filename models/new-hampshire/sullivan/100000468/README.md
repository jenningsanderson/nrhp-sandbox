---
nrhp_ref: 100000468
name: Richards, Dexter, & Sons Woolen Mill
state: new-hampshire
county: sullivan
city: Newport
address: 169 Sunapee St.
gers_id: f618b287-e036-4fe5-beab-2ad2da24a093
overture_version: 4
status: held
lon: -72.163844033
lat: 43.366166083
eave_height_m: 4.3
total_height_m: 20.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000468.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000468.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000468
sculpt: sculpt.py
anchor:
  lon: -72.163844033
  lat: 43.366166083
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000031a715f07c0a52c05e49f25cdfae4540ea25c6327d0a52c0dbf40c86dfae45407ee200fa7d0a52c0ad0617e1dcae4540d3bb1d867b0a52c0bf492e5adbae45401b12f7587a0a52c00b4b9759dfae45400eba298a7c0a52c0e69c8eb6e0ae454031a715f07c0a52c05e49f25cdfae4540
  bbox:
  - -72.163939
  - 43.3660691
  - -72.1637175
  - 43.3662327
publishable: false
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held (sullivan-0): only contributing office modelled
  inside fragment footprint; actual 4-storey 142x116ft mill + 5-storey Romanesque
  SW tower unrooted in any footprint, footprint fit 1 (JUDGE)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 1.0
  footprint_fit: 1.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held (sullivan-0): only contributing office
    modelled inside fragment footprint; actual 4-storey 142x116ft mill + 5-storey
    Romanesque SW tower unrooted in any footprint, footprint fit 1 (JUDGE)'
  sculptor_agent: e2686e57-32b9-41d4-82fd-975bd65b3f4f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100000468 — Richards, Dexter, & Sons Woolen Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence
Text-only (Photos PDF not digitized). 1905 complex: main 4-story brick mill 142x116ft, 15-bay north facade, Romanesque 5-story SW tower (not in chosen footprint, see match); contributing 1905 office 45x30ft brick, slate flared hip roof, granite belt below windows, header-brick course above, centered north entry under copper canopy flanked by arched 6/2 windows, east secondary entry + three arched 6/1, west two bays, south five openings each of two levels.

## Match decision
identity_held: score35.4 dist4.6m area185m2 irregular ML fragment at NRHP point; main mill footprint absent from candidates (next 275m+), chosen fragment is office-area (office 13.7x9.1m) so office sculpted inside fragment, main mill/tower not modelled - footprint does not contain them. Chosen GERS `f618b287-e036-4fe5-beab-2ad2da24a093` v4, score 35.4, dist 4.6 m, area 185.3 m2, sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.163844033, 43.366166083), never the NRHP point (-72.16383199299997, 43.36603706600005).

## Model / stages / heights
1. Massing: footprint-rooted block(s)/roof/tower per evidence (frame u at -8 deg).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tower caps as documented; lettering not modelled.
Heights eave 4.3 m / total 6.9 m from nomination form and photo proportion. Unseen elevations follow documented rhythm. Mapillary not used.
5. Fix (stage-5, judge HELD 2.60): main 4-storey 142x116ft mill (15-bay north, 10-bay east, flat roof) and 5-storey Romanesque SW tower (triple top arches, hip cap) now modelled at nomination size south of the office toward the Sugar River; office south elevation corrected to five openings on each of two levels, flared eave added, undocumented chimney removed. No mill footprint exists in Overture within 500m (only house-size outlines), so mill massing is rooted relative to the office fragment, not footprint-locked — footprint identity remains held. Total height now 20.5m (tower).
6. Fix (stage-6, re-judge HELD 2.80): tower moved from SW to front/west (NW) corner with north-face entrance, 15-bay north facade now east of tower; low picker/boiler/dye appendage blocks added along south (documented existence, sizes inferred). Mill still not footprint-rooted (no mill footprint in Overture) — footprint identity remains held/fragment.

## Judge reviews

# Judge review — 100000468 Richards, Dexter, & Sons Woolen Mill
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 2/3/3/4/1 = 2.60
Verdict: HELD
Largest discrepancy: Model the actual 4-story 142x116 ft mill and 5-story Romanesque SW tower; only the contributing office is present, inside a fragment footprint.
footprintProblem: fragment

As an office model this is credible: 13.6x9.2 m brick block, hip roof, centered north entry under canopy, arched flanking windows, belt/header courses.
But the listed resource is the mill complex; the main mill, tower, picker/boiler/dye appendages are entirely absent because the chosen footprint does not contain them.
South elevation shows arch+basement rows rather than five openings on each of two levels; hip is not flared and the chimney is undocumented.
Identity/footprint fit therefore fails regardless of office fidelity.

## Re-judge after stage 5
Re-judge scores: 3/3/3/4/1 = 2.80
Verdict: HELD
Largest discrepancy: Tower is placed at the far SW corner, but nomination puts it at the front/west (NW) corner with the 15-bay north facade east of it; mill is not footprint-rooted and picker/boiler/dye appendages are absent.
footprintProblem: fragment
Main 142x116 ft mill and 5-storey tower now exist and office south front/flared eave/chimney fixes are verified, a real improvement in completeness.
But massing is rooted only relative to the office fragment, south windows/12-bay rhythm are partly invented, and tower entrance/corner are wrong vs Section 7.
Improvement from prior mean 2.60, still HELD on footprint fit.

## Re-judge after stage 6
Re-judge scores: 3/4/3/4/1 = 3.00
Verdict: HELD
Largest discrepancy: Picker/boiler/dye appendages are low blocks along the south, but Section 7 puts a 3-storey picker west of the tower with dynamo/boiler/dye further west/southwest; mill remains unrooted in any footprint.
footprintProblem: fragment
Tower now at front/west (NW) corner with north entrance and 15-bay north facade east of it (8 lowest windows), matching Section 7; candidate verified identical to rounds/stage-6.gltf.
Regression check vs stage 3: completeness is far better than office-only stage 3 and window rhythm is regular, but south appendages and 12-bay south rhythm are invented placement/complexity.
Improvement from stage-5 mean 2.80 to 3.00, still HELD on fragment footprint fit.
