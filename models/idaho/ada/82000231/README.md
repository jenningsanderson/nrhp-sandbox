---
nrhp_ref: '82000231'
name: Parker, John, House
state: idaho
county: ada
city: Boise
address: 713 Franklin St.
gers_id: fdac21e0-e221-4eef-be56-73271e9ba8c6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.1986345
lat: 43.619676999999996
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000231.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000231.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000231
sculpt: sculpt.py
anchor:
  lon: -116.1986345
  lat: 43.619676999999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000e68e90ab60c5dc0f2cea10c55cf454030f0dc7bb80c5dc048f949b54fcf4540ae450bd0b60c5dc067463f1a4ecf45408cbd175fb40c5dc0111c977153cf45400e68e90ab60c5dc0f2cea10c55cf4540
  bbox:
  - -116.19876
  - 43.619571
  - -116.198509
  - 43.619783
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 2.0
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

# 82000231 — Parker, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical; no stage-4).
Status held: stage-5 fix built, awaiting independent re-judge. Stage-3 judge scores in JUDGE.md; no stage-5 score claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"two-story building with boxy massing, a brick veneer first story, and a stucco and fictive half-timber second story" "low-pitched, hipped roof with a short lateral ridge" "floor plan is nearly square—thirty-four feet wide by twenty-nine feet deep" centered porch, triple windows. Photo view from north-northwest.

## Match decision

Chosen fdac21e0 v2 dist6.6 area213m2; frame width 10.4m matches documented 34ft, depth 22.0m merges rear porches/neighbour so 10.4x8.8m house inset at front with plinth. 65588ae3 adjacent rejected.
Anchor = footprint ring vertex-mean (-116.1986345, 43.619676999999996), never the NRHP point
(-116.19858624699998, 43.61983998800008).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone/brick walls
   meet shingle/stucco gables (roof material for shingle, never cream trim as wall).

Heights eave 6.6 m / total 9.2 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.56, 0.34, 0.26, 1], roof [0.45, 0.42, 0.38, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Stucco upper shown by band split over brick texture; rear porches simplified.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 2.60 HELD, cap too-big): stucco/half-timber second story changed from dark roof material to wall material with half-timber bands/strips; main block rebalanced within the documented width so the east dining bay projects 0.95 m with its own window (was buried); dormer widened. Inset on demoted plinth retained. Candidate = stage-5; awaiting independent re-judge, no new score claimed.

## Judge reviews

# Judge — 82000231 Parker, John, House (stage-3)
Scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Stucco/half-timber second story is rendered as dark roof material, and the east dining bay is buried inside the main block.
footprintProblem: too-big
Evidence: NPS/photo: boxy two-story, brick first story, stucco/fictive half-timber second, low hip roof short lateral ridge, 34x29 ft plan, centred porch, triple windows, battered hip dormer. Render: brick lower/porch/dormer present, upper blank dark, dormer token, bayU protrudes only to inside wall face. Footprint 213 m2 depth merges rear/neighbour; 10.4x8.8 m inset on large plinth, cap too-big. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 3/3/2/2/2 = 2.40
Verdict: HELD
Largest discrepancy: Stucco/half-timber second story renders as brick with black bands, and the large gabled front porch shrinks to a small pediment
footprintProblem: too-big
Candidate verified byte-identical to rounds/stage-5.gltf and rendered z-buffered with wall texture (mean [0.54,0.32,0.24]) in +Z/-Z/+X/-X elevations and two isos; NPS text/photos checked against README/JUDGE evidence. Boxy two-story massing, low hipped roof with short lateral ridge, centred entry, front dormer and chimney are readable. Triple transomed windows either side of the porch are not expressed, the documented 34x29 ft plan is inset in a much deeper merged outline, and footprint fit is capped at 2.
