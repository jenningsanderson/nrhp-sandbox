---
nrhp_ref: '85002788'
name: Moore-Lindsay House
state: oklahoma
county: cleveland
city: Norman
address: 508 N. Peters
gers_id: 4a13daa9-6ea6-4f5f-ace2-f9cc1e441488
overture_version: 2
status: finished
held_reason: null
lon: -97.44470025
lat: 35.2254831
eave_height_m: 7.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002788.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002788.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002788
sculpt: sculpt.py
anchor:
  lon: -97.44470025
  lat: 35.2254831
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000030dae385745c58c089168f41dd9c41407198c349755c58c0935cb4b6df9c414016ffd2fd775c58c05f2118acdd9c414005c58f31775c58c0e93ea5efda9c414058f49892765c58c0e9c8db5bdb9c41402326f26e765c58c02b2e3311db9c41407d186bc9745c58c0a71bcd36dc9c414018224cf6745c58c0cb4dd4d2dc9c414030dae385745c58c089168f41dd9c4140
  bbox:
  - -97.4448237
  - 35.2254314
  - -97.444612
  - 35.2255772
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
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

# 85002788 — Moore-Lindsay House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Moore-Lindsay House 1899 Queen Anne: two-story half-basement/attic ~35x60 ft wood frame clapboard/shingles painted yellow, gabled cedar-shingle roof iron cresting, wraparound porch seven Tuscan columns spindle railing, turret 15/1 windows diagonal muntins, porthole red glass, three dormers two chimneys. Photos viewed.

## Match decision

Chosen GERS `4a13daa9-6ea6-4f5f-ace2-f9cc1e441488` v2, score 56.8, dist 2.6 m,
area 183.6 m², sources OpenStreetMap, Microsoft ML Buildings. Named candidate 184m2 dist 2.6m score 56.8 vs 35x60ft=195m2; 227m2 neighbour rejected. Identity confidence high.
Anchor = footprint ring vertex-mean (-97.44470025, 35.22548310), never the NRHP point
(-97.44459997999996, 35.22546556800006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.9×11.9 m frame on footprint axes (u at 24.7°),
   roof/tower massing per nomination (gable_u).
2. Openings/features: 4-bay front / 4-bay sides, 2 floor(s),
   rect openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.

Heights eave 7.0 m / total 10.0 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 85002788 Moore-Lindsay House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: documented porch, turret absent/weak in sculpt.py
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Moore-Lindsay House 1899 Queen Anne: two-story half-basement/attic ~35x60 ft wood frame clapboard/shingles painted yellow, gabled cedar-shingle roof iron cresting, wraparound porch seven Tuscan columns spindle railing, turret 15/1 windows diagonal muntins, porthole red glass, three dormers two chimneys. Photos viewed. Model: 1. Massing: footprint-rooted 16.9×11.9 m frame on footprint axes (u at 24.7°), roof/tower massing per nomination (gable_u). 2. Openings/features: 4-bay front / 4-bay sides, 2 floor(s), rect openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as  Match: score 56.8, dist 2.6 m, area 183.6 m², sources OpenStreetMap, Microsoft ML Buildings. Named candidate 184m2 dist 2.6m score 56.8 vs 35x60ft=195m2; 227m2 neighbour rejected. Identity confidence high. Anchor = footprint ring vertex-mean (-97.44470025, 35.22548310), never the NRHP point (-97.4445999799 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 win calls, 3 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
