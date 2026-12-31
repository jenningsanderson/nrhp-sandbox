---
nrhp_ref: '82004938'
name: Arthur Pendrey Cottage
state: idaho
county: bear-lake
city: Paris
address: 193 Main St.
gers_id: 2c37e34e-a32d-407d-bdd5-60e14f9ec446
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.4014315
lat: 42.230904499999994
eave_height_m: 3.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004938.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004938.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004938
sculpt: sculpt.py
anchor:
  lon: -111.4014315
  lat: 42.230904499999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e2cd1abcafd95bc0ff756eda8c1d4540e2cd1abcafd95bc0ce893db48f1d4540e63c635fb2d95bc0ce893db48f1d4540e63c635fb2d95bc0ff756eda8c1d4540e2cd1abcafd95bc0ff756eda8c1d4540
  bbox:
  - -111.401512
  - 42.230861
  - -111.401351
  - 42.230948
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

# 82004938 — Arthur Pendrey Cottage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Queen Anne cottage facing east at Main/West Second North; front entry porch right-hand intersection of crossing wings, front/side ells gabled, rear hip, small secondary porch right rear, bungaloid garage; tent-and-ridge porch open bay on slender fluted columns, front gable over broad bracketed square bay window four panes/double Queen Anne lights, sunburst above, fishscale gable vs shiplap body, vertically bisected circular gable light; one interior corbelled brick chimney. Photo from northeast.

## Match decision

Point-in 2c37e34e v2 score90 dist0 area128m2 bbox13.3x9.6; cottage inset east/center, west remainder (garage/rear fabric) plinth. Southern candidate is Shepherd bungalow, rejected.
Candidate 2c37e34e-a32d-407d-bdd5-60e14f9ec446 v2 score 90.0 dist 0.0m area 127.6m2.
Anchor = footprint ring vertex-mean (-111.4014315, 42.230904499999994), never the NRHP point
(-111.40145420099998, 42.23089810000005).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north, rotated 0 deg);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where shingle gables meet siding.

Heights eave 3.6 m / total 7.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.85, 0.78, 1], roof [0.32, 0.28, 0.25, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Garage not modelled; sunburst/Queen Anne lights simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: 128 m2 outline includes garage/rear fabric; cream plinth fills west/south plan around inset cottage
footprintProblem: too-big

East front gable with circular light, broad bay window, entry porch door and crossing-wing massing are recognisable. Porch tent roof/columns and bracketed bay are weak, fishscale gable is dark roof material, chimney is overscaled, side/rear openings sparse. Cottage is inset on an oversize footprint with slab plinth. Footprint cap applies.

Fix round (stage-5, candidate byte-identical, no stage-4): quiet earth plinth (cap remains); fishscale gables in wall material, porch beams + stouter columns, bay brackets, chimney slimmed, side/rear openings, plain sash. Scores/verdict unchanged pending re-judge.

Final scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: 128 m2 outline includes garage/rear fabric; plinth fills west/south plan around inset cottage, porch tent roof weak
footprintProblem: too-big
Fixes verified: quiet earth plinth, fishscale gables in wall material, porch beams/stouter columns, bay brackets, chimney slimmed, side/rear openings, plain sash. East front gable circular light, broad bay and crossing-wing massing recognisable. Footprint cap applies.
