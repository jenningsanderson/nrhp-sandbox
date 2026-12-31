---
nrhp_ref: '85003107'
name: US Post Office and Immigration Station--Nogales Main
state: arizona
county: santa_cruz
city: Nogales
address: Hudgin St. and Morley Ave.
gers_id: 01984e1d-ae0b-4077-9a72-b0c7587186fd
overture_version: 2
status: finished
held_reason: null
lon: -110.93722603
lat: 31.33745113
eave_height_m: 9.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003107.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003107.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003107
sculpt: sculpt.py
anchor:
  lon: -110.93722603
  lat: 31.33745113
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000049e9e3ebfcbb5bc0c0ce4d9b71563f40ad01a5fcffbb5bc02697b50364563f4090c657f1fcbb5bc01217dbff5b563f40d88f5e1efcbb5bc0bdc458a65f563f40336e6aa0f9bb5bc0cc8af21659563f40162de521f8bb5bc05ebc1fb75f563f40bb37d08dfabb5bc0c00d8c1766563f402d978dcef9bb5bc01d66796869563f4049e9e3ebfcbb5bc0c0ce4d9b71563f40
  bbox:
  - -110.9374992
  - 31.3372969
  - -110.9370198
  - 31.337671
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 85003107 — US Post Office and Immigration Station--Nogales Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
US Post Office/Immigration Station: 2.5 stories + basement, reinforced poured concrete stucco, flat asphalt roof, rectangular, ornate carved stone arch main central entry, eagle bas-relief panels, stepped pediment over entry, flat window surrounds; photo tall windows + grille vents above, central entry. Overture height 9.87m corroborates eave. Nomination Text + Photos PDFs fetched to cache-az2-1, Section 7/form read, photos viewed (rendered pages). Mapillary not used — NPS evidence sufficient / identity from match.

## Match decision
Chosen GERS `01984e1d-ae0b-4077-9a72-b0c7587186fd` v2, score 36.9, dist 3.1 m, area 906.8 m², margin 33.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 3.1m']. Anchor = footprint ring vertex-mean (-110.93722603, 31.33745113), never NRHP point [-110.93736034299997, 31.33766362600005]. Held/identity: awaiting judge; score36.9 dist3.1m margin33.9.

## Model / stages / palette / heights
1. Massing: modelled block 27×26 m on footprint axes (u 52.2°, front +v, centre offset 0,-2), roof per evidence.
2. Openings/features: explicit bay rhythm on modelled walls F/Bk/Lf/Rt (not footprint bbox).
3. Refinement: parapet/cornice/porch/tower/chimney/signage panel as documented; lettering not modelled.
Heights eave 9.8 m / total 10.6 m from form/photo proportion (inference where form silent). Palette wall [0.9, 0.86, 0.78, 1] roof [0.5, 0.48, 0.46, 1] accent [0.32, 0.3, 0.28, 1], texture stucco. Unseen elevations follow documented rhythm — flagged inference.

## Judge reviews

# Judge — 85003107 (independent, az2-1 Santa Cruz)

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: ornate carved stone entry arch and eagle bas-relief panels are reduced to a flat pediment/canopy panel
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Evidence: nomination Text Section 7/form and Photos from cache-az2-1 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt.py opening/feature specification for elevations not facing the render camera.

Critique: Near-square 2.5-storey stucco block, tall windows on two floors with grille-vent row above, central entry with steps and stepped pediment match photo and text; eave height is corroborated by Overture height. Window surrounds and bas-relief ornament are simplified.

Regression/detail check: Vent row is distinct from main windows; no invented dome/tower; entry hierarchy is clear.
