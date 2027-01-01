---
nrhp_ref: '96000376'
name: Spring Dell School
state: oklahoma
county: lincoln
city: Meeker
address: 5 mi. S, .5 W of Jct. of US 66 and OK 18
gers_id: 06c38811-47e1-4664-9afe-589d5acc8469
overture_version: 4
status: finished
held_reason: null
lon: -96.89216175
lat: 35.6256031
eave_height_m: 3.8
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000376.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000376.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000376
sculpt: sculpt.py
anchor:
  lon: -96.89216175
  lat: 35.6256031
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e27c4512183958c097f7dd1912d041402355ca21183958c025027a8615d041401c02ec481a3958c01fcf786c15d04140db2967391a3958c092c4dcff11d04140e27c4512183958c097f7dd1912d04140
  bbox:
  - -96.8922293
  - 35.6255493
  - -96.8920942
  - 35.6256569
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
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

# 96000376 — Spring Dell School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

WPA Spring Dell School rectangular one-story asphalt gable native stone painted red, weatherboard white gables, red brick slope chimney west, ribbon windows infilled, gabled entrance brackets exposed rafters, paired south windows vent (photo distant).

## Match decision

Chosen GERS `06c38811-47e1-4664-9afe-589d5acc8469` v4. score 90.0 dist 0.0m. Overture height 3.6924712657928467.
Anchor = footprint ring vertex-mean (-96.89216175, 35.62560310), never the NRHP point
(-96.89209974699997, 35.62557179800007).
Frame u at 0.0deg, model rect u -6.11..6.11 v -5.95..5.95, front W.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, gable_u roof, eave 3.8 m / total 6.3 m.
2. Openings/features: 5 front bays, 2 side bays, 1 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.62, 0.36, 0.3, 1] ROOF [0.38, 0.36, 0.34, 1] ACCENT [0.9, 0.87, 0.8, 1] texture stone.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 96000376 Spring Dell School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: WPA Spring Dell School rectangular one-story asphalt gable native stone painted red, weatherboard white gables, red brick slope chimney west, ribbon windows infilled, gabled entrance brackets exposed rafters, paired south windows vent (photo distant). Model: 1. Massing: footprint-rooted block, gable_u roof, eave 3.8 m / total 6.3 m. 2. Openings/features: 5 front bays, 2 side bays, 1 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.62, 0.36, 0.3, 1] ROOF [0.38, 0.36, 0.34 Match: Chosen GERS `06c38811-47e1-4664-9afe-589d5acc8469` v4. score 90.0 dist 0.0m. Overture height 3.6924712657928467. Anchor = footprint ring vertex-mean (-96.89216175, 35.62560310), never the NRHP point (-96.89209974699997, 35.62557179800007). Frame u at 0.0deg, model rect u -6.11..6.11 v -5.95..5.95, f Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
