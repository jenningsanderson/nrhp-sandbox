---
nrhp_ref: '94001530'
name: Eyrich--Kohl House
state: arizona
county: maricopa
city: Phoenix
address: 1015 Woodland Ave.
gers_id: 5a74c2e5-7da1-461b-86e1-618e1b463f75
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.08610242
lat: 33.4508162
eave_height_m: 3.9
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001530.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001530.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001530
sculpt: sculpt.py
anchor:
  lon: -112.08610242
  lat: 33.4508162
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006a3af18b81055cc0dee34c13b6b9404069e9656f84055cc0dee34c13b6b9404069e9656f84055cc06f0c01c0b1b940406a3af18b81055cc06f0c01c0b1b940406a3af18b81055cc0dee34c13b6b94040
  bbox:
  - -112.0862082
  - 33.450737
  - -112.0860319
  - 33.450869
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001530 — Eyrich--Kohl House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Eyrich-Kohl House, rectangular 1-story brick sheathed stucco 30x40ft, truncated hip asphalt roof, stone foundation, faces north onto Woodland Ave, deep veranda wood posts, paired windows symmetric either side central doorway (one of each pair converted to door), 4/4 double-hung segmental-arch openings, transom, boxed cornices, two brick chimneys. Photo 1 viewed.

## Match decision

Chosen GERS `5a74c2e5-7da1-461b-86e1-618e1b463f75` v1, score 29.0, dist 11.0 m,
area 238.9 m². REJECTED point-in tiny 51m2 fragment (outbuilding/veranda piece, far below documented 111m2); chosen east candidate 11.0m 238.9m2 h5.8 hip-height over west neighbour; identity_held reassignment.
Anchor = footprint ring vertex-mean (-112.08610242, 33.4508162), never the NRHP point
(-112.08632611299998, 33.45085461900004). Mapillary not used — NPS text/photos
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

Palette WALL [0.86, 0.82, 0.73, 1] / ROOF [0.42, 0.4, 0.38, 1] / dark glass accent, texture
`stucco`, from documented materials in evidence above. Heights eave
3.9 m / total 6.4 m from nomination stories/dimensions and
photo proportion. Gaps/inference: awaiting judge; identity_held reassignment, main shrunk to documented dims inside footprint; unseen elevations follow the
documented rhythm.

5. Stage 5 (fix round, addressing judge's largest discrepancy): Main resized to documented 12.2x9.1 m (40x30 ft) inside the oversize footprint with deep north veranda, truncated-hip flat cap added, stone foundation band, segmental-arch window panels. Wall colour: `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL, saved as `rounds/stage-5.gltf`. Regression check vs stage 3: openings remain regular panels, no complexity without evidence.

## Judge reviews

Awaiting independent judge.
