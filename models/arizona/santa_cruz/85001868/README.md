---
nrhp_ref: '85001868'
name: Nogales Steam Laundry Building
state: arizona
county: santa_cruz
city: Nogales
address: 223--219 East
gers_id: 35de5eae-0851-479d-8b3e-84922e4d494e
overture_version: 1
status: finished
held_reason: null
lon: -110.93877718
lat: 31.33416322
eave_height_m: 4.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001868.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001868.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001868
sculpt: sculpt.py
anchor:
  lon: -110.93877718
  lat: 31.33416322
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000a70ea8ed15bc5bc086d1072692553f40242df07016bc5bc02d4abf3390553f40d1bb671316bc5bc0488ac8b08a553f40b44f6caa13bc5bc0e68013c083553f40a3a2fb8312bc5bc078faf7cf89553f40a70ea8ed15bc5bc086d1072692553f40
  bbox:
  - -110.9388697
  - 31.3340416
  - -110.9386301
  - 31.3342613
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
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

# 85001868 — Nogales Steam Laundry Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
1909-17 steam laundry, concrete brick/stucco, gable rocked roof, exposed rafters, stepped gable parapets, infilled original openings, central double door, pilasters/corbelling at structural bays, 85x35ft; photo stepped parapet gable end + long side doors/windows. Stories blank, modelled 1 tall story. Nomination Text + Photos PDFs fetched to cache-az2-1, Section 7/form read, photos viewed (rendered pages). Mapillary not used — NPS evidence sufficient / identity from match.

## Match decision
Chosen GERS `35de5eae-0851-479d-8b3e-84922e4d494e` v1, score 35.6, dist 4.4 m, area 258.5 m², margin 8.8, sources ['OpenStreetMap'], evidence ['dist 4.4m']. Anchor = footprint ring vertex-mean (-110.93877718, 31.33416322), never NRHP point [-110.93872928199994, 31.334010103000026]. Held/identity: awaiting judge; score35.6 dist4.4m margin8.8.

## Model / stages / palette / heights
1. Massing: modelled block 25×10.5 m on footprint axes (u -35.4°, front +v, centre offset 0,0), roof per evidence.
2. Openings/features: explicit bay rhythm on modelled walls F/Bk/Lf/Rt (not footprint bbox).
3. Refinement: parapet/cornice/porch/tower/chimney/signage panel as documented; lettering not modelled.
Heights eave 4.6 m / total 6.4 m from form/photo proportion (inference where form silent). Palette wall [0.7, 0.6, 0.5, 1] roof [0.48, 0.46, 0.44, 1] accent [0.3, 0.26, 0.22, 1], texture brick. Unseen elevations follow documented rhythm — flagged inference.

## Judge reviews

# Judge — 85001868 (independent, az2-1 Santa Cruz)

Scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: infilled original openings and rocked-roof texture are not distinguished; all modelled openings read as live windows
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Evidence: nomination Text Section 7/form and Photos from cache-az2-1 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt.py opening/feature specification for elevations not facing the render camera.

Critique: Tall one-storey gabled block (25x10.5 m vs documented 85x35 ft), stepped gable parapet, pilasters at structural bays, central double door and six front windows match text and photo. Materials are generic brick/stucco tones and exposed rafters are minimal.

Regression/detail check: Stepped parapet silhouette is correct in kind; no invented chimney/signage; pilaster rhythm aligns with bays.
