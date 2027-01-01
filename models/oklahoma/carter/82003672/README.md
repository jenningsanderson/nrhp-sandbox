---
nrhp_ref: '82003672'
name: Sayre-Mann House
state: oklahoma
county: carter
city: Ardmore
address: 323 F, SW
gers_id: 612cbd0d-a409-4a6f-816d-88b60675a476
overture_version: 4
status: finished
held_reason: null
lon: -97.13632395
lat: 34.16880675
eave_height_m: 7.0
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003672.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003672.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003672
sculpt: sculpt.py
anchor:
  lon: -97.13632395
  lat: 34.16880675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000f4893c49ba4858c07455eaa39d1541408949134aba4858c04533aa679c1541400b6aae89bb4858c003722e6a9c154140ff48c78bbb4858c09f56d11f9a154140240ed940ba4858c0e1174d1d9a154140b9cdaf41ba4858c0827170e9981541408a9a9e66b74858c0703491e39815414001fcae63b74858c009490b3c9c154140e9b6442eb84858c033c8b83d9c1541408a97022db84858c0f7d7e19e9d154140f4893c49ba4858c07455eaa39d154140
  bbox:
  - -97.1364469
  - 34.1687283
  - -97.1361932
  - 34.1688733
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

# 82003672 — Sayre-Mann House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Queen Anne wooden clapboard house, two-story main block steep hipped roof, three-story round tower with conical roof/finial, wraparound veranda porch turned posts/balusters/spindles, scalloped siding bands, bay projections with spoked gable motifs, two corbelled brick chimneys, white paint. Photos viewed.

## Match decision

Chosen GERS `612cbd0d-a409-4a6f-816d-88b60675a476` v4, score 39.7, dist 0.3 m,
area 292.5 m², sources Microsoft ML Buildings. Score 39.7 dist 0.3m margin 11.0, 292m2 house+porch. Identity confidence good.
Anchor = footprint ring vertex-mean (-97.13632395, 34.16880675), never the NRHP point
(-97.13619005699996, 34.16873610400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.3×15.9 m frame on footprint axes (u at -0.3°),
   roof/tower massing per nomination (hip).
2. Openings/features: 4-bay front / 4-bay sides, 2 floor(s),
   rect openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.

Heights eave 7.0 m / total 10.5 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 82003672 Sayre-Mann House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Queen Anne wooden clapboard house, two-story main block steep hipped roof, three-story round tower with conical roof/finial, wraparound veranda porch turned posts/balusters/spindles, scalloped siding bands, bay projections with spoked gable motifs, two corbelled brick chimneys, white paint. Photos viewed. Model: 1. Massing: footprint-rooted 23.3×15.9 m frame on footprint axes (u at -0.3°), roof/tower massing per nomination (hip). 2. Openings/features: 4-bay front / 4-bay sides, 2 floor(s), rect openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as docu Match: score 39.7, dist 0.3 m, area 292.5 m², sources Microsoft ML Buildings. Score 39.7 dist 0.3m margin 11.0, 292m2 house+porch. Identity confidence good. Anchor = footprint ring vertex-mean (-97.13632395, 34.16880675), never the NRHP point (-97.13619005699996, 34.16873610400006). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
