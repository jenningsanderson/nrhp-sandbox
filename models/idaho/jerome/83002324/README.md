---
nrhp_ref: '83002324'
name: Cooke, E. V., House
state: idaho
county: jerome
city: Jerome
address: NE of Jerome
gers_id: fa75e363-dc3b-4818-bfdf-c0c10d075b74
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.4717004125
lat: 42.75509145
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002324.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002324.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002324
sculpt: sculpt.py
anchor:
  lon: -114.4717004125
  lat: 42.75509145
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d67e219a2f9e5cc05793a7aca660454083273e882e9e5cc069d086b2a660454053a3a1902e9e5cc0cd5b751daa604540e759a4e4309e5cc0a9e1b611aa604540a07c30df309e5cc0754af6bea7604540bdbdb55d329e5cc0a4ce92b6a7604540cee38b51329e5cc0e240a3cfa26045403ba352912f9e5cc0c4f9e5dda2604540d67e219a2f9e5cc05793a7aca6604540
  bbox:
  - -114.4718241
  - 42.7549686
  - -114.4715901
  - 42.7551915
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002324 — Cooke, E. V., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1.5-story bungalow approx 38x40 ft with basement, lateral shingled gable roof, exposed rafters, gable dormer centered on facade roof above full inset 10-ft porch, shed dormer centered rear, clapboard gables/dormers painted light yellow, facade porch low stone walls with raised piers and four square white posts, centered front door flanked by four-window panels, concrete lintels/lug sills, brick chimney left front roof and higher stone chimney left rear, inset corner porch right rear enclosed. Photo: view from southwest.

## Match decision

Nearest outline 6.3 m away is a 338 m2 merged farmstead outline (19.2x24.7 m); documented 11.6x12.2 m house inset offset west toward NRHP point, remainder not filled. Chosen fa75e363-dc3b-4818-bfdf-c0c10d075b74 v4 score 33.7, dist 6.3 m,
area 338.0 m2, Overture release 2026-12-16.0. Anchor = footprint ring
vertex-mean (-114.4717004, 42.7550915), never the NRHP point
(-114.47190087499996, 42.755125314000054).
footprintProblem: merged

## Model / stages / palette / heights

1. Massing: documented-size blocks/roofs inset in the footprint where the
   outline is merged/oversize (frame u=east, v=north); no plinth filling.
2. Openings/features: documented bay rhythm, plain dark sash proud of walls
   on explicit outward normals, concrete lintel strips; no invented grids.
3. Refinement: bands, chimneys, porch/dormer/steps as documented;
   lettering not modelled.

Heights eave 3.6 m / total 6.8 m from documented dimensions
and photo proportion. Wall [0.42, 0.35, 0.27, 1], roof [0.31, 0.28, 0.25, 1],
accent [0.10, 0.14, 0.18, 1], texture stone (baseColorFactor white/default,
texture carries wall color).
Gaps: Inset position within merged outline approximate; rear corner porch simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 83002324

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

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Chosen outline is a 338 m2 merged farmstead polygon (19.2x24.7 m) versus the documented 38x40 ft house, so inset position is approximate and footprint fit is capped; rear shed dormer renders as a flat floating cap and both chimneys are oversized.
footprintProblem: too-big

Lateral gable, centred front gable dormer, full inset porch on four posts with low stone walls, and two chimneys match the southwest photo in broad form; light-yellow clapboard gables/dormers are not clearly differentiated.

Fix round (stage-5): rear shed dormer rooted (cheeks extended down into roof slope, windows resized), both chimneys narrowed/lowered, merged-farmstead remainder east of house demoted to 0.4 m plinth; documented house inset unchanged.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Eastern merged-farmstead plinth dominates plan (about 68 m2 slab-only vs 169 m2 building, extent 18.2x13.8 m vs documented 38x40 ft house), capping footprint fit.
footprintProblem: too-big

Re-judged candidate.gltf against Section 7 and the southwest photo: rear shed dormer is rooted with a visible north face and both chimneys are narrowed/lowered, so the fix landed in part, though the dormer still reads as a boxy cap from east/west and the inset porch low stone walls are weak. The demoted eastern slab is too large a share of plan to lift the too-big cap.
