---
nrhp_ref: 00001581
name: Norman Public Library
state: oklahoma
county: cleveland
city: Norman
address: 329 S. Peters Ave.
gers_id: 32074a30-c54b-4614-9fb0-1b05c569a6bb
overture_version: 1
status: finished
held_reason: null
lon: -97.44006295
lat: 35.2191031
eave_height_m: 5.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001581.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001581.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001581
sculpt: sculpt.py
anchor:
  lon: -97.44006295
  lat: 35.2191031
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000860b994295c58c0f262bc410f9c4140d8e951022c5c58c029965b5a0d9c41402cd7db662a5c58c0d2904ce2079c41405d4d43f9275c58c09c5dadc9099c41400860b994295c58c0f262bc410f9c4140
  bbox:
  - -97.4401861
  - 35.2189906
  - -97.4399398
  - 35.2192156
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

# 00001581 — Norman Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Norman Public Library: Italian Renaissance blond brick one-story raised basement, low flat-topped hipped asphalt roof broad boxed eaves, projecting central entry pavilion brick parapet concrete arch, flanking three arched 16-pane casements fanlights each floor, concrete beltcourse. Photos viewed.

## Match decision

Chosen GERS `32074a30-c54b-4614-9fb0-1b05c569a6bb` v1, score 90.0, dist 0.0 m,
area 306.0 m², sources OpenStreetMap. Score 90.0 point-in, 306m2 original; 456m2 candidate is later addition, rejected. Identity confidence high.
Anchor = footprint ring vertex-mean (-97.44006295, 35.21910310), never the NRHP point
(-97.43999718999999, 35.219095147000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.6×14.9 m frame on footprint axes (u at -64.2°),
   roof/tower massing per nomination (hip).
2. Openings/features: 3-bay front / 4-bay sides, 2 floor(s),
   arch openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.

Heights eave 5.2 m / total 7.0 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 00001581 Norman Public Library
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Norman Public Library: Italian Renaissance blond brick one-story raised basement, low flat-topped hipped asphalt roof broad boxed eaves, projecting central entry pavilion brick parapet concrete arch, flanking three arched 16-pane casements fanlights each floor, concrete beltcourse. Photos viewed. Model: 1. Massing: footprint-rooted 20.6×14.9 m frame on footprint axes (u at -64.2°), roof/tower massing per nomination (hip). 2. Openings/features: 3-bay front / 4-bay sides, 2 floor(s), arch openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as doc Match: score 90.0, dist 0.0 m, area 306.0 m², sources OpenStreetMap. Score 90.0 point-in, 306m2 original; 456m2 candidate is later addition, rejected. Identity confidence high. Anchor = footprint ring vertex-mean (-97.44006295, 35.21910310), never the NRHP point (-97.43999718999999, 35.219095147000075). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
