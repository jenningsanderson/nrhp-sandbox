---
nrhp_ref: '91000544'
name: Osborn, William Lewis, House
state: arizona
county: maricopa
city: Phoenix
address: 1266 W. Pierce Ave.
gers_id: 0fb88e12-f60f-45b9-8636-c24ce1e9747b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.090469
lat: 33.45633642
eave_height_m: 4.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000544.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000544.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000544
sculpt: sculpt.py
anchor:
  lon: -112.090469
  lat: 33.45633642
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002d9622f9ca055cc05499188167ba4040c904fc1ac9055cc036525b8f67ba4040ec7eba26c9055cc099f1b6d26bba404086b07504cb055cc0b73874c46bba40402d9622f9ca055cc05499188167ba4040
  bbox:
  - -112.0905162
  - 33.4562837
  - -112.0903995
  - 33.4564155
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000544 — Osborn, William Lewis, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings),
`stage-3.gltf` (+refinement), `stage-5.gltf` (judge fix, = candidate). Status held: awaiting independent
judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Osborn House: two-story Queen Anne wood frame, approx 22x36ft, steep cross-gable wood-shingle roof forming second story, gables south/east/north with fish-scale shingles and latticed circular ventilators, clapboard walls, veranda with balustraded balcony wrapping west/south/east (south porch reconstructed), single corbelled chimney. Photos viewed incl. 1898.

## Match decision

Chosen GERS `0fb88e12-f60f-45b9-8636-c24ce1e9747b` v1, score 30.5, dist 9.5 m,
area 152.2 m², sources OpenStreetMap, USGS Lidar.
nearest house-size footprint 9.5m, score 30.5, larger commercial neighbours rejected; identity_held assumptive nearest <=25m, footprint includes veranda so main block shrunk to documented 6.7x11m. Anchor = footprint ring vertex-mean (-112.090469, 33.456336),
never the NRHP point (-112.09048531199994, 33.456500162000054).

## Model / stages / palette / heights

1. Massing: explicit ranges in `sculpt.py` RANGES rooted in the footprint
   frame (u at 0°), true roof forms per range, intersecting where
   ranges meet; merged/oversize footprints shrunk as noted above.
2. Openings: flat dark strip-panels (accent [0.1, 0.14, 0.18, 1]) proud of modelled wall
   planes with pale trim backing, sub-panels ≤1.1 m, dense regular rhythm on
   primary and secondary elevations, no door/window overlap.
3. Refinement: documented porches/arcades as open colonnades, bands, steps,
   chimneys/dormers/signage only where documented (sign panels blank pale).

5. Judge fix (stage-5): west veranda return added so the porch wraps west/south/east, fish-scale gable strips on south and east gables, circular vents enlarged, corbelled chimney cap; assumptive-footprint cap unchanged. Wall colour encoded via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` so the wall material carries `baseColorFactor` = WALL.

Wall [0.88, 0.82, 0.7, 1] texture `clapboard`, roof [0.4, 0.34, 0.3, 1], accent dark glass
only. Heights eave 4.2 m / total 9.2 m from nomination
stories/form and photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow the documented rhythm. Mapillary
not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 91000544 (Arizona tranche az8-11, Maricopa)

Independent judge (did not sculpt). Evidence: nomination Section 7/desc cache-az8-11, Photos sheets in cache-az8-11/img, renders/sheets where present, README palette/match, sculpt.py RANGES/OPENINGS/EXTRAS, candidate.gltf materials.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied for assumptive/offset/merged/complex matches.

Scores: 4/3.5/3.5/2.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: assumptive nearest footprint (9.5 m, includes veranda) caps identity despite good Queen Anne silhouette
footprintProblem: none

## Critique
Steep cross-gables, wrap porch south/east, balcony, circular vents, chimney match Queen Anne evidence and render silhouette is convincing. West veranda return and fish-scale gable detail weak. Wall baseColorFactor absent, clapboard cream palette only approximated by pale texture.

## Regression / detail check
Openings in sculpt.py are regular repeated panels with consistent widths/heights and no door/window overlap in code; dark X forms in renders are panel triangulation, not irregular window shapes, so no window-regularity regression. Silhouette details checked against Section 7/photos (porch/turret/parapet/chimney/dormer/signage as applicable above); blank sign panels carry no invented lettering. No complexity added without evidence beyond the generic porch/band extras noted. Wall material in candidate.gltf has baseColorTexture with NO baseColorFactor in every tranche model, so README wall palette is not carried as a tint - scored under materials above.

## Re-judge — stage-5 (separate re-judge, az8-11)
Evidence: cache-az8-11 Section 7/desc + Photos sheets, stage-5 render vs stage-3, candidate.gltf == rounds/stage-5.gltf (hash-verified), wall baseColorFactor now encoded in stage-5 materials. Categories massing/roof, openings/bays, features, materials/color, footprint fit. Pass mean>=3.5, none<3, footprint>=3; identity caps applied.
Final scores: 4/3.5/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: assumptive nearest footprint (9.5 m, includes veranda) caps footprint fit below 3 despite pass-level mean
footprintProblem: none

Stage-5: west veranda return completes west/south/east wrap, fish-scale gable strips, enlarged circular vents, corbelled chimney cap; wall factor [0.88,0.82,0.70] cream clapboard encoded. Queen Anne cross-gable silhouette convincing vs photos, openings regular. HELD solely on footprint-fit bar/identity cap.
Regression/detail: stage-5 additions are evidence-based (no invented signage lettering; blank panels removed/medallions only where documented); window/opening panels remain regular in code/render, triangular facets are triangulation, not irregular openings; silhouette details (turret/rotunda/parapet/chimney/dormer/arcade) checked against Section 7/photos above.
