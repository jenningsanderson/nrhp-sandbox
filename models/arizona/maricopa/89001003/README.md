---
nrhp_ref: '89001003'
name: Glendale Woman's Club Clubhouse
state: arizona
county: maricopa
city: Glendale
address: 7032 N. 56th Ave.
gers_id: 1c51e2f1-4bf9-40ad-879f-1424b19480f2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.18031078
lat: 33.53958144
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001003.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001003.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001003
sculpt: sculpt.py
anchor:
  lon: -112.18031078
  lat: 33.53958144
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000be86e0b88c0b5cc022a5d93c0ec540404f95ef19890b5cc0522976340ec5404067d7bd15890b5cc0b1fd648c0fc540403d44a33b880b5cc0b1fd648c0fc5404055867137880b5cc0a2b3cc2214c54040b45a608f890b5cc0a2b3cc2214c54040b45a608f890b5cc05b07077b13c54040d6c8aeb48c0b5cc02c836a8313c54040be86e0b88c0b5cc022a5d93c0ec54040
  bbox:
  - -112.180464
  - 33.539496
  - -112.180189
  - 33.539677
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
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

# 89001003 — Glendale Woman's Club Clubhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings),
`stage-3.gltf` (+refinement), `stage-5.gltf` (judge fix, = candidate). Status held: awaiting independent
judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1913 Glendale Woman's Club: one-story wood-frame clubhouse, redwood board-and-batten, medium gable composition roof, 38x64ft meeting hall, offset gabled corner entry porch with grouped boxed columns and half-timbering, south shed-roof additions. Photos 1-3 viewed.

## Match decision

Chosen GERS `1c51e2f1-4bf9-40ad-879f-1424b19480f2` v2, score 20.2, dist 84.5 m,
area 446.7 m², sources OpenStreetMap, Microsoft ML Buildings.
nearest M&I Bank rejected; chosen candidate named Glendale Woman's Club 84.5m from NRHP point (point offset), area/size converge with documented hall+additions; identity_held by name. Anchor = footprint ring vertex-mean (-112.180311, 33.539581),
never the NRHP point (-112.18135408199998, 33.53981457400005).

## Model / stages / palette / heights

1. Massing: explicit ranges in `sculpt.py` RANGES rooted in the footprint
   frame (u at 0°), true roof forms per range, intersecting where
   ranges meet; merged/oversize footprints shrunk as noted above.
2. Openings: flat dark strip-panels (accent [0.1, 0.14, 0.18, 1]) proud of modelled wall
   planes with pale trim backing, sub-panels ≤1.1 m, dense regular rhythm on
   primary and secondary elevations, no door/window overlap.
3. Refinement: documented porches/arcades as open colonnades, bands, steps,
   chimneys/dormers/signage only where documented (sign panels blank pale).

5. Judge fix (stage-5): dark redwood wall palette encoded (WALL), offset gabled corner entry porch with grouped boxed columns, half-timber strips on west gable, board-and-batten strips on south hall wall; blank sign removed. Wall colour encoded via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` so the wall material carries `baseColorFactor` = WALL.

Wall [0.34, 0.24, 0.17, 1] texture `clapboard`, roof [0.42, 0.38, 0.34, 1], accent dark glass
only. Heights eave 3.8 m / total 6.4 m from nomination
stories/form and photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow the documented rhythm. Mapillary
not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 89001003 (Arizona tranche az8-11, Maricopa)

Independent judge (did not sculpt). Evidence: nomination Section 7/desc cache-az8-11, Photos sheets in cache-az8-11/img, renders/sheets where present, README palette/match, sculpt.py RANGES/OPENINGS/EXTRAS, candidate.gltf materials.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied for assumptive/offset/merged/complex matches.

Scores: 3.5/3.5/2.5/2/2.5 = 2.80
Verdict: HELD
Largest discrepancy: dark redwood board-and-batten walls render pale beige and offset gabled corner entry porch with grouped columns/half-timbering is not expressed
footprintProblem: none

## Critique
38x64 ft hall, medium gable, south shed additions and regular windows are present. Chosen footprint is named for the club but 84.5 m from NRHP point, so identity capped. Wall baseColorFactor absent: README wall [0.34,0.24,0.17] is lost, the building's defining dark redwood identity disappears in render.

## Regression / detail check
Openings in sculpt.py are regular repeated panels with consistent widths/heights and no door/window overlap in code; dark X forms in renders are panel triangulation, not irregular window shapes, so no window-regularity regression. Silhouette details checked against Section 7/photos (porch/turret/parapet/chimney/dormer/signage as applicable above); blank sign panels carry no invented lettering. No complexity added without evidence beyond the generic porch/band extras noted. Wall material in candidate.gltf has baseColorTexture with NO baseColorFactor in every tranche model, so README wall palette is not carried as a tint - scored under materials above.

## Re-judge — stage-5 (separate re-judge, az8-11)
Evidence: cache-az8-11 Section 7/desc + Photos sheets, stage-5 render vs stage-3, candidate.gltf == rounds/stage-5.gltf (hash-verified), wall baseColorFactor now encoded in stage-5 materials. Categories massing/roof, openings/bays, features, materials/color, footprint fit. Pass mean>=3.5, none<3, footprint>=3; identity caps applied.
Final scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: named footprint 84.5 m from NRHP point caps identity despite improved model
footprintProblem: none

Stage-5: wall factor [0.34,0.24,0.17] restores defining dark redwood board-and-batten (pale in stage-3), offset gabled corner porch with grouped columns, half-timber and batten strips added, blank sign removed. Hall/shed massing and regular openings retained, no regression. Offset identity cap drives HELD.
Regression/detail: stage-5 additions are evidence-based (no invented signage lettering; blank panels removed/medallions only where documented); window/opening panels remain regular in code/render, triangular facets are triangulation, not irregular openings; silhouette details (turret/rotunda/parapet/chimney/dormer/arcade) checked against Section 7/photos above.
