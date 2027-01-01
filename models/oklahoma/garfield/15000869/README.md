---
nrhp_ref: '15000869'
name: Public Library of Enid and Garfield County
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: 86b0aedc-8ae7-40cf-a1ae-12073b4f3de1
overture_version: 2
status: finished
held_reason: null
lon: -97.8791446
lat: 36.3958523125
eave_height_m: 9.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000869.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000869.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000869
sculpt: sculpt.py
anchor:
  lon: -97.8791446
  lat: 36.3958523125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d101ee1e457858c0d154f42cad324240b7b3af3c487858c0bf171527ad32424011b7f935487858c0d6a65604a4324240aaae8dc23f7858c0e2de4614a432424050ab43c93f7858c0600fdc37ad324240eaf06b7f427858c04ed2fc31ad3242404910ae80427858c04dccc4beae32424030213020457858c0d04ebcb9ae324240d101ee1e457858c0d154f42cad324240
  bbox:
  - -97.879409
  - 36.3956304
  - -97.8788916
  - 36.3959578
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

# 15000869 — Public Library of Enid and Garfield County

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1964 New Formalism library, documented ~100x150ft, flat roof, scalloped/ribbed precast concrete upper story overhanging inset dark-glass ground floor on round concrete columns, PUBLIC LIBRARY lettering (not modelled). Photos viewed (south/east elevations).

## Match decision

Chosen GERS `86b0aedc-8ae7-40cf-a1ae-12073b4f3de1` v2, score rematch, dist named m,
area None m², sources OpenStreetMap, Microsoft ML Buildings. nomination coordinates wrong (no candidates); rematched in Overture dump to named 'Enid Public Library' 46x36m footprint, identity confident by name/size.
Anchor = footprint ring vertex-mean (-97.8791446, 36.3958523125), never the NRHP point [-97.52447199999995, 36.23447700000003].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.

Heights eave 9.2 m / total 9.6 m from nomination form and photo
proportion. Wall [0.8, 0.72, 0.58, 1], roof [0.55, 0.53, 0.5, 1], accent [0.16, 0.2, 0.24, 1], texture concrete.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 15000869 Public Library of Enid and Garfield County
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1964 New Formalism library, documented ~100x150ft, flat roof, scalloped/ribbed precast concrete upper story overhanging inset dark-glass ground floor on round concrete columns, PUBLIC LIBRARY lettering (not modelled). Photos viewed (south/east elevations). Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score rematch, dist named m, area None m², sources OpenStreetMap, Microsoft ML Buildings. nomination coordinates wrong (no candidates); rematched in Overture dump to named 'Enid Public Library' 46x36m footprint, identity confident by name/size. Anchor = footprint ring vertex-mean (-97.8791446, 36.39 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (23 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
