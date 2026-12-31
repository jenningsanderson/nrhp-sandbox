---
nrhp_ref: '83002337'
name: Laughlin, Ben, Water Tank House-Garage
state: idaho
county: jerome
city: Jerome
address: E of Jerome
gers_id: 035c201a-6a3e-4827-9dc6-884c792a8ff4
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.38608215
lat: 42.6747416
eave_height_m: 2.9
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002337.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002337.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002337
sculpt: sculpt.py
anchor:
  lon: -114.38608215
  lat: 42.6747416
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b598e9a8b4985cc09a081b9e5e564540afd2dd75b6985cc0e70187ab5e5645402c50e67ab6985cc09537763f5d5645403216f2adb4985cc0473e0a325d564540b598e9a8b4985cc09a081b9e5e564540
  bbox:
  - -114.3861377
  - 42.6747191
  - -114.3860266
  - 42.6747641
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002337 — Laughlin, Ben, Water Tank House-Garage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Continuous facade approx 26 ft: left low one-story garage approx 18 ft long, shallow shingled gable roof, garage about 15 ft wide at rear extending about 9 ft beyond rear wall of tank house, double X-framed wooden garage door full height offset right of garage front, horizontal planks in gable; right approx 9-ft-square water tank house approx 16 ft tall, shingled pyramidal roof, centered horizontal casement just below midpoint of facade with flush concrete lintel, door to tank chamber inside garage. Photo: view from east, garage left with X door, stone tank tower right.

## Match decision

Size-convergent candidate chosen over nearer merged outline: 9.0x5.0 m / 43 m2 at 16.6 m matches documented 7.9 m facade + garage depth, vs 396 m2 merged outline 9.5 m away rejected as farmstead fabric. Identity flagged unsure-match; facade orientation approximate. Chosen 035c201a-6a3e-4827-9dc6-884c792a8ff4 v4 score 23.4, dist 16.6 m,
area 43.2 m2, Overture release 2026-12-16.0. Anchor = footprint ring
vertex-mean (-114.3860821, 42.6747416), never the NRHP point
(-114.38583618499996, 42.674671198000055).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: documented-size blocks/roofs inset in the footprint where the
   outline is merged/oversize (frame u=east, v=north); no plinth filling.
2. Openings/features: documented bay rhythm, plain dark sash proud of walls
   on explicit outward normals, concrete lintel strips; no invented grids.
3. Refinement: bands, chimneys, porch/dormer/steps as documented;
   lettering not modelled.

Heights eave 2.9 m / total 5.6 m from documented dimensions
and photo proportion. Wall [0.3, 0.26, 0.21, 1], roof [0.33, 0.3, 0.27, 1],
accent [0.10, 0.14, 0.18, 1], texture stone (baseColorFactor white/default,
texture carries wall color).
Gaps: X-bracing on garage door not modelled as invented grid (plain door panel); orientation approximate.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 83002337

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

Scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Identity is unproven: a size-convergent 9.0x5.0 m outline 16.6 m away was chosen over a nearer merged outline, capping footprint fit; the full-height X-framed garage door renders as a plain panel and the tank house pyramidal roof reads nearly flat.
footprintProblem: unsure-match

Garage-plus-tank-tower continuous facade, garage gable, tall square tank house and centred horizontal casement follow the east photo; facade orientation remains approximate.

Fix round: none applied — cap is identity-based (unsure-match, size-convergent outline chosen over nearer merged outline); model left unchanged per identity-cap rule, no stage-5.
