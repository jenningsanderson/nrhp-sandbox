---
nrhp_ref: '82000241'
name: Sidenfaden, William, House
state: idaho
county: ada
city: Boise
address: 906 Franklin St.
gers_id: a4c57932-3bee-444d-9b2d-2ff5a35be460
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.2005619
lat: 43.6213002
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000241.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000241.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000241
sculpt: sculpt.py
anchor:
  lon: -116.2005619
  lat: 43.6213002
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000028277f9cd50c5dc0cb0cc0ab8acf454073b8567bd80c5dc0fd8e972485cf45406f015768d60c5dc0c3f2e7db82cf4540cf712486d30c5dc09170106388cf454028277f9cd50c5dc0cb0cc0ab8acf4540
  bbox:
  - -116.200713
  - 43.621181
  - -116.2004104
  - 43.6214194
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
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

# 82000241 — Sidenfaden, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical; no stage-4).
Status held: stage-5 fix built, awaiting independent re-judge. Stage-3 judge scores in JUDGE.md; no stage-5 score claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"very large double-level brick- and stucco-veneer bungaloid house with a lateral ridgebeam and side-facing gables" cross-facade shed porch, centered overdoor gable, red brick first story, stucco/half-timber second, massive square porch posts, tall stone foundation. Photo view from west.

## Match decision

Chosen a4c57932 v2 dist0.5 area300m2 13.7x23.8m; very large house but outline merges rear outset/neighbour depth, inset with plinth. a5de7180 adjacent smaller outline rejected.
Anchor = footprint ring vertex-mean (-116.2005619, 43.6213002), never the NRHP point
(-116.20067397499997, 43.621295255000064).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone/brick walls
   meet shingle/stucco gables (roof material for shingle, never cream trim as wall).

Heights eave 6.8 m / total 9.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.54, 0.32, 0.24, 1], roof [0.45, 0.42, 0.38, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Half-timber strips shown as bands; rear kitchen/sleeping porch simplified.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 2.60 HELD, cap too-big): stucco/half-timber second story and side gables changed from dark roof material to wall material with half-timber bands/strips; centred overdoor gable rebuilt as a large wall dormer on the facade plane above the porch roof; massive square porch posts. Inset on demoted plinth retained. Candidate = stage-5; awaiting independent re-judge, no new score claimed.

## Judge reviews

# Judge — 82000241 Sidenfaden, William, House (stage-3)
Scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Stucco/half-timber second story renders as dark roof material and centred overdoor gable is a token dormer in the porch roof.
footprintProblem: too-big
Evidence: NPS/photo: very large double-level bungaloid, lateral ridge/side gables, cross-facade shed porch, centred overdoor gable, red brick first story, stucco/half-timber second, massive square porch posts, tall stone foundation. Render: brick lower, full-width porch and foundation band present, upper blank dark without half-timber, posts thin. Footprint 300 m2 merges rear depth; inset on plinth, cap too-big. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Stucco/half-timber second story renders as brick with black bands, losing the documented two-material facade
footprintProblem: too-big
Candidate verified byte-identical to rounds/stage-5.gltf and rendered z-buffered with wall texture (mean [0.52,0.30,0.23]) in +Z/-Z/+X/-X elevations and two isos; NPS text/photos checked against README/JUDGE evidence. Very large lateral-ridge bungaloid massing, side-facing gables, cross-facade shed porch on massive posts, centred overdoor gable, tall foundation and chimney are present. The rear outset reads as a tower-like block, half-timber is only banding, and the merged outline caps footprint fit at 2.
