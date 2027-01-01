---
nrhp_ref: '83002103'
name: Mideke Supply Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 100 E. Main St.
gers_id: 63fd865e-05f5-49ca-a2ca-fd4f6329c6ea
overture_version: 2
status: finished
held_reason: null
lon: -97.51015391
lat: 35.46720569
eave_height_m: 20
total_height_m: 21
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002103.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002103.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002103
sculpt: sculpt.py
anchor:
  lon: -97.51015391
  lat: 35.46720569
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000065f1aceea26058c06a4a5755d4bb4140d2b9ec21ab6058c0fe65529ed4bb4140ae84494cab6058c0b76e9406c8bb4140e61f7d93a66058c0a603a3dcc7bb4140bda0cf91a66058c005c4245cc8bb4140183d5c17a36058c082131b3dc8bb414065f1aceea26058c06a4a5755d4bb4140
  bbox:
  - -97.5104552
  - 35.4670368
  - -97.5099446
  - 35.4674261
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

# 83002103 — Mideke Supply Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Five-story red-brick Mideke Supply, among largest in district; ground loading dock/entry/windows, upper casements aligned vertically/horizontally, limestone torches between floors 3-4, ornate north doorway limestone border/pediment, MIDEKE vertical sign and awnings in photo.

## Match decision

Chosen GERS `63fd865e-05f5-49ca-a2ca-fd4f6329c6ea` v2, score 90.0, dist 0.0 m,
area 1896.2 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Top candidate with margin; form/address converge.
Anchor = footprint ring vertex-mean (-97.51015391, 35.46720569), never the NRHP point
(-97.51015962899999, 35.467285770000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted 46.3×43.0 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 9 front bays, 8 side bays, 5 floor(s), rect openings, centred entry.
3. Refinement: documented features (cornice,sign,awnings); sign lettering not modelled.

Heights eave 20 m / total 21 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 83002103 Mideke Supply Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Five-story red-brick Mideke Supply, among largest in district; ground loading dock/entry/windows, upper casements aligned vertically/horizontally, limestone torches between floors 3-4, ornate north doorway limestone border/pediment, MIDEKE vertical sign and awnings in photo. Model: 1. Massing: footprint-rooted 46.3×43.0 m block (u at -180°, front at +v), roof form per nomination/photo. 2. Openings/features: 9 front bays, 8 side bays, 5 floor(s), rect openings, centred entry. 3. Refinement: documented features (cornice,sign,awnings); sign lettering not modelled. Match: score 90.0, dist 0.0 m, area 1896.2 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Top candidate with margin; form/address converge. Anchor = footprint ring vertex-mean (-97.51015391, 35.46720569), never the NRHP point (-97.51015962899999, 35.467285770000046). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
