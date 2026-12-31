---
nrhp_ref: '93000740'
name: Dunbar School
state: arizona
county: maricopa
city: Phoenix
address: 707 W. Grant
gers_id: b9c2af68-1be4-4285-818f-55480f801f5b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.08543874
lat: 33.44207734
eave_height_m: 5.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000740.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000740.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000740
sculpt: sculpt.py
anchor:
  lon: -112.08543874
  lat: 33.44207734
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000061b8848d7c055cc0670e492d94b840404f5ebfbb70055cc0de86623c94b84040433dd8bd70055cc00bcb44b698b8404055979d8f7c055cc0ff9254a698b8404061b8848d7c055cc0670e492d94b84040
  bbox:
  - -112.0857276
  - 33.442022
  - -112.0850057
  - 33.4421604
publishable: false
footprint_problem: merged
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

# 93000740 — Dunbar School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings),
`stage-3.gltf` (+refinement), `stage-5.gltf` (judge fix, = candidate). Status held: awaiting independent
judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Dunbar School: symmetrical one-story brick Second Renaissance Revival, hip roof clay tile/asphalt, central hipped-roof bay projecting slightly, arcaded entrance, two-tone brick diamond patterns, cast-stone frieze/cornice/keystones/quoins. Photos 1-3 viewed. Footprint 67m long merged with later wings; historic core modelled at east end toward point plus lower west wing range.

## Match decision

Chosen GERS `b9c2af68-1be4-4285-818f-55480f801f5b` v2, score 90.0, dist 0.0 m,
area 1011.5 m², sources OpenStreetMap, Microsoft ML Buildings.
score 90.0 point-in footprint but 1011m2/67m merged length; identity_held merged, core shrunk within footprint. Anchor = footprint ring vertex-mean (-112.085439, 33.442077),
never the NRHP point (-112.08514132099998, 33.442116412000075).

## Model / stages / palette / heights

1. Massing: explicit ranges in `sculpt.py` RANGES rooted in the footprint
   frame (u at 0°), true roof forms per range, intersecting where
   ranges meet; merged/oversize footprints shrunk as noted above.
2. Openings: flat dark strip-panels (accent [0.1, 0.14, 0.18, 1]) proud of modelled wall
   planes with pale trim backing, sub-panels ≤1.1 m, dense regular rhythm on
   primary and secondary elevations, no door/window overlap.
3. Refinement: documented porches/arcades as open colonnades, bands, steps,
   chimneys/dormers/signage only where documented (sign panels blank pale).

5. Judge fix (stage-5): brick walls encoded (WALL), dominant west wing shortened and lowered so the historic east core reads first, arcaded east entrance, diamond medallions, quoins and keystone strips on the core. Wall colour encoded via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` so the wall material carries `baseColorFactor` = WALL.

Wall [0.6, 0.36, 0.27, 1] texture `brick`, roof [0.62, 0.34, 0.24, 1], accent dark glass
only. Heights eave 5.2 m / total 7.0 m from nomination
stories/form and photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow the documented rhythm. Mapillary
not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 93000740 (Arizona tranche az8-11, Maricopa)

Independent judge (did not sculpt). Evidence: nomination Section 7/desc cache-az8-11, Photos sheets in cache-az8-11/img, renders/sheets where present, README palette/match, sculpt.py RANGES/OPENINGS/EXTRAS, candidate.gltf materials.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied for assumptive/offset/merged/complex matches.

Scores: 3/3.5/2.5/2/2.5 = 2.70
Verdict: HELD
Largest discrepancy: historic brick core is attached to a dominant 44 m flat west wing from the merged footprint and brick/diamond patterning renders pale
footprintProblem: merged

## Critique
East arcaded entrance core with hip tile roof and arched openings matches photos; cast-stone frieze/keystones/quoins and two-tone brick diamonds absent beyond a band. Wall baseColorFactor absent, brick palette lost.

## Regression / detail check
Openings in sculpt.py are regular repeated panels with consistent widths/heights and no door/window overlap in code; dark X forms in renders are panel triangulation, not irregular window shapes, so no window-regularity regression. Silhouette details checked against Section 7/photos (porch/turret/parapet/chimney/dormer/signage as applicable above); blank sign panels carry no invented lettering. No complexity added without evidence beyond the generic porch/band extras noted. Wall material in candidate.gltf has baseColorTexture with NO baseColorFactor in every tranche model, so README wall palette is not carried as a tint - scored under materials above.

## Re-judge — stage-5 (separate re-judge, az8-11)
Evidence: cache-az8-11 Section 7/desc + Photos sheets, stage-5 render vs stage-3, candidate.gltf == rounds/stage-5.gltf (hash-verified), wall baseColorFactor now encoded in stage-5 materials. Categories massing/roof, openings/bays, features, materials/color, footprint fit. Pass mean>=3.5, none<3, footprint>=3; identity caps applied.
Final scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: shortened/lowered west wing from merged footprint still dominates the historic east core in plan
footprintProblem: merged

Stage-5: wall factor [0.60,0.36,0.27] brick encoded, west wing shortened/lowered, arcaded east entrance with diamond medallions, quoins and keystone strips on core. East hip-tile core now reads first but long flat wing remains; openings regular, no regression. Merged cap drives HELD.
Regression/detail: stage-5 additions are evidence-based (no invented signage lettering; blank panels removed/medallions only where documented); window/opening panels remain regular in code/render, triangular facets are triangulation, not irregular openings; silhouette details (turret/rotunda/parapet/chimney/dormer/arcade) checked against Section 7/photos above.
