---
nrhp_ref: '82000222'
name: McElroy, H. E., House
state: idaho
county: ada
city: Boise
address: 924 W. Fort St.
gers_id: 5cb143dd-daab-4a08-b816-8ef76f66753c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.19947425
lat: 43.622944000000004
eave_height_m: 4.3
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000222.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000222.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000222
sculpt: sculpt.py
anchor:
  lon: -116.19947425
  lat: 43.622944000000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000242bbf0cc60c5dc08e76dcf0bbcf4540c5707500c40c5dc07782fdd7b9cf45405b087250c20c5dc0bdc62e51bdcf4540a180ed60c40c5dc0d4ba0d6abfcf4540242bbf0cc60c5dc08e76dcf0bbcf4540
  bbox:
  - -116.199588
  - 43.622859
  - -116.19936
  - 43.623029
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000222 — McElroy, H. E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical; no stage-4).
Status held: stage-5 fix built, awaiting independent re-judge. Stage-3 judge scores in JUDGE.md; no stage-5 score claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"generally rectangular plan set laterally to the street, a double-slope roof, large side-facing shingled gables, a large gabled dormer centered above the entrance" "lower-story fabric is brick" "centered outset porch" Doric columns, beveled bay left, hip enclosed porch right. Photo view from west.

## Match decision

Point-in 5cb143dd v2 score90 dist0 area177m2, 12.4x14.4m in frame; neighbours 5d3198eb/4620c11d rejected as adjacent houses.
Anchor = footprint ring vertex-mean (-116.19947425, 43.622944000000004), never the NRHP point
(-116.19953709499998, 43.622908048000056).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone/brick walls
   meet shingle/stucco gables (roof material for shingle, never cream trim as wall).

Heights eave 4.3 m / total 8.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.52, 0.3, 0.22, 1], roof [0.44, 0.41, 0.37, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Rear elevation and enclosed-porch fenestration simplified.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 3.00 HELD, footprint none): shingled upper story and gambrel gables changed from dark roof material to wall material with thin shingle-course bands and a lighter roof tone; main block rebalanced within the footprint so the right enclosed porch is a real 1.35 m-deep fenestrated hip-roofed volume (was a 0.5 m sliver), depth extended, centred Doric porch given four columns and an entablature. Candidate = stage-5; awaiting independent re-judge, no new score claimed.

## Judge reviews

# Judge — 82000222 McElroy, H. E., House (stage-3)
Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Dark gambrel and roof-material upper walls swallow the shingled side gables/dormer; centred porch is diminished and the right enclosed porch is only a 0.5 m sliver.
footprintProblem: none
Evidence: NPS: rectangular lateral plan, double-slope roof, large side-facing shingled gables, large centred gabled dormer, brick lower story, centred Doric porch, beveled bay left, hip enclosed porch right. Render: brick lower story, bay and dormer pair present, but upper/gable/dormer all read as one dark roof mass, porch columns/entablature weak, enclosed porch token sliver, model depth underfills 177 m2 footprint. Candidate==stage-3 verified; wall texture factor white/absent.

## Re-judge (stage-5)
Final scores: 3/3/3/2/4 = 3.00
Verdict: HELD
Largest discrepancy: Shingled side gables, dormer and porch walls render in the same brick texture as the lower story, so the documented two-material split is lost
footprintProblem: none
Candidate verified byte-identical to rounds/stage-5.gltf and rendered z-buffered with wall texture (mean [0.50,0.28,0.21]) in +Z/-Z/+X/-X elevations and two isos; NPS text/photos checked against README/JUDGE evidence. Lateral rectangular massing, large centred gabled dormer with paired lights, columned outset porch, enclosed side porch and chimney are readable against the NPS photo/text. The porch roof reads flat rather than hip-and-ridge with pedimented gable, the beveled bay is weak, and brick texture covers the fish-scale/square-cut shingle gables and dormer, capping materials.
