---
nrhp_ref: '84003141'
name: Logan County Courthouse
state: oklahoma
county: logan
city: Guthrie
address: 301 E. Harrison St.
gers_id: 218af512-28c3-4fdb-b987-d328784b3d66
overture_version: 2
status: finished
held_reason: null
lon: -97.422453
lat: 35.876706
eave_height_m: 13.0
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003141.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003141.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003141
sculpt: sculpt.py
anchor:
  lon: -97.422453
  lat: 35.876706
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002a000000b27f9e060c5b58c0a5e320d73cf041400c9af1110c5b58c0060c37853af041406b01eb820b5b58c0e29178793af041404da3247f0b5b58c0658a39083af04140ad1e8bc80b5b58c0534d5a023af04140593739d70b5b58c055455d1036f041404da3247f0b5b58c067823c1636f041406b01eb820b5b58c0865968e734f0414041237dff0b5b58c062dfa9db34f04140b27f9e060c5b58c01c391ca732f04140a17609980a5b58c00afc3ca132f04140dd32969f0a5b58c09297906a33f04140b98ac56f0a5b58c06f4be48233f041409b2cff6b0a5b58c0aa4f28fa32f04140c095ecd8085b58c0991249f432f04140139447dc085b58c03994467133f041404906cab7085b58c08088c38833f041404906cab7085b58c0f8be5d9b32f04140028bb26d075b58c00afc3ca132f04140028bb26d075b58c0741c89e134f04140f6f301dc075b58c0741c89e134f04140675023e3075b58c067823c1636f041405bbc0e8b075b58c055455d1036f0414008beb387075b58c0f6c65a8d36f04140b5ed6aa8075b58c0f6c65a8d36f04140f0a9f7af075b58c0722486d338f0414008beb387075b58c04eaac7c738f041405bbc0e8b075b58c0b3cb5c8539f0414049f25cdf075b58c08f519e7939f04140a30cb0ea075b58c0060c37853af041401a9f6e45075b58c0f4ce577f3af04140e415e357075b58c0c95ddfe23cf04140075c57cc085b58c01c5c3ae63cf04140c69adbce085b58c05289a18b3cf041402bd615d8085b58c0179f02603cf04140618db3e9085b58c00506ff113cf04140016e71e8085b58c0a587fc8e3cf04140017f42870a5b58c0ab8ceb843cf04140017f42870a5b58c0b80c93043cf0414006b243a10a5b58c0c949720a3cf04140dd32969f0a5b58c0b72000dd3cf04140b27f9e060c5b58c0a5e320d73cf04140
  bbox:
  - -97.422612
  - 35.876544
  - -97.422319
  - 35.876858
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 84003141 — Logan County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text+photo: large four-story buff brick Beaux Arts/Neo-Classical Revival, stone foundation rusticated raised basement, two monumental Ionic brick columns define central porch, projecting modillion cornice surmounted by attic story, central portico pediment stone tympanum shield/wreath, flanking pavilions, tall windows. Front photo facing east viewed.

## Match decision

Chosen GERS `218af512-28c3-4fdb-b987-d328784b3d66` v2, score 60.2, dist 0.7 m,
area 790 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 0.7m', "name-sim 0.84 'Logan County District Courthouse'"].
score 60.2 dist 0.7m name-sim Logan County District Courthouse. Anchor = footprint ring vertex-mean (-97.422453, 35.876706), never the NRHP point
(-97.42233556499997, 35.87672610900006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.7×26.4 m block at frame centre (0.47, -1.13), u at -90°,
   front N, roof flat, eave 13.0 m / total 16.5 m.
2. Openings: 7 front bays, 5 side bays, floors [0, 4.2, 8.4], window (1.1, 2.4) m
   kind rect, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.72, 0.58, 0.42, 1] roof [0.45, 0.46, 0.48, 1] accent [0.82, 0.78, 0.68, 1],
   texture brick.

Gaps/inference: attic/pediment simplified; side elevations follow front rhythm. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 84003141 Logan County Courthouse
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: attic/pediment simplified
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Text+photo: large four-story buff brick Beaux Arts/Neo-Classical Revival, stone foundation rusticated raised basement, two monumental Ionic brick columns define central porch, projecting modillion cornice surmounted by attic story, central portico pediment stone tympanum shield/wreath, flanking pavilions, tall windows. Front photo facing east viewed. Model: 1. Massing: footprint-rooted 34.7×26.4 m block at frame centre (0.47, -1.13), u at -90°, front N, roof flat, eave 13.0 m / total 16.5 m. 2. Openings: 7 front bays, 5 side bays, floors [0, 4.2, 8.4], window (1.1, 2.4) m kind rect, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/sign Match: score 60.2, dist 0.7 m, area 790 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 0.7m', "name-sim 0.84 'Logan County District Courthouse'"]. score 60.2 dist 0.7m name-sim Logan County District Courthouse. Anchor = footprint ring vertex-mean (-97.422453, 35.876706), never the NRHP  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
