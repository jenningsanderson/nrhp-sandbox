---
nrhp_ref: '83000270'
name: Pendrey, Joe and Zina, Bungalow
state: idaho
county: bear-lake
city: Paris
address: N. Main St.
gers_id: a5b5b086-9b3f-4247-8170-4b97ac6fc667
overture_version: 2
status: finished
held_reason: null
lon: -111.401464
lat: 42.227863
eave_height_m: 3.4
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000270.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000270.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000270
sculpt: sculpt.py
anchor:
  lon: -111.401464
  lat: 42.227863
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005d6dc5feb2d95bc0f7afac34291d45405ed5592db0d95bc0f7afac34291d45405ed5592db0d95bc0f54718062c1d45405d6dc5feb2d95bc0f54718062c1d45405d6dc5feb2d95bc0f7afac34291d4540
  bbox:
  - -111.40155
  - 42.22782
  - -111.401378
  - 42.227906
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

# 83000270 — Pendrey, Joe and Zina, Bungalow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"faces east on Main Street, single-story with habitable attic lighted by double multi-light windows in the front-facing gable and a long shed dormer breaking the south slope"; inset entry porch left front corner single battered post, large front window right, beveled three-sided bay south, narrow clapboard body shiplap gable/dormer, slat band, two corbelled brick chimneys. Photo view from southwest.

## Match decision

Nearest candidate 0.3m, 14.2x9.5m area134.8m2; east-facing gable depth fits. Shed candidate 5.5m south rejected.
Anchor = footprint ring vertex-mean (-111.401464, 42.227863), never the NRHP point
(-111.40137424299996, 42.22783627100006).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 3.4 m / total 6.9 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.85, 0.78, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Slat band as trim band; dormer windows plain.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Facade door/window handedness and slat band simplified
footprintProblem: none
East front gable with double attic windows, inset corner porch, large front window, south shed dormer and three-sided south bay all read in the renders; two chimneys present. Near point-in 14.2x9.5m footprint fits east-facing depth.
