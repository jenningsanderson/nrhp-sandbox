---
nrhp_ref: '88001183'
name: Hominy School
state: oklahoma
county: osage
city: Hominy
address: 200 blk., S. Pettit St.
gers_id: 48018370-8689-4d07-9c0d-e08bb1b8d857
overture_version: 2
status: finished
held_reason: null
lon: -96.3907773
lat: 36.41394246
eave_height_m: 5.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001183.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001183.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001183
sculpt: sculpt.py
anchor:
  lon: -96.3907773
  lat: 36.41394246
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000edbce886011958c0668929ecfd344240818af4ec031958c0a245b6f3fd344240c86768f2031958c027da5548f9344240fff9c78c011958c0ec1dc940f9344240edbce886011958c0668929ecfd344240
  bbox:
  - -96.3908659
  - 36.4138566
  - -96.3907182
  - 36.414
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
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

# 88001183 — Hominy School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: Hominy Stone School 1904, 50x40ft 20ft high dressed sandstone, faces north, keystone arch front door carved 'Hominy School 1904', two 1/1 north windows + panelled door fanlight, five east windows, two windows+two doors south, west windows mostly closed 1907, hip roof brown composition over wood shingles, replicated bell tower north end with original bell, flat roof center railing, two original chimneys, shingle vents/bands front.

## Match decision

Chosen GERS `48018370-8689-4d07-9c0d-e08bb1b8d857` v2, score 90.0, dist 0.0 m,
area 206.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint area 206.5m2 extents 15.8x13.1m vs nomination 15.2x12.2m, margin 70.6; rejected 3131.8m2 school complex.
Anchor = footprint ring vertex-mean (-96.39077730, 36.41394246), never the NRHP point
(-96.39082547399994, 36.41396813600005). Identity: identity ok.

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.8×13.1 m block on footprint axes
   (u at 89.5°, front at -v), roof form per evidence (hip).
2. Openings/features: bay rhythm (3 front / 5 side bays,
   1 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.62, 0.55, 0.45, 1] ROOF [0.38, 0.28, 0.2, 1] ACCENT [0.2, 0.2, 0.22, 1] texture stone.
Heights eave 5.4 m / total 8.6 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

## Judge reviews

# Judge — 88001183 Hominy School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: Hominy Stone School 1904, 50x40ft 20ft high dressed sandstone, faces north, keystone arch front door carved 'Hominy School 1904', two 1/1 north windows + panelled door fanlight, five east windows, two windows+two doors south, west windows mostly closed 1907, hip roof brown composition over wood shingles, replicated bell tower north end with original bell, flat roof center railing, two original chim Model: 1. Massing: footprint-rooted 15.8×13.1 m block on footprint axes (u at 89.5°, front at -v), roof form per evidence (hip). 2. Openings/features: bay rhythm (3 front / 5 side bays, 1 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in sculpt. Match: score 90.0, dist 0.0 m, area 206.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint area 206.5m2 extents 15.8x13.1m vs nomination 15.2x12.2m, margin 70.6; rejected 3131.8m2 school complex. Anchor = footprint ring vertex-mean (-96.39077730, 36.41394246), never the  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
