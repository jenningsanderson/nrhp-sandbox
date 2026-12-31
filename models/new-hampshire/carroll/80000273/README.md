---
nrhp_ref: 80000273
name: Town Hall
state: new-hampshire
county: carroll
city: Center Sandwich
address: Maple St.
gers_id: 9124bb17-320f-4a56-b9bc-f6dd624d51af
overture_version: 2
status: finished
lon: -71.43764935
lat: 43.807246825
eave_height_m: 7.0
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000273.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000273.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000273
sculpt: sculpt.py
anchor:
  lon: -71.43764935
  lat: 43.807246825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008ee55df500dc51c05aa6badb50e74540b90b83e8ffdb51c034aac25554e745403fc978ef03dc51c033e609df56e7454015a353fc04dc51c0c3222b6453e745408ee55df500dc51c05aa6badb50e74540
  bbox:
  - -71.4378043
  - 43.8071551
  - -71.4374944
  - 43.8073386
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: e58e7eb5-c6f3-45f1-8f5e-e5ef7f3d3dd2
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000273 — Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: confident (name+size convergence); awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

2-story white clapboard Colonial Revival, granite foundation, about 45x70ft, gable roof, square clock tower domed top midway long axis; short street facade 3 bays, pediment circular window, 4 pilasters/3 doors (center double with own pediment), 6/6 windows above; long sides 3 groups of paired 6/6 upstairs, 3 windows+doors downstairs, stair windows; small 1936 rear addition. Photos long side with clock tower and rear gable/fire escape.

## Match decision

Chosen 9124bb17 v2 score26.0 dist30.6m area276.2 named 'Sandwich Town Hall', 12.8x21.5m = 42x70ft matching nomination dimensions. Rejected 14ecec9d/0a186d1c north neighbours, library/school named candidates south. Name+size convergence = confident despite 30.6m.
Anchor = footprint ring vertex-mean (-71.43764935, 43.807246825), never the NRHP point
(-71.43784842199995, 43.80760426900008). Identity: confident (name+size convergence).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -24°, U -10.639999999999999..10.639999999999999, V -6.369999999999999..6.359999999999999), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   and material palette per evidence. Eave 7.0 m, total 10.5 m
   (tower/cupola may exceed total where noted in sculpt.py).

## Judge reviews

# Judge review — 80000273 Town Hall
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Replace pyramidal clock cap with domed top and add 1936 rear addition
footprintProblem: none
45x70ft white Colonial Revival block, paired-window groups, 3-bay street facade, pilasters and circular pediment window match.
Clock tower cap is pyramidal, not domed as documented/photographed.
Name+dimensions converge (Sandwich Town Hall, 42x70ft) despite point offset; rear addition omitted.
