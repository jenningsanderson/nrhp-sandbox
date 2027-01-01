---
nrhp_ref: '100006007'
name: West Concord High School
state: minnesota
county: dodge
city: West Concord
address: 600 1st St. West
gers_id: cefa9ce6-c0bf-4238-9c22-f7654a7b5bde
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -92.90108489
lat: 44.14859626
eave_height_m: 11.0
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006007.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006007.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006007
sculpt: sculpt.py
anchor:
  lon: -92.90108489
  lat: 44.14859626
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000074194861a83957c0bcb612150513464092770e65a83957c0becbfbee0c134640e4800294ab3957c06bcda0eb0c13464019219793ab3957c0410c74ed0b13464077908df6ae3957c0ee0d19ea0b134640249232f3ae3957c0505c44ca051346401938a0a5ab3957c0a45a9fcd05134640ba185ea4ab3957c07b29e1ae031346401244824ead3957c051aa33ad031346400107a348ad3957c0fd88ba6af91246402df41ceca83957c07a06c36ff91246403e31fcf1a83957c03435649703134640c020e9d3aa3957c00ab6b6950313464055e0bfd4aa3957c069b8b7110513464074194861a83957c0bcb6121505134640
  bbox:
  - -92.9013039
  - 44.1482366
  - -92.9009021
  - 44.1488322
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006007 — West Concord High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NPS nomination Text/Photos PDFs are 1,965-byte placeholders (not digitized). Substitute evidence (West Concord Historical Society / Minnesota Prairie Roots exterior photo viewed): 1902 brick school with 1914 south addition, three stories, stone basement, large classroom windows (later infilled smaller), hipped roof with open cupola/bell tower and chimney; attached 1936 PWA/WPA gym+classrooms. Chosen footprint is the merged school+gym complex, modelled as north school block + south gym block + connector.

## Match decision

Chosen GERS `cefa9ce6-c0bf-4238-9c22-f7654a7b5bde` v2, score 90.0, dist 0.0 m,
area 1513.4 m², margin 72.7 over next candidate, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-92.90108489, 44.14859626), never the NRHP point (-92.90103499999998, 44.14839400000005).
Identity confidence / flags: awaiting judge; NPS not digitized, substitute evidence; merged complex footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/signage band as documented; lettering not modelled.

Heights eave 11.0 m / total 14.0 m from nomination form and photo
proportion. Palette wall [0.55, 0.28, 0.2, 1], roof [0.3, 0.3, 0.32, 1], accent/trim [0.82, 0.74, 0.6, 1],
texture brick. Gaps/inference flagged in held_reason and Evidence;
unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 100006007

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: merged school+gym footprint modelled as squat school block with flattened cupola and undocumented flat gym block; NPS nomination not digitized, substitute photo only
footprintProblem: one-of-several

Evidence label: NPS Text/Photos are placeholders/not digitized; judged against substitute exterior photo in cache-mn19 (brick three-story school, stone basement, infilled large classroom windows, hip roof, open cupola/bell tower, chimney, attached brick gym/classroom block at right). Model has brick, stone basement band, regular classroom windows, hip roof, cupola columns/pyramid, chimney and south gym+connector, but school proportions are squat, cupola reads flattened/small in render, window infill pattern and Museum sign not captured, gym height/roof/windows undocumented. Match point-in-footprint score 90 but footprint is whole complex (1513 m2), not school alone. Regression/detail: regular windows maintained; cupola silhouette present but under-scaled, no invented lettering.

Judge: independent mn19j, cache-mn19 evidence + candidate.gltf render (pipeline/render_gltf_png.py). Pass bar mean>=3.5, none<3, footprint>=3. No sculpt.py edits.
