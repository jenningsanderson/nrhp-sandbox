---
nrhp_ref: '82000243'
name: South Boise Fire Station
state: idaho
county: ada
city: Boise
address: 1011 Williams St.
gers_id: 630c5376-9913-4e6e-943a-776753188cd3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.19429099999999
lat: 43.5821245
eave_height_m: 3.8
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000243.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000243.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000243
sculpt: sculpt.py
anchor:
  lon: -116.19429099999999
  lat: 43.5821245
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ba111615710c5dc08fff024180ca4540b0ff3a376d0c5dc08fff024180ca4540b0ff3a376d0c5dc0d44334ba83ca4540a31d37fc6e0c5dc0d44334ba83ca4540a31d37fc6e0c5dc0bce7c07284ca45402cb98ac56f0c5dc0bce7c07284ca45402cb98ac56f0c5dc0753bfbca83ca4540ba111615710c5dc0753bfbca83ca4540ba111615710c5dc08fff024180ca4540
  bbox:
  - -116.194402
  - 43.582039
  - -116.194166
  - 43.582167
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 2.0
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

# 82000243 — South Boise Fire Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical; no stage-4).
Status held: stage-5 fix built, awaiting independent re-judge. Stage-3 judge scores in JUDGE.md; no stage-5 score claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"one-and-a-half story brick bungalow style building" "sixty-seven foot, six inch by thirty-five foot, eight inch L plan, rendered rectangular by a front porch" ell east with front-to-back ridge and stucco half-timbered gable facing Williams, large vehicle door, screened porch doors, east gabled wall dormer. Photo view from northwest.

## Match decision

Chosen 630c5376 v2 dist2.9 area234m2 19.0x14.2m vs documented 20.6x10.9m; outline includes porch/rear notch imperfectly, hence wrong-shape. d1d4916f north neighbour rejected.
Anchor = footprint ring vertex-mean (-116.19429099999999, 43.5821245), never the NRHP point
(-116.19437895199997, 43.582173054000066).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone/brick walls
   meet shingle/stucco gables (roof material for shingle, never cream trim as wall).

Heights eave 3.8 m / total 7.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.56, 0.34, 0.26, 1], roof [0.45, 0.42, 0.38, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Screened porch shown open with columns; half-timber as gable banding.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 2.80 HELD, cap wrong-shape): stucco/half-timber gables changed from dark roof material to wall material with half-timber bands/strips; screened front porch lowered to sit contained under the main eave with screen panels/rails between columns; vehicle door given panel bands. Candidate = stage-5; awaiting independent re-judge, no new score claimed.

## Judge reviews

# Judge — 82000243 South Boise Fire Station (stage-3)
Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Stucco/half-timbered gables render dark as roof and screened front porch is an open shed appendage rather than contained under the main slope.
footprintProblem: wrong-shape
Evidence: NPS/photo: 1.5-story brick bungalow, 67'6"x35'8" L plan rendered rectangular by front porch under gabled slope, east ell front-to-back ridge with stucco half-timber gable, large vehicle door, screened porch doors, east gabled wall dormer. Render: brick masses, vehicle door, porch columns/windows and east dormer present; gable material/porch containment wrong. Footprint 234 m2, 19.0x14.2 m vs documented 20.6x10.9 m, cap wrong-shape. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 4/3/3/2/2 = 2.80
Verdict: HELD
Largest discrepancy: Stucco/half-timbered ell gable renders as brick with black bands and the outline misses the L-plan/porch notches
footprintProblem: wrong-shape
Candidate verified byte-identical to rounds/stage-5.gltf and rendered z-buffered with wall texture (mean [0.54,0.32,0.24]) in +Z/-Z/+X/-X elevations and two isos; NPS text/photos checked against README/JUDGE evidence. One-and-a-half-story brick bungalow massing, east ell with front-to-back ridge and large vehicle door, long screened front porch on battered columns under the roof slope and east gabled wall dormer read clearly. Screened doors and segmental arches are simplified, and the wrong-shape outline caps footprint fit at 2.
