---
nrhp_ref: '83002334'
name: Lee, J.O., Honey House
state: idaho
county: jerome
city: Jerome
address: 5th Ave., E.
gers_id: 6e1402b6-eaf7-468f-b26a-488669a7d151
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.51419705
lat: 42.729185725
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002334.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002334.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002334
sculpt: sculpt.py
anchor:
  lon: -114.51419705
  lat: 42.729185725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002a487da3e7a05cc06a616067545d4540b90265aee7a05cc0748de090575d45406571ff91e9a05cc027947483575d4540d6b61787e9a05cc087a81d59545d45402a487da3e7a05cc06a616067545d4540
  bbox:
  - -114.514256
  - 42.7291366
  - -114.5141381
  - 42.7292348
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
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

# 83002334 — Lee, J.O., Honey House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

High one-story approx 20x35 ft building, composition-shingled hipped roof, concrete water course continuous around forming lintels for high basement windows, front on longer dimension, panel of four double-hung windows offset right of front wall with continuous concrete sill, high redwood deck with steps to front door offset left, rubble walls, frame shed addition approx 12x16 ft offset right on rear wall, placed at back of lot next to J.O. Lee house. Photo: view from south, four-window panel right, deck left.

## Match decision

Nearest footprint 13.1 m from point, 9.7x10.9 m / 101 m2 vs documented 6.1x10.7 m + rear addition; documented massing inset, distinct from Lee house footprint to the east (duplicate-GERS check: separate). Chosen 6e1402b6-eaf7-468f-b26a-488669a7d151 v4 score 26.9, dist 13.1 m,
area 100.7 m2, Overture release 2026-12-16.0. Anchor = footprint ring
vertex-mean (-114.5141971, 42.7291857), never the NRHP point
(-114.51399979599995, 42.72907824300006).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: documented-size blocks/roofs inset in the footprint where the
   outline is merged/oversize (frame u=east, v=north); no plinth filling.
2. Openings/features: documented bay rhythm, plain dark sash proud of walls
   on explicit outward normals, concrete lintel strips; no invented grids.
3. Refinement: bands, chimneys, porch/dormer/steps as documented;
   lettering not modelled.

Heights eave 3.4 m / total 5.6 m from documented dimensions
and photo proportion. Wall [0.32, 0.27, 0.22, 1], roof [0.35, 0.32, 0.29, 1],
accent [0.10, 0.14, 0.18, 1], texture stone (baseColorFactor white/default,
texture carries wall color).
Gaps: Deck simplified; rear addition plain.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 83002334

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

Scores: 3/4/2/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Outline (9.7x10.9 m, 101 m2, 13.1 m away) is larger than the documented 20x35 ft building plus rear shed addition, so placement is approximate; the high redwood deck with steps renders as a miniature table-like platform.
footprintProblem: too-big

Hipped roof, front four-window panel offset right, door offset left, basement windows and rear shed addition match Section 7 and the south photo; continuous concrete watercourse/sill character is weak and the hip reads as a flat slab.

Fix round (stage-5): high redwood deck rebuilt at scale (larger platform, four posts, three entrance steps, rails), hip roof steepened/raised, continuous concrete watercourse band strengthened with continuous sill under four-window panel.

Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Model (11.5x12.2 m) fills/exceeds the 9.7x10.9 m outline 13.1 m from the point versus documented 20x35 ft building plus rear shed, capping footprint fit; steepened hip now reads too steep against the south photo.
footprintProblem: too-big

Re-judged candidate.gltf against Section 7 and the south photo: high deck is rebuilt at scale with posts, steps and rails, continuous concrete watercourse band and sill under the four-window panel are visible, and the four-window panel/door offset match well. The deck bridge floats thin from east/west, the watercourse cuts across the tall panel windows, rear addition is a blank beige block, and no inset/plinth work lifts the too-big cap.
