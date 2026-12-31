---
nrhp_ref: '76001561'
name: Saline District Courthouse
state: oklahoma
county: delaware
city: Rose
address: 1.5 mi. S. of the intersection of OK 33, Scenic 412 and County Road NS449
gers_id: 242d99ff-41fb-4f4a-9601-6be509c5e30b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.00974965
lat: 36.2080098
eave_height_m: 5.0
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001561.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001561.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001561
sculpt: sculpt.py
anchor:
  lon: -95.00974965
  lat: 36.2080098
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000141c03579ec057c0c1aa7af99d1a42400e59935d9fc057c0245e4315a31a4240cbd6fa22a1c057c09b94dd27a21a4240d2996a1ca0c057c039e1140c9d1a4240141c03579ec057c0c1aa7af99d1a4240
  bbox:
  - -95.009835
  - 36.2079177
  - -95.0096643
  - 36.2081019
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001561 — Saline District Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1884-89 wood Cherokee Nation district courthouse; 1883 specification 21x33ft, two stories, walls 16ft, one room below/four above, eight 8-light windows above and below, painted inside/out, shingle roof. Photo (from SW) viewed: long two-story gabled block, full-length shed porch on long SW side on posts, five upper windows on long side, gable-end windows, two small chimneys. Model follows photo proportions within named footprint; specification dimensions are smaller (see match).

## Match decision

Chosen GERS `242d99ff-41fb-4f4a-9601-6be509c5e30b` v1, score 54.5, dist 48.5 m,
area 184.9 m², sources OpenStreetMap. named footprint 'Saline District Court House' score54.5 (polygon-overlap 1.00 + name-sim 0.98), dist48.5m to NRHP point; footprint 18.2x10.2m/185m2 is ~1.8x the 21x33ft (6.4x10.1m/64m2) specification - oversize/too-big flag, modelled to footprint+photo, identity confident by name.
Anchor = footprint ring vertex-mean (-95.00974965, 36.20800980), never the NRHP point
(-95.01015817864285, 36.20761083703924).
## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 108°, see sculpt.py),
   roof/tower massing per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos
   (inferred items flagged in Evidence/sculpt.py comments).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, sign bands as
   documented; lettering not modelled.

Heights eave 5.0 m / total 7.7 m from nomination storeys/dimensions and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.45, 0.36, 0.28, 1] ROOF [0.42, 0.4, 0.38, 1]
ACCENT [0.2, 0.22, 0.25, 1] texture clapboard. Gaps/inference are flagged in held_reason and
Evidence above; unseen elevations follow the documented rhythm. Mapillary not
used — NPS text/photos were sufficient except where substitute/not-digitized
evidence is explicitly flagged.

## Stage 5 fix
Addressed judge's largest discrepancy (see JUDGE.md); saved `rounds/stage-5.gltf`, regression-checked vs stage-3 (no added complexity without evidence; footprint/identity caveats unchanged where noted). Awaiting independent re-judge.

## Judge reviews

# Judge review - 76001561 (independent judge, ok2-3/4, separate from sculptor)

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: footprint 18.2x10.2m/185m2 is ~1.8x the 21x33ft specification
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7 + Photos from sculptor cache (cache-ok2-3/cache-ok2-4) vs render of candidate.gltf; README match decision checked. Identity_held / not-digitized flags carried where sculptor recorded them - not upgraded by this judge.

Two-story gabled wood block, shed porch, five upper windows and chimneys follow the SW photo. Named footprint gives identity confidence but scale contradicts 1883 spec (walls 16ft, 8 windows/floor); model inherits oversize. Regression/detail: windows regular; porch posts thin but present.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. Spec-size core now modelled, but 185m2 named footprint ~1.8x 21x33ft spec; root mismatch remains (too-big).
