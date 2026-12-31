---
nrhp_ref: 83001151
name: Wiggin, Cornet Thomas, House
state: new-hampshire
county: rockingham
city: Stratham
address: 249 Portsmouth Ave.
gers_id: 7d4f21e9-956b-4f2a-96f5-78e44fbd4399
overture_version: 4
status: finished
lon: -70.8984875
lat: 43.04106432
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001151.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001151.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001151
sculpt: sculpt.py
anchor:
  lon: -70.8984875
  lat: 43.04106432
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006b85443580b951c0a82c54484385454040fdc28682b951c04f5d54e64185454058422dbc81b951c06907b7103f8545404e2a1a6b7fb951c0c1d6b672408545406b85443580b951c0a82c544843854540
  bbox:
  - -70.8985917
  - 43.0409871
  - -70.898402
  - 43.0411158
publishable: true
held_reason: null
footprint_problem: fragment
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001151 — Wiggin, Cornet Thomas, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

2.5-story Federal dwelling, post-and-beam, feather-edge clapboard (dark in photo), cornerboards, boxed cornice, gable asphalt roof, interior brick end chimneys corbelled caps, symmetrical south facade center monumental 6-panel door 5-light transom tapering pilasters/entablature, 9/6 sash both stories; 1-story west wing and 1.5-story rear ell and barn in text but outside chosen footprint, not modelled. Photo 1 viewed.

## Match decision

Chosen 7d4f21e9 score36.2 dist3.8m 127.0m2 12.5x10.3m main block; next 23.3m 230m2. Confident main block; wing/ell/barn outside footprint flagged. Chosen GERS `7d4f21e9-956b-4f2a-96f5-78e44fbd4399` v4, score 36.2,
dist 3.8 m, area 127.0 m².
Anchor = footprint ring vertex-mean (-70.8984875, 43.04106432), never the NRHP point
(-70.89846337899996, 43.04097364000006).

## Model / stages / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 22.1°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, shutters/sign band as documented; lettering not modelled.

Heights eave 6.4 m / total 9.0 m from nomination form, story count and
photo proportion. Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 83001151 Wiggin, Cornet Thomas, House
Judge agent: b9dd215c-4307-4040-a905-e8d665c42193
Scores: M/O/F/Mat/FP = 4/4/3/3/4 = 3.60
Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: West 1-story wing and 1.5-story rear ell are absent (outside chosen footprint); chimneys/foundation are near-white instead of brick/granite.
footprintProblem: fragment

Main block fills its 12.5x10.3 m footprint: 2.5-story gable, interior end chimneys on the ridge, boxed-cornice band.
Symmetrical south facade with wide center door and 4 sash bays per story matches text/photo; attic gable windows present.
Dark feather-edge clapboard palette matches the photo; roof pitch and heights plausible.
Entrance transom/pilasters/entablature reduced to a lintel box; rear 4-bay rhythm is invented regularity.
Identity confident for the main block; footprintProblem fragment because wing/ell/barn are unmodelled.
