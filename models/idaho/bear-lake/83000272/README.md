---
nrhp_ref: '83000272'
name: Price, Fred, Bungalow
state: idaho
county: bear-lake
city: Paris
address: N. 1st, West
gers_id: 5a45137c-7ac6-46da-94c4-d87385bfd84b
overture_version: 2
status: finished
held_reason: null
lon: -111.4044595
lat: 42.2296355
eave_height_m: 4.2
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000272.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000272.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000272
sculpt: sculpt.py
anchor:
  lon: -111.4044595
  lat: 42.2296355
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000206118b0e4d95bc0c7f0d8cf621d45401c261aa4e0d95bc0c7f0d8cf621d45401c261aa4e0d95bc0608f8994661d4540206118b0e4d95bc0608f8994661d4540206118b0e4d95bc0c7f0d8cf621d4540
  bbox:
  - -111.404583
  - 42.229578
  - -111.404336
  - 42.229693
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000272 — Price, Fred, Bungalow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"one-and-a-half story house with its main gable end facing North First. A hip-roofed porch crosses this facade" substantial corner posts, entrance right of center, triple windows left, triad in gable, fishscale shaped-shingle apron, narrow siding/vertical strips gable, shiplap lower, clapboard band between levels, single-story hipped porch/sunroom at left, small frame barn at rear. Photo view from east.

## Match decision

Nearest candidate 8.5m but 20.4x12.7m area258.8m2 merges house+sunroom+rear barn; house inset at west/front, barn modelled low at east rear, remainder plinth. Next candidate 23.3m rejected.
Anchor = footprint ring vertex-mean (-111.4044595, 42.2296355), never the NRHP point
(-111.40423341799999, 42.229627451000056).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 4.2 m / total 7.9 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.85, 0.78, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Fishscale apron as trim panel; iron balustrade simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Fishscale apron and iron balustrade simplified; large merged plinth remains
footprintProblem: one-of-several
Facade has main gable with triad, hip porch crossing it, entrance and triple windows, plus hipped sunroom at side and low rear barn modelled within the merged 20.4x12.7m outline. Merged house/sunroom/barn footprint is one-of-several, not a cap.
