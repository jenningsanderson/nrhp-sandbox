---
nrhp_ref: '77000756'
name: Mille Lacs County Courthouse
state: minnesota
county: mille_lacs
city: Milaca
address: 635 2nd St.SE
gers_id: f658aaaf-a89e-419b-9f28-ec3e0df315b0
overture_version: 1
status: finished
held_reason: null
lon: -93.64318996
lat: 45.75433292
eave_height_m: 11.0
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000756.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000756.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000756
sculpt: sculpt.py
anchor:
  lon: -93.64318996
  lat: 45.75433292
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001a9760272b6957c0f850a2258fe04640f486fbc82d6957c08d5830968ee04640a7be3d192d6957c0c6f99b5088e04640871ae0dd256957c007b5dfda89e04640fe614b8f266957c0c80e852a90e0464056cfee35296957c0c8563c9a8fe04640b5053a49296957c00afe124c90e04640d8eced3b2b6957c033f389e18fe046401a9760272b6957c0f850a2258fe04640
  bbox:
  - -93.6434195
  - 45.75416
  - -93.6429362
  - 45.7544036
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8a58406f-a952-4956-aad7-9a4c698c1702
  judge_agent: 2eeef833-0435-4a34-a467-b2456adb43f6 (JUDGE.md complete before error)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000756 — Mille Lacs County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1923 Renaissance Revival courthouse, 2 storeys on full basement, symmetrical facades, rusticated basement, ashlar Bedford stone over concrete, parapet cap, only projection central north entrance pavilion with urns, carved wreath/swag, high central multi-pane window pilasters/entablature, balustraded balcony, granite base/steps. Photo from northwest viewed.

## Match decision

Chosen GERS `f658aaaf-a89e-419b-9f28-ec3e0df315b0` v1, score 90.0, dist 0.0 m,
area 772.3 m², sources ['OpenStreetMap']. Point-in f658aaaf score90 area772.3m2 34.7x21.5m, margin73.6; confident.
Anchor = footprint ring vertex-mean (-93.64318996, 45.75433292), never the NRHP point [-93.64310802799997, 45.75433503900007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.7×23.9 m extent on footprint axes (u at 8.6°), roof/tower massing per nomination (subset rects where footprint is merged, see sculpt.py).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/plaques as documented; lettering not modelled.

Heights eave 11.0 m / total 11.9 m from nomination form and photo
proportion. Wall [0.74, 0.7, 0.62, 1], roof [0.45, 0.44, 0.42, 1], accent [0.28, 0.31, 0.36, 1], texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 77000756

Scores: 4/3/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: central north pavilion ornament (urns, wreath/swag, balustraded balcony detail) is simplified and side openings are sparse in render
footprintProblem: none

Independent judge (separate from sculptor), cache-mn11: nomination Section 7 text and Photos viewed in cache, candidate render viewed, README/sculpt.py checked for features/footprint. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Symmetrical two-storey-on-basement stone block, flat parapet roof, rusticated/base bands, central entrance pavilion with pilasters/balcony/steps and regular multi-pane rhythm match the Renaissance Revival courthouse; confident point-in footprint fits plan. Ashlar stone palette is plausible. Regression/detail: windows regular, no dormers/chimneys invented, silhouette correctly parapeted with no spire/statue; urns/wreath are the missing detail.
