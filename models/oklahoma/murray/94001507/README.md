---
nrhp_ref: '94001507'
name: Davis Santa Fe Depot
state: oklahoma
county: murray
city: Davis
address: 12 Main St.
gers_id: 4d3f2471-84bc-4592-819e-6c7c2494bd30
overture_version: 4
status: finished
held_reason: null
lon: -97.12188002
lat: 34.50332766
eave_height_m: 3.9
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001507.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001507.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001507
sculpt: sculpt.py
anchor:
  lon: -97.12188002
  lat: 34.50332766
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000f666e19cb4758c0e83e4a36684041409169c8d3cd4758c094fb784375404140bf2c488ecf4758c0bf38a74874404140088959d4cc4758c0137c783b674041400f666e19cb4758c0e83e4a3668404140
  bbox:
  - -97.1220432
  - 34.5031504
  - -97.1217712
  - 34.5035786
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 94001507 — Davis Santa Fe Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + 2 photos viewed: 1908 one-story weatherboard Italianate depot, gabled roof red diamond slate, wide overhanging eaves with brackets, large gabled bay window west (track) side, two corbelled brick chimneys, 8 entrances 20+ windows, 6/6 double-hung with pediment lintels, freight doors south-west (some elevated), painted DAVIS name + Santa Fe cross-in-circle on gable ends (lettering/symbol simplified to disc), raised platform. Frame u along long axis NNW, +v = west/track front.

## Match decision

Chosen GERS `4d3f2471-84bc-4592-819e-6c7c2494bd30` v4, score 90.0, dist 0.0 m,
area 476.8 m², sources Microsoft ML Buildings. score 90 point-in-footprint, margin 73.1; 47.0x11.7m long depot footprint.
Anchor = footprint ring vertex-mean (-97.12188002, 34.50332766), never the NRHP point
(-97.12191131899999, 34.50348895900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 109.3°,
   u -18.7..28.0 m, v -4.2..6.2 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 3.9 m / total 6.4 m from nomination form and photo
proportion. Palette WALL [0.88, 0.86, 0.8, 1] / ROOF [0.42, 0.3, 0.28, 1] / ACCENT [0.2, 0.22, 0.24, 1],
texture clapboard. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 94001507 Davis Santa Fe Depot
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok2-2 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3.5/3.5/3.5/3.5/4.5 = 3.70
Verdict: PASS
Largest discrepancy: DAVIS lettering simplified to disc and freight-door/platform rhythm simplified.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Long weatherboard depot, red slate gable, bracketed eaves, west bay window, two chimneys and many 6/6 windows fit footprint. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: chimneys/bay present; windows regular ranked; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.
