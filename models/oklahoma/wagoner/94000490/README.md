---
nrhp_ref: '94000490'
name: Wagoner Armory
state: oklahoma
county: wagoner
city: Wagoner
address: 509 E. Cherokee St.
gers_id: 994a777e-3cf7-4971-ae42-b36591ce6d1d
overture_version: 4
status: finished
held_reason: null
lon: -95.371256
lat: 35.959899
eave_height_m: 6.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000490.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000490.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000490
sculpt: sculpt.py
anchor:
  lon: -95.371256
  lat: 35.959899
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a7c4bf19c6d757c041ac4896ddfa4140bff2203dc5d757c04db62682ddfa4140fadcbf68c5d757c008a63fa0d8fa414027e4de57c0d757c00e21f829d8fa4140ebf93f2cc0d757c0e8f0b50cddfa414033953435bfd757c036bc0ff6dcfa4140e656adf1bed757c09db00e91e4fa4140598638d6c5d757c0a9a04731e5fa4140a7c4bf19c6d757c041ac4896ddfa4140
  bbox:
  - -95.371466
  - 35.959722
  - -95.371029
  - 35.960119
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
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

# 94000490 — Wagoner Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text+photo: 1935-37 WPA single-story native sandstone armory 129x140ft, randomly laid rusticated sandstone beaded mortar limestone parapet, south administrative front central complex portal crenelations pediment pilasters arched entry eagle/National Guard Armory carving (lettering not modelled), grouped steel hopper windows, drill hall barrel roof behind, pediment piers ends. Photo viewed.

## Match decision

Chosen GERS `994a777e-3cf7-4971-ae42-b36591ce6d1d` v4, score 90.0, dist 0.0 m,
area 1436 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
point-in-footprint score90; extents 38.9x43.3m match 129x140ft. Anchor = footprint ring vertex-mean (-95.371256, 35.959899), never the NRHP point
(-95.37119091899996, 35.960007295000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted 38.9×42.7 m block at frame centre (0.74, 2.43), u at 0°,
   front S, roof flat, eave 6.8 m / total 9.0 m.
2. Openings: 7 front bays, 6 side bays, floors [0], window (1.3, 2.2) m
   kind rect, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.58, 0.52, 0.44, 1] roof [0.45, 0.46, 0.48, 1] accent [0.82, 0.78, 0.68, 1],
   texture stone.

Gaps/inference: drill hall barrel roof approximated raised rear block. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 94000490 Wagoner Armory
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: drill hall barrel roof approximated raised rear block
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Text+photo: 1935-37 WPA single-story native sandstone armory 129x140ft, randomly laid rusticated sandstone beaded mortar limestone parapet, south administrative front central complex portal crenelations pediment pilasters arched entry eagle/National Guard Armory carving (lettering not modelled), grouped steel hopper windows, drill hall barrel roof behind, pediment piers ends. Photo viewed. Model: 1. Massing: footprint-rooted 38.9×42.7 m block at frame centre (0.74, 2.43), u at 0°, front S, roof flat, eave 6.8 m / total 9.0 m. 2. Openings: 7 front bays, 6 side bays, floors [0], window (1.3, 2.2) m kind rect, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculp Match: score 90.0, dist 0.0 m, area 1436 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m']. point-in-footprint score90; extents 38.9x43.3m match 129x140ft. Anchor = footprint ring vertex-mean (-95.371256, 35.959899), never the NRHP point (-95.37119091899996, 35 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (7 win calls, 13 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
