---
nrhp_ref: 03000960
name: Hog Park Guard Station
state: colorado
county: jackson
city: Cowdry
address: Routt National Forest
gers_id: 31b0cb1f-816d-4ae9-bc9d-2c620223f79e
overture_version: 4
status: finished
held_reason: null
lon: -106.8143512
lat: 40.998976
eave_height_m: 3.0
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000960.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000960.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000960
sculpt: sculpt.py
anchor:
  lon: -106.8143512
  lat: 40.998976
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000200c3cf71eb45ac0bd512b4cdf7f4440a9dbd9571eb45ac0d124b1a4dc7f4440271763601db45ac0d6e1e82add7f44409d47c5ff1db45ac0c30e63d2df7f4440200c3cf71eb45ac0bd512b4cdf7f4440
  bbox:
  - -106.81439
  - 40.998921
  - -106.814293
  - 40.999018
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000960 — Hog Park Guard Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; assumptive sole candidate 24.4m; footprint oversize vs 14x28ft text. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Front-gabled 1-story log cabin 14x28ft, 8ft ceiling, square-notched logs, shake gable, stone/concrete foundation, interior brick ridge chimney, 1 window each E/W/S wall, north door 1-bay roofed porch. Photo1 viewed: log gable end.

## Match decision

Chosen GERS `31b0cb1f-816d-4ae9-bc9d-2c620223f79e` v4, candidate #0, score 15.6, dist 24.4 m,
area 50.3 m², name None, sources ['Microsoft ML Buildings'], evidence ['dist 24.4m'].
Footprint problem: assumptive sole candidate 24.4m; footprint oversize vs 14x28ft text.
Anchor = footprint ring vertex-mean (-106.8143512, 40.998976), never the NRHP point [-106.81459227599998, 40.99879813000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.5×4.3 m block on footprint axes (u at 109.6°,
   front at +v), gable roof, eave 3.0 m / total 4.8 m.
2. Openings/features: 2 front bays, 1 floor(s), rect windows, central door;
   features: porch,chimney.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.45, 0.32, 0.2, 1] roof [0.4, 0.3, 0.22, 1],
   texture log. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 03000960 Hog Park Guard Station

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 4, openings/bays 3, features 3.5, materials/color 3.5, footprint fit 3.5 (mean 3.50)
Verdict: PASS (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: windows oversized for 14x28ft cabin and log coursing only implied by palette/texture; porch/chimney/gable otherwise read correctly
footprintProblem: none
