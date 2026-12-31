---
nrhp_ref: 82001687
name: Wilton Public and Gregg Free Library
state: new-hampshire
county: hillsborough
city: Wilton
address: Forest St.
gers_id: 4761dcbf-99da-4e3d-9d3b-388254a41857
overture_version: 2
status: finished
lon: -71.73847018333333
lat: 42.8453161
eave_height_m: 8.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001687.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001687.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001687
sculpt: sculpt.py
anchor:
  lon: -71.73847018333333
  lat: 42.8453161
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005004ccd740ef51c08d3cb59f316c4540df5ff36041ef51c0c2bf081a336c45405004ccd740ef51c098ca9184336c454038d66ab441ef51c044da6be6356c4540c631923d42ef51c06ecfe27b356c454019e835d142ef51c090436914376c45403c87325445ef51c00e3d7320356c4540e9d08ec044ef51c0ecc8ec87336c4540adfa5c6d45ef51c0e60bb501336c4540c528be9044ef51c03afcda9f306c454001ffefe343ef51c040b91226316c454072a3c85a43ef51c00b36bfab2f6c45405004ccd740ef51c08d3cb59f316c4540
  bbox:
  - -71.7386125
  - 42.8452048
  - -71.7383327
  - 42.8454309
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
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

# 82001687 — Wilton Public and Gregg Free Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1905-07 Neoclassical, rectangular 45x65ft, front projecting pedimented pavilion, basement half above grade granite base, Flemish bond brick, 4 monumental limestone Corinthian columns flanking arched entrance, limestone pilasters/entablature, copper cornice/pediment, round-headed front windows, curved bay projections east/west, 2 brick chimneys, slate hip roof copper skylight monitor. Photo: curved side bay, tall windows, entablature, basement windows.

## Match decision

Chosen GERS `4761dcbf-99da-4e3d-9d3b-388254a41857` v2, score 63.7, dist 1.3 m,
area 352 m², sources OpenStreetMap, Microsoft ML Buildings. score 63.7, dist 1.3m, 352m2, exact name match.
Identity: confident.
Anchor = footprint ring vertex-mean (-71.73847018333333, 42.8453161), never the NRHP point
(-71.73832723899994, 42.84534002800007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 28°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps as documented; lettering not modelled.

Heights eave 8.2 m / total 12.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82001687 Wilton Public and Gregg Free Library
Judge agent: separate judge
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Sharpen pediment/entablature and limestone pilasters; columns currently distort in render.
footprintProblem: none
Rectangular hip block, projecting pedimented pavilion and curved east/west bays match 45x65ft nomination/photo.
Round-headed front windows, tall side/bay windows and basement lights regular.
Four columns, arched entrance, skylight monitor and two chimneys present.
Flemish brick/limestone/slate palette correct. Exact-name 352m2 footprint, confident.
Regression/detail: window regularity and silhouette details checked against NPS text/photos in render + sculpt.py; no signage modelled.
