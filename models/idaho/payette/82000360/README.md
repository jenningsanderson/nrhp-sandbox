---
nrhp_ref: '82000360'
name: Palumbo, J. C., Fruit Company Packing Warehouse Building
state: idaho
county: payette
city: Payette
address: 2nd Ave. and 6th St.
gers_id: 6382ad17-4ee5-422a-85f1-011822289df3
overture_version: 1
status: finished
held_reason: null
lon: -116.93758066000001
lat: 44.07282528
eave_height_m: 14.6
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000360.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000360.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000360
sculpt: sculpt.py
anchor:
  lon: -116.93758066000001
  lat: 44.07282528
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000003678ba4efe3b5dc0d49b51f3550946409e55b0d7053c5dc0d49b51f3550946409e55b0d7053c5dc05b50ce064f0946403678ba4efe3b5dc05b50ce064f0946403678ba4efe3b5dc0bef561bd510946403678ba4efe3b5dc0d49b51f355094640
  bbox:
  - -116.9378566
  - 44.0727242
  - -116.9373967
  - 44.0729355
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000360 — Palumbo, J. C., Fruit Company Packing Warehouse Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Four-story industrial packing/warehouse structure presenting nearly unfenestrated profile across from railroad tracks; red brick walls with deep concrete lintels over openings almost entirely confined to first floor and shallow basement; packing/shipping first floor, storage upper three; south elevation row of multi-light shop windows punctuated by loading doors and pedestrian entry; rear one-story brick addition obscuring northeast corner, brick-walled continuously; basement rows of horizontally oriented rectangular barred windows at base of south walls; tallest to west, plain parapeted sidewalls, gently sloping shed roof; painted 'J. C. Palumbo' banner (lettering not modelled). Photos viewed from southwest and east-southeast: monolithic brick mass, sparse ground openings, parapet, small rooftop penthouse/chimney east.

## Match decision

Chosen 6382ad17 v1, score 112.2, point-in-footprint, named 'J. C. Palumbo Fruit Company Packing and Warehouse Building', 859.1 m2, 36.8x23.4 m. Rejected c1c083b1 (804 m2, 2 m north adjacent warehouse), e8e4d927 (788 m2 east) and 03dcda13 (1299.8 m2 merged north).
Anchor = footprint ring vertex-mean (-116.93758066000001, 44.07282528), never the NRHP point
(-116.93755522299995, 44.07291745800006). Match confidence: high (exact name).

## Model / stages / palette / heights

1. Massing: 36.8x23.4 m four-story brick block, parapeted sidewalls, gently sloping shed roof west-high, one-story rear (north-east) addition demoted, rooftop penthouse.
2. Openings: south shop windows/loading doors/pedestrian entry, barred basement windows, sparse upper openings only where photographed (no invented grid on blank storage walls).
3. Refinement: concrete lintel bands over ground openings, parapet coping, banner panel (blank, no lettering), chimney.

Heights eave 14.6 m / total 15.6 m: Four industrial stories parapet eave 14.6m/total 15.6m from photos over 23.4m depth.
Wall [0.56, 0.32, 0.24, 1], roof [0.34, 0.31, 0.28, 1], accent [0.78, 0.72, 0.62, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in the tranche-2 cache. Scores are massing/openings/features/materials/footprint-fit, each /5. Window triangulation/X outlines in wireframe checks were not counted as modelled mullions; pale window slabs without sash division were scored as openings simplification. Merged/fragmented/unsure-match footprints were capped honestly.

Scores: 4/3.5/3.5/4/4.5 = 3.90
Verdict: PASS
Largest discrepancy: Blank banner panels appear on more than the photographed elevation and ground openings are simplified, but the monolithic four-story brick mass, sparse fenestration (no invented grid), parapet and penthouse match.
footprintProblem: none
