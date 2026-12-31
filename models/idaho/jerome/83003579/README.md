---
nrhp_ref: '83003579'
name: Canyonside School
state: idaho
county: jerome
city: Jerome
address: S of Jerome
gers_id: a6bbaf67-9dd8-420b-a446-854f6ed8b61d
overture_version: 4
status: finished
held_reason: null
lon: -114.51892
lat: 42.666547
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003579.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003579.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003579
sculpt: sculpt.py
anchor:
  lon: -114.51892
  lat: 42.666547
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d9cd8c7e34a15cc06342cc2555554540ead0e97937a15cc06342cc2555554540ead0e97937a15cc0d2fc31ad4d554540d9cd8c7e34a15cc0d2fc31ad4d554540d9cd8c7e34a15cc06342cc2555554540
  bbox:
  - -114.519011
  - 42.666433
  - -114.518829
  - 42.666661
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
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

# 83003579 — Canyonside School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story school approx 80x46ft high basement, shingled hipped roof close boxed eaves, shallow gable ventilator dormer centered each roof angle, two tall red brick chimneys rear roof, continuous concrete watercourse above basement windows, pedimented overporch centered facade peak below eaves, transom over door, square stone pillars, small sash each side entrance flanked by bank of five double casements, no first-floor end windows, two window panels rear, rear stoop, small-medium rounded tannish-brown-pink rubble light mortar; former centered bell tower removed. Photo from southeast: hipped roof, window banks, overporch, watercourse.

## Match decision

Chosen 376m2/14.9x25.2m at 1.3m converges with documented 14.0x24.4m school. Chosen a6bbaf67-9dd8-420b-a446-854f6ed8b61d v4 score 38.7, dist 1.3 m,
area 375.5 m2. Anchor = footprint ring vertex-mean (-114.5189200, 42.6665470),
never the NRHP point (-114.51881263199999, 42.666554451000025).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 4.6 m / total 7.4 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.36, 0.3, 0.26, 1], roof [0.42, 0.38, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture stone; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: The shallow gable ventilator dormers centred on each roof angle are absent and the two tall red-brick rear chimneys render as stone stacks.
footprintProblem: none

Section 7/photo: 80x46 ft school, hipped roof, pedimented overporch, small sash plus bank of five casements each side, no first-floor end windows, continuous watercourse, high basement. Model reproduces hipped massing, overporch, watercourse, window banks and blank ends in a convergent 376 m2 outline; simplified banks/features keep the mean below the pass bar.

Fix round (stage-5): shallow gable ventilator dormers added centred on each roof slope/angle with louver panels, tall rear chimneys in red-brown brick colour with corbel caps, banks rebuilt as five casements each side of entrance, rear window panels, overporch transom; panelized.

Final scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: Roof is too red-brown and wall texture too regularly coursed for the documented rubble stone and shingles.
footprintProblem: none

Stage-5 fixes visible: shallow gable ventilator dormers with louver panels centred on each roof slope/angle, tall rear chimneys in red-brown brick with corbel caps, five casements each side of the entrance plus small sash, rear window panels, pedimented overporch with transom, continuous watercourse, high basement and blank ends. Outline converges with the documented 80x46 ft school; no regression seen.
