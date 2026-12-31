---
nrhp_ref: '05000601'
name: Air Service, Inc. Hangar at Bellanca Airfield
state: delaware
county: new_castle
city: New Castle
address: DE 273 and Center Point Blvd
gers_id: 0c01f93c-cb4c-427e-bb6b-326313b62ad2
overture_version: 2
status: finished
lon: -75.58673945714285
lat: 39.664271907142854
eave_height_m: 4.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000601.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000601.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000601
anchor:
  lon: -75.58673945714285
  lat: 39.664271907142854
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000c850042791e552c006ac0b2e0cd543405c806c4892e552c02321db430cd543409781148692e552c0a4ea0dad04d54340d9e9077591e552c01b35159804d5434033ed516e91e552c0090ca36a05d54340f7d4a01e91e552c0f7cec36405d54340b4e7323589e552c0279b17cc04d5434019236d3e89e552c0feabd8a903d54340841e7b0789e552c016eea6a503d543405b74571b88e552c0e036099403d543409702d2fe87e552c0bb3a110e07d54340674d87a988e552c008347d1b07d54340379bd88d88e552c0d7ff94850ad54340ce6cfc2e91e552c0f42cad2b0bd54340c850042791e552c006ac0b2e0cd54340
  bbox:
  - -75.5870681
  - 39.6641717
  - -75.5864255
  - 39.6644368
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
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

# 05000601 — Air Service, Inc. Hangar at Bellanca Airfield

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Sec.7: 60x180ft, concrete block/brick piers, modified closed-arch roof, 9 sliding south doors, north glass wall, west hip addition + vestibule, east shed addition. South/west photos viewed; ghost-sign lettering not modelled.

Identity confidence: high (point-in-footprint + name + plan). Chosen GERS 0c01f93c-cb4c-427e-bb6b-326313b62ad2 v2,
score 106.9, dist 0.0 m, area 1091.8 m2,
Overture height 3.587434768676758, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Air Service, Inc. Hangar",
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.68 'Air Service, Inc. Hangar'"]. NRHP point [-75.58678704499994, 39.66427371900005] (never the anchor).
Match decision: Top candidate kept (106.9, point-in-footprint, 0.0 m, 1091.8 m2, exact-ish name); outline main block + both additions, total ~54 m long.
Anchor = footprint ring vertex-mean (-75.58673945714285, 39.664271907142854), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   cornices/parapets/chimneys/porches as documented; lettering not modelled.

Heights: eave 4.6 m, total 9.8 m. Hangar doors ~4.2 m, modified closed-arch roof crown 9.8 m sloping to north glass wall (Sec.7 + Photos); additions 1 storey ~3.4 m. Overture height 3.59 m is addition-scale, not arch crown.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge — 05000601 (New Castle tranche NJ1, independent judge, did not sculpt)

Final scores: 4/3.5/3.5/3.5/4 = 3.7
Verdict: PASS
Largest discrepancy: South sliding doors are solid dark slabs without their multi-pane upper lights/boarded panels, and the centre roll-up overlaps the middle sliding door.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, no category <3, footprint >=3). Judged against cached nomination Text/Photos (cache-NC1) and candidate.gltf render in judge-scratch-NJ1/05000601.png. Note: flat renderer shows textured walls as tan and painter-sort artifacts on large roof triangles; materials judged from sculpt.py palette/texture, geometry from render + code.

Justification: Massing: modified closed-arch roof profile sloping to the north wall, west hip-roof frame addition with gable vestibule and east shed addition match Sec.7 and south/west/rear photos; 60x180 ft scale is right. Openings: nine south sliding doors, six grouped north glass sets with end singles and irregular west-addition windows; pedestrian doors and door lights missing, centre overlap noted above. Features: arched end tympana, brick piers at truss lines, cornice line and vestibule present; ghost-sign lettering omitted (acceptable). Materials: pale concrete-block/weatherboard walls and grey metal arch roof match photos, though clapboard texture on the main block is approximate. Footprint: point-in-footprint outline covers main block plus both additions at ~54 m total length.

Identity confidence: high — point-in-footprint, near-exact name and plan convergence.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
