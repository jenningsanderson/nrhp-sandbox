---
nrhp_ref: '83002344'
name: Jerome City Pump House
state: idaho
county: jerome
city: Jerome
address: 600 Block of E. B St.
gers_id: 854ea9ba-a546-44b9-856f-d6297e2c6b68
overture_version: 2
status: finished
held_reason: null
lon: -114.50965655
lat: 42.72258475
eave_height_m: 4.3
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002344.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002344.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002344
sculpt: sculpt.py
anchor:
  lon: -114.50965655
  lat: 42.72258475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c07630629fa05cc0b96a436a7f5c4540eaf5dd639fa05cc0a3aaaee87b5c4540d9c1d20a9da05cc0e46b2ae67b5c4540b04225099da05cc0fa2bbf677f5c4540c07630629fa05cc0b96a436a7f5c4540
  bbox:
  - -114.5097284
  - 42.7225311
  - -114.5095847
  - 42.7226384
publishable: true
footprint_problem: none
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

# 83002344 — Jerome City Pump House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Tall one-story shed-roofed pump house approx 42x38ft facade on longer dimension, low false front, side walls three stepdowns, centered interior brick chimney, offset right tall double sliding wooden door with small door cut in, offset left triple-fold garage door with six-pane panel above and continuous concrete lintel, two boarded rectangular windows between doors, single square window each other wall, concrete lintels/lug sills, rubble walls approx 14ft front to 10ft rear, wood and concrete painted white. Photo from south: false front, two white doors, boarded windows, ivy.

## Match decision

Top candidate 731m2 merged complex rejected; chosen 139m2/11.9x11.8m at 10.8m converges with documented 12.8x11.6m plan. Chosen 854ea9ba-a546-44b9-856f-d6297e2c6b68 v2 score 29.2, dist 10.8 m,
area 138.6 m2. Anchor = footprint ring vertex-mean (-114.5096566, 42.7225847),
never the NRHP point (-114.50986030899998, 42.72263995800006).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 4.3 m / total 4.9 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.36, 0.3, 0.26, 1], roof [0.42, 0.38, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture stone; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Side walls lack the three documented stepdowns and the white-painted doors/boarded windows render as plain brown/dark panels.
footprintProblem: none

Section 7/photo: 42x38 ft tall shed-roofed pump house, low false front, two large facade doors flanking two boarded windows, single square window on other walls, centred brick chimney. Model reproduces plan (11.9x11.8 m outline vs 12.8x11.6 m documented), facade rhythm, false front and chimney; six-pane panel over the folding door is simplified.
