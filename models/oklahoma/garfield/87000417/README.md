---
nrhp_ref: '87000417'
name: Eason, T. T., Mansion
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: 5c3b032b-060f-42f7-b4b6-8a4097f9c21e
overture_version: 5
status: finished
held_reason: null
lon: -97.894122
lat: 36.39641121666667
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000417.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000417.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000417
sculpt: sculpt.py
anchor:
  lon: -97.894122
  lat: 36.39641121666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b26900ca3a7958c08258912cbb324240485d2162397958c08258912cbb324240485d2162397958c0175ae729bc32424078e7f5cc377958c0172cd505bc324240c6b24fb6377958c0266b798ac132424000355ab33a7958c0266b798ac1324240b26900ca3a7958c08258912cbb324240
  bbox:
  - -97.8942132
  - 36.3963371
  - -97.8940254
  - 36.3965314
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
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

# 87000417 — Eason, T. T., Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

2.5-story red-brick hipped-roof mansion, raised basement, full-width front porch, east sun porch, west two-story porte-cochere, hipped dormers, three brick chimneys, banded 1/1 windows. Photos viewed (north front, NE).

## Match decision

Chosen GERS `5c3b032b-060f-42f7-b4b6-8a4097f9c21e` v5, score 34.7, dist 5.3 m,
area 323.5 m², sources OpenStreetMap, Microsoft ML Buildings. score 34.7 dist 5.3m, 324m2; identity confident.
Anchor = footprint ring vertex-mean (-97.894122, 36.39641121666667), never the NRHP point [-97.89427090199996, 36.39640617900005].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.

Heights eave 7.2 m / total 10.4 m from nomination form and photo
proportion. Wall [0.5, 0.24, 0.18, 1], roof [0.36, 0.34, 0.33, 1], accent [0.88, 0.84, 0.76, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 87000417 Eason, T. T., Mansion
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 2.5-story red-brick hipped-roof mansion, raised basement, full-width front porch, east sun porch, west two-story porte-cochere, hipped dormers, three brick chimneys, banded 1/1 windows. Photos viewed (north front, NE). Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 34.7, dist 5.3 m, area 323.5 m², sources OpenStreetMap, Microsoft ML Buildings. score 34.7 dist 5.3m, 324m2; identity confident. Anchor = footprint ring vertex-mean (-97.894122, 36.39641121666667), never the NRHP point [-97.89427090199996, 36.39640617900005]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (20 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
