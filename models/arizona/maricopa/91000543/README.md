---
nrhp_ref: '91000543'
name: Phoenix Union Colored High School
state: arizona
county: maricopa
city: Phoenix
address: 415 E. Grant St.
gers_id: c10834a4-93de-4990-9180-c48ffa67eba2
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.06819968
lat: 33.44053555
eave_height_m: 8.6
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000543.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000543.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000543
sculpt: sculpt.py
anchor:
  lon: -112.06819968
  lat: 33.44053555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000020000001b0000006f7dfdb561045cc01532fc4c62b8404039dd68b661045cc06317fb8161b840406270839062045cc0f8d6d18261b84040f72f5a9162045cc0ee5465845cb84040093f277362045cc0ee5465845cb84040093f277362045cc0664348275cb8404032981afc58045cc0bf4692205cb840406738affb58045cc01d5d00755eb8404037df88ee59045cc0b21cd7755eb84040d8bf46ed59045cc0c73258cc63b8404062c32ee557045cc09db3aaca63b840402c239ae557045cc092dd167662b840404be3bca456045cc0fd1d407562b84040b623e6a356045cc09c4b169c66b84040bbaf6fcc57045cc0310bed9c66b8404026f098cb57045cc04d60dff368b84040671e0ab059045cc0e21fb6f468b84040671e0ab059045cc089c047b368b84040f9f94a7b5e045cc0dcbea2b668b84040f9f94a7b5e045cc0069a740069b8404069ac585760045cc02f19220269b84040340cc45760045cc06cc779a466b840407bccf6d761045cc0018750a566b84040452c62d861045cc0264ffe9364b84040b0f95d7d61045cc0264ffe9364b840407b59c97d61045cc01532fc4c62b840406f7dfdb561045cc01532fc4c62b84040050000003b5fa2305e045cc0c972124a5fb8404028c0666f5f045cc088b1964c5fb84040d5c10b6c5f045cc02c6e92d563b84040b2c0b22d5e045cc06e2f0ed363b840403b5fa2305e045cc0c972124a5fb84040
  bbox:
  - -112.0685161
  - 33.4403115
  - -112.0677881
  - 33.4407046
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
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

# 91000543 — Phoenix Union Colored High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings),
`stage-3.gltf` (+refinement), `stage-5.gltf` (judge fix, = candidate). Status held: awaiting independent
judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Phoenix Union Colored High School/Carver High School c.1926: two-story symmetrical stucco-over-brick commercial building, flat built-up roof behind parapet with cartouches, raised foundation, central entrance with parapet accent, regular tall windows both floors, 1948 two-story southwest addition plainer. Photos 1-3 viewed.

## Match decision

Chosen GERS `c10834a4-93de-4990-9180-c48ffa67eba2` v4, score 41.6, dist 28.4 m,
area 2147.1 m², sources OpenStreetMap, USGS Lidar.
chosen candidate named George Washington Carver Museum and Cultural Center (successor) over point-in merged campus rectangles; identity_held merged campus, model shrunk to main block+SW addition within footprint. Anchor = footprint ring vertex-mean (-112.068200, 33.440536),
never the NRHP point (-112.06811471082892, 33.44005522302189).

## Model / stages / palette / heights

1. Massing: explicit ranges in `sculpt.py` RANGES rooted in the footprint
   frame (u at 0°), true roof forms per range, intersecting where
   ranges meet; merged/oversize footprints shrunk as noted above.
2. Openings: flat dark strip-panels (accent [0.1, 0.14, 0.18, 1]) proud of modelled wall
   planes with pale trim backing, sub-panels ≤1.1 m, dense regular rhythm on
   primary and secondary elevations, no door/window overlap.
3. Refinement: documented porches/arcades as open colonnades, bands, steps,
   chimneys/dormers/signage only where documented (sign panels blank pale).

5. Judge fix (stage-5): parapet cartouche blocks with disc medallions across the south parapet, taller central parapet accent, raised-foundation band and entrance surround; blank sign panel removed. Wall colour encoded via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` so the wall material carries `baseColorFactor` = WALL.

Wall [0.88, 0.8, 0.68, 1] texture `stucco`, roof [0.76, 0.7, 0.6, 1], accent dark glass
only. Heights eave 8.6 m / total 9.3 m from nomination
stories/form and photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow the documented rhythm. Mapillary
not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 91000543 (Arizona tranche az8-11, Maricopa)

Independent judge (did not sculpt). Evidence: nomination Section 7/desc cache-az8-11, Photos sheets in cache-az8-11/img, renders/sheets where present, README palette/match, sculpt.py RANGES/OPENINGS/EXTRAS, candidate.gltf materials.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied for assumptive/offset/merged/complex matches.

Scores: 3.5/4/2.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: merged campus footprint shrunk to main block+SW addition; parapet cartouches/central accent are only a band and blank sign panel
footprintProblem: merged

## Critique
Two-story symmetrical stucco-over-brick school, flat roof, raised foundation, 13-bay regular tall windows both floors - openings are the strength. Photos show diamond/cartouche parapet detail not modelled. Wall baseColorFactor absent, pale texture close to stucco in photos.

## Regression / detail check
Openings in sculpt.py are regular repeated panels with consistent widths/heights and no door/window overlap in code; dark X forms in renders are panel triangulation, not irregular window shapes, so no window-regularity regression. Silhouette details checked against Section 7/photos (porch/turret/parapet/chimney/dormer/signage as applicable above); blank sign panels carry no invented lettering. No complexity added without evidence beyond the generic porch/band extras noted. Wall material in candidate.gltf has baseColorTexture with NO baseColorFactor in every tranche model, so README wall palette is not carried as a tint - scored under materials above.

## Re-judge — stage-5 (separate re-judge, az8-11)
Evidence: cache-az8-11 Section 7/desc + Photos sheets, stage-5 render vs stage-3, candidate.gltf == rounds/stage-5.gltf (hash-verified), wall baseColorFactor now encoded in stage-5 materials. Categories massing/roof, openings/bays, features, materials/color, footprint fit. Pass mean>=3.5, none<3, footprint>=3; identity caps applied.
Final scores: 3.5/4/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: merged campus footprint shrunk to main block plus southwest addition caps footprint fit
footprintProblem: merged

Stage-5: parapet cartouche blocks/disc medallions, taller central parapet accent, raised-foundation band and entrance surround added, blank sign removed; wall factor [0.88,0.80,0.68] stucco encoded. Symmetrical flat-roof massing and regular 13-bay tall windows remain the strength, no regression. Merged cap drives HELD.
Regression/detail: stage-5 additions are evidence-based (no invented signage lettering; blank panels removed/medallions only where documented); window/opening panels remain regular in code/render, triangular facets are triangulation, not irregular openings; silhouette details (turret/rotunda/parapet/chimney/dormer/arcade) checked against Section 7/photos above.
