---
nrhp_ref: '83002349'
name: Goff, Hugh and Susie, House
state: idaho
county: jerome
city: Jerome
address: NE of Jerome
gers_id: 389ab128-0346-4481-b281-8c1cb4c56e5d
overture_version: 4
status: finished
held_reason: null
lon: -114.4728595833
lat: 42.8114126
eave_height_m: 3.0
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002349.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002349.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002349
sculpt: sculpt.py
anchor:
  lon: -114.4728595833
  lat: 42.8114126
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000013affc43449e5cc01a53b0c6d96745401a5eff64429e5cc0dec435e3d9674540f611537d429e5cc018d1764cdd674540d294f837439e5cc089168f41dd67454019726c3d439e5cc0beb38707de6745406ce05861449e5cc088fce9f5dd67454013affc43449e5cc01a53b0c6d9674540
  bbox:
  - -114.4729236
  - 42.8113335
  - -114.4728024
  - 42.8114633
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 83002349 — Goff, Hugh and Susie, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story house approx 34x44ft shallow shingled gable roof close eaves, white-painted shingles in gables above one-story stone walls, centered door flanked by symmetrically set one-over-one sash, wooden stoops front and back, concrete lintels/lug sills, ornate four-part twelve-pane window left wall, low shed frame addition approx 12x14ft offset right rear gable, coursed rubble small stones. Photo from southwest: white gable, stone walls, centered door, stoop.

## Match decision

Chosen 122m2 outline with rear jog at 1.2m converges with documented 10.4x13.4m house plus rear addition. Chosen 389ab128-0346-4481-b281-8c1cb4c56e5d v4 score 38.8, dist 1.2 m,
area 122.3 m2. Anchor = footprint ring vertex-mean (-114.4728596, 42.8114126),
never the NRHP point (-114.47290817499999, 42.81147248500008).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.0 m / total 5.9 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.36, 0.3, 0.26, 1], roof [0.42, 0.38, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture stone; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: The ornate four-part twelve-pane window on the left wall renders as a plain single sash and the roof pitch is steeper than the documented shallow gable.
footprintProblem: none

Section 7/photo: 34x44 ft one-story house, white-painted shingle gables above stone walls, centred door flanked by symmetrically set sash, stoops, 12x14 ft rear shed addition. Model reproduces white gable, facade rhythm, stoop and rear addition inside a convergent 122 m2 outline at 1.2 m; plain dark sash, no invented grids.
