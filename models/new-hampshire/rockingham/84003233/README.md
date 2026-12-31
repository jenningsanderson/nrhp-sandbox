---
nrhp_ref: 84003233
name: Sanborn Seminary
state: new-hampshire
county: rockingham
city: Kingston
address: 178 Main St.
gers_id: 3cd8e14a-08cc-45a7-9ce1-ac5c43b4d5be
overture_version: 1
status: finished
lon: -71.053872458
lat: 42.938810725
eave_height_m: 10.5
total_height_m: 18
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003233.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003233.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003233
sculpt: sculpt.py
anchor:
  lon: -71.053872458
  lat: 42.938810725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000079af5a9970c351c09b8015962e78454059b8510974c351c0fa1285f12e7845402446cf2d74c351c0fb4c07fc2b7845404d350e5075c351c0e93d3a1a2c784540ac6b596375c351c0c1c4c48b2a784540eed34c5274c351c0fc523f6f2a784540d6bf907a74c351c06971c630277845404399fc0571c351c0751f80d426784540852c66df70c351c0c7116bf1297845406744696f70c351c0a397ace529784540080e1e5c70c351c037514b732b784540371cf1bf70c351c0314c5c7d2b78454079af5a9970c351c09b8015962e784540
  bbox:
  - -71.0540398
  - 42.938685
  - -71.0537329
  - 42.9389326
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 84003233 — Sanborn Seminary

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.
Identity: confident exact-name.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1883 High Victorian Gothic, 2.5-story pressed brick/limestone, steep hip roof banded colored slate, central west entry tower above roofline with gabled portico on clustered colonnettes, 2 pointed-arch windows tower 2nd level, facade 2 bays each side of tower (2 pointed windows 1st,3 2nd per bay), limestone water table/sillcourse, corbelled/bracketed cornice, 4 gable dormers front, 3 side/rear. Photo west elevation viewed.

## Match decision

Chosen 3cd8e14a name-sim 1.00 'Sanborn Seminary', 484.7m2, dist43.9m (NRHP point offset NE on campus); rejected c791b62f 2846m2 modern school block west and 0d49cf80 Swasey Gymnasium north by name/size. Confident by exact name.
Anchor = footprint ring vertex-mean (-71.053872458, 42.938810725), never the NRHP point (-71.05386575299997, 42.93932602800004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 86deg, 26x24m frame), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/dormers as documented; lettering not modelled.

Heights eave 10.5 m / total 18 m from nomination form and
photo proportion. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 84003233 Sanborn Seminary
Judge agent: b9dd215c-4307-4040-a905-e8d665c42193
Scores: M/O/F/Mat/FP = 4/3/3/4/5 = 3.80
Final scores: 4/3/3/4/5 = 3.80
Verdict: PASS
Largest discrepancy: Facade windows are six evenly spaced singles instead of two grouped bays each side of the tower (2 pointed windows 1st story, 3 on 2nd); portico needs its gable, not a flat slab.
footprintProblem: none

Exact-name footprint matched well, including central west tower protrusion and rear projection; steep hip roof, dormers and tower above ridge present.
Tower has the two tall pointed-arch windows, door, steps and finial; limestone water-table/sillcourse/cornice bands over brick read correctly.
Roof pitch is shallower than the photo and side/rear dormers (3 per face) are missing; banded colored slate is a flat blue-grey.
Portico is a flat box on two thin columns versus gabled portico on clustered colonnettes.
Identity confident by exact name despite the offset NRHP point.
