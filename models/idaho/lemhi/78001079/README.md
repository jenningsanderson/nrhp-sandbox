---
nrhp_ref: '78001079'
name: Odd Fellows Hall
state: idaho
county: lemhi
city: Salmon
address: 516 Main St.
gers_id: 71dfe25e-1431-4754-ba1e-14e02317268f
overture_version: 1
status: finished
lon: -113.89298605
lat: 45.17558985
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001079
sculpt: sculpt.py
anchor:
  lon: -113.89298605
  lat: 45.17558985
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bccb457c27795cc0c0a37cf77d964640b57867a329795cc03ff1ad5978964640a578a6e125795cc0b29e5a7d75964640accb84ba23795cc03251291b7b964640bccb457c27795cc0c0a37cf77d964640
  bbox:
  - -113.8931664
  - 45.1754605
  - -113.8928057
  - 45.1757192
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001079 — Odd Fellows Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-4.gltf` (= candidate, re-root fix).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1874 two-story Greek Revival frame hall, lodge upstairs/store down, gable returns, 1888 wood front mimicking cast iron, Ionic pilasters, inset double doors, balcony. Photo front from west: steep front gable, two tall upper windows, balcony, storefronts flanking doors. Signage not modelled.

## Match decision

Chosen top candidate 71dfe25e (440.4 m2, 1.1 m): SE neighbour in the Main St row, consistent with 516 Main St SE of 510-514; square outline is a merged envelope (frame hall + rear/adjacent), narrow 10.6 m-front hall modelled in its SE half, steep front gable/balcony kept. Duplicate claim by 82000352 (200 Main St, NW end of commercial row) rejected by address - 71dfe25e belongs to 516 Main. Merged-envelope flagged. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `71dfe25e-1431-4754-ba1e-14e02317268f` v1, score 38.9, dist 1.1 m, area 440.4 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-113.892986050, 45.175589850), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.6x21.6 m block on footprint axes (u at 152°, front at +v, centre offset OU=-5.0 OV=0.0 in envelope), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses as documented; lettering not modelled.

Heights eave 6.4 m / total 9.2 m from nomination form and
photo proportion. Palette wall [0.93, 0.91, 0.86, 1], roof [0.45, 0.44, 0.43, 1], accent [0.85, 0.82, 0.76, 1],
texture clapboard. Gaps: unseen elevations follow documented rhythm; front
orientation inferred from photo caption/address, flagged where assumptive.
Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 78001079 Odd Fellows Hall (lemhi, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-1, plus idaho-matches.json match evidence. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color.

Scores: 4/3/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: Side elevation openings are sparse/irregular (3 windows) and gable returns/Ionic pilasters are weak
footprintProblem: none

Photo: steep front-gabled white frame hall, two tall upper windows, balcony over inset double doors flanked by storefronts. Model captures gable massing, balcony, storefront and white clapboard; point-in-footprint match is the correct side of the duplicate Odd Fellows claim (78001080 is the adjacent buff-brick hall). Fix side bay rhythm and pilaster/return detail; signage correctly omitted.
