---
nrhp_ref: '93000739'
name: Cartwright School
state: arizona
county: maricopa
city: Phoenix
address: 5833 W. Thomas Rd.
gers_id: 15d7f89b-df00-4742-ab57-979f4612625a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.18595305
lat: 33.480038
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000739.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000739.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000739
sculpt: sculpt.py
anchor:
  lon: -112.18595305
  lat: 33.480038
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000d0b4c4cae80b5cc015866d3079bd4040e7d95141ea0b5cc0d4c4f13279bd4040c4769c47ea0b5cc09847a3a76dbd4040006773e6e80b5cc0da081fa56dbd404077c883e3e80b5cc0b390251873bd40407d5a457fe80b5cc01ed14e1773bd404048bab07fe80b5cc013b3035372bd40404ed944c1e70b5cc07ef32c5272bd404042b85dc3e70b5cc04abec8ba6ebd4040f4482822e80b5cc0df7d9fbb6ebd40408908ff22e80b5cc0fe54cb8c6dbd4040cb70f211e70b5cc0d4d51d8b6dbd40406030c912e70b5cc0ec4b361e6cbd404019598d80e50b5cc02e0db21b6cbd40408599b67fe50b5cc0159799886dbd4040c141d6aee40b5cc081d7c2876dbd4040020352ace40b5cc037d19d1672bd4040d913138ae30b5cc00d52f01472bd4040cdf22b8ce30b5cc09847a3a76dbd40409253e009e20b5cc0da081fa56dbd4040b6b69503e20b5cc06351c71979bd40409769a09ee30b5cc021904b1c79bd40402c29779fe30b5cc0d5264eee77bd404065749bcbe80b5cc0a5a2b1f677bd4040d0b4c4cae80b5cc015866d3079bd4040
  bbox:
  - -112.1861743
  - 33.4798617
  - -112.1856698
  - 33.4802612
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

# 93000739 — Cartwright School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings),
`stage-3.gltf` (+refinement), `stage-5.gltf` (judge fix, = candidate). Status held: awaiting independent
judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Cartwright School: symmetrical one-story wire-cut brick, hip roof with gable ells covered asbestos tile, long central arcade flanked by projecting gable-roof ells, gable heads with triple porthole ventilators and cast-stone cartouche, recessed arcade below steep hip roof with small pediment over central arch, blank sign panel in pediment. Photos 1-3 viewed.

## Match decision

Chosen GERS `15d7f89b-df00-4742-ab57-979f4612625a` v2, score 90.0, dist 0.0 m,
area 1547.2 m², sources OpenStreetMap, Microsoft ML Buildings.
score 90.0 point-in merged U-shaped campus footprint 1547m2; identity_held merged, model is U ranges within footprint, later school/maintenance buildings may be included in footprint. Anchor = footprint ring vertex-mean (-112.185953, 33.480038),
never the NRHP point (-112.18603216899999, 33.48015451500004).

## Model / stages / palette / heights

1. Massing: explicit ranges in `sculpt.py` RANGES rooted in the footprint
   frame (u at 0°), true roof forms per range, intersecting where
   ranges meet; merged/oversize footprints shrunk as noted above.
2. Openings: flat dark strip-panels (accent [0.1, 0.14, 0.18, 1]) proud of modelled wall
   planes with pale trim backing, sub-panels ≤1.1 m, dense regular rhythm on
   primary and secondary elevations, no door/window overlap.
3. Refinement: documented porches/arcades as open colonnades, bands, steps,
   chimneys/dormers/signage only where documented (sign panels blank pale).

5. Judge fix (stage-5): brick walls encoded (WALL), triple porthole ventilators in each gable head with cartouche below, heavier central arcade piers/voussoirs, cast-stone eave bands on ells and centre, pediment medallion. Wall colour encoded via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` so the wall material carries `baseColorFactor` = WALL.

Wall [0.56, 0.32, 0.24, 1] texture `brick`, roof [0.55, 0.58, 0.52, 1], accent dark glass
only. Heights eave 4.6 m / total 7.4 m from nomination
stories/form and photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow the documented rhythm. Mapillary
not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 93000739 (Arizona tranche az8-11, Maricopa)

Independent judge (did not sculpt). Evidence: nomination Section 7/desc cache-az8-11, Photos sheets in cache-az8-11/img, renders/sheets where present, README palette/match, sculpt.py RANGES/OPENINGS/EXTRAS, candidate.gltf materials.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied for assumptive/offset/merged/complex matches.

Scores: 3.5/3.5/3/2/2.5 = 2.90
Verdict: HELD
Largest discrepancy: wire-cut brick walls render pale beige within a 1547 m2 merged U-shaped campus footprint
footprintProblem: merged

## Critique
Symmetrical one-story school, hip central range, gable ells, central arcade, pediment and porthole discs: U massing and regular openings read well in render. Wall baseColorFactor absent so brick [0.56,0.32,0.24] lost; asbestos-tile roof colour present but uniform.

## Regression / detail check
Openings in sculpt.py are regular repeated panels with consistent widths/heights and no door/window overlap in code; dark X forms in renders are panel triangulation, not irregular window shapes, so no window-regularity regression. Silhouette details checked against Section 7/photos (porch/turret/parapet/chimney/dormer/signage as applicable above); blank sign panels carry no invented lettering. No complexity added without evidence beyond the generic porch/band extras noted. Wall material in candidate.gltf has baseColorTexture with NO baseColorFactor in every tranche model, so README wall palette is not carried as a tint - scored under materials above.

## Re-judge — stage-5 (separate re-judge, az8-11)
Evidence: cache-az8-11 Section 7/desc + Photos sheets, stage-5 render vs stage-3, candidate.gltf == rounds/stage-5.gltf (hash-verified), wall baseColorFactor now encoded in stage-5 materials. Categories massing/roof, openings/bays, features, materials/color, footprint fit. Pass mean>=3.5, none<3, footprint>=3; identity caps applied.
Final scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: model sits inside 1547 m2 merged U-shaped campus footprint, capping footprint fit
footprintProblem: merged

Stage-5: wall factor [0.56,0.32,0.24] wire-cut brick encoded (pale in stage-3), triple porthole ventilators with cartouches in gable heads, heavier arcade piers/voussoirs, cast-stone eave bands, pediment medallion. Symmetrical U massing/arcade and regular openings read well, no regression. Merged cap drives HELD.
Regression/detail: stage-5 additions are evidence-based (no invented signage lettering; blank panels removed/medallions only where documented); window/opening panels remain regular in code/render, triangular facets are triangulation, not irregular openings; silhouette details (turret/rotunda/parapet/chimney/dormer/arcade) checked against Section 7/photos above.
