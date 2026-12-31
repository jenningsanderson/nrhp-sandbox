---
nrhp_ref: '82000293'
name: Price, Dan, House
state: idaho
county: bear-lake
city: Paris
address: W. 1st, North and N. 1st, West
gers_id: 083058dd-8fc6-4974-a843-9e2e14556496
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.4034155
lat: 42.22935516666667
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000293
sculpt: sculpt.py
anchor:
  lon: -111.4034155
  lat: 42.22935516666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008350dec7d1d95bc0fce07cea581d45408350dec7d1d95bc0789acc785b1d45408a75aa7ccfd95bc0a81e69705b1d45408a75aa7ccfd95bc065c746205e1d45404cc11a67d3d95bc03543aa285e1d4540357f4c6bd3d95bc0cd5ce0f2581d45408350dec7d1d95bc0fce07cea581d4540
  bbox:
  - -111.403529
  - 42.229276
  - -111.403289
  - 42.229436
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000293 — Price, Dan, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Dan Price house 1905 cross-planned Queen Anne cottage: shiplap crossing wings gabled front ells hipped rear, square front bay Queen Anne lights sunburst panel, shaped-shingle gables round lights aprons floral ornaments, turned Eastlake porch columns spindle eave rows, entry porch gazebo-like bay left front intersection two doors, back porch right rear, simply-framed sash, interior chimney front ell ridge. Chicken coop/log barn behind separate, not modelled. Photo from southeast.

## Match decision

Assumptive nearest chosen 083058dd v2 score31.2 dist8.8m area249m2 19.8x17.8m (score<34, <=25m); cross plan modelled inset, remainder demoted, identity unsure-match.
Anchor = footprint ring vertex-mean (-111.4034155, 42.22935516666667), never the NRHP point
(-111.40332226099997, 42.229270417000066).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.6 m / total 6.2 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.85, 0.82, 0.76, 1], roof [0.36, 0.33, 0.3, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Cross-wing extents from photo; outbuildings flagged not modelled.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000293

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: The cross-planned cottage is stretched into a long low block with shallow roofs, losing the steep gabled front ells seen in the photo.
footprintProblem: unsure-match

Round gable lights, square front bay, entry porch and shiplap texture are present, but the front bay is a black slab, porches are token, and the demoted plinth of the 249 m2 outline is prominent. Identity rests on an assumptive nearest footprint 8.8 m from the NRHP point with no point-in match, so unsure-match caps the verdict.

## Fix round (stage-5)

Cross wings steepened (lower eave, same total) with wall-material gable faces replacing roof-material pyramids; square front bay rebuilt as three framed sash instead of a black slab; back porch added, plinth quiet ground-tone 0.35 m. Unsure-match cap remains; no identity evidence fabricated.
Scores/verdict above unchanged; separate re-judge follows.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity rests on an assumptive nearest footprint 8.8 m from the NRHP point with no point-in match, so unsure-match caps the verdict; the cottage also still reads long and low against the steep front ells in the photo.
footprintProblem: unsure-match

Fix verified: cross wings steepened with wall-material gable faces replacing roof-material pyramids, square front bay rebuilt as three framed sash, back porch added, plinth quieted to ground tone. Round gable lights, entry porch and shiplap texture are present with no regression, but porches remain token and the demoted plinth is prominent in plan.
