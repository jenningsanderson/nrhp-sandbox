---
nrhp_ref: '83000267'
name: Lewis Bungalow
state: idaho
county: bear-lake
city: Paris
address: W. 2nd, North
gers_id: 6555da11-b4ab-4488-94f2-9ca0c00fa90d
overture_version: 2
status: finished
held_reason: null
lon: -111.4059685
lat: 42.231450499999994
eave_height_m: 3.3
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000267.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000267.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000267
sculpt: sculpt.py
anchor:
  lon: -111.4059685
  lat: 42.231450499999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000910e0f61fcd95bc097fdbad39d1d4540d34b8c65fad95bc097fdbad39d1d4540d34b8c65fad95bc0fa264d83a21d4540910e0f61fcd95bc0fa264d83a21d4540910e0f61fcd95bc097fdbad39d1d4540
  bbox:
  - -111.406029
  - 42.231379
  - -111.405908
  - 42.231522
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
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

# 83000267 — Lewis Bungalow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"front-facing gables on a rectangular body and on an outset, front porch at right"; porch on two battered elephantine wooden posts, shiplap body/gables, vertical gable strips, doubled purlins, entry just right-of-center, flanking windows, side sash, one brick chimney. Photo view from southeast; facade south.

## Match decision

Nearest candidate 4.5m, 10.0x15.8m area157.7m2; ordering west of Fred Lewis cottage matches points. 206.5m2 candidate 6.0m east rejected as neighbouring mass.
Anchor = footprint ring vertex-mean (-111.4059685, 42.231450499999994), never the NRHP point
(-111.40588176099999, 42.23155795200006).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 3.3 m / total 6.4 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.85, 0.8, 0.7, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Clothespin bargeboards indicated by trim band only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/2/4/4 = 3.20
Verdict: HELD
Largest discrepancy: Outset front porch gable and elephantine battered posts not legible on the facade; porch mass reads as a low shed at the wrong corner
footprintProblem: none
Main front gable, shiplap, entry and flanking/side sash are present and the 10.0x15.8m rectangle fits a rectangular body, but the defining paired front gables (body plus porch at right in text/photo) do not read in front/iso renders.
Fix round (stage 5): outset front porch rebuilt with a tall front gable echoing the body gable, two elephantine battered posts with bases/capitals, front beam and gable strips; quiet plinth. Scores/verdict unchanged; awaiting separate re-judge.

Final scores: 3/3/4/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Side roof planes read as a deep slab and side sash are plain
footprintProblem: none
South/front elevation now shows paired front gables (body plus outset porch at right), two elephantine battered posts with bases/capitals, front beam/gable strips, entry and flanking windows; shiplap, side sash and chimney present in ends/plan/iso, matching text/photo. Rectangular footprint fits; no regression.
