---
nrhp_ref: '82000229'
name: Neitzel, H. R., House
state: idaho
county: ada
city: Boise
address: 705 N. 9th St.
gers_id: de14d633-72c7-4aea-a7ce-5416d3e00a0f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.2002905
lat: 43.6211325
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000229.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000229.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000229
sculpt: sculpt.py
anchor:
  lon: -116.2002905
  lat: 43.6211325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007097fdbad30c5dc01ea67d737fcf4540653733fad10c5dc02b8881ae7dcf454019028063cf0c5dc07555a01683cf454024624a24d10c5dc069739cdb84cf45407097fdbad30c5dc01ea67d737fcf4540
  bbox:
  - -116.200423
  - 43.621023
  - -116.200158
  - 43.621242
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000229 — Neitzel, H. R., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical; no stage-4).
Status held: stage-5 fix built, awaiting independent re-judge. Stage-3 judge scores in JUDGE.md; no stage-5 score claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"primarily two-story house of rock-faced, random coursed stone; the lateral block has a steeply pitched, laterally oriented hip-and-ridge roof with a large stucco and fictive half-timber gable at left front and a small gabled roof dormer at right front" centered overdoor gable, enclosed porch north, garage right rear. Photo view from east-southeast.

## Match decision

Chosen de14d633 v2 dist3.3 area233m2 22.2x10.6m; outline merges house with rear garage/porch, so documented house inset with demoted plinth. 8224089b/7c1548ae neighbours rejected.
Anchor = footprint ring vertex-mean (-116.2002905, 43.6211325), never the NRHP point
(-116.20018063099997, 43.62111172400006).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 55° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone/brick walls
   meet shingle/stucco gables (roof material for shingle, never cream trim as wall).

Heights eave 6.6 m / total 10.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.58, 0.5, 0.42, 1], roof [0.44, 0.41, 0.37, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Half-timber pattern shown only as gable massing/bands; garage demoted to plinth.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 2.60 HELD, cap too-big): large stucco/half-timber left-front gable brought proud of the facade as a real wall dormer with dark half-timber bands/strips and a larger pale-framed window; hip-and-ridge roof steepened to the documented total height; overdoor porch widened with stronger columns; rear enclosed porch fenestrated. Inset on demoted plinth retained. Candidate = stage-5; awaiting independent re-judge, no new score claimed.

## Judge reviews

# Judge — 82000229 Neitzel, H. R., House (stage-3)
Scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Large stucco/half-timber left-front gable is absent as a readable feature and the steep hip-and-ridge roof is modelled too low/flat.
footprintProblem: too-big
Evidence: NPS/photo: two-story rock-faced stone, steep lateral hip-and-ridge roof, large stucco/fictive half-timber gable left front, small gabled dormer right front, centred overdoor gable, enclosed north porch/garage. Render: stone mass and small dormer/overdoor present, but left dormer/gable sunk without half-timber/stucco contrast. Footprint 233 m2 merges garage/porch; house inset on plinth, cap too-big. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 2/3/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Large stucco/half-timber front gable is not readable, leaving a dark outlined opening floating in the hip roof
footprintProblem: too-big
Candidate verified byte-identical to rounds/stage-5.gltf and rendered z-buffered with wall texture (mean [0.57,0.49,0.43]) in +Z/-Z/+X/-X elevations and two isos; NPS text/photos checked against README/JUDGE evidence. Stone texture, two-story lateral block, centred entry and regular casement rhythm are present. The steep hip-and-ridge roof reads low, the small right dormer is a slit, the overdoor gable is a token pediment, and the merged garage/porch outline with demoted plinth caps footprint fit at 2.
