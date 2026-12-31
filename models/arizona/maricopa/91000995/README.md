---
nrhp_ref: '91000995'
name: Mesa Woman's Club
state: arizona
county: maricopa
city: Mesa
address: 200 N. Macdonald
gers_id: 33c8ab54-742c-45d4-9dd3-150336c63912
overture_version: 2
status: finished
held_reason: null
lon: -111.83447571
lat: 33.41990843
eave_height_m: 5.0
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000995.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000995.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000995
sculpt: sculpt.py
anchor:
  lon: -111.83447571
  lat: 33.41990843
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007d40a03369f55bc088855ad3bcb5404096ea025e66f55bc099f04bfdbcb5404037e2c96e66f55bc02dd2c43bc0b54040efe714e467f55bc0bb5e9a22c0b54040a721aaf067f55bc08a7269fcc2b54040d671fc5069f55bc0ea7aa2ebc2b540407d40a03369f55bc088855ad3bcb54040
  bbox:
  - -111.834553
  - 33.419825
  - -111.834373
  - 33.420013
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000995 — Mesa Woman's Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings),
`stage-3.gltf` (+refinement), `stage-5.gltf` (judge fix, = candidate). Status held: awaiting independent
judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Mesa Woman's Club: one-story brick Spanish Colonial Revival, approx 70x42ft with 15x12ft northwest kitchen protrusion, flat roof with gabled rise, round corner turret stucco with terra-cotta mission-tile cap and corbel arch, recessed entry with fanlight and banner sign (blank panel), arched windows with brick Roman arches, three brick chimneys. Photos 1-3 viewed.

## Match decision

Chosen GERS `33c8ab54-742c-45d4-9dd3-150336c63912` v2, score 90.0, dist 0.0 m,
area 250.6 m², sources OpenStreetMap, Microsoft ML Buildings.
score 90.0 point-in-footprint L-plan; identity confident. Anchor = footprint ring vertex-mean (-111.834476, 33.419908),
never the NRHP point (-111.83447533099996, 33.41988507100007).

## Model / stages / palette / heights

1. Massing: explicit ranges in `sculpt.py` RANGES rooted in the footprint
   frame (u at 0°), true roof forms per range, intersecting where
   ranges meet; merged/oversize footprints shrunk as noted above.
2. Openings: flat dark strip-panels (accent [0.1, 0.14, 0.18, 1]) proud of modelled wall
   planes with pale trim backing, sub-panels ≤1.1 m, dense regular rhythm on
   primary and secondary elevations, no door/window overlap.
3. Refinement: documented porches/arcades as open colonnades, bands, steps,
   chimneys/dormers/signage only where documented (sign panels blank pale).

5. Judge fix (stage-5): full tile gable replaced by flat roof behind parapet with a smaller central gabled rise in tile, stucco turret in pale trim against the encoded brick walls (WALL). Wall colour encoded via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` so the wall material carries `baseColorFactor` = WALL.

Wall [0.58, 0.34, 0.26, 1] texture `brick`, roof [0.62, 0.3, 0.2, 1], accent dark glass
only. Heights eave 5.0 m / total 6.6 m from nomination
stories/form and photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow the documented rhythm. Mapillary
not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 91000995 (Arizona tranche az8-11, Maricopa)

Independent judge (did not sculpt). Evidence: nomination Section 7/desc cache-az8-11, Photos sheets in cache-az8-11/img, renders/sheets where present, README palette/match, sculpt.py RANGES/OPENINGS/EXTRAS, candidate.gltf materials.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied for assumptive/offset/merged/complex matches.

Scores: 3/3.5/3.5/2/4 = 3.20
Verdict: HELD
Largest discrepancy: brick walls render pale beige and flat roof with gabled rise is modelled as a full red-tile gable roof
footprintProblem: none

## Critique
70x42 ft brick Spanish Colonial club, NW kitchen protrusion, round corner turret with tile cap, arched windows, three chimneys, blank sign: features/openings good and footprint point-in confident. Wall baseColorFactor absent so README brick [0.58,0.34,0.26] is lost - defining material identity gone.

## Regression / detail check
Openings in sculpt.py are regular repeated panels with consistent widths/heights and no door/window overlap in code; dark X forms in renders are panel triangulation, not irregular window shapes, so no window-regularity regression. Silhouette details checked against Section 7/photos (porch/turret/parapet/chimney/dormer/signage as applicable above); blank sign panels carry no invented lettering. No complexity added without evidence beyond the generic porch/band extras noted. Wall material in candidate.gltf has baseColorTexture with NO baseColorFactor in every tranche model, so README wall palette is not carried as a tint - scored under materials above.

## Re-judge — stage-5 (separate re-judge, az8-11)
Evidence: cache-az8-11 Section 7/desc + Photos sheets, stage-5 render vs stage-3, candidate.gltf == rounds/stage-5.gltf (hash-verified), wall baseColorFactor now encoded in stage-5 materials. Categories massing/roof, openings/bays, features, materials/color, footprint fit. Pass mean>=3.5, none<3, footprint>=3; identity caps applied.
Final scores: 3.5/3.5/3.5/4/4 = 3.70
Verdict: PASS
Largest discrepancy: central gabled tile rise is oversized and slab-like, and round turret cap reads weakly
footprintProblem: none

Stage-5 fixes both stage-3 defects: wall factor [0.58,0.34,0.26] brick encoded (was pale beige), full tile gable replaced by flat roof behind parapet with central gabled rise, stucco turret in pale trim against brick. Arched windows, chimneys, NW protrusion and confident point-in footprint retained; openings regular.
Regression/detail: stage-5 additions are evidence-based (no invented signage lettering; blank panels removed/medallions only where documented); window/opening panels remain regular in code/render, triangular facets are triangulation, not irregular openings; silhouette details (turret/rotunda/parapet/chimney/dormer/arcade) checked against Section 7/photos above.
