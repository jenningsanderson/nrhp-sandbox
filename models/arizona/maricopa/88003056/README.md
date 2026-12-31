---
nrhp_ref: '88003056'
name: Mesa Journal--Tribune FHA Demonstration Home
state: arizona
county: maricopa
city: Mesa
address: 238 W. 2nd Street.
gers_id: 85aea7cd-6d0a-4a15-8965-81d8a6ea6404
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.83780927
lat: 33.41984073
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88003056.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88003056.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88003056
sculpt: sculpt.py
anchor:
  lon: -111.83780927
  lat: 33.41984073
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000091f2936a9ff55bc0deaf027cb7b5404097fdbad39df55bc0ae2b6684b7b5404038f581e49df55bc092cb7f48bfb54040390f27309df55bc092cb7f48bfb5404021cd58349df55bc01a33897ac1b54040268a90ba9df55bc04ab72572c1b540400f48c2be9df55bc0a857ca32c4b540408b1bb7989ff55bc0d7db662ac4b54040d2e1218c9ff55bc02e3a596abdb540408b355ce49ef55bc02e3a596abdb54040a3772ae09ef55bc0342bdb87bcb540405b971aa19ff55bc0342bdb87bcb5404073d9e89c9ff55bc0e8f527f1b9b5404079b0c56e9ff55bc0e8f527f1b9b5404091f2936a9ff55bc0deaf027cb7b54040
  bbox:
  - -111.837868
  - 33.419662
  - -111.837719
  - 33.42005
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88003056 — Mesa Journal--Tribune FHA Demonstration Home

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings),
`stage-3.gltf` (+refinement), `stage-5.gltf` (judge fix, = candidate). Status held: awaiting independent
judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1936 one-story FHA demonstration home: plastered Celotex walls, low compound gable copper roof perpendicular to street, circular vents under main and smaller front gables, entry porch under projecting eave, attached east garage with gable copper roof. Photos 1-2 viewed. Footprint merged with later carports/rear additions; shrunk to house+garage.

## Match decision

Chosen GERS `85aea7cd-6d0a-4a15-8965-81d8a6ea6404` v2, score 90.0, dist 0.0 m,
area 433.3 m², sources OpenStreetMap, Microsoft ML Buildings.
score 90.0 point-in-footprint, area 433m2 merged/oversize; identity_held merged, model shrunk to documented house+garage toward NRHP point. Anchor = footprint ring vertex-mean (-111.837809, 33.419841),
never the NRHP point (-111.83780937999995, 33.41986259000004).

## Model / stages / palette / heights

1. Massing: explicit ranges in `sculpt.py` RANGES rooted in the footprint
   frame (u at 0°), true roof forms per range, intersecting where
   ranges meet; merged/oversize footprints shrunk as noted above.
2. Openings: flat dark strip-panels (accent [0.1, 0.14, 0.18, 1]) proud of modelled wall
   planes with pale trim backing, sub-panels ≤1.1 m, dense regular rhythm on
   primary and secondary elevations, no door/window overlap.
3. Refinement: documented porches/arcades as open colonnades, bands, steps,
   chimneys/dormers/signage only where documented (sign panels blank pale).

5. Judge fix (stage-5): garage separated from house range with driveway slab and wide garage door, circular gable vents enlarged; merged-footprint identity cap unchanged. Wall colour encoded via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` so the wall material carries `baseColorFactor` = WALL.

Wall [0.93, 0.9, 0.84, 1] texture `stucco`, roof [0.38, 0.48, 0.42, 1], accent dark glass
only. Heights eave 3.4 m / total 5.4 m from nomination
stories/form and photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow the documented rhythm. Mapillary
not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 88003056 (Arizona tranche az8-11, Maricopa)

Independent judge (did not sculpt). Evidence: nomination Section 7/desc cache-az8-11, Photos sheets in cache-az8-11/img, renders/sheets where present, README palette/match, sculpt.py RANGES/OPENINGS/EXTRAS, candidate.gltf materials.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied for assumptive/offset/merged/complex matches.

Scores: 3.5/3/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: 433 m2 merged footprint shrunk to house+garage; identity/footprint fit cannot be verified from the merged outline
footprintProblem: merged

## Critique
1936 one-story FHA home, plastered walls, compound copper gables, circular gable vents, entry porch, east garage. Render shows compound green-copper gables, porch and vent discs (discs read as dark X holes). Openings regular in code. Wall baseColorFactor absent (texture only), pale result acceptable for plaster; copper-patina roof present.

## Regression / detail check
Openings in sculpt.py are regular repeated panels with consistent widths/heights and no door/window overlap in code; dark X forms in renders are panel triangulation, not irregular window shapes, so no window-regularity regression. Silhouette details checked against Section 7/photos (porch/turret/parapet/chimney/dormer/signage as applicable above); blank sign panels carry no invented lettering. No complexity added without evidence beyond the generic porch/band extras noted. Wall material in candidate.gltf has baseColorTexture with NO baseColorFactor in every tranche model, so README wall palette is not carried as a tint - scored under materials above.

## Re-judge — stage-5 (separate re-judge, az8-11)
Evidence: cache-az8-11 Section 7/desc + Photos sheets, stage-5 render vs stage-3, candidate.gltf == rounds/stage-5.gltf (hash-verified), wall baseColorFactor now encoded in stage-5 materials. Categories massing/roof, openings/bays, features, materials/color, footprint fit. Pass mean>=3.5, none<3, footprint>=3; identity caps applied.
Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: 433 m2 merged footprint shrunk to house+garage; identity/footprint fit cannot be verified from merged outline
footprintProblem: merged

Stage-5: garage separation/driveway/wide door and enlarged circular gable vents improve features; wall factor [0.93,0.90,0.84] plaster with green-copper compound gables now encoded. Openings regular, no regression vs stage-3. Merged identity cap unchanged.
Regression/detail: stage-5 additions are evidence-based (no invented signage lettering; blank panels removed/medallions only where documented); window/opening panels remain regular in code/render, triangular facets are triangulation, not irregular openings; silhouette details (turret/rotunda/parapet/chimney/dormer/arcade) checked against Section 7/photos above.
