---
nrhp_ref: '86001098'
name: Johnson Hotel and Boarding House
state: oklahoma
county: stephens
city: Duncan
address: 314 W. Mulberry
gers_id: 2ca08cd3-b49b-43f4-84b3-6d47d8df38e4
overture_version: 4
status: finished
held_reason: null
lon: -97.95149292
lat: 34.49509965
eave_height_m: 6.1
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001098.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001098.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001098
sculpt: sculpt.py
anchor:
  lon: -97.95149292
  lat: 34.49509965
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002504abeae57c58c00fa3d6ea613f4140c00d8c17e67c58c0ee0cae145d3f4140cd4bb49ae47c58c0c55feeee5c3f414067e2676de47c58c0e6f516c5613f41402504abeae57c58c00fa3d6ea613f4140
  bbox:
  - -97.9515437
  - 34.4950236
  - -97.9514421
  - 34.4951757
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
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

# 86001098 — Johnson Hotel and Boarding House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (nomination description read; Photos PDF viewed, cache-ok3-2)

1934 Johnson Hotel/Boarding House, rectangular detached wood-frame two-story, gabled composition-shingle roof, clapboard, north front two-story porch on square wood columns, identical floors: two 1/1 windows flanking central panel door each floor; west six 1/1 (three/floor) + seventh, east paired+singles, rear enclosed/partial porches, exposed rafter eaves. Photo viewed: gabled front, two-story porch.

## Match decision

Chosen GERS `2ca08cd3-b49b-43f4-84b3-6d47d8df38e4` v4, score 90.0, dist 0.0 m,
area 136.5 m², sources Microsoft ML Buildings. Score 90.0 point-in-footprint dist 0 area 137 m2 bbox 16.4x8.4 m; identity confident.
Anchor = footprint ring vertex-mean (-97.95149292, 34.49509965), never the NRHP point
(-97.95149250099996, 34.495072211000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 86.5°,
   u -8.2..8.2 m, v -4.2..4.2 m), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

Heights eave 6.1 m / total 8.4 m from nomination
description and photo proportion. Palette wall [0.82, 0.78, 0.7, 1] roof [0.34, 0.32, 0.31, 1]
accent [0.3, 0.28, 0.26, 1], texture clapboard. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 86001098 Johnson Hotel and Boarding House
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-2 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: north two-story porch on square columns and identical floor rhythm (two windows flanking central door) are on the far elevation and thin in render.
footprintProblem: none
Critique: Point-in footprint (90), rectangular two-story wood-frame massing, gabled shingle roof, clapboard palette and regular 1/1 windows match photo/description.
Regression/detail check: Windows regular both floors; porch columns present, no spurious dormers/chimney.
