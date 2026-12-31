---
nrhp_ref: '79000805'
name: Evans, D. L., Sr., Bungalow
state: idaho
county: oneida
city: Malad City
address: 203 N. Main St
gers_id: f9754ad3-0272-4e7e-b010-04cc53179426
overture_version: 2
status: finished
held_reason: null
lon: -112.2455455
lat: 42.1900015
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000805.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000805.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000805
sculpt: sculpt.py
anchor:
  lon: -112.2455455
  lat: 42.1900015
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000adf71bedb80f5cc05e9f39eb53184540adf71bedb80f5cc08411fb04501845405c1fd61bb50f5cc08411fb04501845405c1fd61bb50f5cc05e9f39eb53184540adf71bedb80f5cc05e9f39eb53184540
  bbox:
  - -112.245662
  - 42.189942
  - -112.245429
  - 42.190061
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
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

# 79000805 — Evans, D. L., Sr., Bungalow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1916 D.L. Evans Sr. bungalow at corner of N. Main and 200 North, oriented to corner by diagonal walk and oblique entry porch, dark decoratively-coursed brick walls/pillars and two interior chimneys, light stucco/wood trim, emphatic vergeboards/purlins/porch supports, generally L-shaped with porch filling intersection, sun-room NE wing flanked by pillars/low urns with casements under half-timber adornment in low-pitched front-facing (east) gable, complex single-story roof with gables facing three directions and swept overdoor line facing fourth, leaded/stained casements. Photo 1 viewed: east sun-room gable right, porch center-left with swept roof, main gable behind left, two chimneys.

## Match decision

Point-in-footprint, corrected score 90.0, dist 0.0 m, area 252.8 m2, 19.2x13.2 m; north footprint 219a4222 (8.0 m away) rejected as neighbouring house - NRHP point is inside chosen footprint at the Main/200N corner. Margin over next score (32.0).
Chosen GERS `f9754ad3-0272-4e7e-b010-04cc53179426` v2, corrected score 90.0, dist 0.0 m,
area 252.8 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-112.2455455, 42.1900015), never the NRHP point
(-112.24562734499995, 42.190026852000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u=east, v=north),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.4 m / total 5.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps: L plan and oblique porch fitted inside rectangular outline; half-timber/leaded glass simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Awaiting independent judge. No judge scores claimed.

## Stage-5 fix (2026-12-30)

Stage-5 fix: entry porch moved off the south face to the NE corner -- oblique diagonal porch filling the L intersection between the west main block and the east sun-room wing, facing the Main/200 North corner, with brick pillars, columns, swept roof slab and diagonal steps, all inside the outline. Half-timber trim added to the sun-room east gable, flank pillars/urns, purlin brackets; regular invented S/N window grids replaced with sparse irregular openings. Two chimneys and complex low roof retained.

`rounds/stage-5.gltf` = corrected `candidate.gltf`; awaiting independent re-judge. Held status and judge scores unchanged; no JUDGE.md/index edits.
