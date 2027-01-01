---
nrhp_ref: '79002024'
name: Albion State Bank
state: oklahoma
county: pushmataha
city: Albion
address: Off U.S. 271
gers_id: 52782c61-91dc-433f-8a8b-d1365ecb8ab9
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.09979595
lat: 34.66341925
eave_height_m: 5.2
total_height_m: 5.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002024.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002024.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002024
sculpt: sculpt.py
anchor:
  lon: -95.09979595
  lat: 34.66341925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000234000a64c657c0c8cedbd8ec54414056325b0d64c657c024f83a04e9544140f78e1a1362c657c0a77a32ffe8544140a490bf0f62c657c04b51d3d3ec5441400234000a64c657c0c8cedbd8ec544140
  bbox:
  - -95.0998567
  - 34.6633605
  - -95.0997352
  - 34.663478
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 2.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002024 — Albion State Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok2-4)

Albion State Bank: one-story irregularly rectangular red brick, approx 40x25 ft, 14 ft ceilings; front (south) one large oval-arch window and double-door entry at southeast corner, board panels in arch tops, three concrete steps, painted 'Armstrong Grocery' lettering low on front and high on east; west two smaller windows, east two large oval-arch windows near front plus rear door, rear center door flanked by medium windows. Photos 1-3 viewed.

## Match decision

Chosen GERS `52782c61-91dc-433f-8a8b-d1365ecb8ab9` v4, score 34.9, dist 5.1 m,
area 142.8 m², sources Microsoft ML Buildings. score 34.9, dist 5.1 m, area 142.8 m2, margin 20.8; footprint 12.9x11.1 m wider than nomination 40x25 ft -- irregular plan/addition, footprint fit flagged.
Anchor = footprint ring vertex-mean (-95.09979595, 34.66341925), never the NRHP point
(-95.09991223799994, 34.663361001000055).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.9×11.1 m on footprint axes
   (u at -90.3°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: parapets/bands, chimneys, porch/canopy/sign bands as documented;
   lettering not modelled.

Heights eave 5.2 m / total 5.65 m from nomination dimensions and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient for this building.

## Stage 5 fix
Addressed judge's largest discrepancy (see JUDGE.md); saved `rounds/stage-5.gltf`, regression-checked vs stage-3 (no added complexity without evidence; footprint/identity caveats unchanged where noted). Awaiting independent re-judge.

## Judge reviews

# Judge review - 79002024 (independent judge, ok2-3/4, separate from sculptor)

Scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: red brick rendered pale tan and footprint wider than 40x25ft nomination
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7 + Photos from sculptor cache (cache-ok2-3/cache-ok2-4) vs render of candidate.gltf; README match decision checked. Identity_held / not-digitized flags carried where sculptor recorded them - not upgraded by this judge.

One-story bank with large oval-arch front/east windows, corner double-door entry and steps is recognisable; arch tops/board panels present. Painted Armstrong Grocery lettering only a band, colour wrong. Regression/detail: arches regular and correct silhouette; no invented chimney/dormer.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 3/4/2/4/3 = 3.20
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. Red brick and 25ft depth fixed, but stage-5 shrink left chimney floating outside walls (regression).
