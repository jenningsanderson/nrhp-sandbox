---
nrhp_ref: 80000269
name: Cook Memorial Library
state: new-hampshire
county: carroll
city: Tamworth
address: Main St.
gers_id: a915ebb8-ff93-4478-b96c-412448081a78
overture_version: 4
status: finished
lon: -71.26552723333333
lat: 43.859686399999994
eave_height_m: 5.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000269.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000269.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000269
sculpt: sculpt.py
anchor:
  lon: -71.26552723333333
  lat: 43.859686399999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000008701f5efcd051c0b401d88008ee45401ac40776fcd051c0fa2b64ae0cee454041d8840f00d151c053019c830cee4540a1e0bdfeffd051c06c7dec8909ee45409b3d2bc4fed051c04e362f9809ee45402ae109bdfed051c0f08f526408ee454008701f5efcd051c0b401d88008ee4540
  bbox:
  - -71.2656287
  - 43.8596311
  - -71.2654033
  - 43.859762
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: e58e7eb5-c6f3-45f1-8f5e-e5ef7f3d3dd2
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000269 — Cook Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, HELD fix round).
Status held: confident (score>=34); awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1-story+basement+attic rectangular frame 28x32ft, gable roof hipped ends, deep eaves paired brackets, NW low tower arched door, clock 2nd story, high-pitched flared roof; upper ornamental cut shingles, lower clapboard, all white; front paired windows under hipped pent roof on turned brackets, Palladian window in gable; stone foundation; small west addition behind tower. Photos front (tower right looking south) and rear/side.

## Match decision

Chosen a915ebb8 v4 score35.6 dist4.4m area225.0 (includes west addition/merged ML extent, larger than 28x32ft main body). Rejected 941b9c3a east neighbour, cc0d9c21 south smaller building, 07ec13f0 west oversize merged footprint.
Anchor = footprint ring vertex-mean (-71.26552723333333, 43.859686399999994), never the NRHP point
(-71.26539281099997, 43.85959536300004). Identity: confident (score>=34).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0°, U -7.99..9.799999999999999, V -5.96..8.209999999999999), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   and material palette per evidence. Eave 5.2 m, total 8.0 m
   (tower/cupola may exceed total where noted in sculpt.py).
5. Stage-5 fix (judge HELD 3.20, largest discrepancy: full-hip main roof, merged west-addition extent): main body rebuilt at nomination size 28x32ft (8.5x9.8m) inside the merged footprint (east merged extent unused), roof now gable (ridge along depth) with hipped/clipped ends and Palladian window in the front gable, west addition shrunk behind the tower, tower cap given flared skirt, pent roof + brackets over the front window pair. Identity/footprint merge remains flagged in front matter.

## Judge reviews

# Judge review — 80000269 Cook Memorial Library
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Change main roof to gable with hipped ends and reduce merged west-addition extent
footprintProblem: merged
NW clock tower with flared pyramid, arched door, clock disc, Palladian gable window and pent roof match photos.
Main roof is a full hip, losing gable/Palladian end; footprint includes west addition/merged ML extent beyond 28x32ft body.
White clapboard/cut-shingle band and brackets present.

## Re-judge after stage 5
Re-judge scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Front Palladian window/pent roof still small relative to tower
footprintProblem: merged
Main body rebuilt at nomination 28x32ft inside the merged footprint with gable roof, hipped/clipped ends and Palladian front gable, replacing the full hip.
West addition shrunk behind flared-cap clock tower; merged extent flagged, east merged area unused. Improvement +0.40 over prior 3.20.
