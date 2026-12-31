---
nrhp_ref: 84000555
name: New Ipswich Town Hall
state: new-hampshire
county: hillsborough
city: New Ipswich
address: Main St.
gers_id: 1917aa8a-d302-411e-92f3-ae7eb6291e5d
overture_version: 2
status: finished
held_reason: null
lon: -71.8541551
lat: 42.748276925
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000555.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000555.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000555
sculpt: sculpt.py
anchor:
  lon: -71.8541551
  lat: 42.748276925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005b6c49fdabf651c04e68ed11c55f45402d3cd45ba8f651c04701a260c65f4540bbae04f7a8f651c0e0714001ca5f4540e9de7998acf651c07c9862b3c85f45405b6c49fdabf651c04e68ed11c55f4540
  bbox:
  - -71.8542844
  - 42.7482016
  - -71.8540258
  - 42.7483522
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000555 — New Ipswich Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, text+photos)

1817/1869 tall clapboard 1.5-story hall 36x61ft, split-granite foundation, asphalt gable roof, east gable facade to Main St: central six-panel door with pilasters/entablature, two tall 12/12 windows, wide corner pilasters, full entablature + raking cornice triangular tympanum, arched 24-light gable window; each side three tall 12/12 windows, corner pilasters/entablature returns; rear blank; single-flue chimney south slope near front. Photo 1 (east+south) viewed.

## Match decision

Chosen 1917aa8a v2 score61.7 dist3.3 area231.5 named New Ipswich Town Hall, facade color white/gabled in Overture. Rejected 79337f4b Congregational Church 55m and 02e57a79 32m.
Identity: confident: name-sim 1.00 'New Ipswich Town Hall', score 61.7, dist 3.3m, 18.6m depth = 61ft nomination.
Anchor = primary footprint ring vertex-mean (-71.854155100, 42.748276925), never the NRHP point [-71.85416636999997, 42.74818551200008].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at -76.3°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses/clocks as documented; lettering not modelled.

Heights eave 6.4 m / total 9.8 m from nomination form and photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 84000555 New Ipswich Town Hall
Judge agent: separate judge
Final scores: 4/4/3/4/5 = 4.00
Verdict: PASS
Largest discrepancy: Add raking cornice/tympanum and entablature returns; front currently plain gable.
footprintProblem: none
36x61ft tall 1.5-story gable hall dimensions match footprint/nomination.
Central door, two tall front 12/12, arched gable window and three tall side windows exact; rear blank.
Pilasters, door entablature, steps and south-slope chimney present; cornice detail minimal.
White clapboard/asphalt roof correct. Exact-name footprint, depth equals 61ft.
Regression/detail: window regularity and silhouette details checked against NPS text/photos in render + sculpt.py; no signage modelled.
