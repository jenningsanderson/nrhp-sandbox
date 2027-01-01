---
nrhp_ref: '85002789'
name: Broadway Tower
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: 915f1b4b-6aa6-48ad-81f4-e2e9f48ec508
overture_version: 1
status: finished
held_reason: null
lon: -97.8774318
lat: 36.39701515
eave_height_m: 46.0
total_height_m: 52.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002789.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002789.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002789
sculpt: sculpt.py
anchor:
  lon: -97.8774318
  lat: 36.39701515
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005eb23bee257858c063da92b0ca32424016d5c7e8257858c0f1ab2814d8324240d9092fc1297858c0d9695a18d832424020e7a2c6297858c04b98c4b4ca3242405eb23bee257858c063da92b0ca324240
  bbox:
  - -97.8775498
  - 36.3968106
  - -97.8773138
  - 36.3972197
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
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

# 85002789 — Broadway Tower

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1931 Art Deco Broadway Tower: buff brick, base 75x150ft, tower 75x90ft floors 2-14, two-story penthouse, six-bay front/five-bay sides, two-story entry, terra-cotta sunrise/zigzag crown, mosaic spandrels. Photos viewed (front, crown, entrance, east).

## Match decision

Chosen GERS `915f1b4b-6aa6-48ad-81f4-e2e9f48ec508` v1, score 61.0, dist 4.0 m,
area 949.9 m², sources OpenStreetMap. named Broadway Tower, score 61 dist 4.0m, 950m2 base footprint; identity confident.
Anchor = footprint ring vertex-mean (-97.8774318, 36.39701515), never the NRHP point [-97.87759416899996, 36.396836532000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.

Heights eave 46.0 m / total 52.0 m from nomination form and photo
proportion. Wall [0.76, 0.62, 0.46, 1], roof [0.5, 0.47, 0.44, 1], accent [0.62, 0.72, 0.7, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 85002789 Broadway Tower
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: side-elevation windows detached from tower in render; crown/entry detail simplified
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1931 Art Deco Broadway Tower: buff brick, base 75x150ft, tower 75x90ft floors 2-14, two-story penthouse, six-bay front/five-bay sides, two-story entry, terra-cotta sunrise/zigzag crown, mosaic spandrels. Photos viewed (front, crown, entrance, east). Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 61.0, dist 4.0 m, area 949.9 m², sources OpenStreetMap. named Broadway Tower, score 61 dist 4.0m, 950m2 base footprint; identity confident. Anchor = footprint ring vertex-mean (-97.8774318, 36.39701515), never the NRHP point [-97.87759416899996, 36.396836532000066]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (171 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
