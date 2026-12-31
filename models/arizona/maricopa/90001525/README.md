---
nrhp_ref: '90001525'
name: McClintock, James H., House
state: arizona
county: maricopa
city: Phoenix
address: 323 E. Willetta St.
gers_id: 01bfbc44-2d69-4a02-9889-1f1da2d4fb36
overture_version: 2
status: finished
held_reason: null
lon: -112.06628792
lat: 33.46370048
eave_height_m: 3.8
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001525.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001525.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001525
sculpt: sculpt.py
anchor:
  lon: -112.06628792
  lat: 33.46370048
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000988b53083f045cc07fbf982d59bb40405ec1919b3c045cc05540eb2b59bb4040c901bb9a3c045cc065cd7e935cbb404003cc7c073f045cc08f4c2c955cbb4040988b53083f045cc07fbf982d59bb4040
  bbox:
  - -112.0663472
  - 33.4636588
  - -112.066199
  - 33.4637629
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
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

# 90001525 — McClintock, James H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings),
`stage-3.gltf` (+refinement), `stage-5.gltf` (judge fix, = candidate). Status held: awaiting independent
judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1911 McClintock House: 1.5-story stuccoed-brick bungalow, rectangular plan, steep shingled gable roof, full front (north) porch, large bracketed dormers north/south defining open sleeping porches, west bay window with dormer, chimney from parlor fireplace projecting from west roof, offset entry. Photos 2-3 viewed.

## Match decision

Chosen GERS `01bfbc44-2d69-4a02-9889-1f1da2d4fb36` v2, score 39.6, dist 0.4 m,
area 157.9 m², sources OpenStreetMap, Microsoft ML Buildings.
score 39.6 dist 0.4m; identity confident, carriage house/duplex not modelled. Anchor = footprint ring vertex-mean (-112.066288, 33.463700),
never the NRHP point (-112.06625552499997, 33.46365570300003).

## Model / stages / palette / heights

1. Massing: explicit ranges in `sculpt.py` RANGES rooted in the footprint
   frame (u at 0°), true roof forms per range, intersecting where
   ranges meet; merged/oversize footprints shrunk as noted above.
2. Openings: flat dark strip-panels (accent [0.1, 0.14, 0.18, 1]) proud of modelled wall
   planes with pale trim backing, sub-panels ≤1.1 m, dense regular rhythm on
   primary and secondary elevations, no door/window overlap.
3. Refinement: documented porches/arcades as open colonnades, bands, steps,
   chimneys/dormers/signage only where documented (sign panels blank pale).

5. Judge fix (stage-5): chimney relocated onto west roof slope, grounded through the slope to above the ridge (no floating detached box); south sleeping-porch dormer added mirroring the north open porch with deck, columns, rail and brackets, small punched dormer removed. Wall colour encoded via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` so the wall material carries `baseColorFactor` = WALL.

Wall [0.9, 0.85, 0.76, 1] texture `stucco`, roof [0.45, 0.4, 0.36, 1], accent dark glass
only. Heights eave 3.8 m / total 7.8 m from nomination
stories/form and photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow the documented rhythm. Mapillary
not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 90001525 (Arizona tranche az8-11, Maricopa)

Independent judge (did not sculpt). Evidence: nomination Section 7/desc cache-az8-11, Photos sheets in cache-az8-11/img, renders/sheets where present, README palette/match, sculpt.py RANGES/OPENINGS/EXTRAS, candidate.gltf materials.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied for assumptive/offset/merged/complex matches.

Scores: 3.5/3/2.5/3/4 = 3.20
Verdict: HELD
Largest discrepancy: chimney floats detached beside the house in render and large north/south sleeping-porch dormers are not readable as open porches
footprintProblem: none

## Critique
1.5-story stuccoed-brick bungalow, steep gable, full front porch, west bay. Footprint confident and massing close, but render shows a detached floating chimney box and dormer windows punched in roof rather than bracketed sleeping porches. Wall baseColorFactor absent, pale texture acceptable for stucco.

## Regression / detail check
Openings in sculpt.py are regular repeated panels with consistent widths/heights and no door/window overlap in code; dark X forms in renders are panel triangulation, not irregular window shapes, so no window-regularity regression. Silhouette details checked against Section 7/photos (porch/turret/parapet/chimney/dormer/signage as applicable above); blank sign panels carry no invented lettering. No complexity added without evidence beyond the generic porch/band extras noted. Wall material in candidate.gltf has baseColorTexture with NO baseColorFactor in every tranche model, so README wall palette is not carried as a tint - scored under materials above.

## Re-judge — stage-5 (separate re-judge, az8-11)
Evidence: cache-az8-11 Section 7/desc + Photos sheets, stage-5 render vs stage-3, candidate.gltf == rounds/stage-5.gltf (hash-verified), wall baseColorFactor now encoded in stage-5 materials. Categories massing/roof, openings/bays, features, materials/color, footprint fit. Pass mean>=3.5, none<3, footprint>=3; identity caps applied.
Final scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: sleeping-porch dormers still read as small punched roof windows rather than open bracketed porches
footprintProblem: none

Stage-5: chimney relocated onto west roof slope through to above ridge (floating detached box of stage-3 gone), south sleeping-porch dormer added mirroring north, wall factor [0.90,0.85,0.76] stucco encoded. Steep gable, full porch, west bay and confident footprint retained; openings regular, no regression. Meets pass bar exactly.
Regression/detail: stage-5 additions are evidence-based (no invented signage lettering; blank panels removed/medallions only where documented); window/opening panels remain regular in code/render, triangular facets are triangulation, not irregular openings; silhouette details (turret/rotunda/parapet/chimney/dormer/arcade) checked against Section 7/photos above.
