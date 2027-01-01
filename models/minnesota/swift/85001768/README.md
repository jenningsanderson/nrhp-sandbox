---
nrhp_ref: '85001768'
name: Church of St. Bridget--Catholic
state: minnesota
county: swift
city: DeGraff
address: 3rd St. and Ireland Ave.
gers_id: e59be87a-f5f9-4f63-973f-f05275dcf0c8
overture_version: 2
status: finished
held_reason: null
lon: -95.46917425
lat: 45.25919752
eave_height_m: 8.5
total_height_m: 36.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001768.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001768.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001768
sculpt: sculpt.py
anchor:
  lon: -95.46917425
  lat: 45.25919752
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e0000004a82cbbe06de57c0f4c5de8b2fa1464050841e7b07de57c0be9877e62fa146407fa9faf007de57c017409d972fa14640a296e65608de57c066112ff42da146406dc5a3f908de57c00c6a09432ea14640a8f45d5b09de57c066738baf2ca14640dec5a0b808de57c0c01ab1602ca146406dae9ae708de57c0de7b139e2ba146409173ac9c07de57c0fc0a88ff2aa14640382b476d07de57c00729d3c32ba146401781b1be01de57c02706370829a146402332079c00de57c0892fc9b72da146404421b88006de57c0dbc58f8c30a146404a82cbbe06de57c0f4c5de8b2fa14640
  bbox:
  - -95.4693211
  - 45.2590647
  - -95.4687872
  - 45.2592941
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: mn15 c5268b9c+b750de25
  judge_agent: mn15 judge 2544d0c3 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001768 — Church of St. Bridget--Catholic

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1901 Gothic Revival church 115x50x119 ft, red Twin City brick, St Cloud granite foundation, Kasota limestone trim, square 3.5-story bell tower at NE corner with crenelated parapet + polygonal spire + cross, double pointed-arch entrance south of tower under large pointed-arch stained window in main gable, five-bay sidewalls pointed-arch windows, polygonal apse + gabled sacristy at rear, buttresses, asphalt gabled roof. Photos viewed.

## Match decision

Chosen GERS `e59be87a-f5f9-4f63-973f-f05275dcf0c8` v2, score 90.0, dist 0.0 m,
area 607.7 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
awaiting judge. Anchor = footprint ring vertex-mean (-95.46917425, 45.25919752), never the NRHP point [-95.46904305499999, 45.25922772800004].

## Model / stages / palette / heights

1. Massing: footprint-frame bounds u -17..17, v -7.5..7.5 m at -18.7°, roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps, signs/crosses as documented; lettering not modelled.

Palette wall [0.52, 0.28, 0.22, 1], roof [0.3, 0.28, 0.27, 1], accent [0.8, 0.75, 0.64, 1], texture brick.
Heights eave 8.5 m / total 36.3 m. Eave 8.5m, ridge 13.8m, spire+cross 36.3m = documented 119ft total height.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 85001768 Church of St. Bridget--Catholic

Independent critical judge (separate from sculptor, mn15 retry). Compared candidate render and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn15 (11000469 Photos not digitized, text-only). Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3. Wall colour is in the embedded wall texture, which the PNG renderer does not show.

Scores: 4.0/3.5/3.5/3.5/4.5 = 3.8
Verdict: PASS
Largest discrepancy: crenelated tower parapet is only a trim band and a small disc window above the main Gothic window is not documented
footprintProblem: none

Massing/roof: 115x50 ft Gothic church (modelled 34x15 m nave), NE square bell tower with polygonal spire and cross to the documented 119 ft, polygonal apse and gabled sacristy match the photo. Openings/bays: double pointed-arch entrance south of tower under the large pointed-arch stained window, five-bay pointed-arch sidewalls and tower belfry openings are correct. Features: buttresses, foundation band, tower band and steps present; Kasota trim simplified. Materials/color: red Twin City brick, limestone-toned trim, dark asphalt roof/spire correct. Footprint fit: point-in-footprint score 90/dist 0, 607.7 m2 footprint consistent with nave plus tower/apse/sacristy.

Regression/detail check: stage-3 buttresses/bands/cross/steps keep Gothic openings regular; spire-plus-cross silhouette correct (not a statue), no chimney/dormer invented.
