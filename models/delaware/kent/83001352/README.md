---
nrhp_ref: '83001352'
name: Rawley House
state: delaware
county: kent
city: Leipsic
address: Main St.
gers_id: 1e8115aa-b210-4855-8e26-16ba29121f5a
overture_version: 1
status: finished
lon: -75.51390317142857
lat: 39.24098802857144
eave_height_m: 5.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001352.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001352.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001352
anchor:
  lon: -75.51390317142857
  lat: 39.24098802857144
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000aac3c029e2e052c015cac2d7d79e4340b612ba4be2e052c061a35126da9e434073d53c47e4e052c08bc6dadfd99e4340bb9ba73ae4e052c0e4b5b700d99e4340c09a5ebde5e052c04490decbd89e434037e565a8e5e052c09ec7725cd79e4340aac3c029e2e052c015cac2d7d79e4340
  bbox:
  - -75.5140222
  - 39.2409473
  - -75.5138039
  - 39.2410324
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 749825ef-c987-4d77-a77d-c163a3a2b46b
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001352 — Rawley House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text K-1593: west side of Main St, "two-story braced frame dwelling" 2nd quarter 19th c., asbestos shingle, gable roof flush vergeboard, symmetrical 3-bay facade, side-hall single-pile origin, later two-story lean-to making double-pile, 1-story lean-to north, 1-story frame ell rear; full-length tetra-style porch hipped roof squared columns sawn trim; south gable brick chimney with exposed exterior chimney back. Photos pp.1-2: white shingle, dark shutters, 3-bay east facade behind porch, steep roof, south gable 2 attic windows + exposed chimney base, rear ell left.

MATCH: REASSIGNED: top candidates are Leipsic Fire Station Garage (53.7, 348 m2) and Fire Company Station 53 (51.1, 1582 m2) - rejected by name/use/size. Chosen 3rd candidate exact name "Rawley House", score 43.0, dist 22.0 m, area 121.1 m2; footprint main double-pile block east + rear ell west matches text.

Identity confidence: confident after reassignment (exact name; fire-station candidates rejected). Chosen GERS 1e8115aa-b210-4855-8e26-16ba29121f5a v1,
score 43.0, dist 22.0 m, area 121.1 m2,
Overture height None, sources ['OpenStreetMap'], name 'Rawley House',
evidence ['dist 22.0m', "name-sim 1.00 'Rawley House'"]. NRHP point [-75.51378196499996, 39.24076415700006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.51390317142857, 39.24098802857144), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (shingle-wall), trim bands,
   cornices/chimneys/porches as documented.

Heights: eave 5.8 m, total 9.4 m. Eave 5.8/ridge 9.0 m, south chimney 9.4 m from Photos pp.1-2 steep gable; no Overture height for chosen candidate.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Footprint problem: none major; north 1-story lean-to not separable in footprint, absorbed in main block.

## Judge reviews

# Judge KJ10 — 83001352 Rawley House (independent, did not sculpt)
Final scores: 3.5/3.5/3.0/3.5/4.0 = 3.5
Verdict: PASS
Largest discrepancy: Full-length hipped porch reads as a flat shed roof on sparse columns, and the exposed south chimney back is undersized.
footprintProblem: none
Justification: Massing/roof 3.5 — steep-gabled 2-storey double-pile main block with lower 1-storey rear ell matches Photos pp.1-2; north 1-storey lean-to absorbed, ell roof junction crude. Openings/bays 3.5 — symmetrical 3-bay east facade with side-hall door, south gable windows/attic pair and dark shutters, regular rhythm, no regression. Features 3.0 — porch, rail, south/rear chimneys present but sawn trim/brackets and chimney-back mass simplified. Materials/color 3.5 — white/pale shingle-wall, dark roof and shutters correct. Footprint fit 4.0 — exact-name 121.1 m2 outline reads main block plus rear ell.
Identity: Confident after reassignment — exact Overture name 'Rawley House'; higher-scoring fire-station candidates correctly rejected by name/use/size.
