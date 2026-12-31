---
nrhp_ref: '94000571'
name: Scottsdale Grammar School
state: arizona
county: maricopa
city: Scottsdale
address: 7333 E. Scottsdale Mall
gers_id: fcf330f0-4e7f-4984-8235-aac621c71a3b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.92358276
lat: 33.49289174
eave_height_m: 4.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000571.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000571.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000571
sculpt: sculpt.py
anchor:
  lon: -111.92358276
  lat: 33.49289174
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f8286dbb1afb5bc04199ebd918bf4040749a05da1dfb5bc04199ebd918bf4040749a05da1dfb5bc00d501a6a14bf4040f8286dbb1afb5bc00d501a6a14bf4040f8286dbb1afb5bc04199ebd918bf4040
  bbox:
  - -111.923697
  - 33.4928105
  - -111.9235066
  - 33.4929459
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000571 — Scottsdale Grammar School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1909 red brick grammar school, 52ft frontage x40ft deep, 1-story over basement, medium hip cedar-shake roof, two front gabled projections, central triangular front dormer, symmetric north facade central entry with transom+sidelights, 20 windows (8 side tall, 12 front/rear), double windows in projections, semi-circular gable vents, basement windows. Photo 1 viewed.

## Match decision

Chosen GERS `fcf330f0-4e7f-4984-8235-aac621c71a3b` v2, score 18.0, dist 35.8 m,
area 264.6 m². REJECTED point-in 4190m2 parking garage; chosen 'Little Red Schoolhouse' candidate 35.8m, 17.7x15.0m vs documented 15.8x12.2m, name convergence; identity_held reassignment.
Anchor = footprint ring vertex-mean (-111.92358276, 33.49289174), never the NRHP point
(-111.92344149799999, 33.492491151000024). Mapillary not used — NPS text/photos
sufficient for form; identity uncertainty, where flagged, is recorded above.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on Phoenix-grid axes (u=east, v=north),
   roof forms per nomination; merged/oversize footprints shrunk to documented
   dimensions toward the NRHP point, bbox inside footprint.
2. Openings: flat dark strip-panels (sub-panels ≤1.1 m) proud of modelled wall
   planes with pale trim backing, dense regular rhythm on primary and secondary
   elevations; infilled openings as pale panels; no door/window overlap.
3. Refinement: bands/cornices, documented porches/porticos as open colonnades,
   towers/dormers/chimneys/signage only where documented (blank pale sign
   panels, no lettering).

Palette WALL [0.56, 0.32, 0.24, 1] / ROOF [0.48, 0.4, 0.32, 1] / dark glass accent, texture
`brick`, from documented materials in evidence above. Heights eave
4.6 m / total 7.8 m from nomination stories/dimensions and
photo proportion. Gaps/inference: awaiting judge; identity_held name-based reassignment over point-in garage; unseen elevations follow the
documented rhythm.

5. Stage 5 (fix round, addressing judge's largest discrepancy): Red brick via wall factor, roof warmed to cedar-shake tone, entry sidelights and transom added, undocumented blank sign panel removed. Wall colour: `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL, saved as `rounds/stage-5.gltf`. Regression check vs stage 3: openings remain regular panels, no complexity without evidence.

## Judge reviews

Awaiting independent judge.
