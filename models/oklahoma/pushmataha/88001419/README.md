---
nrhp_ref: '88001419'
name: Fewell School
state: oklahoma
county: pushmataha
city: Nashoba
address: Off OK 144
gers_id: 3dc73cad-16ce-4c3d-bb93-07b1dde07608
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: sole candidate 19.3
  m, L extension approximated within rectangular footprint'
lon: -95.0429592
lat: 34.52157875
eave_height_m: 3.4
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001419.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001419.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001419
sculpt: sculpt.py
anchor:
  lon: -95.0429592
  lat: 34.52157875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007a5567b5c0c257c026b330fac04241408c6a6c0abfc257c085bb69e9c042414081327cfabec257c0b9d62835c54241406e1d77a5c0c257c05aceef45c54241407a5567b5c0c257c026b330fac0424140
  bbox:
  - -95.043012
  - 34.5215122
  - -95.0429064
  - 34.5216453
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: sole candidate
    19.3 m, L extension approximated within rectangular footprint'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001419 — Fewell School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok2-4)

1936-37 Fewell School: single story L-shaped 28x42 ft with 15x13 ft extension, undressed/uncoursed native sandstone, beaded mortar, sheet-metal intersecting gables, front entry at southeast corner behind double arches, wood sash windows on concrete sills rising to eaves. Photos 151-A/151-B viewed.

## Match decision

Chosen GERS `3dc73cad-16ce-4c3d-bb93-07b1dde07608` v4, score 20.7, dist 19.3 m,
area 135.4 m², sources Microsoft ML Buildings. only candidate, dist 19.3 m, area 135.4 m2, 9.3x14.5 m vs nomination L plan approx 135 m2 -- size convergence, identity_held (score 20.7, no road evidence).
Anchor = footprint ring vertex-mean (-95.04295920, 34.52157875), never the NRHP point
(-95.04269668399996, 34.52165153100003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.5×9.3 m on footprint axes
   (u at 88.6°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: parapets/bands, chimneys, porch/canopy/sign bands as documented;
   lettering not modelled.

Heights eave 3.4 m / total 5.3 m from nomination dimensions and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient for this building.

## Stage 5 fix
Addressed judge's largest discrepancy (see JUDGE.md); saved `rounds/stage-5.gltf`, regression-checked vs stage-3 (no added complexity without evidence; footprint/identity caveats unchanged where noted). Awaiting independent re-judge.

## Judge reviews

# Judge review - 88001419 (independent judge, ok2-3/4, separate from sculptor)

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: L-shaped plan approximated inside rectangular footprint; southeast double-arch entry illegible
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7 + Photos from sculptor cache (cache-ok2-3/cache-ok2-4) vs render of candidate.gltf; README match decision checked. Identity_held / not-digitized flags carried where sculptor recorded them - not upgraded by this judge.

Native sandstone, intersecting sheet-metal gables and tall sash windows to eaves match photos; sole candidate 19.3m, area matches L plan. Identity_held, extension/entry arches weak. Regression/detail: windows regular, gable silhouette correct; chimney-like element needs evidence check.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. Sandstone/intersecting gables read; L plan approximated in rectangle, SE double-arch entry illegible, identity_held.
