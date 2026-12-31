---
nrhp_ref: '90000823'
name: Webster Auditorium
state: arizona
county: maricopa
city: Phoenix
address: 1201 N. Galvin Pkwy.
gers_id: fe5b81c5-89e2-4e41-b422-0588f6358fe3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.94479709
lat: 33.46001572
eave_height_m: 5.2
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000823.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000823.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000823
sculpt: sculpt.py
anchor:
  lon: -111.94479709
  lat: 33.46001572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002300000011a4f73276fc5bc0676902a0e5ba40401117258d76fc5bc0908653e6e6ba404021318b9a79fc5bc0b5f2dc8ce4ba4040c29e1b3f79fc5bc0a4175a42e3ba40402cd90ccb7afc5bc0986fd811e2ba40406ef9484a7afc5bc0ed174740e0ba4040daf7f24c79fc5bc0ceb6e402e1ba4040ec06c02e79fc5bc0a5ad0095e0ba404045d95bca79fc5bc081a90b1de0ba4040f7dfefbc79fc5bc034828debdfba40401bb6d2107afc5bc070e2f5aadfba40409e66dc2f7afc5bc00b1d8535dfba4040f1f109d979fc5bc0a010a6cdddba4040f79ad48679fc5bc06bb52c04deba4040c287122d79fc5bc04d6e6f12deba4040b136c64e78fc5bc018ff8870ddba4040ec7f25fc77fc5bc05f2118acddba4040d5f83bca77fc5bc0777d8bf3dcba4040c3d5011077fc5bc04db62682ddba4040db76908d76fc5bc07dc4f9e5ddba4040c90567f077fc5bc0bcfd03f6e2ba40402e8cf4a276fc5bc0bb3f83f2e3ba4040171c148376fc5bc050471163e3ba40403b23a53476fc5bc0201f99b3e3ba4040edfb260376fc5bc0fda4daa7e3ba4040e7f6370d76fc5bc0f715b545e3ba4040b8d15b9775fc5bc0f7e7a221e3ba4040e86c01a175fc5bc0096d3997e2ba404077e569af74fc5bc057dc6e38e2ba404047ee9f5d74fc5bc008c3256ce4ba4040ac0f351b75fc5bc0329ef7b5e4ba4040be4c142175fc5bc0856e4095e4ba4040e86c01a175fc5bc0c75dceb6e4ba40401df68c8e75fc5bc0f6c7c562e5ba404011a4f73276fc5bc0676902a0e5ba4040
  bbox:
  - -111.9449947
  - 33.4598679
  - -111.9446024
  - 33.4601715
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000823 — Webster Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings),
`stage-3.gltf` (+refinement), `stage-5.gltf` (judge fix, = candidate). Status held: awaiting independent
judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Webster Auditorium, Desert Botanical Garden: single-story Pueblo Revival adobe/stucco, irregular plan, rectangular auditorium plus former guest quarters, flat asphalt roof behind stepped parapets, battered buttresses, wood vigas at roof height, steel casements with wood headers, French doors, one chimney between auditorium and guest wing. Photos 1-3 viewed.

## Match decision

Chosen GERS `fe5b81c5-89e2-4e41-b422-0588f6358fe3` v2, score 15.6, dist 221.2 m,
area 530.7 m², sources OpenStreetMap, Microsoft ML Buildings.
nearest 10.6m2 shed rejected; chosen Webster Center footprint 221m from NRHP point by name/successor use; identity_held, additions shrunk out, model within footprint bbox. Anchor = footprint ring vertex-mean (-111.944797, 33.460016),
never the NRHP point (-111.94224811399994, 33.45979006300007).

## Model / stages / palette / heights

1. Massing: explicit ranges in `sculpt.py` RANGES rooted in the footprint
   frame (u at 24°), true roof forms per range, intersecting where
   ranges meet; merged/oversize footprints shrunk as noted above.
2. Openings: flat dark strip-panels (accent [0.1, 0.14, 0.18, 1]) proud of modelled wall
   planes with pale trim backing, sub-panels ≤1.1 m, dense regular rhythm on
   primary and secondary elevations, no door/window overlap.
3. Refinement: documented porches/arcades as open colonnades, bands, steps,
   chimneys/dormers/signage only where documented (sign panels blank pale).

5. Judge fix (stage-5): vigas enlarged and darkened (asphalt/wood roof palette) on south, north and west faces, parapet coping bands and stepped parapet blocks on all ranges, extra south buttresses; floating step-parapet at guest wing replaced with grounded steps. Wall colour encoded via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` so the wall material carries `baseColorFactor` = WALL.

Wall [0.84, 0.74, 0.6, 1] texture `stucco`, roof [0.78, 0.72, 0.62, 1], accent dark glass
only. Heights eave 5.2 m / total 5.9 m from nomination
stories/form and photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow the documented rhythm. Mapillary
not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 90000823 (Arizona tranche az8-11, Maricopa)

Independent judge (did not sculpt). Evidence: nomination Section 7/desc cache-az8-11, Photos sheets in cache-az8-11/img, renders/sheets where present, README palette/match, sculpt.py RANGES/OPENINGS/EXTRAS, candidate.gltf materials.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied for assumptive/offset/merged/complex matches.

Scores: 3.5/3/3.5/2.5/2 = 2.90
Verdict: HELD
Largest discrepancy: chosen Webster Center footprint is 221 m from NRHP point by successor name; identity/additions unverified
footprintProblem: wrong-building

## Critique
Pueblo Revival adobe/stucco, flat roof, stepped parapets, vigas, buttresses, French doors: vigas/buttresses/chimney extras are strong evidence-based features. Roof colour [0.78,0.72,0.62] is too pale for asphalt. Wall baseColorFactor absent, adobe tan palette weakened. Footprint identity cap drives held verdict.

## Regression / detail check
Openings in sculpt.py are regular repeated panels with consistent widths/heights and no door/window overlap in code; dark X forms in renders are panel triangulation, not irregular window shapes, so no window-regularity regression. Silhouette details checked against Section 7/photos (porch/turret/parapet/chimney/dormer/signage as applicable above); blank sign panels carry no invented lettering. No complexity added without evidence beyond the generic porch/band extras noted. Wall material in candidate.gltf has baseColorTexture with NO baseColorFactor in every tranche model, so README wall palette is not carried as a tint - scored under materials above.

## Re-judge — stage-5 (separate re-judge, az8-11)
Evidence: cache-az8-11 Section 7/desc + Photos sheets, stage-5 render vs stage-3, candidate.gltf == rounds/stage-5.gltf (hash-verified), wall baseColorFactor now encoded in stage-5 materials. Categories massing/roof, openings/bays, features, materials/color, footprint fit. Pass mean>=3.5, none<3, footprint>=3; identity caps applied.
Final scores: 3.5/3/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: chosen Webster Center footprint 221 m from NRHP point by successor name; identity unverified
footprintProblem: wrong-building

Stage-5: enlarged dark vigas on three faces, parapet coping/stepped blocks, extra buttresses, grounded guest-wing steps; wall factor [0.84,0.74,0.60] adobe and dark asphalt roof [0.32,0.28,0.24] fix stage-3 pale roof. Features strong, no window regression. Wrong-building/identity cap drives HELD.
Regression/detail: stage-5 additions are evidence-based (no invented signage lettering; blank panels removed/medallions only where documented); window/opening panels remain regular in code/render, triangular facets are triangulation, not irregular openings; silhouette details (turret/rotunda/parapet/chimney/dormer/arcade) checked against Section 7/photos above.
