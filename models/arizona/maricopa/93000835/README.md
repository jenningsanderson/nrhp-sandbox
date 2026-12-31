---
nrhp_ref: '93000835'
name: Grace Lutheran Church
state: arizona
county: maricopa
city: Phoenix
address: 1124 N. 3rd St.
gers_id: 3151a43b-80e4-475d-b9b7-1de90a76e72b
overture_version: 1
status: finished
held_reason: null
lon: -112.06990133
lat: 33.46107351
eave_height_m: 8.8
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000835.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000835.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000835
sculpt: sculpt.py
anchor:
  lon: -112.06990133
  lat: 33.46107351
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000bb7cebc37a045cc041e955ae01bb4040b04797ed79045cc0176aa8ac01bb40407aa702ee79045cc09ad832cf00bb40408e0af72576045cc0899b53c900bb40409a2bde2376045cc0c87e710404bb404070ac302276045cc0d9afe02307bb4040f3a1557776045cc0d9afe02307bb404070928bd676045cc06d6fb72407bb4040a5773b0c77045cc0022f8e2507bb4040bc5175d979045cc0eaecbf2907bb404086b1e0d979045cc086cb2a6c06bb4040a92803ac7a045cc0af4ad86d06bb40402b18f08d7c045cc06e895c7006bb40408b37328f7c045cc0694826f103bb4040ea5674907c045cc0ff27dab001bb4040bb7cebc37a045cc041e955ae01bb4040
  bbox:
  - -112.0701028
  - 33.4609615
  - -112.0697103
  - 33.4611561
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

# 93000835 — Grace Lutheran Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1928 Gothic Revival scored-plaster stone, 80x100ft 2-story, gable asphalt roof with cross-gable transept, faces east, twin crenulated towers framing gable parapet, raised pointed-arch entry with paired wood doors, rose window, pointed-arch stained-glass windows symmetrically, buttressed pilasters, lancets rear; noncontributing classrooms west/south in footprint. Photos 1+3 viewed.

## Match decision

Chosen GERS `3151a43b-80e4-475d-b9b7-1de90a76e72b` v1, score 115.0, dist 0.0 m,
area 698.0 m². point-in + name-sim1.0; church east part, west low range = noncontributing classroom in footprint.
Anchor = footprint ring vertex-mean (-112.06990133, 33.46107351), never the NRHP point
(-112.06977407899996, 33.46100983000008). Mapillary not used — NPS text/photos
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

Palette WALL [0.84, 0.81, 0.72, 1] / ROOF [0.38, 0.36, 0.34, 1] / dark glass accent, texture
`stucco`, from documented materials in evidence above. Heights eave
8.8 m / total 13.2 m from nomination stories/dimensions and
photo proportion. Gaps/inference: awaiting judge; identity confident; unseen elevations follow the
documented rhythm.

5. Stage 5 (fix round, addressing judge's largest discrepancy): Noncontributing west classroom range removed; nave extended west so church spans 30.2 m overall (documented 100 ft; 80 ft depth capped by 21.5 m footprint), transept/buttresses repositioned, scored-plaster stone texture with wall colour factor. Wall colour: `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL, saved as `rounds/stage-5.gltf`. Regression check vs stage 3: openings remain regular panels, no complexity without evidence.

## Judge reviews

Awaiting independent judge.
