---
nrhp_ref: '76001558'
name: President's House, University of Oklahoma
state: oklahoma
county: cleveland
city: Norman
address: 401 W. Boyd St.
gers_id: 41065759-1922-4576-9b4a-bbf94d435640
overture_version: 4
status: finished
held_reason: null
lon: -97.4297404
lat: 35.21136723
eave_height_m: 7.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001558.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001558.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001558
sculpt: sculpt.py
anchor:
  lon: -97.4297404
  lat: 35.21136723
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000000a4dbb77f5b58c033326da4119b414046787b10825b58c00fb8ae98119b41408e3ee603825b58c0d7ff94850a9b4140486a46ab7f5b58c066ba7c900a9b414000a4dbb77f5b58c033326da4119b4140
  bbox:
  - -97.4298135
  - 35.2112586
  - -97.4296673
  - 35.2114759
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

# 76001558 — President's House, University of Oklahoma

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

OU President's House: two-story plain box 34x55 ft with one-story east wing 16x24 and two-story west addition 26x26, gracious classic south entrance balcony massive Ionic columns pediment, hipped/gabled shingle roof. Photos viewed.

## Match decision

Chosen GERS `41065759-1922-4576-9b4a-bbf94d435640` v4, score 90.0, dist 0.0 m,
area 310.9 m², sources Microsoft ML Buildings. Score 90.0 point-in margin 56.1, 311m2 main+wings. Identity confidence high.
Anchor = footprint ring vertex-mean (-97.42974040, 35.21136723), never the NRHP point
(-97.42976188699998, 35.21145254500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.9×13.0 m frame on footprint axes (u at -89.3°),
   roof/tower massing per nomination (gable_u).
2. Openings/features: 5-bay front / 4-bay sides, 2 floor(s),
   rect openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.

Heights eave 7.4 m / total 10.0 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 76001558 President's House, University of Oklahoma
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: OU President's House: two-story plain box 34x55 ft with one-story east wing 16x24 and two-story west addition 26x26, gracious classic south entrance balcony massive Ionic columns pediment, hipped/gabled shingle roof. Photos viewed. Model: 1. Massing: footprint-rooted 23.9×13.0 m frame on footprint axes (u at -89.3°), roof/tower massing per nomination (gable_u). 2. Openings/features: 5-bay front / 4-bay sides, 2 floor(s), rect openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as Match: score 90.0, dist 0.0 m, area 310.9 m², sources Microsoft ML Buildings. Score 90.0 point-in margin 56.1, 311m2 main+wings. Identity confidence high. Anchor = footprint ring vertex-mean (-97.42974040, 35.21136723), never the NRHP point (-97.42976188699998, 35.21145254500004). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
