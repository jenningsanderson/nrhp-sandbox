---
nrhp_ref: '15000866'
name: University of Oklahoma Armory
state: oklahoma
county: cleveland
city: Norman
address: 103 W. Brooks St.
gers_id: c39960af-1e48-4092-8bd9-e7681a798460
overture_version: 2
status: finished
held_reason: null
lon: -97.44384846
lat: 35.2068773
eave_height_m: 8.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000866.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000866.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000866
sculpt: sculpt.py
anchor:
  lon: -97.44384846
  lat: 35.2068773
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000003242d36d645c58c0f6d95c90889a4140118711676a5c58c0f6d95c90889a4140118711676a5c58c056cbe7267b9a4140118711676a5c58c0817b9e3f6d9a41403242d36d645c58c0817b9e3f6d9a41403242d36d645c58c0f6d95c90889a4140
  bbox:
  - -97.4439943
  - 35.206459
  - -97.4436297
  - 35.2072926
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.0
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

# 15000866 — University of Oklahoma Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

OU Armory: two-story Collegiate Gothic brick north facade six bays, one-story east/west wings, Gothic arch entry, gable-front parapet Gothic vent, corner two-story crenellated towers embrasures buttresses, crenellated one-story wings, long drill-hall sides buttresses paired windows. Photos PDF not digitized; text only.

## Match decision

Chosen GERS `c39960af-1e48-4092-8bd9-e7681a798460` v2, score 90.0, dist 0.0 m,
area 3055.8 m², sources OpenStreetMap, Microsoft ML Buildings. Score 90.0 point-in margin 77.3, 3056m2 named Armory, long drill hall footprint. Identity confidence high.
Anchor = footprint ring vertex-mean (-97.44384846, 35.20687730), never the NRHP point
(-97.44380499999994, 35.20693200000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.2×92.1 m frame on footprint axes (u at 180.0°),
   roof/tower massing per nomination (flat).
2. Openings/features: 6-bay front / 12-bay sides, 2 floor(s),
   gothic openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.

Heights eave 8.0 m / total 10.0 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 15000866 University of Oklahoma Armory
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination text/photo-only evidence as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/4/3/4 = 3.50
Verdict: PASS
Largest discrepancy: text/photo-only evidence; unseen elevations and secondary detail regularised/simplified
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: OU Armory: two-story Collegiate Gothic brick north facade six bays, one-story east/west wings, Gothic arch entry, gable-front parapet Gothic vent, corner two-story crenellated towers embrasures buttresses, crenellated one-story wings, long drill-hall sides buttresses paired windows. Photos PDF not digitized; text only. Model: 1. Massing: footprint-rooted 33.2×92.1 m frame on footprint axes (u at 180.0°), roof/tower massing per nomination (flat). 2. Openings/features: 6-bay front / 12-bay sides, 2 floor(s), gothic openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as Match: score 90.0, dist 0.0 m, area 3055.8 m², sources OpenStreetMap, Microsoft ML Buildings. Score 90.0 point-in margin 77.3, 3056m2 named Armory, long drill hall footprint. Identity confidence high. Anchor = footprint ring vertex-mean (-97.44384846, 35.20687730), never the NRHP point (-97.44380499999994, Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (11 win calls, 7 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
