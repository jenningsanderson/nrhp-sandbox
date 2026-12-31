---
nrhp_ref: '82000251'
name: Wallace, J. N., House
state: idaho
county: ada
city: Boise
address: 1202 Franklin St.
gers_id: a7f16651-dea5-436f-a367-3e2be63dee2d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.20382620000001
lat: 43.6229049
eave_height_m: 6.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000251.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000251.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000251
sculpt: sculpt.py
anchor:
  lon: -116.20382620000001
  lat: 43.6229049
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a76153420b0d5dc087db46a8becf4540b87e55890d0d5dc0e2c226d7b9cf45400c27c4b70b0d5dc01f29c709b8cf4540fb09c270090d5dc0c341e7dabccf4540a76153420b0d5dc087db46a8becf4540
  bbox:
  - -116.2039512
  - 43.6228039
  - -116.2037012
  - 43.6230059
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000251 — Wallace, J. N., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

shingled colonial house, rectangular plan deep dimension back along Twelfth and short side fronting Franklin, deep porch from left front corner past left-of-center entrance around east side to beveled dining bay, porch inset under two-slope roof, square posts and turned Tuscan columns, first-story random-coursed stone, large gables/dormers with pediment-like pent eaves on modillions, front gable dimple window and small shingled balcony, side gables with shallow square upper bays. Photo view from southeast.

## Match decision

Chosen a7f16651 dist6.2 area213m2 19.8x10.8m deep rectangle matches plan; f3c38236 rejected as neighbouring house, Cathedral of the Rockies rejected. Hence none. Extant 2019.
Anchor = footprint ring vertex-mean (-116.20382620000001, 43.6229049), never the NRHP point
(-116.20362697799999, 43.62293659300008).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 55.4 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 6.6 m / total 10.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.58, 0.5, 0.42, 1], roof [0.38, 0.34, 0.3, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Stone/shingle two-tone by lower roof-tone band; balcony simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000251 Wallace, J. N., House (stage-3)
Scores: 3/3/2/2/3 = 2.60
Verdict: HELD
Largest discrepancy: Deep inset porch wrapping to beveled dining bay does not read—columns are tokens on a flat wall—and stone first story/shingled upper both render dark brown.
footprintProblem: none
Evidence: NPS/photo: shingled colonial deep rectangle, porch left front past entrance around east side to beveled bay inset under two-slope roof, square/Tuscan posts, random-coursed stone first story, large gables/dormers pent eaves, dimple window/balcony. Render: deep mass and window rhythm present; gable/dimple/balcony absent, side walls blank, texture mean 0.54/0.46/0.40 too dark. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: deep wrap porch, dimple window and balcony barely read under an oversized dark roof slab
footprintProblem: none
Candidate verified identical to stage-5 and rendered z-buffered/texture-aware (mean [0.75,0.69,0.60]) at az45/225 against the NPS photo. Deep rectangle, beveled dining bay, dormer and two-tone stone/shingle split are present, but the stone first story is plain cream and porch posts/columns are lost.
