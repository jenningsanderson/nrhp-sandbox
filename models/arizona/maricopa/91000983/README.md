---
nrhp_ref: '91000983'
name: Strauch House
state: arizona
county: maricopa
city: Mesa
address: 148 N. Macdonald
gers_id: 395a7b77-319e-4926-811b-f17acad8491a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.8345792
lat: 33.4182622
eave_height_m: 4.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000983.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000983.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000983
sculpt: sculpt.py
anchor:
  lon: -111.8345792
  lat: 33.4182622
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a0e238f06af55bc0ee3ec7478bb54040cf66d5e76af55bc0f0daa50d87b540408fdfdbf467f55bc091d26c1e87b54040605b3ffd67f55bc08f368e588bb54040a0e238f06af55bc0ee3ec7478bb54040
  bbox:
  - -111.834652
  - 33.418184
  - -111.83447
  - 33.418315
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000983 — Strauch House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings),
`stage-3.gltf` (+refinement), `stage-5.gltf` (judge fix, = candidate). Status held: awaiting independent
judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Strauch House: one-story Mission Revival stucco-over-brick, flat tar-paper roof behind mission-shaped parapets with brick coping, open front porch with six arches facing street plus one each end, porch flat roof lower than main walls with curvilinear gable parapet, 1/1 double-hung windows with leaded transoms. Photos 1-3 viewed.

## Match decision

Chosen GERS `395a7b77-319e-4926-811b-f17acad8491a` v2, score 25.9, dist 14.1 m,
area 238.5 m², sources OpenStreetMap, Microsoft ML Buildings.
nearest house footprint 14.1m score 25.9; identity_held assumptive nearest <=25m, size/plan converge. Anchor = footprint ring vertex-mean (-111.834579, 33.418262),
never the NRHP point (-111.83446151599998, 33.41844205800004).

## Model / stages / palette / heights

1. Massing: explicit ranges in `sculpt.py` RANGES rooted in the footprint
   frame (u at 0°), true roof forms per range, intersecting where
   ranges meet; merged/oversize footprints shrunk as noted above.
2. Openings: flat dark strip-panels (accent [0.1, 0.14, 0.18, 1]) proud of modelled wall
   planes with pale trim backing, sub-panels ≤1.1 m, dense regular rhythm on
   primary and secondary elevations, no door/window overlap.
3. Refinement: documented porches/arcades as open colonnades, bands, steps,
   chimneys/dormers/signage only where documented (sign panels blank pale).

5. Judge fix (stage-5): six-arch arcade made legible with heavier piers and arch voussoirs and a taller porch roof, curvilinear mission parapet stepped up over the arcade centre and at the main east corners, brick coping band at the parapet. Wall colour encoded via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` so the wall material carries `baseColorFactor` = WALL.

Wall [0.93, 0.89, 0.82, 1] texture `stucco`, roof [0.78, 0.72, 0.62, 1], accent dark glass
only. Heights eave 4.4 m / total 5.2 m from nomination
stories/form and photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow the documented rhythm. Mapillary
not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 91000983 (Arizona tranche az8-11, Maricopa)

Independent judge (did not sculpt). Evidence: nomination Section 7/desc cache-az8-11, Photos sheets in cache-az8-11/img, renders/sheets where present, README palette/match, sculpt.py RANGES/OPENINGS/EXTRAS, candidate.gltf materials.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied for assumptive/offset/merged/complex matches.

Scores: 3/3/2.5/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: mission-shaped parapets and six-arch front arcade are reduced to a flat box, column row and small gable slab; assumptive nearest footprint
footprintProblem: none

## Critique
One-story Mission Revival stucco, flat roof, arcaded porch. Render arcade columns look detached, arches/parapet coping absent, stairwell rise not shown. Openings regular. Wall baseColorFactor absent, pale texture suits painted stucco.

## Regression / detail check
Openings in sculpt.py are regular repeated panels with consistent widths/heights and no door/window overlap in code; dark X forms in renders are panel triangulation, not irregular window shapes, so no window-regularity regression. Silhouette details checked against Section 7/photos (porch/turret/parapet/chimney/dormer/signage as applicable above); blank sign panels carry no invented lettering. No complexity added without evidence beyond the generic porch/band extras noted. Wall material in candidate.gltf has baseColorTexture with NO baseColorFactor in every tranche model, so README wall palette is not carried as a tint - scored under materials above.

## Re-judge — stage-5 (separate re-judge, az8-11)
Evidence: cache-az8-11 Section 7/desc + Photos sheets, stage-5 render vs stage-3, candidate.gltf == rounds/stage-5.gltf (hash-verified), wall baseColorFactor now encoded in stage-5 materials. Categories massing/roof, openings/bays, features, materials/color, footprint fit. Pass mean>=3.5, none<3, footprint>=3; identity caps applied.
Final scores: 3.5/3/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: mission-shaped parapets remain only stepped blocks and pale flat roof does not read as tar paper; assumptive nearest footprint
footprintProblem: none

Stage-5: six-arch arcade legible with heavier piers/voussoirs and taller porch roof, curvilinear parapet stepped over arcade centre/east corners, brick coping band; wall factor [0.93,0.89,0.82] painted stucco encoded, but roof [0.78,0.72,0.62] too pale. Openings regular, no regression vs stage-3.
Regression/detail: stage-5 additions are evidence-based (no invented signage lettering; blank panels removed/medallions only where documented); window/opening panels remain regular in code/render, triangular facets are triangulation, not irregular openings; silhouette details (turret/rotunda/parapet/chimney/dormer/arcade) checked against Section 7/photos above.
