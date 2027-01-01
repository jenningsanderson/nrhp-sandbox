---
nrhp_ref: '83002114'
name: Coleman Theatre
state: oklahoma
county: ottawa
city: Miami
address: 1st and Main Sts.
gers_id: 78ad028c-ffc2-46a7-9c8a-1413dfc27072
overture_version: 1
status: finished
held_reason: null
lon: -94.877841
lat: 36.876012
eave_height_m: 10.6
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002114.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002114.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002114
sculpt: sculpt.py
anchor:
  lon: -94.877841
  lat: 36.876012
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000797187f22ab857c0ecea44381c704240eab69fe72ab857c09fb8d22126704240bd789a2732b857c09f8ac0fd25704240bd789a2732b857c05759805b1c704240797187f22ab857c0ecea44381c704240
  bbox:
  - -94.878061
  - 36.875861
  - -94.877619
  - 36.876164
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

# 83002114 — Coleman Theatre

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos 1-2 viewed: 1929 Coleman Theatre, buff stucco Spanish Colonial Revival east/south street facades, eastern half two stories flat roof ornate parapets, western half three stories red-tile low gable roof, east facade theatre entrance south end + storefronts with pilaster columns/glazed tile bases, two curvilinear gables second floor, compound arched windows with terra-cotta ornament, 14 lintel windows, south twin bell towers red-tile hip roofs with arched openings/balconets, nine rejas with finials between towers, marquee.

## Match decision

Chosen GERS `78ad028c-ffc2-46a7-9c8a-1413dfc27072` v1, score 90.0, dist 0.0 m,
area 1295 m², sources OpenStreetMap, evidence ['point-in-footprint', 'dist 0.0m'].
score 90.0 point-in-footprint, dist 0.0m, area 1295.3m2, margin 73.3; footprint 39.8x33.4m theatre block (east 2-story/west 3-story split modelled). Anchor = footprint ring vertex-mean (-94.877841, 36.876012), never the NRHP point
(-94.87777848199994, 36.87607382700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-19.8,20.0]
   v[-17.0,16.5], u at 0.7°,
   eave 10.6 m / total 13.4 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.82, 0.76, 0.64, 1] roof [0.52, 0.26, 0.18, 1] accent [0.88, 0.84, 0.74, 1],
   texture stucco.

Gaps/inference: awaiting independent judge; bell towers/marquee simplified. Unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 83002114 Coleman Theatre
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: bell towers/marquee simplified
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos 1-2 viewed: 1929 Coleman Theatre, buff stucco Spanish Colonial Revival east/south street facades, eastern half two stories flat roof ornate parapets, western half three stories red-tile low gable roof, east facade theatre entrance south end + storefronts with pilaster columns/glazed tile bases, two curvilinear gables second floor, compound arched windows with terra-cotta ornament, 14 lintel windows Model: 1. Massing: footprint-rooted rect u[-19.8,20.0] v[-17.0,16.5], u at 0.7°, eave 10.6 m / total 13.4 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering n Match: score 90.0, dist 0.0 m, area 1295 m², sources OpenStreetMap, evidence ['point-in-footprint', 'dist 0.0m']. score 90.0 point-in-footprint, dist 0.0m, area 1295.3m2, margin 73.3; footprint 39.8x33.4m theatre block (east 2-story/west 3-story split modelled). Anchor = footprint ring vertex-mean (-94.877 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (8 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
