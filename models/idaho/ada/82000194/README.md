---
nrhp_ref: '82000194'
name: Minnie Preist Dunton House
state: idaho
county: ada
city: Boise
address: 906 Hays St.
gers_id: 5a15581c-3423-4c9e-87df-b9dac043ad23
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.19969474999999
lat: 43.6220022
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000194.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000194.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000194
sculpt: sculpt.py
anchor:
  lon: -116.19969474999999
  lat: 43.6220022
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003387a416ca0c5dc0b66455849bcf45409f9ff364c80c5dc0f3f807db99cf454036b05582c50c5dc08aa5ed04a0cf4540ca970634c70c5dc04e113baea1cf45403387a416ca0c5dc0b66455849bcf4540
  bbox:
  - -116.1998345
  - 43.6218828
  - -116.199555
  - 43.6221216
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

# 82000194 — Minnie Preist Dunton House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"1913 alteration of Queen Anne cottage: shiplapped clip-cornered first story, stucco and half-timbered second story, main hipped roof with short lateral ridge, offset forward gable over original polygonal bay, gable over second-story oriel bay, low bungaloid front gables on figure-four brackets, exposed rafters, gabled entry porch at right front on blocky posts on brick pedestals with stepped parapet walls and terrace wall across front (photo from west)"

## Match decision

Nearest outline 10.4x25.3 m far wider than the house in the photo, conflating neighbouring mass along Hays Street; house inset at photo scale on the front (northwest) edge with demoted plinth remainder. Second candidate rejected as the neighbouring house across the side lot line.
Chosen GERS 5a15581c-3423-4c9e-87df-b9dac043ad23 v2 score 38.4 dist 1.6 m
area 252.8 m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean (-116.19969474999999, 43.6220022), never the NRHP point
(-116.19967416099996, 43.62191855300006).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination; documented size
   inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat
   sash, dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled.

Heights eave 6.8 m / total 9.8 m from documented dimensions
where given and photo proportion. Wall [0.8, 0.74, 0.64, 1], roof [0.42, 0.37, 0.31, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor
left white/absent so the texture carries the colour.
Gaps: Oriel and polygonal bay positions from text/photo; half-timbering as applied strips on stucco upper (two-tone split).
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: 10.4x25.3 m outline conflates neighbouring mass, leaving demoted plinth around the inset house
footprintProblem: too-big
Hipped roof, forward gables, oriel/polygonal bays, entry porch and shiplap/stucco split are recognisable, but half-timbering is barely visible and the over-wide footprint caps the verdict.
Fix round (stage-5): plinth quieted (0.12 m, inset 0.25 m, cap strictly inside outline); half-timbering made legible on all upper faces (bolder dark verticals + mid rail front/sides/rear). Scores/verdict unchanged; awaiting re-judge.

## Re-judge (stage-5)
Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: 10.4x25.3 m outline conflates neighbouring mass, leaving plinth at both ends in iso
footprintProblem: too-big
Half-timbering is now legible on all upper faces (bold dark verticals and mid rail over cream stucco, shiplap below), with hipped roof, forward/oriel gables and gabled entry porch recognisable against the west photo. Brackets, exposed rafters and stepped terrace walls are absent/token, side lower walls are blank, and the entry porch is underscaled. The 0.12 m inset plinth does not overshoot but still covers the merged outline, capping footprint fit.
