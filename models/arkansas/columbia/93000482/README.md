---
nrhp_ref: '93000482'
name: Couch, Harvey C., School
state: arkansas
county: columbia
city: Calhoun
address: NE of jct. of Co. Rd. 11 (Calhoun Rd.) and Co. Rd. 25
gers_id: f3414118-1554-4e2d-949f-58f45836be3e
overture_version: 4
status: held
held_reason: 'identity held: see README match decision'
lon: -93.15376645
lat: 33.22010558
eave_height_m: 4.7
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000482.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000482.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000482
sculpt: sculpt.py
anchor:
  lon: -93.15376645
  lat: 33.22010558
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000deb0c80ad94957c0a4552de9289c4040dafc6431d64957c045679945289c40408d4bb093d54957c065952ded2f9c404091ff136dd84957c058439891309c4040deb0c80ad94957c0a4552de9289c4040
  bbox:
  - -93.1538722
  - 33.219979
  - -93.1536607
  - 33.2202322
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000482 — Couch, Harvey C., School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; embedded nomination photos viewed where present)

1928 Harvey C. Couch School: single-storey brick-veneer Craftsman school, rectangular plan, combination hipped/gable asbestos-shingle roof, continuous brick foundation, three brick chimneys, projecting open gable front/south porch slightly east of centre sheltering recessed double-leaf 18-pane doors with 6-pane transoms, concrete pediment signage (lettering not modelled), 8-pane fanlight in main gable peak, 9/9 sash throughout (two each side of porch south; west four triple groups + single; east triple/triple/quad/pair groups), rear/side doors with bracketed shed roofs and concrete stairs, Craftsman eave brackets. Section 7 + embedded photo viewed. Photos PDF in cache is an invalid placeholder for this tranche;
evidence is the Text PDF (Section 7 + embedded photo pages). Mapillary not used.

## Match decision

Score 36.0, dist 4.0m, area 425.8m2, margin 3.1 over 144.9m2 east fragment rejected on size (school is the large rectangle). Identity_held for small margin.
Chosen GERS `f3414118-1554-4e2d-949f-58f45836be3e` v4, area 425.8 m².
Anchor = footprint ring vertex-mean (-93.15376645, 33.22010558), never the NRHP point
(-93.15362353199998, 33.22017313600003). Frame u at -6.5°, 16.9×26.4 m footprint bbox
(centre offset u0.0/v0.0 m from anchor, folded into frame transform).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows, porch/portico/dormers as documented.
3. Refinement: bands/cornices, chimneys, columns, steps, signage band
   (lettering not modelled) as documented.

Heights eave 4.7 m / total 7.4 m from storey count and photo
proportion. Palette wall [0.56, 0.33, 0.26, 1] roof [0.42, 0.42, 0.4, 1] accent [0.18, 0.22, 0.28, 1],
texture brick. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge — 93000482 Couch, Harvey C., School

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: hip roof is a single form rather than the documented combination hip/gable, and grouped side windows are regularised into even runs
footprintProblem: none

Identity: identity_held: score 36.0 margin 3.1, chosen on size/form over east fragment, f3414118-1554-4e2d-949f-58f45836be3e.

Critique: Single-storey brick Craftsman school, projecting gable porch east of centre, recessed double door, fanlight disc, concrete sign band, eave brackets, three chimneys, side/rear doors with steps and dense 9/9 sash rhythm all match Section 7/photo. Regression/detail: openings regular and grouped plausibly, signage lettering omitted honestly, chimney count correct.
