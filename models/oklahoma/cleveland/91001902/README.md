---
nrhp_ref: '91001902'
name: Gimeno, Patricio, House
state: oklahoma
county: cleveland
city: Norman
address: 800 Elm St.
gers_id: 69b7d1f4-bd56-42d8-8490-cf3ee5ac55ec
overture_version: 1
status: finished
held_reason: null
lon: -97.44820655
lat: 35.20551194
eave_height_m: 7.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001902.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001902.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001902
sculpt: sculpt.py
anchor:
  lon: -97.44820655
  lat: 35.20551194
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000006add1bcad5c58c0064c3b90509a4140be56f8e9ae5c58c018891a96509a4140e8d5a5ebae5c58c06c7308c14f9a4140635e471cb25c58c00d6bcfd14f9a4140167ce420b25c58c014909b864d9a4140dc9db5dbae5c58c0ded8fd744d9a4140591bbee0ae5c58c05110e1044b9a414060c724c8ad5c58c03fd301ff4a9a414006add1bcad5c58c0064c3b90509a4140
  bbox:
  - -97.4483721
  - 35.2054137
  - -97.4481041
  - 35.2055843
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

# 91001902 — Gimeno, Patricio, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Patricio Gimeno House 1927: two-story Spanish Colonial Revival stucco concrete, 52 ft east facade 50 ft deep, cross-gabled variegated mission tile roof, Spanish Baroque limestone entry quoins/palmette, diamond-paned steel casements limestone surrounds balconets, 44x6 ft uncovered porch low wall urn posts, gable-wall chimney bell-tower cap. Photos viewed.

## Match decision

Chosen GERS `69b7d1f4-bd56-42d8-8490-cf3ee5ac55ec` v1, score 39.8, dist 0.2 m,
area 256.1 m², sources OpenStreetMap. Score 39.8 dist 0.2m margin 22.0, 256m2 vs 52x50ft=241m2; current name Saint Anselm center. Identity confidence high.
Anchor = footprint ring vertex-mean (-97.44820655, 35.20551194), never the NRHP point
(-97.44810970699996, 35.20558508600004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.8×24.2 m frame on footprint axes (u at 89.3°),
   roof/tower massing per nomination (gable_u).
2. Openings/features: 6-bay front / 4-bay sides, 2 floor(s),
   rect openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.

Heights eave 7.0 m / total 9.6 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 91001902 Gimeno, Patricio, House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Patricio Gimeno House 1927: two-story Spanish Colonial Revival stucco concrete, 52 ft east facade 50 ft deep, cross-gabled variegated mission tile roof, Spanish Baroque limestone entry quoins/palmette, diamond-paned steel casements limestone surrounds balconets, 44x6 ft uncovered porch low wall urn posts, gable-wall chimney bell-tower cap. Photos viewed. Model: 1. Massing: footprint-rooted 18.8×24.2 m frame on footprint axes (u at 89.3°), roof/tower massing per nomination (gable_u). 2. Openings/features: 6-bay front / 4-bay sides, 2 floor(s), rect openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as  Match: score 39.8, dist 0.2 m, area 256.1 m², sources OpenStreetMap. Score 39.8 dist 0.2m margin 22.0, 256m2 vs 52x50ft=241m2; current name Saint Anselm center. Identity confidence high. Anchor = footprint ring vertex-mean (-97.44820655, 35.20551194), never the NRHP point (-97.44810970699996, 35.2055850860 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
