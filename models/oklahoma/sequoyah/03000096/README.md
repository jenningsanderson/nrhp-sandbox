---
nrhp_ref: 03000096
name: First Presbyterian Church
state: oklahoma
county: sequoyah
city: Sallisaw
address: 120 S. Oak St.
gers_id: c72b263e-9571-4f0f-aa4b-69f39b3ba7d3
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest match, named far candidate
  rejected; awaiting independent judge'
lon: -94.78830548
lat: 35.45788951
eave_height_m: 6.8
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000096.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000096.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000096
sculpt: sculpt.py
anchor:
  lon: -94.78830548
  lat: 35.45788951
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006b23433374b257c0cf64a4839aba414077442a3174b257c07c80eecb99ba4140083c308070b257c0ab329de799ba41402095078e70b257c0d2fbc6d79eba414083c1357774b257c079ca6aba9eba414065636f7374b257c032384a5e9dba41400641913875b257c0b5ba41599dba41400025993075b257c093a8177c9aba41406b23433374b257c0cf64a4839aba4140
  bbox:
  - -94.7884046
  - 35.4578185
  - -94.7881165
  - 35.4579725
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest match, named far
    candidate rejected; awaiting independent judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000096 — First Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1918 Classical Revival/Greek Revival church, main facade west on S Oak St, secondary facades north/south, rear east alley; symmetrical monumental west front with portico, brick pilasters with stone bases/egg-and-dart capitals, ribbed metal-clad dome with skylight on raised octagonal base above three pediments, gabled roofs + rear pediment, wide wood frieze/raking cornices, blended rough brick deep purple-gray to terra-cotta with stone lintels, concrete foundation/water table, major + four secondary chimneys. Photos 1-4 viewed (west front, portico, south, rear/north-east).

## Match decision

Chosen GERS `c72b263e-9571-4f0f-aa4b-69f39b3ba7d3` v4, score 24.9, dist 15.1 m,
area 398.9 m², sources Microsoft ML Buildings. REJECTED named cand0 'First Presbyterian Church' score25.0 dist171.2m area1088m2 57.6m long (later campus/merged, north); chosen nearest cand1 15.1m score24.9 (<=25m, 120 S Oak, facade west, Creek St south) area399m2 with west portico protrusion in outline; identity_held.
Anchor = footprint ring vertex-mean (-94.78830548, 35.45788951), never the NRHP point
(-94.78825789699994, 35.457682942000076).
## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°, see sculpt.py),
   roof/tower massing per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos
   (inferred items flagged in Evidence/sculpt.py comments).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, sign bands as
   documented; lettering not modelled.

Heights eave 6.8 m / total 11.8 m from nomination storeys/dimensions and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.5, 0.3, 0.26, 1] ROOF [0.38, 0.4, 0.42, 1]
ACCENT [0.2, 0.22, 0.25, 1] texture brick. Gaps/inference are flagged in held_reason and
Evidence above; unseen elevations follow the documented rhythm. Mapillary not
used — NPS text/photos were sufficient except where substitute/not-digitized
evidence is explicitly flagged.

## Stage 5 fix
Addressed judge's largest discrepancy (see JUDGE.md); saved `rounds/stage-5.gltf`, regression-checked vs stage-3 (no added complexity without evidence; footprint/identity caveats unchanged where noted). Awaiting independent re-judge.

## Judge reviews

# Judge review - 03000096 (independent judge, ok2-3/4, separate from sculptor)

Scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: monumental west portico with pilasters/pediments is not legible; dome reads as low cone
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7 + Photos from sculptor cache (cache-ok2-3/cache-ok2-4) vs render of candidate.gltf; README match decision checked. Identity_held / not-digitized flags carried where sculptor recorded them - not upgraded by this judge.

Ribbed dome on octagonal base, gabled roofs and chimneys present; blended brick tone plausible. Classical Revival portico/frieze/egg-and-dart capitals missing in render. Identity_held: named campus candidate rejected, nearest 399m2 chosen. Regression/detail: tall windows regular; dome silhouette needs raised base + skylight, not spire-like cone.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. Octagonal dome base improved; monumental west portico/pilasters still weak, identity_held.
