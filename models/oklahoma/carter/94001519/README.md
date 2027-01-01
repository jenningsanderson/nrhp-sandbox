---
nrhp_ref: '94001519'
name: Bethel Missionary Baptist Church
state: oklahoma
county: carter
city: Tatums
address: Jct. of Webster and Lane Sts., SE corner
gers_id: bd4c51c5-a34e-4a16-8aeb-d3ded56c80b0
overture_version: 2
status: finished
held_reason: null
lon: -97.4614964
lat: 34.48240257
eave_height_m: 4.0
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001519.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001519.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001519
sculpt: sculpt.py
anchor:
  lon: -97.4614964
  lat: 34.48240257
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000def9ea4f875d58c0f65ca626c13d4140bf5e06088b5d58c0d9e7d610c13d414083a279008b5d58c06924f895bd3d4140a33d5e48875d58c0f2d9f0aabd3d4140def9ea4f875d58c0f65ca626c13d4140
  bbox:
  - -97.4616108
  - 34.4823482
  - -97.461382
  - 34.482457
publishable: true
footprint_problem: none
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

# 94001519 — Bethel Missionary Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Bethel Missionary Baptist Church: 40x60 ft one-story wood clapboard gable-end church, front-gabled asphalt roof slight overhang, square pyramidal enclosed bell tower at west/front end with vents/lightning rod, central double doors, five 1/1 windows each side. Photos viewed.

## Match decision

Chosen GERS `bd4c51c5-a34e-4a16-8aeb-d3ded56c80b0` v2, score 90.0, dist 0.0 m,
area 244.7 m², sources OpenStreetMap, Microsoft ML Buildings. Score 90.0 point-in margin 66.1, 245m2 vs 40x60ft=223m2. Identity confidence high.
Anchor = footprint ring vertex-mean (-97.46149640, 34.48240257), never the NRHP point
(-97.46156919899994, 34.48235837800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.8×20.8 m frame on footprint axes (u at 90.8°),
   roof/tower massing per nomination (gable_v).
2. Openings/features: 3-bay front / 5-bay sides, 1 floor(s),
   rect openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.

Heights eave 4.0 m / total 6.8 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 94001519 Bethel Missionary Baptist Church
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Bethel Missionary Baptist Church: 40x60 ft one-story wood clapboard gable-end church, front-gabled asphalt roof slight overhang, square pyramidal enclosed bell tower at west/front end with vents/lightning rod, central double doors, five 1/1 windows each side. Photos viewed. Model: 1. Massing: footprint-rooted 11.8×20.8 m frame on footprint axes (u at 90.8°), roof/tower massing per nomination (gable_v). 2. Openings/features: 3-bay front / 5-bay sides, 1 floor(s), rect openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as  Match: score 90.0, dist 0.0 m, area 244.7 m², sources OpenStreetMap, Microsoft ML Buildings. Score 90.0 point-in margin 66.1, 245m2 vs 40x60ft=223m2. Identity confidence high. Anchor = footprint ring vertex-mean (-97.46149640, 34.48240257), never the NRHP point (-97.46156919899994, 34.48235837800007). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
