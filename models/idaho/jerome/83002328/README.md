---
nrhp_ref: '83002328'
name: Ricketts, Julian T., House
state: idaho
county: jerome
city: Jerome
address: SE of Jerome
gers_id: 50baf3bb-d5a3-4431-90b1-45d82a6c76c8
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.4215536125
lat: 42.6806912625
eave_height_m: 3.3
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002328.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002328.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002328
sculpt: sculpt.py
anchor:
  lon: -114.4215536125
  lat: 42.6806912625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f13389d5fa9a5cc06c9d13d621574540262da6e3fb9a5cc0d1d84ddf21574540ea8722eefb9a5cc06157ee601f5745408cca3ca8fa9a5cc03ddd2f551f574540032c4da5fa9a5cc05505590520574540f195e590f99a5cc05b0a48fb1f574540f79ad486f99a5cc0369ebe5422574540fd5470d3fa9a5cc05a187d6022574540f13389d5fa9a5cc06c9d13d621574540
  bbox:
  - -114.4216266
  - 42.6806437
  - -114.4214799
  - 42.6807366
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002328 — Ricketts, Julian T., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1.5-story English cottage approx 44x30 ft, basement, steep shingled gable roof with intersecting gable offset right of front exposure, light gray stucco with half-timbering in gables above one-story stone walls, high narrow rear dormer, exterior stone/concrete-block chimney left gable wall, pair of double-hung windows centered in peak of each of three gables, varied double-hung/casement windows, centered round-top front door with round arch of dressed stone, large horizontal window left of door, pair of small windows right, corner casement pairs. Photo: view from east, cross gable right with half-timbering, arched door center.

## Match decision

Point-in-footprint; 12.0x10.3 m / 98 m2 outline vs documented 13.4x9.1 m, cross-gable plan compressed to outline (wrong-shape in detail). Chosen 50baf3bb-d5a3-4431-90b1-45d82a6c76c8 v4 score 90.0, dist 0.0 m,
area 98.3 m2, Overture release 2026-12-16.0. Anchor = footprint ring
vertex-mean (-114.4215536, 42.6806913), never the NRHP point
(-114.42158713599997, 42.68070474800004).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: documented-size blocks/roofs inset in the footprint where the
   outline is merged/oversize (frame u=east, v=north); no plinth filling.
2. Openings/features: documented bay rhythm, plain dark sash proud of walls
   on explicit outward normals, concrete lintel strips; no invented grids.
3. Refinement: bands, chimneys, porch/dormer/steps as documented;
   lettering not modelled.

Heights eave 3.3 m / total 7.0 m from documented dimensions
and photo proportion. Wall [0.33, 0.28, 0.23, 1], roof [0.36, 0.33, 0.3, 1],
accent [0.10, 0.14, 0.18, 1], texture stone (baseColorFactor white/default,
texture carries wall color).
Gaps: Half-timbering suggested by trim gable material only, no invented timber grid; rear dormer plain.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 83002328

Independent stage-3 judge (did not sculpt this model). Rendered
`rounds/stage-3.gltf` at four azimuths (45/135/225/315 degrees) with a
z-buffered renderer and compared against nomination Section 7 text and
Photos sheet in cache-tranche2-22, plus the match record in README.md.
Wall texture is not shown by the renderer; materials scored from glTF
material/texture assignments. Pass bar: mean>=3.5, no category<3,
footprint fit>=3; too-big/too-small/unsure-match/wrong-shape/wrong-building
cap footprint fit below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 4/3/2/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Point-in-footprint outline (12.0x10.3 m) compresses the documented 44x30 ft cross-gable plan; identity features are missing: no half-timbering in the light-gray stucco gables and the round-topped front door/arch renders rectangular.
footprintProblem: wrong-shape

Steep intersecting gables, exterior chimney and varied openings give the English-cottage massing of the east photo, but gable window pairs render as singles, the rear dormer is malformed, and stucco/timber materials are not differentiated.

Fix round (stage-5): half-timbering added to east and south stucco gables (dark verticals + rail), round-topped front door given semicircular arch fan with dressed-stone trim ring, gable windows paired, rear dormer rooted/resized, roof darkened.

Final scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Outline/model plan (about 11.9x12.8 m) still compresses and deepens the documented 44x30 ft cross-gable plan, capping footprint fit; east gable window remains a single wide pane.
footprintProblem: wrong-shape

Re-judged candidate.gltf against Section 7 and the east photo: half-timbering is now visible on east and south stucco gables, the round-topped front door has a semicircular arch fan with trim ring, north gable windows are paired, and roof is darkened, so the fix landed. Timber pattern is a crude cross, stucco reads warm beige trim tint rather than light gray, and the rear dormer is a boxy cap; wrong-shape footprint cap stands.
