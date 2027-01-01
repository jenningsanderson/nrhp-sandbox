---
nrhp_ref: '84000379'
name: Moore Public School Building
state: oklahoma
county: cleveland
city: Moore
address: NW First and Broadway
gers_id: 88f0fbd8-87a2-409e-add8-0d9cd77105df
overture_version: 2
status: finished
held_reason: null
lon: -97.48718519
lat: 35.33990889
eave_height_m: 8.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000379.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000379.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000379
sculpt: sculpt.py
anchor:
  lon: -97.48718519
  lat: 35.33990889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000004419aa622a5f58c0339f18fe78ab4140fc3b365d2a5f58c0c59107228bab414018a5958c2d5f58c083d08b248bab4140d7e3198f2d5f58c0933a014d84ab41403057f5a82e5f58c0bcb9ae4e84ab414065f789a82e5f58c021938c9c85ab4140c3972e69315f58c04b123a9e85ab4140b776476b315f58c0e30396b77eab41404194d4ae2e5f58c0b984e8b57eab4140773469ae2e5f58c0c45a7c0a80ab414036035c902d5f58c0309ba50980ab41402ae274922d5f58c0f2dd9c0079ab41404419aa622a5f58c0339f18fe78ab4140
  bbox:
  - -97.4873913
  - 35.3396299
  - -97.4869607
  - 35.3401838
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

# 84000379 — Moore Public School Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Moore Public School 1928: two-story T-shaped brick Gothic entry stone ornament, east front 133 ft N-S 57 ft deep, auditorium shaft 70 ft west 76 ft wide, 1938/1941 classroom extensions matching brick/stone, metal sash banks of three, flat tar roof brick smokestack. Photos viewed.

## Match decision

Chosen GERS `88f0fbd8-87a2-409e-add8-0d9cd77105df` v2, score 103.0, dist 0.0 m,
area 1523.3 m², sources OpenStreetMap, Microsoft ML Buildings. Score 103.0 point-in+name margin 101.9, 1523m2 T-plan. Identity confidence high.
Anchor = footprint ring vertex-mean (-97.48718519, 35.33990889), never the NRHP point
(-97.48702974699995, 35.339830008000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted 39.0×61.2 m frame on footprint axes (u at 179.9°),
   roof/tower massing per nomination (flat).
2. Openings/features: 9-bay front / 6-bay sides, 2 floor(s),
   rect openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.

Heights eave 8.2 m / total 10.2 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 84000379 Moore Public School Building
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Moore Public School 1928: two-story T-shaped brick Gothic entry stone ornament, east front 133 ft N-S 57 ft deep, auditorium shaft 70 ft west 76 ft wide, 1938/1941 classroom extensions matching brick/stone, metal sash banks of three, flat tar roof brick smokestack. Photos viewed. Model: 1. Massing: footprint-rooted 39.0×61.2 m frame on footprint axes (u at 179.9°), roof/tower massing per nomination (flat). 2. Openings/features: 9-bay front / 6-bay sides, 2 floor(s), rect openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as do Match: score 103.0, dist 0.0 m, area 1523.3 m², sources OpenStreetMap, Microsoft ML Buildings. Score 103.0 point-in+name margin 101.9, 1523m2 T-plan. Identity confidence high. Anchor = footprint ring vertex-mean (-97.48718519, 35.33990889), never the NRHP point (-97.48702974699995, 35.339830008000035). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
