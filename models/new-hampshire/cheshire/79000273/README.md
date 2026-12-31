---
nrhp_ref: 79000273
name: Richmond Town Hall
state: new-hampshire
county: cheshire
city: Richmond
address: NH 32
gers_id: 23bff921-f204-4fe6-9c85-be4c253e2ec9
overture_version: 1
status: finished
lon: -72.268518887
lat: 42.762493225
eave_height_m: 6.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000273.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000273.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000273
sculpt: sculpt.py
anchor:
  lon: -72.268518887
  lat: 42.762493225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ff25a94c311152c07bd6daa09b614540fe6ac482311152c088765fdf986145409a385e262f1152c059688c7b986145409a4f67382f1152c0d09e268e9761454030e4c74e2e1152c01232906797614540777c201e2e1152c046f762de99614540d698c6e52e1152c0f3261aff99614540c444decd2e1152c03a8b28379b614540ff25a94c311152c07bd6daa09b614540
  bbox:
  - -72.2686469
  - 42.762433
  - -72.2684398
  - 42.7625619
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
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

# 79000273 — Richmond Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1780 plain white clapboard meetinghouse/town hall 30ft wide x 40ft deep, no steeple, slate roof (1884), two ground windows front(west)+rear(east), three each side, 6/6 sash; circular front window removed, upper side windows removed, center upper front replaced by three-sash unit; privy-woodshed added rear(east). Photo p1 viewed: gable front, central door, tall ground windows, five upper windows, TOWN HALL sign (lettering not modelled).

## Match decision

CONFIDENT by name: top candidate OSM-named 'Richmond Town Hall' name-sim 1.00 score 30.5 dist 34.5m (NRHP point offset), 149.7m2 incl rear privy-woodshed; main block in footprint ~12x9.5m matches 40x30ft. Rejected nearer ML candidates 360289c7 (174.4m2 L-shape north) and b28dd255 (107.6m2 rectangle SE) - unnamed, wrong position vs named footprint. Chosen GERS `23bff921-f204-4fe6-9c85-be4c253e2ec9` v1, score 30.5,
dist 34.5 m, area 149.7 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-72.268518887, 42.762493225), never the NRHP point
(-72.26842821699995, 42.76285900200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/roof and documented wings/extensions
   (u axis 90.0°; see sculpt.py `massing()`).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos
   (`openings()`).
3. Refinement: bands/cornices, chimneys, porch/tower/bays, steps as documented
   (`refinement()`); lettering not modelled.

Heights eave 6.2 m / total 10.0 m from nomination
form/dimensions and photo proportion. Unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 79000273 Richmond Town Hall
Judge agent: separate judge 081919be-7838-4171-9346-30474e2cf715
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Shrink the rear privy-woodshed block, modelled nearly half the main footprint and strongly offset.
footprintProblem: none
Plain 30x40 ft white clapboard meetinghouse, no steeple, slate gable roof, centre door, two tall front ground windows and five upper front units (three-sash centre) match text/photo.
Three ground windows per side and two rear, with upper side windows removed, is correctly observed; a small remaining upper side window in photo is missed.
Sign board is present without TOWN HALL lettering; 1884 chimney included.
Named footprint match exact in bbox; only the oversized rear privy-woodshed massing detracts.
