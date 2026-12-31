---
nrhp_ref: 1835370
name: Rowe, Benjamin, House
state: new-hampshire
county: belknap
city: Gilford
address: 88 Belknap Mountain Rd.
gers_id: e5de2083-c85d-4128-b71f-a25cb971824f
overture_version: 4
status: finished
held_reason: null
lon: -71.402444233
lat: 43.543626383
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000552.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000552.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000552
sculpt: sculpt.py
anchor:
  lon: -71.402444233
  lat: 43.543626383
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000097dea3a3c1d951c05fb532e197c5454096653ed6c2d951c0b2e19f0898c54540b44d3b46c3d951c0e449d23593c545406eaa494bc0d951c06e19709692c545404aeb6f09c0d951c07817de9b95c545407fcae7cbc1d951c096e8d1f995c5454097dea3a3c1d951c05fb532e197c54540
  bbox:
  - -71.4025436
  - 43.543536
  - -71.402346
  - 43.5437022
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 60b01c62-c3a4-4a2a-ac1c-e7b61e9916c2
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000552 — Rowe, Benjamin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed: c.1835 brick cape facing south, granite foundation, common-bond brick, wood-shingle gable roof close eaves, 4 interior brick chimneys, 5-bay south facade center Greek Revival door with sidelights, 9/6 sash, granite lintels; east gable 2 first-story + door + 2 gable windows, west gable 4 first-story + 3 gable windows with 1-story open hip-roof porch full width on granite base, double posts scroll brackets; 1.5-story clapboard rear ell NW with gable roof, brick stove chimney, west dormer. Photo 1 SW view confirms.

## Match decision

Confident: e5de2083 score35.3 dist4.7m area188.9m2, margin over school campuses north (rejected 5619/13542m2 school footprints). L outline = cape + NW ell + west porch.
Chosen GERS `e5de2083-c85d-4128-b71f-a25cb971824f` v4, score 35.3, dist 4.7 m,
area 188.9 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.402444233, 43.543626383), never the NRHP point
(-71.40229733399997, 43.54365194600007).

## Model / stages / heights

1. Massing rooted in footprint outline on u-axis at -8°.
2. Openings/features per evidence above; unseen elevations follow documented rhythm.
3. Refinement: bands/cornices, chimneys/cupola/porch/steps as documented; lettering not modelled.

Heights eave 3.6 m / total 7.4 m from nomination form and
photo proportion. Gaps/inference flagged in match decision. Mapillary not used.

## Judge reviews

# Judge review — 07000552 Rowe, Benjamin, House
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Restore east gable door (model has three windows) and move four interior chimneys onto roof ridges/slopes as photographed.
footprintProblem: none
Brick cape, NW clapboard ell and west hip porch reproduce the L footprint and Photo 1 SW massing well.
South five-bay facade with center door is regular; east elevation misses documented door and gable-window count is compressed.
Double porch posts, dormer, granite band and five chimneys capture silhouette, though chimney placement pierces slopes awkwardly.
Brick/wood-shingle palette is right; confident match with rejected school footprints supports footprint 4.
