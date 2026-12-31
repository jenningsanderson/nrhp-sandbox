---
nrhp_ref: 89002057
name: Moultonborough Town House
state: new-hampshire
county: carroll
city: Moultonborough
address: NH 25, .3 mi. SW of NH 109
gers_id: ee57f047-afde-488f-88ab-9dae96e866c9
overture_version: 1
status: finished
lon: -71.3999719
lat: 43.7521432
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002057.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002057.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002057
sculpt: sculpt.py
anchor:
  lon: -71.3999719
  lat: 43.7521432
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b7b2446799d951c0e7ef94c448e0454028f224e99ad951c0e2523afd45e045401d3636e098d951c02b3982af43e045407756c15e97d951c02fd6dc7646e04540b7b2446799d951c0e7ef94c448e04540
  bbox:
  - -71.40008
  - 43.7520656
  - -71.3998639
  - 43.7522207
publishable: true
held_reason: null
footprint_problem: unsure-match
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
  sculptor_agent: 8e4cb58c-b398-451e-819e-f6673c7b709e
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89002057 — Moultonborough Town House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Tall 1-story gable town house, SE gable front to Route 25, 40ft long x36ft wide x10ft studding (1830s spec in text), clapboard cornerboards, asphalt gable box cornice returns, 3-bay front center double doors, 2/2 windows (2 front +2 gable, 4 SW side, 3 NE side + side door), rear NW small shed restroom + concrete-block exterior chimney, signs/honor roll. Photo 1 viewed.

## Match decision

REJECTED top 87bc0370 70m2 9x7.8m: too small vs 40x36ft, is smaller schoolhouse NE in photo. REJECTED d5ee63e8 383.8m2 named Historical Society: merged multi-building complex N. Chosen ee57f047 score26.6 dist13.4m 151.2m2 12.6x11.9m rectangle matching 40x36ft; assumptive identity_held.
Chosen GERS `ee57f047-afde-488f-88ab-9dae96e866c9` v1, score 26.6, dist 13.4 m,
area 151.2 m², sources OpenStreetMap. Identity: assumptive identity_held.
Anchor = footprint ring vertex-mean (-71.3999719, 43.7521432), never the NRHP point
(-71.39969809099995, 43.752141315000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 51.7°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/veranda/steps, signs as
   documented; lettering not modelled.

Heights eave 4.6 m / total 8.2 m. Eave 4.6m (10ft stud+foundation)/ridge 8.2m from spec + photo.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 89002057 Moultonborough Town House
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Add signs/honor roll boards and correct rear chimney/shed materials
footprintProblem: unsure-match
40x36ft tall 1-story town house, 3-bay gable front, double doors, side window counts match nomination/photo.
Rear concrete-block chimney is a white trim box; sign boards simplified.
Rejected too-small schoolhouse and merged complex; chosen rectangle matches documented dimensions, still assumptive.
