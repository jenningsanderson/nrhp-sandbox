---
nrhp_ref: '93000525'
name: Copper Creek Guard Station
state: arizona
county: yavapai
city: Black Canyon City
address: NE of Black Canyon City, Tonto NF
gers_id: 0d4fe726-b889-46b0-880c-e755b6a0af85
overture_version: 1
status: held
held_reason: 'identity_held: assumptive sole candidate'
lon: -111.978556475
lat: 34.2138157
eave_height_m: 2.9
total_height_m: 4.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000525.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000525.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000525
sculpt: sculpt.py
anchor:
  lon: -111.978556475
  lat: 34.2138157
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009cb4bae69ffe5bc011397d3d5f1b41403dd7f7e1a0fe5bc09fabadd85f1b414048b02770a1fe5bc000a6b1625d1b4140de2d7f74a0fe5bc0713381c75c1b41409cb4bae69ffe5bc011397d3d5f1b4140
  bbox:
  - -111.9786034
  - 34.2137689
  - -111.9785096
  - 34.2138625
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 4.5
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: 'identity_held: assumptive sole candidate'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000525 — Copper Creek Guard Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1935 Copper Creek Guard Station cabin: 2-room angular-stone walls, centrally located front door flanked by two windows, rear two windows, sides one window each, raftered side-gabled wood-shingle roof, decorative gable trusses, small gabled dormer over front door. Photo p.1 viewed: stone cabin, entry dormer, gable-end chimney.

## Match decision

Chosen GERS `0d4fe726-b889-46b0-880c-e755b6a0af85` v1, score 17.7, dist 22.3 m,
area 52.2 m², sources OpenStreetMap. sole candidate 22.3m, 52m2 (8.9x5.9m), size fits 2-room stone cabin; assumptive nearest, no competing footprint.
Margin vs next listed candidate score: None. Anchor = footprint ring
vertex-mean (-111.978556475, 34.2138157), never the NRHP point [-111.978571408, 34.21406399000006].
Identity flag: awaiting judge; identity_held: assumptive sole candidate.

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-block(s) on footprint axes (u at 69°),
   roof form per nomination; cross-gable/porch volumes kept as separate
   intersecting/attached volumes where documented, not collapsed to bbox.
2. Openings/features: bay rhythm, doors and windows on modelled walls only.
3. Refinement: parapets/bands, porches attached and legible, chimneys/dormers
   only where evidenced, signage band where documented (lettering not modelled).

Heights eave 2.9 m / total 4.7 m from nomination
stories/dimensions and photo proportion. Palette wall [0.5, 0.44, 0.38, 1], roof
[0.38, 0.3, 0.24, 1], accent [0.88, 0.84, 0.76, 1], texture ashlar — from documented
materials, not generic tan. Gaps/inference flagged in held_reason and match
decision; unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 93000525

Scores: 4.5/4.5/4/4/4 = 4.20
Verdict: PASS
Largest discrepancy: decorative gable trusses are only trim strips and stone texture is generic ashlar rather than angular rubble
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Judge did not sculpt this building. Evidence: nomination Text Section 7 / README evidence summary and Photos PDF page image from cache-az5-3, compared with a fresh render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt geometry/opening placement. Front elevations on the far side of the isometric render were verified from geometry, not penalised for viewpoint.

Critique: Small side-gabled stone cabin at correct scale; central front door flanked by two windows, two rear and one-per-side windows exactly as documented, small gabled entry dormer and gable-end chimney present. Stone/wood-shingle palette plausible.

Regression/detail check: Opening count/regularity exemplary; dormer is a dormer, chimney is a chimney, no signage or extra features invented.
