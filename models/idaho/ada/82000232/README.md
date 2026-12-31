---
nrhp_ref: '82000232'
name: Paynton, Charles, House
state: idaho
county: ada
city: Boise
address: 1213 N. 8th St.
gers_id: c799eef2-7090-4758-b9ea-f6fbf060f8e7
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.197853
lat: 43.6252635
eave_height_m: 3.8
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000232.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000232.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000232
sculpt: sculpt.py
anchor:
  lon: -116.197853
  lat: 43.6252635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000eba86a82a80c5dc0fcfb8c0b07d04540eba86a82a80c5dc0efe53e390ad04540438cd7bcaa0c5dc0efe53e390ad04540438cd7bcaa0c5dc0fcfb8c0b07d04540eba86a82a80c5dc0fcfb8c0b07d04540
  bbox:
  - -116.197921
  - 43.625215
  - -116.197785
  - 43.625312
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000232 — Paynton, Charles, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical; no stage-4).
Status held: stage-5 fix built, awaiting independent re-judge. Stage-3 judge scores in JUDGE.md; no stage-5 score claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"early shingled colonial style house with broad shingle-sided gables over a lower story sided with shiplap" "gabled roof has a laterally running ridgebeam, and a gabled dormer is centered in front" beveled bay left, open corner porch under roof, triple front windows. Photo view from northeast.

## Match decision

Chosen c799eef2 v1 dist1.7 area118m2 11.0x10.8m; e4ba810e north neighbour and small rear outlines rejected.
Anchor = footprint ring vertex-mean (-116.197853, 43.6252635), never the NRHP point
(-116.19789362999995, 43.62532764900004).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone/brick walls
   meet shingle/stucco gables (roof material for shingle, never cream trim as wall).

Heights eave 3.8 m / total 8.4 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.82, 0.78, 0.68, 1], roof [0.45, 0.42, 0.38, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Sleeping porch at rear simplified.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 3.20 HELD, footprint none): broad shingle gables changed from dark roof material to wall material with shingle-course bands; centred dormer enlarged/proud; north bay deepened to 0.95 m with bay window; open corner porch roof raised to meet the main eave with fascia, low rail and stronger columns so it reads under the roof. Candidate = stage-5; awaiting independent re-judge, no new score claimed.

## Judge reviews

# Judge — 82000232 Paynton, Charles, House (stage-3)
Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Broad shingle-sided gables and centred dormer merge into the dark roof; open corner porch under the roof is weakly read.
footprintProblem: none
Evidence: NPS/photo: shingled colonial, lateral ridge, broad shingle gables over shiplap lower story, centred gabled dormer, beveled bay left, triple front windows, open corner porch confined under roof. Render: clapboard lower, triple windows, dormer and porch present, footprint 118 m2 fit close, but gable/dormer shingle contrast lost and porch is a shed appendage rather than under main roof. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Beveled side bay and rear sleeping porch are barely readable and shingle gables share the shiplap siding texture
footprintProblem: none
Candidate verified byte-identical to rounds/stage-5.gltf and rendered z-buffered with wall texture (mean [0.77,0.72,0.64]) in +Z/-Z/+X/-X elevations and two isos; NPS text/photos checked against README/JUDGE evidence. Laterally-ridged gabled massing, centred front dormer, triple front windows, corner porch under the roof on posts, pent-eave bands on the gables and chimney match the photo. Openings are plain squares and the fancy-cut shingle banks are not distinguished from shiplap, keeping openings and materials at 3.

## Final re-judge (stage-6)
Final scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Cream secondary gables/dormer are plain untextured panels, so the fancy-cut/square-cut shingle banks and beveled side bay remain weakly expressed
footprintProblem: none
Candidate verified byte-identical to rounds/stage-6.gltf (sha256 7c34e0fb...) and rendered z-buffered with wall texture (mean [0.77,0.72,0.64]) in +Z/-Z/+X/-X elevations and two isos; NPS text/photos checked against README/JUDGE evidence. Stage-6 two-material split verified: broad gables, centred dormer, shingled porch frieze and rear sleeping porch now read as the cream secondary material (trim [0.88,0.83,0.72]) against the shiplap-textured lower story and dark roof, with pent-eave/shingle-course bands, documented vertical gable slots, triple front windows, corner porch on posts and chimney matching the northeast photo. Openings stay plain oversized squares, the cream faces carry no shingle texture, and the plinth slab extends beyond the close 11.07x10.8 m footprint fit, capping openings, materials and footprint fit at 3. Mean below the 3.5 pass threshold; ships held with quality noted.
