---
nrhp_ref: '83002354'
name: Epperson, George, House
state: idaho
county: jerome
city: Jerome
address: SE of Jerome
gers_id: 6cf830b8-5138-4bc0-b54c-57126f93635e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.464239
lat: 42.670009
eave_height_m: 3.1
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002354.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002354.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002354
sculpt: sculpt.py
anchor:
  lon: -114.464239
  lat: 42.670009
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bc41b456b49d5cc0b9c2bb5cc45545400186e5cfb79d5cc05aba826dc4554540d20149d8b79d5cc0d943fb58c15545408cbd175fb49d5cc0384c3448c1554540bc41b456b49d5cc0b9c2bb5cc4554540
  bbox:
  - -114.464346
  - 42.669961
  - -114.464132
  - 42.670057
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

# 83002354 — Epperson, George, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1.5-story house approx 36x46ft basement shingled gable roof, gable porch approx 24ft wide offset left of gable front extending house approx 10ft, intersecting gable left roof over outset porch approx 10x20ft lower gable, double-gabled front and left wall, battered stone porch piers tapered square white columns, flush concrete lintels outset sills, paired/single four-over-one sash, side porch enclosed twelve eight-pane windows, dark brown shingles porches/gables, white frames/eaves/columns, water course. Photos southwest and south: front gable porch, side enclosed porch, stone piers.

## Match decision

Chosen 180m2/17.4x10.4m at 20.3m is house-sized for documented 14.0x11.0m plus porches but identity rests on proximity, so unsure-match; documented massing inset, remainder demoted to low plinth. Chosen 6cf830b8-5138-4bc0-b54c-57126f93635e v4 score 19.7, dist 20.3 m,
area 180.3 m2. Anchor = footprint ring vertex-mean (-114.4642390, 42.6700090),
never the NRHP point (-114.46388749299996, 42.66994350700003).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.1 m / total 6.3 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.36, 0.3, 0.26, 1], roof [0.42, 0.38, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture stone; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: The 24 ft gable-roofed front porch renders with a pyramidal/hipped roof, so the documented double-gabled front does not read.
footprintProblem: unsure-match

Section 7/photos: 36x46 ft 1.5-story house, offset front gable porch, intersecting left gable over enclosed outset porch with twelve eight-pane windows, battered piers/tapered columns, dark-brown shingle gables. Model has intersecting roofs, porch piers and enclosed side porch as one large dark pane, but gable shingles are not distinct and identity rests on a house-sized outline 20.3 m away.

Fix round (stage-5): 24ft front porch rebuilt as true gable (shallower pitch, white barge/beam trim, four battered piers/tapered columns, low stone walls, steps) so double-gabled front reads; dark-brown shingle gables darkened; enclosed side porch split into window rhythm under intersecting gable; identity cap (unsure-match) remains; panelized.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity still rests on a house-sized outline 20.3 m away, unproven by address.
footprintProblem: unsure-match

Stage-5 fix visible: 24 ft front porch is now a true gable with shallower pitch, pale barge/beam trim, battered piers/tapered columns, low stone walls and steps, so the double-gabled front reads; dark-brown shingle gables are distinct and the enclosed side porch is split into a window rhythm under the intersecting gable. No regression seen; the unsure-match cap remains.
