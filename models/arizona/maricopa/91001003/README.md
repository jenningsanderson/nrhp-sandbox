---
nrhp_ref: '91001003'
name: Morristown Store
state: arizona
county: maricopa
city: Morristown
address: US 89 NW of Castle Hot Springs Rd.
gers_id: db67f930-a366-4acd-8571-82e76d743e07
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.62210435
lat: 33.85507337
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001003.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001003.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001003
sculpt: sculpt.py
anchor:
  lon: -112.62210435
  lat: 33.85507337
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000008a198634cf275cc0ad156d8e73ed4040e333d93fcf275cc06a90381a76ed40404704e3e0d2275cc0706715ec75ed4040175234c5d2275cc0b56e83da6fed40400cf26904d1275cc0d3e352f06fed40404ecaee13d1275cc00cf0935973ed4040ad7603bbd0275cc0f5adc55d73ed404066998fb5d0275cc031ccae2072ed4040e9c2fea1cf275cc07ec51a2e72ed4040c55f49a8cf275cc09bd88d8873ed40408a198634cf275cc0ad156d8e73ed4040
  bbox:
  - -112.622246
  - 33.854976
  - -112.6220218
  - 33.8551667
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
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

# 91001003 — Morristown Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings),
`stage-3.gltf` (+refinement), `stage-5.gltf` (judge fix, = candidate). Status held: awaiting independent
judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Morristown Store/Hot Springs Junction Hotel: two-story rectangular wood-frame, front-gabled wood-shingle roof with wide eaves and cross-brace brackets, 6/6 sash with wood lintels, second-story exterior doors north/east/west (wrap porch removed), first-story south porch enclosed, blank sign panel on south porch fascia. Photos 1-3 viewed.

## Match decision

Chosen GERS `db67f930-a366-4acd-8571-82e76d743e07` v3, score 22.0, dist 32.7 m,
area 322.2 m², sources OpenStreetMap, Microsoft ML Buildings.
chosen footprint named Morristown Volunteer Library 32.7m from point, L-plan with main 20.6x9.3m two-story range converging with photos; post office/fire station rejected; identity_held by size/form, successor use name. Anchor = footprint ring vertex-mean (-112.622104, 33.855073),
never the NRHP point (-112.62259030699994, 33.855230136000046).

## Model / stages / palette / heights

1. Massing: explicit ranges in `sculpt.py` RANGES rooted in the footprint
   frame (u at 0°), true roof forms per range, intersecting where
   ranges meet; merged/oversize footprints shrunk as noted above.
2. Openings: flat dark strip-panels (accent [0.1, 0.14, 0.18, 1]) proud of modelled wall
   planes with pale trim backing, sub-panels ≤1.1 m, dense regular rhythm on
   primary and secondary elevations, no door/window overlap.
3. Refinement: documented porches/arcades as open colonnades, bands, steps,
   chimneys/dormers/signage only where documented (sign panels blank pale).

5. Judge fix (stage-5): second-story south balcony porch with deck, rail and balusters over the enclosed porch, exterior stair flight descending at its east end, eave brackets; invented north rail removed. Wall colour encoded via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` so the wall material carries `baseColorFactor` = WALL.

Wall [0.72, 0.64, 0.52, 1] texture `clapboard`, roof [0.42, 0.36, 0.3, 1], accent dark glass
only. Heights eave 6.2 m / total 8.8 m from nomination
stories/form and photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow the documented rhythm. Mapillary
not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 91001003 (Arizona tranche az8-11, Maricopa)

Independent judge (did not sculpt). Evidence: nomination Section 7/desc cache-az8-11, Photos sheets in cache-az8-11/img, renders/sheets where present, README palette/match, sculpt.py RANGES/OPENINGS/EXTRAS, candidate.gltf materials.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied for assumptive/offset/merged/complex matches.

Scores: 3.5/3.5/3/2.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: successor-use footprint 32.7 m from point caps identity; exterior east staircase and second-story porch/balcony in photos are weak/misplaced
footprintProblem: none

## Critique
Two-story wood store/hotel, front gable shingle roof, regular sash and second-story doors, south porch/sign. Photos show prominent exterior stair and balcony porch not clearly modelled; rail_n may invent a removed wrap porch. Wall baseColorFactor absent, weathered wood palette paled.

## Regression / detail check
Openings in sculpt.py are regular repeated panels with consistent widths/heights and no door/window overlap in code; dark X forms in renders are panel triangulation, not irregular window shapes, so no window-regularity regression. Silhouette details checked against Section 7/photos (porch/turret/parapet/chimney/dormer/signage as applicable above); blank sign panels carry no invented lettering. No complexity added without evidence beyond the generic porch/band extras noted. Wall material in candidate.gltf has baseColorTexture with NO baseColorFactor in every tranche model, so README wall palette is not carried as a tint - scored under materials above.

## Re-judge — stage-5 (separate re-judge, az8-11)
Evidence: cache-az8-11 Section 7/desc + Photos sheets, stage-5 render vs stage-3, candidate.gltf == rounds/stage-5.gltf (hash-verified), wall baseColorFactor now encoded in stage-5 materials. Categories massing/roof, openings/bays, features, materials/color, footprint fit. Pass mean>=3.5, none<3, footprint>=3; identity caps applied.
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: successor-use footprint 32.7 m from NRHP point caps identity
footprintProblem: none

Stage-5: second-story south balcony porch with deck/rail/balusters, exterior stair at east end and eave brackets added, invented north rail removed; wall factor [0.72,0.64,0.52] weathered wood encoded. Front-gable massing and regular sash/doors retained, no regression. Identity cap drives HELD.
Regression/detail: stage-5 additions are evidence-based (no invented signage lettering; blank panels removed/medallions only where documented); window/opening panels remain regular in code/render, triangular facets are triangulation, not irregular openings; silhouette details (turret/rotunda/parapet/chimney/dormer/arcade) checked against Section 7/photos above.
