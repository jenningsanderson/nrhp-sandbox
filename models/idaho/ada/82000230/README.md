---
nrhp_ref: '82000230'
name: Nixon, Axel, House
state: idaho
county: ada
city: Boise
address: 815 N. Hays St.
gers_id: 757f8cf1-37a9-4c5e-8522-e435f991a94f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.1990614
lat: 43.62105185
eave_height_m: 3.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000230.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000230.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000230
sculpt: sculpt.py
anchor:
  lon: -116.1990614
  lat: 43.62105185
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000046651e54bd0c5dc044ea2c697bcf4540d684fe53bb0c5dc0b3c178bc7fcf4540752ed681bd0c5dc088f4dbd781cf4540cecc2786bf0c5dc0191d90847dcf454046651e54bd0c5dc044ea2c697bcf4540
  bbox:
  - -116.1991897
  - 43.6209537
  - -116.1989336
  - 43.62115
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000230 — Nixon, Axel, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical; no stage-4).
Status held: stage-5 fix built, awaiting independent re-judge. Stage-3 judge scores in JUDGE.md; no stage-5 score claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"small Queen Anne cottage ... hip-and-ridge-roofed block. The ridgebeam runs front to back" flared eaves, center-front dormer pair of square lights, broad beveled bay left, outset porch right with flared gable, large side attic dormers. Photo view from northeast.

## Match decision

Chosen 757f8cf1 v2 dist1.3 area227m2 13.2x18.0m; outline includes rear porches/extension, small cottage inset with plinth. Larger 55ede8b5 adjacent outline rejected.
Anchor = footprint ring vertex-mean (-116.1990614, 43.62105185), never the NRHP point
(-116.19894131099994, 43.62110305200008).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone/brick walls
   meet shingle/stucco gables (roof material for shingle, never cream trim as wall).

Heights eave 3.6 m / total 7.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.84, 0.8, 0.7, 1], roof [0.44, 0.41, 0.37, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Rear balcony/porches omitted as additions; secondary door simplified.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 3.80, HELD solely by too-big cap): correct inset model retained, never filled to the overstated outline; only flared-eave band, porch entablature/extra column and a lighter roof tone added. Candidate = stage-5; awaiting independent re-judge, no new score claimed.

## Judge reviews

# Judge — 82000230 Nixon, Axel, House (stage-3)
Scores: 4/4/4/4/3 = 3.80
Verdict: HELD
Largest discrepancy: Footprint outline (227 m2) far overstates the small cottage, so the correct inset model sits on a large demoted plinth.
footprintProblem: too-big
Evidence: NPS/photo: small Queen Anne cottage, front-to-back hip-and-ridge roof with flared eaves, centre-front dormer with pair of square lights, broad beveled bay left, outset porch right with flared gable, large side attic dormers, shiplap. Render captures bay/porch/dormers/clapboard and hip mass well; inset-never-fill is correct. Verdict HELD solely by too-big cap despite passing scores. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Broad beveled front bay and flared porch gable are weak; the cottage sits inset on an oversized plinth
footprintProblem: too-big
Candidate verified byte-identical to rounds/stage-5.gltf and rendered z-buffered with wall texture (mean [0.78,0.75,0.65]) in +Z/-Z/+X/-X elevations and two isos; NPS text/photos checked against README/JUDGE evidence. Small hip-and-ridge cottage, flared eaves, centre-front dormer, large side attic dormers, columned outset porch and cream shiplap texture match the NPS evidence well. The tent-roofed beveled bay reads as a flat square window, and the too-big merged outline caps footprint fit at 2 despite the inset house.
