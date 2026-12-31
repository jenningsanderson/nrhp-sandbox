---
nrhp_ref: '95000236'
name: Mangum Community Building
state: oklahoma
county: greer
city: Mangum
address: 201 W. Lincoln
gers_id: bfbd8169-917c-4638-9c0a-e1d32f72f3b7
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive size-convergence match (score 30.7);
  awaiting judge'
lon: -99.50723402
lat: 34.87253993
eave_height_m: 7.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000236.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000236.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000236
sculpt: sculpt.py
anchor:
  lon: -99.50723402
  lat: 34.87253993
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a0c03bf974e058c0fae70e07ae6f4140d05be10275e058c0bc75feedb26f41408da262f778e058c09f002fd8b26f414033880fec78e058c0f5ceb238ad6f41401d0d96a075e058c0bf45274bad6f41407c2cd8a175e058c0a7e9b303ae6f4140a0c03bf974e058c0fae70e07ae6f4140
  bbox:
  - -99.5073832
  - 34.8724738
  - -99.5071395
  - 34.872648
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive size-convergence match (score
    30.7); awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000236 — Mangum Community Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: identity_held: assumptive size-convergence match (score 30.7); awaiting judge. No judge scores claimed.

## Evidence

2.5-story polychromatic native limestone community building/library, 60.5x70.25 ft, gambrel asphalt roof (gambrel approximated), full-width arcaded south front porch with second-story balcony, integral arcaded east porch, massive square stone porch supports, double plank doors, 64 six-over-six windows, four fixed oval attic windows each side elevation, massive west chimney, exposed rafter tails. Photos viewed (south porch front; east gambrel gable with oval windows and arcade).

## Match decision

Chosen candidate 1 (score 30.7, dist 9.3m, area 409.2m2, 22.3x19.3m) by size convergence with documented 60.5x70.25ft=395m2; rejected candidate 0 (240.3m2 too small). Score<34 identity_held assumptive. Chosen GERS `bfbd8169-917c-4638-9c0a-e1d32f72f3b7` v2, score 30.7, dist 9.3 m, area 409.2 m², sources OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean (-99.50723402, 34.87253993), never the NRHP point (-99.50706711799995, 34.872705567000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (angle 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos as coded explicitly in `sculpt.py`.
3. Refinement: bands/cornices, chimneys, porch/steps, parapets/signage slabs as documented; lettering not modelled.

5. Fix (judge 3/3/2/4/3 HELD): true gambrel profile (steep lower slopes + shallow upper gable, stepped gable-end walls), south arcade arches between supports, integral east arcade (supports, arches, shed roof), south rafter tails.

Heights eave 7.6 m / total 11.2 m from story count and photo proportion. Palette wall [0.74, 0.68, 0.58, 1], roof [0.36, 0.33, 0.3, 1], accent [0.42, 0.34, 0.26, 1], texture stone. Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 95000236

Scores: 3/3/2/4/3 = 3.0
Verdict: HELD
Largest discrepancy: gambrel roof is plain steep gable and arcaded porches are missing: south supports carry no arches, integral east arcade absent
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3. Separate judge, not sculptor; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7/photos in cache-ok1-1 (wall texture renders washed in PNG; materials scored from sculpt palette/texture).

Polychromatic limestone 2.5-storey block size-converges with 60.5x70.25ft (identity assumptive, score 30.7), south balcony/rail, massive supports, oval attic discs and west chimney present. Photos show arched south arcade as defining feature. Regression/detail: 6/6 windows regular, oval windows present, rafter tails absent, no invented dormers.
