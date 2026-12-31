---
nrhp_ref: '85000699'
name: Rock Island Depot
state: oklahoma
county: grady
city: Chickasha
address: Chickasha Ave.
gers_id: 75c28595-e722-4e24-86f5-02665dffce91
overture_version: 1
status: finished
held_reason: null
lon: -97.93233447
lat: 35.05190356
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000699.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000699.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000699
sculpt: sculpt.py
anchor:
  lon: -97.93233447
  lat: 35.05190356
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e4839ecdaa7b58c05a24928dac864140e335afeaac7b58c0379666a9ab864140a21babdeab7b58c0a03138efa4864140e97fb916ad7b58c0b8e9cf7ea4864140c636a968ac7b58c0d2996a1ca0864140147b681fab7b58c0ba0fe5b0a086414008b941a3aa7b58c08664b7859d864140aa1501a9a87b58c0cd6ca1759e864140e4839ecdaa7b58c05a24928dac864140
  bbox:
  - -97.9324395
  - 35.0516822
  - -97.9321692
  - 35.0521409
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000699 — Rock Island Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless flagged text-only)

Rock Island Depot: long rectangular N-S plan crossed by waiting room projecting west ~30ft and east ~3ft, Spanish clay tile hipped+gabled roofs, stucco over brick with quartz aggregate, belt course, huge arched east/west waiting-room entrances with three single doors each, terra-cotta ornament, fluted stone ribbon, parapet gable ends. Photos viewed.

## Match decision

Chosen GERS `75c28595-e722-4e24-86f5-02665dffce91` v1, score 115.0, dist 0.0 m,
area 690.0 m², Overture height None, sources ['OpenStreetMap'].
score 115 point-in + name-sim 1.00, area 690, 24.6x50.7m cross plan fits. Anchor = footprint ring vertex-mean (-97.93233447, 35.05190356), never the NRHP point [-97.93231487099996, 35.05194456800007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.6×50.7 m block (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signs as documented; lettering not modelled.

Heights eave 5.2 m / total 8.6 m from nomination/story count/photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos used, with text-only flags where Photos PDF was placeholder/not digitized.

## Judge reviews

# Judge — 85000699 Rock Island Depot
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-5 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3.5/3/3.5/4/4.5 = 3.70
Verdict: PASS
Largest discrepancy: huge arched waiting-room entrances and terra-cotta/fluted ribbon detail read sparse vs photo.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Cross plan, Spanish tile hipped/gabled roofs, stucco/belt course and projecting waiting room fit name-matched footprint. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: parapet gable ends present; arched openings regular, chimneys present; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.
