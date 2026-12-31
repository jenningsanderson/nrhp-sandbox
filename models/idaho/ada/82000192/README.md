---
nrhp_ref: '82000192'
name: Dr. James Davies House
state: idaho
county: ada
city: Boise
address: 1107 W. Washington St.
gers_id: 82b63f3e-190a-4db5-956c-c1b9140655d2
overture_version: 2
status: finished
held_reason: null
lon: -116.203879625
lat: 43.621225525
eave_height_m: 3.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000192.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000192.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000192
sculpt: sculpt.py
anchor:
  lon: -116.203879625
  lat: 43.621225525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000001964b990a0d5dc0aa622afd84cf4540caa7c7b60c0d5dc0f1ac93e986cf454088b201220e0d5dc04c8e3ba583cf4540cac16c020c0d5dc09a03a9b981cf454001964b990a0d5dc0aa622afd84cf4540
  bbox:
  - -116.2039876
  - 43.6211464
  - -116.2037719
  - 43.6213047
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

# 82000192 — Dr. James Davies House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"shingled colonial house, roof falls from lateral ridgebeam in broad unflared gambrel covering entire floor space except beneath large centered gabled dormer, cross-facade porch inset under roof with massive stone corner pillars and turned Tuscan columns, beveled side bay at right front, dormer with pediment-like gable and tripartite curved bay, large side gambrel gables flared at bases with pairs of sash windows and fanlights, shaped shingles (photo from northeast)"

## Match decision

Nearest outline 13.0x13.8 m converging with gambrel house plus inset porch; Washington Apartments candidate rejected as named neighbour.
Chosen GERS 82b63f3e-190a-4db5-956c-c1b9140655d2 v2 score 33.6 dist 6.4 m
area 159.9 m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean (-116.203879625, 43.621225525), never the NRHP point
(-116.20389562799994, 43.62136274100004).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination; documented size
   inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat
   sash, dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled.

Heights eave 3.6 m / total 8.8 m from documented dimensions
where given and photo proportion. Wall [0.64, 0.56, 0.45, 1], roof [0.38, 0.33, 0.28, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor
left white/absent so the texture carries the colour.
Gaps: Sunburst bay glazing modelled plain (no invented grids); balcony notch right of dormer simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 1/3/2/3/3 = 2.4
Verdict: HELD
Largest discrepancy: gambrel roof geometry is broken into flying shards/spikes in every elevation and iso view
footprintProblem: wrong-shape
Porch pillars, dormer and beveled bay are hinted, but the broad gambrel covering the house does not form a coherent roof; large triangular planes project beyond the walls, so massing fails against text and photo despite a converging outline.
Fix round (stage-5): gambrel roof rebuilt true and closed -- root cause was gambrel_v assigning slope heights to wrong quad corners (ha,ha,hb,hb), producing flying shards; corrected to ha,hb,hb,ha, break at 6.1 m, ridge 8.8 m. Render-verified coherent in all elevations/plan/iso. Scores/verdict unchanged; awaiting re-judge.

## Re-judge (stage-5)
Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: dormer tripartite windows are oversized black slabs and porch stonework/railing are missing
footprintProblem: none
Gambrel fix verified: roof is now a true closed gambrel (break 6.1 m, ridge 8.8 m) coherent in every elevation, plan and iso, with no flying shards and no regression elsewhere. Inset porch with corner pillars and columns, centered gabled dormer and beveled bay match text/photo, but fanlights are absent, pillars carry brick/siding texture rather than stone, there is no porch railing, and shingle walls read as horizontal siding. Mean falls just below the pass line.

## Final re-judge (stage-6)
Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: shingle walls read as large block/brick courses and the dormer tripartite bay is flat plain black glazing without its curved form or sunburst mullions
footprintProblem: none
Independent z-buffered textured render of candidate.gltf (byte-identical to rounds/stage-6.gltf) against the NPS text and northeast photo. Stage-6 fixes verified: dormer tripartite windows are framed/mullioned at a plausible scale beside the small paired sashes, porch corner pillars and base now read as dark stone with spindle railing, columns and steps present, and orange-slice fanlights appear in both side gambrel gables above paired sash windows. The broad gambrel, centered pedimented dormer, inset cross-facade porch and beveled bay remain coherent with no regression; plain glazing and blocky shingle texture cap openings and materials at 3.
