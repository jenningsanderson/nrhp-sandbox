---
nrhp_ref: '82000224'
name: Mickle, Willis, House
state: idaho
county: ada
city: Boise
address: 1415 N. 8th St.
gers_id: d63d7227-12c6-46f8-83d4-93690fa37022
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.197861
lat: 43.627209
eave_height_m: 3.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000224.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000224.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000224
sculpt: sculpt.py
anchor:
  lon: -116.197861
  lat: 43.627209
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007fa4880cab0c5dc0e294b9f946d04540336fd575a80c5dc0e294b9f946d04540336fd575a80c5dc0e02c25cb49d045407fa4880cab0c5dc0e02c25cb49d045407fa4880cab0c5dc0e294b9f946d04540
  bbox:
  - -116.19794
  - 43.627166
  - -116.197782
  - 43.627252
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000224 — Mickle, Willis, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical; no stage-4).
Status held: stage-5 fix built, awaiting independent re-judge. Stage-3 judge scores in JUDGE.md; no stage-5 score claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"one-and-a-half-story cottage" "large gabled wall dormer at upper left and an outset hip-and-ridge porch at lower right" "very large side-facing gable" "main story is rock-faced Boise stone. The upper story and low porch walls are shingled". Photo view from northeast.

## Match decision

Chosen d63d7227 v1 dist4.2 area121m2 12.7x9.5m, centroid latitude matches published house coordinate; a92e2f37 (12.0x5.4m, too narrow for boxy plan) and 52f00067 south neighbour rejected.
Anchor = footprint ring vertex-mean (-116.197861, 43.627209), never the NRHP point
(-116.19786969999996, 43.62712830500004).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone/brick walls
   meet shingle/stucco gables (roof material for shingle, never cream trim as wall).

Heights eave 3.4 m / total 8.2 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.62, 0.55, 0.45, 1], roof [0.45, 0.42, 0.38, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: North outset bay simplified; rear unseen.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 3.00 HELD, footprint none): large side gables changed from dark roof material to wall material with shingle-course bands; wall dormer brought proud of the east wall, enlarged, window shortened with an oculus disc above; north bay deepened to 0.9 m with a bay window by insetting the main depth; porch columns/entablature strengthened. Candidate = stage-5; awaiting independent re-judge, no new score claimed.

## Judge reviews

# Judge — 82000224 Mickle, Willis, House (stage-3)
Scores: 3/3/3/2/4 = 3.00
Verdict: HELD
Largest discrepancy: Shingled upper story, wall dormer and very large side gable are rendered in dark roof material and merge into a blank roof slope.
footprintProblem: none
Evidence: NPS/photo: 1.5-story stone cottage, large gabled wall dormer upper left with oculus, outset hip porch lower right, very large side-facing shingled gable, stone main story. Render: stone lower story, porch and dormer present and footprint fit close (121 m2), but dormer is small/sunk, oculus absent, side gable blank dark with single window, north bay only 0.35 m deep. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 3/3/3/2/3 = 2.80
Verdict: HELD
Largest discrepancy: Shingled upper story, side gable and wall dormer render in the same stone texture as the Boise-stone main story
footprintProblem: none
Candidate verified byte-identical to rounds/stage-5.gltf and rendered z-buffered with wall texture (mean [0.61,0.54,0.44]) in +Z/-Z/+X/-X elevations and two isos; NPS text/photos checked against README/JUDGE evidence. Boxy one-and-a-half-story massing, very large side-facing gable, offset front wall dormer with oculus and outset porch on posts match the nomination in outline. The porch lacks its low shingled walls, the dormer light is an oversized square, and stone texture swallows the half-octagon/diamond shingle work, capping materials.
