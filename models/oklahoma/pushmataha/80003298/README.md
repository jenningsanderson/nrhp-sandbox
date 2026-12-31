---
nrhp_ref: '80003298'
name: Antlers Frisco Depot and Antlers Spring
state: oklahoma
county: pushmataha
city: Antlers
address: Main St.
gers_id: 0cf561bb-445a-4c89-8aba-06a25fea1c3b
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: size-convergence
  reassignment at 32 m, no name/address evidence in candidate'
lon: -95.62112672
lat: 34.23038095
eave_height_m: 4.6
total_height_m: 5.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003298.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003298.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003298
sculpt: sculpt.py
anchor:
  lon: -95.62112672
  lat: 34.23038095
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000631c6d66bee757c06ecb36267a1d41402c42565cc1e757c00b1baf8a811d4140ae79faadc2e757c0a713bf18801d4140b0b37cb8bfe757c00ac446b4781d4140631c6d66bee757c06ecb36267a1d4140
  bbox:
  - -95.6212573
  - 34.2302461
  - -95.6209961
  - 34.2305158
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: size-convergence
    reassignment at 32 m, no name/address evidence in candidate'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003298 — Antlers Frisco Depot and Antlers Spring

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok2-4)

Antlers Frisco Depot c.1911: approx 100x30 ft, fireproof red brick/concrete, parapets with terra cotta cap, flat roof, horizontal wooden canopy over controller's observation window, low long symmetrical vaguely Italian style; passenger half and freight half. Antlers Spring well structure not modelled. Photos 1-2 viewed (track front with bracketed canopy, raised parapet blocks, train-order signal).

## Match decision

Chosen GERS `0cf561bb-445a-4c89-8aba-06a25fea1c3b` v4, score 8.0, dist 32.0 m,
area 265.9 m², sources OpenStreetMap. named candidates FirstBank/Fire/Police/City Hall explicitly rejected; chosen unnamed candidate dist 32.0 m, 30.0x8.9 m = 98x29 ft matching nomination 100x30 ft, area 265.9 m2 -- size convergence, identity_held (score 8.0).
Anchor = footprint ring vertex-mean (-95.62112672, 34.23038095), never the NRHP point
(-95.62085439999998, 34.23002151700007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.0×8.9 m on footprint axes
   (u at 123.7°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: parapets/bands, chimneys, porch/canopy/sign bands as documented;
   lettering not modelled.

Heights eave 4.6 m / total 5.45 m from nomination dimensions and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient for this building.

## Stage 5 fix
Addressed judge's largest discrepancy (see JUDGE.md); saved `rounds/stage-5.gltf`, regression-checked vs stage-3 (no added complexity without evidence; footprint/identity caveats unchanged where noted). Awaiting independent re-judge.

## Judge reviews

# Judge review - 80003298 (independent judge, ok2-3/4, separate from sculptor)

Scores: 3/2/3/2/3 = 2.60
Verdict: HELD
Largest discrepancy: red-brick depot rendered tan with sparse openings; identity is size-convergence only at 32m (score 8.0)
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7 + Photos from sculptor cache (cache-ok2-3/cache-ok2-4) vs render of candidate.gltf; README match decision checked. Identity_held / not-digitized flags carried where sculptor recorded them - not upgraded by this judge.

Long 30.0x8.9m block matches 100x30ft, canopy and train-order signal present, parapet blocks small. Passenger/freight bay rhythm, terra-cotta caps and brick colour do not read. Regression/detail: signal pole correct, not a spire; windows too few/irregular.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 2/2/3/3/3 = 2.60
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. Red brick fixed; identity size-convergence only at 32m, roof slab/openings sparse vs flat-roof depot.
