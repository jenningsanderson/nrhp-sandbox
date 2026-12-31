---
nrhp_ref: '100009337'
name: Crossett, Edward C., Youth Center
state: arkansas
county: ashley
city: Crossett
address: 300 North Dr. Martin Luther King Jr. Dr.
gers_id: 38b8f2de-4780-46bb-b89d-0cc72b7549aa
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -91.96740888
lat: 33.13210002
eave_height_m: 3.4
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009337.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009337.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009337
sculpt: sculpt.py
anchor:
  lon: -91.96740888
  lat: 33.13210002
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000301cbe3be8fd56c0b35c363ae7904040a178df42e8fd56c0ca64822bea9040400432e0d1ebfd56c01730dc14ea9040405e352acbebfd56c06c68b922e7904040301cbe3be8fd56c0b35c363ae7904040
  bbox:
  - -91.9675183
  - 33.1320537
  - -91.9672994
  - 33.1321463
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009337 — Crossett, Edward C., Youth Center

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; nomination not digitized - form/materials inferred, needs photo/nomination check. No judge scores claimed; awaiting independent judge.

## Evidence

Nomination Text/Photos not digitized at NPS (placeholder PNG returned 2026-12-31); no Mapillary panoramas within 250 m. Secondary: City of Crossett - opened 1961, donation by Elizabeth R. Crossett in honour of E.C. Crossett, playground/basketball court/pavilion; listed 2024. Form/materials below are INFERENCE from the 20.4x10.2 m footprint and 1961 community-center type, flagged as such.

## Match decision

Chosen GERS `38b8f2de-4780-46bb-b89d-0cc72b7549aa` v4, score 90.0, dist 0.0 m,
area 201.2 m², sources Microsoft ML Buildings.
score 90.0 point-in-footprint, area 201.2 m2, margin 57.6 over 122.5 m2 neighbour (likely pavilion/auxiliary, not modelled). Identity confident; architectural evidence weak.
Anchor = footprint ring vertex-mean (-91.96740888, 33.13210002), never the NRHP point
(-91.96736027899999, 33.13210739700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses per nomination plan (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows and identity features per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimney/signage detail as documented.

Heights eave 3.4 m / total 4.8 m from nomination form and
photo proportion. Palette wall [0.66, 0.52, 0.4, 1], roof [0.4, 0.4, 0.42, 1], accent [0.25, 0.3, 0.36, 1],
texture brick. Gaps/inference: Roof form, cladding, openings all inferred; entry assumed on south long facade.

## Judge reviews

# Judge — 100009337 (Ashley County, Arkansas)

Independent judge (ar-ashley-judge), separate from sculptor. Compared candidate.gltf render and sculpt.py/README against nomination Section 7 and photo plates in cache-ashley-a/cache-ashley-b (not-digitized cases noted). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Wall texture is not shown by the flat render script, so materials judged from palette/texture in sculpt.py.

Scores: 3/2/2/2/4 = 2.60
Verdict: HELD
Largest discrepancy: roof form, cladding, openings and entry position are inferred — nomination not digitized and no Mapillary/photo evidence, so the model cannot be verified against the building
footprintProblem: none

Footprint-rooted 20.4x10.2 m block fits the point-in-footprint match, but every architectural choice (gable roof, brick, south entry, window rhythm) is type inference flagged by the sculptor. Scores reflect unverifiability, not observed error. Regression/detail: regular invented windows are complexity without evidence; no signage/chimney/dormer can be checked. Needs nomination/photo check before any pass.
