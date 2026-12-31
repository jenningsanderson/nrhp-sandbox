---
nrhp_ref: '93000344'
name: Curtis Cottage
state: arizona
county: maricopa
city: Prescott
address: 125 S. McCormick
gers_id: 95b2d604-147d-4ed9-b8df-93c72a24b2ce
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.47332328
lat: 34.54259447
eave_height_m: 3.3
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000344.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000344.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000344
sculpt: sculpt.py
anchor:
  lon: -112.47332328
  lat: 34.54259447
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f72004e44b1e5cc060504b18724541402d6bac0e4a1e5cc0490e7d1c7245414057ea59104a1e5cc0549c590174454140224ac5104a1e5cc0a11ffc7a74454140eca930114a1e5cc0eea29ef4744541409e375f364b1e5cc09aa443f174454140d4d7f3354b1e5cc0e2e0777874454140ebff1ce64b1e5cc0b961ca7674454140f72004e44b1e5cc060504b1872454140
  bbox:
  - -112.4733825
  - 34.5425444
  - -112.4732701
  - 34.5426317
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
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

# 93000344 — Curtis Cottage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings),
`stage-3.gltf` (+refinement), `stage-5.gltf` (judge fix, = candidate). Status held: awaiting independent
judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Curtis Cottage, Prescott (county in source data Maricopa; assigned county slug retained): simple wood-frame cottage, two gabled roof sections of equal height intersecting at right angles, composition shingles, hipped-roof porch across west front. Photos 1-3 viewed.

## Match decision

Chosen GERS `95b2d604-147d-4ed9-b8df-93c72a24b2ce` v2, score 29.4, dist 10.6 m,
area 92.3 m², sources OpenStreetMap, Microsoft ML Buildings.
nearest 18.6m2 shed rejected; chosen 92.3m2 cottage footprint 10.6m, L-plan converging with cross-gable form; identity_held reassigned by size/form. Anchor = footprint ring vertex-mean (-112.473323, 34.542594),
never the NRHP point (-112.47349739199996, 34.542580104000024).

## Model / stages / palette / heights

1. Massing: explicit ranges in `sculpt.py` RANGES rooted in the footprint
   frame (u at 0°), true roof forms per range, intersecting where
   ranges meet; merged/oversize footprints shrunk as noted above.
2. Openings: flat dark strip-panels (accent [0.1, 0.14, 0.18, 1]) proud of modelled wall
   planes with pale trim backing, sub-panels ≤1.1 m, dense regular rhythm on
   primary and secondary elevations, no door/window overlap.
3. Refinement: documented porches/arcades as open colonnades, bands, steps,
   chimneys/dormers/signage only where documented (sign panels blank pale).

5. Judge fix (stage-5): west porch balustrade and posts read clearly, gable barge strips and foundation band added; reassigned-footprint cap unchanged. Wall colour encoded via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` so the wall material carries `baseColorFactor` = WALL.

Wall [0.86, 0.82, 0.74, 1] texture `clapboard`, roof [0.48, 0.44, 0.4, 1], accent dark glass
only. Heights eave 3.3 m / total 5.6 m from nomination
stories/form and photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow the documented rhythm. Mapillary
not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 93000344 (Arizona tranche az8-11, Maricopa)

Independent judge (did not sculpt). Evidence: nomination Section 7/desc cache-az8-11, Photos sheets in cache-az8-11/img, renders/sheets where present, README palette/match, sculpt.py RANGES/OPENINGS/EXTRAS, candidate.gltf materials.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied for assumptive/offset/merged/complex matches.

Scores: 4/3.5/3/2.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: reassigned cottage footprint 10.6 m from point (Prescott building in Maricopa slug) caps identity
footprintProblem: none

## Critique
Two equal gabled sections intersecting at right angles and hipped west porch match Section 7 and render cross-gable silhouette well. Bay window removed in evidence correctly absent. Wall baseColorFactor absent, clapboard palette approximated pale.

## Regression / detail check
Openings in sculpt.py are regular repeated panels with consistent widths/heights and no door/window overlap in code; dark X forms in renders are panel triangulation, not irregular window shapes, so no window-regularity regression. Silhouette details checked against Section 7/photos (porch/turret/parapet/chimney/dormer/signage as applicable above); blank sign panels carry no invented lettering. No complexity added without evidence beyond the generic porch/band extras noted. Wall material in candidate.gltf has baseColorTexture with NO baseColorFactor in every tranche model, so README wall palette is not carried as a tint - scored under materials above.

## Re-judge — stage-5 (separate re-judge, az8-11)
Evidence: cache-az8-11 Section 7/desc + Photos sheets, stage-5 render vs stage-3, candidate.gltf == rounds/stage-5.gltf (hash-verified), wall baseColorFactor now encoded in stage-5 materials. Categories massing/roof, openings/bays, features, materials/color, footprint fit. Pass mean>=3.5, none<3, footprint>=3; identity caps applied.
Final scores: 4/3.5/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: reassigned cottage footprint 10.6 m from point (Prescott building in Maricopa slug) caps identity
footprintProblem: none

Stage-5: west porch balustrade/posts read clearly, gable barge strips and foundation band added; wall factor [0.86,0.82,0.74] clapboard encoded. Two equal intersecting gables and hipped west porch match Section 7/photos, openings regular, no regression. Reassigned-footprint cap drives HELD.
Regression/detail: stage-5 additions are evidence-based (no invented signage lettering; blank panels removed/medallions only where documented); window/opening panels remain regular in code/render, triangular facets are triangulation, not irregular openings; silhouette details (turret/rotunda/parapet/chimney/dormer/arcade) checked against Section 7/photos above.
