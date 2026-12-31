---
nrhp_ref: 81000076
name: Nichols Memorial Library
state: new-hampshire
county: rockingham
city: Kingston
address: Main St.
gers_id: fe764739-5a9f-4a3a-a5c9-2d157e695dc2
overture_version: 4
status: finished
held_reason: null
lon: -71.052952525
lat: 42.9367295
eave_height_m: 4.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000076.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000076.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000076
sculpt: sculpt.py
anchor:
  lon: -71.052952525
  lat: 42.9367295
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000af7d5c7663c351c0e3c62de6e7774540c1e84da063c351c077dcf0bbe9774540555a35be65c351c0f4cfc254e9774540ea78cc4065c351c0388f79d3e37745406ed685c462c351c085121c4de47745404a8ad9dc62c351c037894160e5774540276fdb5262c351c03dbc427ae5774540a431ff8d62c351c0b370a312e8774540af7d5c7663c351c0e3c62de6e7774540
  bbox:
  - -71.0530849
  - 42.9366402
  - -71.0528762
  - 42.9368205
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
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

# 81000076 — Nichols Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; identity confident. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1898 one-story+basement irregular-stone library facing west, steep red slate hipped roof copper-capped, east ell, porch left of centre with curved roof + granite steps, three-sash bay window left of entrance, round tower right of entrance above eaves with conical roof + four small windows under eaves, three stack-room windows right of tower, stone chimney north side above ridge, dormers east, stained-glass transoms, granite sills. Photo 1 viewed.

## Match decision

Chosen fe764739 v4 score37.5 dist2.5m area242.7 - confident; next 38.9m rejected by distance/margin.
Anchor = footprint ring vertex-mean (-71.0529525, 42.9367295), never the NRHP point
(-71.05292456099994, 42.93682160800006).

## Model / stages / palette / heights

1. Massing: footprint-rooted main/secondary blocks and roof forms per nomination/photos (u at -82.5°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/vents as documented; lettering not modelled.

Eave 4.6m/total 8.8m steep hip from photo (tower roof slightly below main ridge); Overture height 4.59m matches eave. Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 81000076 Nichols Memorial Library
Judge agent: 3934c402-ed37-4f85-840b-fc2da1bf8c3e
Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Restore the third stack-room window right of the tower and darken/texture walls toward irregular stone.
footprintProblem: none
Steep red-slate hipped roof, east ell, round tower with conical cap right of entrance, bay window left, porch and north stone chimney above ridge match Section 7/Photo 1.
Tower's four small windows, dormers, granite steps and raised basement are present.
Only two of three stack-room windows are modelled and the three-sash bay is one wide opening.
Stone walls render pale tan rather than irregular grey-brown stone; footprint match is confident at 2.5m.
