---
nrhp_ref: '83000273'
name: Price, Herber, Bungalow
state: idaho
county: bear-lake
city: Paris
address: 60 W. 1st, North
gers_id: 3ea85fd7-f4d8-493d-b999-c3ae37031252
overture_version: 2
status: finished
held_reason: null
lon: -111.40257299999999
lat: 42.2293375
eave_height_m: 3.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000273.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000273.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000273
sculpt: sculpt.py
anchor:
  lon: -111.40257299999999
  lat: 42.2293375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c556d0b4c4d95bc0b95510035d1d4540c556d0b4c4d95bc05be9b5d9581d4540904946cec2d95bc05be9b5d9581d4540904946cec2d95bc0b95510035d1d4540c556d0b4c4d95bc0b95510035d1d4540
  bbox:
  - -111.402631
  - 42.229274
  - -111.402515
  - 42.229401
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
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

# 83000273 — Price, Herber, Bungalow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"frame bungalow with front-facing clipped gable, with inset front porch and balcony and a small hip-roofed porch outset at right rear"; clapboard corner framing, porch posts on low clapboarded wall slender squared battered, balcony balustrade plain squared, curved bargeboards, filled Prairie eaves, double doors to balcony, single door right of center, square hip-roofed bay right side, one interior chimney. Photo view from southeast.

## Match decision

Nearest candidate 8.4m west, 9.6x14.0m area134.2m2; west position fits 60 W address vs Shepherd 55 W across street. East candidate 9.5m (141.4m2) rejected as opposite-side neighbour.
Anchor = footprint ring vertex-mean (-111.40257299999999, 42.2293375), never the NRHP point
(-111.40241368499994, 42.229318645000035).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 3.6 m / total 7.0 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.85, 0.8, 0.7, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Curved bargeboard/clipped gable approximated by hip roof form.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Clipped front gable replaced by a hip and inset balcony reads as a rail floating at the eave
footprintProblem: none
Porch, low wall, door/windows, side bay and rear porch masses are present on a plausible 9.6x14.0m footprint, but the defining clipped-gable/inset-balcony facade in text and photo is not convincingly modelled.
Fix round (stage 5): true clipped front gable (jerkinhead roof, trapezoid gable wall) replacing the hip; balcony recessed in a real gable opening with deck carried on the porch columns and rails front/sides, no longer floating; east bay inset inside outline. Scores/verdict unchanged; awaiting separate re-judge.

Final scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: North wall is blank and the east bay is only weakly legible from the ends
footprintProblem: none
South/front elevation now shows a true clipped (jerkinhead) front gable with trapezoid gable wall, balcony recessed in the gable opening on porch columns with front/side rails and double doors, inset porch with low wall, door right of centre and flanking windows, matching text/photo; side bay and rear porch present in ends/iso. Footprint plausible; no regression.
