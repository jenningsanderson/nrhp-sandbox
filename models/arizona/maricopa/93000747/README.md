---
nrhp_ref: '93000747'
name: Brophy College Chapel
state: arizona
county: maricopa
city: Phoenix
address: 4701 N. Central Ave.
gers_id: ef51cc10-728f-474d-8cf3-44f3aacbf488
overture_version: 1
status: finished
held_reason: null
lon: -112.07242226
lat: 33.50496709
eave_height_m: 9.0
total_height_m: 23.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000747.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000747.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000747
sculpt: sculpt.py
anchor:
  lon: -112.07242226
  lat: 33.50496709
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000e7285140a4045cc079ca6aba9ec04040eea309caa3045cc0e40a94b99ec04040ae3319e9a0045cc0a94e07b29ec04040967e1d93a0045cc0148f30b19ec0404066e37789a0045cc06e6de179a9c0404006a7f402a2045cc091e79f85a9c04040c4ae9234a4045cc026a77686a9c04040e7285140a4045cc079ca6aba9ec04040
  bbox:
  - -112.0725251
  - 33.5048429
  - -112.0722984
  - 33.5051735
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000747 — Brophy College Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1928 Spanish Colonial Revival stucco brick chapel, 2.5 story, gable clay-tile roof, faces west into arcaded courtyard, 5-story stepped bell tower with dome + cross, round-arch openings tower/sanctuary/arcade, corbelled parapets/band courses, cast-stone finials, oval parapet ventilators, cast-stone entry architrave. Photo 1 viewed.

## Match decision

Chosen GERS `ef51cc10-728f-474d-8cf3-44f3aacbf488` v1, score 44.1, dist 15.0 m,
area 758.3 m². chosen Brophy Chapel candidate score44.1 dist15 name-sim0.76 over nearer unnamed arcade strip and Brophy Hall; identity by name convergence.
Anchor = footprint ring vertex-mean (-112.07242226, 33.50496709), never the NRHP point
(-112.07268483899998, 33.50508819000004). Mapillary not used — NPS text/photos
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

Palette WALL [0.88, 0.84, 0.75, 1] / ROOF [0.62, 0.36, 0.26, 1] / dark glass accent, texture
`stucco`, from documented materials in evidence above. Heights eave
9.0 m / total 23.0 m from nomination stories/dimensions and
photo proportion. Gaps/inference: awaiting judge; tower/arcade allocation within chapel footprint inferred; unseen elevations follow the
documented rhythm.

5. Stage 5 (fix round, addressing judge's largest discrepancy): Bell tower slimmed from 5.5x7 m to 4x4 m with stepped upper tier and smaller dome, cast-stone finials at chapel corners, oval parapet ventilators (small discs) along both parapet bands. Wall colour: `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL, saved as `rounds/stage-5.gltf`. Regression check vs stage 3: openings remain regular panels, no complexity without evidence.

## Judge reviews

Awaiting independent judge.
