---
nrhp_ref: 86003256
name: Point Comfort
state: new-hampshire
county: cheshire
city: Harrisville
address: S. Skatutakee Rd.
gers_id: 977603c4-444c-4d01-b8c5-dcfaa6d586a5
overture_version: 4
status: finished
held_reason: null
lon: -72.0841233
lat: 42.936346099999994
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003256.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003256.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003256
sculpt: sculpt.py
anchor:
  lon: -72.0841233
  lat: 42.936346099999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003ff6c484620552c0668e9bd0da774540fd48b65f630552c02bd20ec9da774540a42e6354630552c0cd0358e4d77745402e910bce600552c056b950f9d777454046eae2db600552c0a230838cdb774540fd344987620552c0bf77407edb7745403ff6c484620552c0668e9bd0da774540
  bbox:
  - -72.0841903
  - 42.936276
  - -72.0840335
  - 42.9363876
publishable: true
footprint_problem: unsure-match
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003256 — Point Comfort

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: assumptive 39.7m match, isolated-lakeside convergence only; awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Evidence read/viewed: NPS Text + Photos (front with screened porch, rear/side with garage). 1892 2.5-story yellow-shingled T-shaped summer cottage, steeply pitched gables, original lakeside porch incorporated + early-20c porch skirting south/east, oriel-like triangular bay west, staggered-butt shingle bands, multi-paned windows, scored rake boards. Front gable: two windows + small attic window over full-width screened porch (photo).

## Match decision

ASSUMPTIVE identity_held: chosen 977603c4 140.0m2 dist39.7m score0.3, by far nearest (next 79.2m), isolated lakeside cottage footprint size/T-plan convergence, S Skatutakee Rd south/lake north. REJECTED ee14a98a 117.9m2 dist79.2m implausible 13.0m ML height (trees/outbuilding); southern candidates 181-211m are other shore cottages/outbuildings.
Chosen GERS `977603c4-444c-4d01-b8c5-dcfaa6d586a5` v4, score 0.3, dist 39.7 m, area 140.0 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.0841233, 42.936346099999994), never the NRHP point (-72.08431988599995, 42.935929618000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps as documented; lettering not modelled.

Heights eave 5.2 m / total 8.6 m from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 86003256 Point Comfort
Judge agent: 319c4a5d-81fa-4754-8bf3-9c615fc16828
Final scores: 4/3/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Assumptive 39.7 m match needs identity verification; isolated T-plan convergence only.
footprintProblem: unsure-match
2.5-story yellow-shingled T cottage, steep gables, full-width screened lakeside porch, two front windows plus attic window match photo/text.
Triangular west oriel, staggered shingle bands and porch columns/screens capture distinctive features.
Side/rear multi-pane windows are regularized/invented in places and porch extends beyond footprint.
Nearest footprint by far with T/lakeside convergence supports identity, but 39.7 m/score 0.3 keeps footprint fit at 3.
