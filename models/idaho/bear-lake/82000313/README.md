---
nrhp_ref: '82000313'
name: Telephone Company Bungalow
state: idaho
county: bear-lake
city: Paris
address: Center St.
gers_id: 1ad2f863-9e96-495a-8cf3-17b0ccb2f288
overture_version: 2
status: finished
held_reason: null
lon: -111.4020715
lat: 42.2271195
eave_height_m: 3.6
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000313.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000313.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000313
sculpt: sculpt.py
anchor:
  lon: -111.4020715
  lat: 42.2271195
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007cf1457bbcd95bc043ab9333141d45407cf1457bbcd95bc0691d554d101d45402fa2ed98bad95bc0691d554d101d45402fa2ed98bad95bc043ab9333141d45407cf1457bbcd95bc043ab9333141d4540
  bbox:
  - -111.402129
  - 42.22706
  - -111.402014
  - 42.227179
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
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

# 82000313 — Telephone Company Bungalow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nearly square, front-facing gables, corner-framed clapboard; open porch squared Tuscan columns/low clapboard wall inset right front; large five-light-upper window left, similar east side and right of front door left-of-center on porch wall; second front door in porch sidewall, glazed multi-light doors; front gable small lateral Queen Anne window, figure-four brackets, clothespin bargeboards, exposed rafters; small hip rear ell vertical strips on high base; two interior brick chimneys either side of ridge. Photo from southeast.

## Match decision

Point-in 1ad2f863 v2 score90 dist0 area125m2 bbox9.5x13.2; main square plus rear ell. Neighbour candidates rejected.
Candidate 1ad2f863-9e96-495a-8cf3-17b0ccb2f288 v2 score 90.0 dist 0.0m area 124.7m2.
Anchor = footprint ring vertex-mean (-111.4020715, 42.2271195), never the NRHP point
(-111.40209675199998, 42.22711323900006).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north, rotated 0 deg);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where shingle gables meet siding.

Heights eave 3.6 m / total 6.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.85, 0.78, 1], roof [0.32, 0.28, 0.25, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Figure-four brackets simplified; porch inset approximated over deck.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/2/2/3/4 = 2.8
Verdict: HELD
Largest discrepancy: Inset right-front porch, both front doors and five-light window rhythm are missing from south front
footprintProblem: none

Nearly square clapboard bungalow with front gable, small attic light, two chimneys and rear hip ell fits 125 m2 footprint. But south elevation is a blank wall with one huge four-pane window: documented inset porch with Tuscan columns/low wall, doors left of centre and in porch sidewall, and large five-light-upper windows are not modelled. Rear ell is plain cream. Held on openings/features.

Fix round (stage-5, candidate byte-identical, no stage-4): inset right-front porch cut open (back wall door left-of-centre + window, second door in porch sidewall, Tuscan columns, beams, low wall with entry gap); large front window plain; rear ell wall material + openings. Scores/verdict unchanged pending re-judge.

Final scores: 3/4/4/3/4 = 3.6
Verdict: PASS
Largest discrepancy: Front gable shingle-pattern texture vs documented clapboard; five-light window rhythm rendered plain
footprintProblem: none
Fixes verified: inset right-front porch cut open with back-wall door/window, second door in porch sidewall, Tuscan columns, beams and low wall with entry gap; large front window plain; rear ell in wall material with openings. Nearly square clapboard bungalow, front gable attic light and two chimneys fit 125 m2 footprint.
