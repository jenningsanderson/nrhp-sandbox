---
nrhp_ref: '87001882'
name: King's Rest Hotel Motor Court
state: arizona
county: maricopa
city: Phoenix
address: 801 S. Seventeenth Ave.
gers_id: 74df652d-9c26-431d-a9f5-98bc59c6e3de
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0954124
lat: 33.43935028
eave_height_m: 3.6
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001882.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001882.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001882
sculpt: sculpt.py
anchor:
  lon: -112.0954124
  lat: 33.43935028
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000062049ec51c065cc076eff2be3bb840400b1060ec18065cc0c4e85ecc3bb84040ca4ee4ee18065cc0515557f43db84040eba28dc81c065cc0991bc2e73db8404062049ec51c065cc076eff2be3bb84040
  bbox:
  - -112.0955068
  - 33.4393233
  - -112.0952712
  - 33.4393907
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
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

# 87001882 — King's Rest Hotel Motor Court

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings),
`stage-3.gltf` (+refinement), `stage-5.gltf` (judge fix, = candidate). Status held: awaiting independent
judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story Mediterranean motor court: white stucco, red mission-tile gable roofs, arched doors/windows, octagonal turrets on cottages facing Seventeenth Ave. Photos 1-2 viewed; complex of 18 contributing buildings, this is the footprint-matched range only.

## Match decision

Chosen GERS `74df652d-9c26-431d-a9f5-98bc59c6e3de` v1, score 39.6, dist 0.4 m,
area 158.9 m², sources OpenStreetMap, USGS Lidar.
score 39.6, dist 0.4m, nearest range of the court complex; identity_held: complex, other cottages/office not modelled. Anchor = footprint ring vertex-mean (-112.095412, 33.439350),
never the NRHP point (-112.09543396599997, 33.43932015100006).

## Model / stages / palette / heights

1. Massing: explicit ranges in `sculpt.py` RANGES rooted in the footprint
   frame (u at 0°), true roof forms per range, intersecting where
   ranges meet; merged/oversize footprints shrunk as noted above.
2. Openings: flat dark strip-panels (accent [0.1, 0.14, 0.18, 1]) proud of modelled wall
   planes with pale trim backing, sub-panels ≤1.1 m, dense regular rhythm on
   primary and secondary elevations, no door/window overlap.
3. Refinement: documented porches/arcades as open colonnades, bands, steps,
   chimneys/dormers/signage only where documented (sign panels blank pale).

5. Judge fix (stage-5): octagonal turret freed at west end (full-height, cone cap, arched lights) and long range split into three separate gabled cottage ranges with gaps, all within the footprint; complex remainder still unmodelled. Wall colour encoded via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` so the wall material carries `baseColorFactor` = WALL.

Wall [0.92, 0.88, 0.8, 1] texture `stucco`, roof [0.62, 0.28, 0.18, 1], accent dark glass
only. Heights eave 3.6 m / total 5.2 m from nomination
stories/form and photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow the documented rhythm. Mapillary
not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 87001882 (Arizona tranche az8-11, Maricopa)

Independent judge (did not sculpt). Evidence: nomination Section 7/desc cache-az8-11, Photos sheets in cache-az8-11/img, renders/sheets where present, README palette/match, sculpt.py RANGES/OPENINGS/EXTRAS, candidate.gltf materials.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied for assumptive/offset/merged/complex matches.

Scores: 3/3.5/2.5/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: only one range of the 18-building motor-court complex is modelled and its octagonal turret is buried inside that range, not readable in render
footprintProblem: complex

## Critique
Section 7/photos: one-story Mediterranean court, white stucco, red mission tile, arched openings, octagonal turrets facing Seventeenth Ave. Long gabled range and 7 regular arched south openings capture one cottage range; office/other cottages absent, turret cylinder/cone at (-7,0.7) sits inside range. Wall material has baseColorTexture but no baseColorFactor; pale texture happens to suit white stucco and roof tile colour is present.

## Regression / detail check
Openings in sculpt.py are regular repeated panels with consistent widths/heights and no door/window overlap in code; dark X forms in renders are panel triangulation, not irregular window shapes, so no window-regularity regression. Silhouette details checked against Section 7/photos (porch/turret/parapet/chimney/dormer/signage as applicable above); blank sign panels carry no invented lettering. No complexity added without evidence beyond the generic porch/band extras noted. Wall material in candidate.gltf has baseColorTexture with NO baseColorFactor in every tranche model, so README wall palette is not carried as a tint - scored under materials above.

## Re-judge — stage-5 (separate re-judge, az8-11)
Evidence: cache-az8-11 Section 7/desc + Photos sheets, stage-5 render vs stage-3, candidate.gltf == rounds/stage-5.gltf (hash-verified), wall baseColorFactor now encoded in stage-5 materials. Categories massing/roof, openings/bays, features, materials/color, footprint fit. Pass mean>=3.5, none<3, footprint>=3; identity caps applied.
Final scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: only a fragment of the 18-building motor-court complex is modelled; freed octagonal turret still barely reads at the range end in stage-5 render
footprintProblem: complex

Stage-5 vs stage-3: three gabled cottage ranges/turret attempted and wall baseColorFactor [0.92,0.88,0.80] now encodes white stucco against red mission tile; render still reads largely as one long range with turret cap peeking at west end. Arched openings regular. Complex incompleteness caps footprint fit.
Regression/detail: stage-5 additions are evidence-based (no invented signage lettering; blank panels removed/medallions only where documented); window/opening panels remain regular in code/render, triangular facets are triangulation, not irregular openings; silhouette details (turret/rotunda/parapet/chimney/dormer/arcade) checked against Section 7/photos above.
