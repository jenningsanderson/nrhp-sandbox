---
nrhp_ref: '82000239'
name: Schmelzel, H. A., House
state: idaho
county: ada
city: Boise
address: 615 W. Hays St.
gers_id: 01f62a09-b364-4a67-b89a-546d01c49168
overture_version: 2
status: finished
held_reason: null
lon: -116.196867425
lat: 43.619937425
eave_height_m: 3.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000239.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000239.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000239
sculpt: sculpt.py
anchor:
  lon: -116.196867425
  lat: 43.619937425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001dee7e70990c5dc006f357c85ccf45400af0822d9b0c5dc04f0dea1159cf4540b1c45e83990c5dc0339e526f57cf4540fa62efc5970c5dc07e4397265bcf45401dee7e70990c5dc006f357c85ccf4540
  bbox:
  - -116.1969713
  - 43.6198558
  - -116.1967635
  - 43.620019
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000239 — Schmelzel, H. A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical; no stage-4).
Status held: stage-5 fix built, awaiting independent re-judge. Stage-3 judge scores in JUDGE.md; no stage-5 score claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"one-and-one-half-story stone house" "roof has a single large front-facing gable, and the plan is rectangular" dining bay and rear porch outset, right front corner inset with entry porch around corner on slender Tuscan columns tripled at corners, stone body vs shingled porch/gables. Photo view from northeast.

## Match decision

Point-in 01f62a09 v2 score90 dist0 area150m2 10.0x15.4m; 9e33a996/e8de7710 neighbours rejected.
Anchor = footprint ring vertex-mean (-116.196867425, 43.619937425), never the NRHP point
(-116.19684883999997, 43.620007885000064).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone/brick walls
   meet shingle/stucco gables (roof material for shingle, never cream trim as wall).

Heights eave 3.8 m / total 8.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.6, 0.52, 0.42, 1], roof [0.45, 0.42, 0.38, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Mantel windows and rear porch simplified.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 3.00 HELD, footprint none): large front shingled gable changed from dark roof material to wall material with shingle-course bands and mantel shelves under the gable windows; main depth extended to fill the rectangular footprint; corner porch columns tripled at the corner. Candidate = stage-5; awaiting independent re-judge, no new score claimed.

## Judge reviews

# Judge — 82000239 Schmelzel, H. A., House (stage-3)
Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Large front-facing shingled gable renders dark and blank, losing contrast with stone body; model depth underfills footprint.
footprintProblem: none
Evidence: NPS/photo: 1.5-story stone house, single large front gable, rectangular plan, dining bay/rear porch outset, right-front inset corner with wrap entry porch on tripled Tuscan columns, shingled porch/gables vs stone. Render: stone lower, gable pair, corner porch and bay present, but gable/porch shingle contrast lost, mantel windows absent, extent ~9.8x12 m vs 150 m2 footprint. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 4/3/3/2/4 = 3.20
Verdict: HELD
Largest discrepancy: Square-shingled front gable and porch walls render in the same brown stone texture as the random-coursed stone body
footprintProblem: none
Candidate verified byte-identical to rounds/stage-5.gltf and rendered z-buffered with wall texture (mean [0.59,0.51,0.41]) in +Z/-Z/+X/-X elevations and two isos; NPS text/photos checked against README/JUDGE evidence. Large front-facing gable with paired attic windows, corner entry porch wrapping on slender columns, side gabled dormer, stone chimney and rectangular plan match the NPS photo. The dining bay and mantel windows are weak, and the lost stone-versus-shingle contrast caps materials at 2.

## Final re-judge (stage-6)
Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Square-shingled front gable, dormer and porch walls are plain cream panels without shingle texture, and the wrap porch columns do not read as tripled at the corners
footprintProblem: none
Candidate verified byte-identical to rounds/stage-6.gltf (sha256 8e156f5c...) and rendered z-buffered with wall texture (mean [0.59,0.51,0.41]) in +Z/-Z/+X/-X elevations and two isos; NPS text/photos checked against README/JUDGE evidence. Stage-6 two-material split verified: large front-facing gable, side gabled dormer and porch-wall panels now read as the cream secondary material (trim [0.88,0.83,0.72]) with roof-material course bands against the ashlar-textured random-coursed stone body, restoring the documented stone-versus-shingle contrast; paired gable windows with small square light above, square mantel windows flanking the stone chimney, deepened tent-roofed dining bay and corner entry porch wrapping on slender columns match the northeast photo. Plain glazing and untextured cream cap openings and materials at 3, but no category is below 3 and footprint fit is 4, so the recognisable stone cottage passes.
