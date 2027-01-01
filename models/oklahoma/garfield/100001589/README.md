---
nrhp_ref: '100001589'
name: Babe's Package Store
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: b47e9ae7-6cfc-4bd8-87d2-e98c98c5503c
overture_version: 5
status: finished
held_reason: null
lon: -97.87525265
lat: 36.394598025
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001589.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001589.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001589
sculpt: sculpt.py
anchor:
  lon: -97.87525265
  lat: 36.394598025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006fc3de7a037858c0ddd0949d7e324240d5b9fd4d037858c01589aeb085324240f2fa82cc047858c015b7c0d4853242408c0464f9047858c0ddd0949d7e3242406fc3de7a037858c0ddd0949d7e324240
  bbox:
  - -97.8753036
  - 36.394489
  - -97.8752017
  - 36.3947092
footprint_problem: none
publishable: true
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

# 100001589 — Babe's Package Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1959-60 Googie package store: thin-shell concrete butterfly roof with prow corners floating over glass walls, eight-sided oblique plan, stacked-stone end wall, exposed steel columns. Photos viewed (front, corner, aerial).

## Match decision

Chosen GERS `b47e9ae7-6cfc-4bd8-87d2-e98c98c5503c` v5, score 90.0, dist 0.0 m,
area 197.2 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in-footprint, 197m2; footprint is roof-scale polygon, identity confident.
Anchor = footprint ring vertex-mean (-97.87525265, 36.394598025), never the NRHP point [-97.87522999999999, 36.394600000000025].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.

Heights eave 3.4 m / total 5.6 m from nomination form and photo
proportion. Wall [0.62, 0.72, 0.74, 1], roof [0.92, 0.9, 0.85, 1], accent [0.45, 0.36, 0.3, 1], texture glass.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 100001589 Babe's Package Store
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: oblique 8-sided plan simplified to footprint frame
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1959-60 Googie package store: thin-shell concrete butterfly roof with prow corners floating over glass walls, eight-sided oblique plan, stacked-stone end wall, exposed steel columns. Photos viewed (front, corner, aerial). Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 197.2 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in-footprint, 197m2; footprint is roof-scale polygon, identity confident. Anchor = footprint ring vertex-mean (-97.87525265, 36.394598025), never the NRHP point [-97.87522999999999, 36.39460000000002 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (7 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
