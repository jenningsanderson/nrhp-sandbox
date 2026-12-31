---
nrhp_ref: '83000262'
name: Grimmett, John, Jr., House and Outbuildings
state: idaho
county: bear-lake
city: Paris
address: 135 W. 2nd, North
gers_id: 0363d4ac-dd33-4437-87ea-bfe0727409ce
overture_version: 2
status: finished
held_reason: null
lon: -111.40463
lat: 42.230867
eave_height_m: 3.6
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000262
sculpt: sculpt.py
anchor:
  lon: -111.40463
  lat: 42.230867
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000de718a8ee4d95bc095f3c5de8b1d4540de718a8ee4d95bc02ec6c03a8e1d4540a20bea5be6d95bc02ec6c03a8e1d4540a20bea5be6d95bc095f3c5de8b1d4540de718a8ee4d95bc095f3c5de8b1d4540
  bbox:
  - -111.404685
  - 42.230831
  - -111.404575
  - 42.230903
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 83000262 — Grimmett, John, Jr., House and Outbuildings

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"one-and-a-half story Queen Anne cottage with a steeply hipped main block and a large gabled ell emerging at right front"; shed porch at intersection, shiplap below, square shingle flared half-story, patterned shingle gable, turned porch posts, small gabled dormer with blind arched screen above porch, transomed entry; log barn/granary outbuildings also nominated. Photo view from north.

## Match decision

Point-in chosen outline 9.1x8.0m area72.2m2 score90 dist0; compact cottage plan fits, larger 15.0x8.3m candidate 2.5m west rejected as neighbouring/outbuilding mass not containing NRHP point. House modelled; barn/granary outside chosen outline.
Anchor = footprint ring vertex-mean (-111.40463, 42.230867), never the NRHP point
(-111.40466559499998, 42.230886793000025).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 3.6 m / total 6.9 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.85, 0.8, 0.7, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Outbuildings not in chosen outline; rear dormer/fanlight indicated only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Porch posts/turned work and shingle two-tone are only indicated
footprintProblem: one-of-several
Back elevation matches the photo: steeply hipped main block, large gabled ell at right with upper/lower sash, shed porch and small dormer at left. Point-in 9.1x8.0m outline fits the compact cottage; log barn/granary are outside it, hence one-of-several, not a cap.
