---
nrhp_ref: 424
name: Lawrence Farm
state: new-hampshire
county: cheshire
city: Troy
address: 9 Lawrence Rd.
gers_id: 857868b7-1325-4fed-b5b0-f793f61f869c
overture_version: 4
status: finished
lon: -72.1853526125
lat: 42.845299125
eave_height_m: 3.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000650.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000650.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000650
sculpt: sculpt.py
anchor:
  lon: -72.1853526125
  lat: 42.845299125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ddd26a48dc0b52c0805ab164336c4540c916ee01df0b52c0e5a95846346c4540889a8d3adf0b52c045e6dbcc326c45407d2656a1dc0b52c06f511cf6316c4540e89491c4dc0b52c07c478d09316c4540e3daf577db0b52c0117d2d9e306c4540373811fdda0b52c080e4e7d0336c45402482cc29dc0b52c05cf45f31346c4540ddd26a48dc0b52c0805ab164336c4540
  bbox:
  - -72.1854998
  - 42.8452337
  - -72.185241
  - 42.8453453
publishable: true
held_reason: null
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
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000650 — Lawrence Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence (read/seen)

NPS Text Section 7 read + Photos PDF p.1 viewed (house facing NW): c.1806 1.5-story center-chimney cape 4x5 bays, clapboard, asphalt gable close eaves, front roof slope extended as porch on chamfered posts, 6-panel center door+transom, 6/9 first-floor and 6/6 gable sash with shutters, long 1-story rear ell, mid-19th-c. high-posted 6-bay north wing with two ridge stove chimneys, detached horse barn (not in footprint, not modelled).

## Match decision

Top candidate 857868b7 score42.6 dist27.4m area137m2 polygon-overlap1.00; distant candidates >140m rejected. Footprint smaller than full connected complex; model rooted inside it, ell compressed. Identity: confident (score>=34). Chosen GERS `857868b7-1325-4fed-b5b0-f793f61f869c` v4,
score 42.6, dist 27.4 m, area 137.0 m², sources
Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-72.1853526, 42.8452991), never the NRHP point
(-72.18583962977473, 42.84529667402054).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis at -4° from east, roof
   forms per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence; unseen
   elevations follow the documented rhythm.
3. Refinement: cornices/bands, chimneys, porch/portico/tower/steps as
   documented; lettering not modelled.

Heights eave 3.2 m / total 5.6 m. Eave 3.2m/total 5.6m from 1.5-story cape form + photo proportion; no Overture height used.

## Judge reviews

# Judge review — 00000650 Lawrence Farm
Judge agent: separate judge (df83f92b-be6f-4e93-af26-228412b29af8)
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Porch is a flat slab, not the documented front roof slope extended over chamfered posts — rebuild as a sloped extension.
footprintProblem: none
1.5-story center-chimney cape, north high-posted wing and lower rear ell read correctly against Section 7 and Photos 1-2, with regular 4x5/6-bay openings and three chimneys.
White clapboard/dark asphalt palette is right; shutters/blinds and the 6-panel door detail are absent.
Footprint (137m2, score 42.6) is smaller than the connected complex, so the ell is compressed, but identity and plan fit are credible.
Regression/detail: window rhythm is regular, no invented dormers; flat porch slab is the main silhouette error.
