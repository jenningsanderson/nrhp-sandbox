---
nrhp_ref: 03000099
name: First Presbyterian Church of Coweta
state: oklahoma
county: wagoner
city: Coweta
address: 200 S Ave. B
gers_id: cae6df4a-63e9-47e3-90d9-9b414b63e460
overture_version: 2
status: finished
held_reason: null
lon: -95.65204
lat: 35.949727
eave_height_m: 5.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000099.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000099.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000099
sculpt: sculpt.py
anchor:
  lon: -95.65204
  lat: 35.949727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f4d1f3b8b9e957c0d987abb992f94140e7035d56bce957c0858950b692f94140f3244454bce957c04c97b4988ef94140cb5246b7b9e957c09f950f9c8ef94140f4d1f3b8b9e957c0d987abb992f94140
  bbox:
  - -95.65212
  - 35.949664
  - -95.65196
  - 35.94979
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

# 03000099 — First Presbyterian Church of Coweta

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text+photos: 1907-14 one-story Late Gothic Revival red brick church, steeply pitched cross-gabled asphalt roof broad eaves triangular knee braces, limestone foundation, prominent NE side tower pyramidal roof metal finial triangular vents corbeling false buttresses double windows, large Gothic tracery windows south/west, round window south, brick stringcourses. Photos viewed.

## Match decision

Chosen GERS `cae6df4a-63e9-47e3-90d9-9b414b63e460` v2, score 90.0, dist 0.0 m,
area 200 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
point-in-footprint score 90 (Overture name Mission Bell, historic name). Anchor = footprint ring vertex-mean (-95.652040, 35.949727), never the NRHP point
(-95.65200515799995, 35.94971197000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.4×13.9 m block at frame centre (-0.0, 0.0), u at 0°,
   front S, roof cross, eave 5.4 m / total 11.0 m.
2. Openings: 2 front bays, 3 side bays, floors [0], window (1.4, 3.0) m
   kind gothic, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.45, 0.26, 0.22, 1] roof [0.25, 0.24, 0.23, 1] accent [0.82, 0.78, 0.68, 1],
   texture brick.

Gaps/inference: tower entrance doors simplified; restroom/sign noncontributing excluded. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 03000099 First Presbyterian Church of Coweta
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: tower entrance doors simplified
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Text+photos: 1907-14 one-story Late Gothic Revival red brick church, steeply pitched cross-gabled asphalt roof broad eaves triangular knee braces, limestone foundation, prominent NE side tower pyramidal roof metal finial triangular vents corbeling false buttresses double windows, large Gothic tracery windows south/west, round window south, brick stringcourses. Photos viewed. Model: 1. Massing: footprint-rooted 14.4×13.9 m block at frame centre (-0.0, 0.0), u at 0°, front S, roof cross, eave 5.4 m / total 11.0 m. 2. Openings: 2 front bays, 3 side bays, floors [0], window (1.4, 3.0) m kind gothic, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sc Match: score 90.0, dist 0.0 m, area 200 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m']. point-in-footprint score 90 (Overture name Mission Bell, historic name). Anchor = footprint ring vertex-mean (-95.652040, 35.949727), never the NRHP point (-95.6520051579 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (7 win calls, 6 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
