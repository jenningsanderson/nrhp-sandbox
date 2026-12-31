---
nrhp_ref: '07001264'
name: Gould Community Building
state: oklahoma
county: harmon
city: Gould
address: Kennedy St.
gers_id: 58f46a6a-4f13-4576-85a0-01c92e6be906
overture_version: 4
status: held
held_reason: 'identity_held: assumptive size-convergence match (score 20); awaiting
  judge'
lon: -99.7731681
lat: 34.6703404
eave_height_m: 7.0
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001264.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001264.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001264
sculpt: sculpt.py
anchor:
  lon: -99.7731681
  lat: 34.6703404
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e6d3be1479f158c0070d58cdce55414025f6bf127ef158c00d4059e7ce554140d7135d177ef158c0fd2257a0cc55414098f15b1979f158c0f7ef5586cc554140e6d3be1479f158c0070d58cdce554140
  bbox:
  - -99.773321
  - 34.6703041
  - -99.7730152
  - 34.6703767
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: assumptive size-convergence match (score 20); awaiting
    judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001264 — Gould Community Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity_held: assumptive size-convergence match (score 20); awaiting judge. No judge scores claimed.

## Evidence

1937-38 WPA two-story stone-veneer flat-roof building, 25x90 ft, west facade center door with sidelights/transom, two 6/6 windows each floor (upper pair nearer center), south side ten windows/floor in pairs, north second-floor paired windows, east center door, concrete cap, WPA shield. Photos viewed (west front).

## Match decision

Chosen candidate 1 (score 20.0, dist 20.0m, area 214.4m2, 28.0x8.0m) by size convergence with documented 25x90ft=209m2; explicitly rejected nearest candidate 0 (18m, 74.7m2, far too small). Score<34 so identity_held assumptive. Chosen GERS `58f46a6a-4f13-4576-85a0-01c92e6be906` v4, score 20.0, dist 20.0 m, area 214.4 m², sources Microsoft ML Buildings. Anchor = footprint ring vertex-mean (-99.77316810, 34.67034040), never the NRHP point (-99.77313572199995, 34.67012427800006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (angle 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos as coded explicitly in `sculpt.py`.
3. Refinement: bands/cornices, chimneys, porch/steps, parapets/signage slabs as documented; lettering not modelled.

Heights eave 7.0 m / total 7.4 m from story count and photo proportion. Palette wall [0.72, 0.66, 0.55, 1], roof [0.45, 0.45, 0.43, 1], accent [0.25, 0.23, 0.2, 1], texture stone. Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 07001264

Scores: 4/4/3/4/3 = 3.6
Verdict: PASS
Largest discrepancy: west entry lacks documented sidelights/transom and south windows are evenly spaced rather than paired; WPA shield is a token plaque
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3. Separate judge, not sculptor; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7/photos in cache-ok1-1 (wall texture renders washed in PNG; materials scored from sculpt palette/texture).

Two-storey flat-roof stone block, 28x8m against documented 25x90ft, west 2+2 windows and long south rhythm read correctly in render vs west-front photo. Identity remains assumptive (score 20, nearest rejected on size) but size convergence is exact, so footprint fit 3 not higher. Regression/detail: windows regular, no invented dormers/chimneys/signage beyond shield plaque; concrete cap present, lettering correctly absent.
