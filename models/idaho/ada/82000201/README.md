---
nrhp_ref: '82000201'
name: Friedline Apartments
state: idaho
county: ada
city: Boise
address: 1312-1326 State St.
gers_id: 9f643b0f-de51-4572-8675-aef9392483d4
overture_version: 2
status: finished
held_reason: null
lon: -116.2070758
lat: 43.62228244375
eave_height_m: 7.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000201.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000201.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000201
sculpt: sculpt.py
anchor:
  lon: -116.2070758
  lat: 43.62228244375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000002562a5dd430d5dc0f502fdcfabcf4540f433f5ba450d5dc02db29defa7cf4540e670523d3e0d5dc013b70a62a0cf45407cac2a453c0d5dc0a6acf078a4cf4540340e9a023e0d5dc046cc913aa6cf4540a4ac3a063f0d5dc070992e1fa4cf4540aa52697a3f0d5dc0d55e9f94a4cf4540e6cc76853e0d5dc0bda0cf91a6cf4540b0e18edc3f0d5dc045f46beba7cf4540f1cd80c4400d5dc08d64ea09a6cf454002ac9f48410d5dc069a2748ea6cf454015be0864400d5dc00ff5166aa8cf4540af4e84c3410d5dc068c416cca9cf45404350dac0420d5dc0e08a1fbea7cf4540c0852b56430d5dc0f17f4754a8cf4540c65fa461420d5dc04402a150aacf45402562a5dd430d5dc0f502fdcfabcf4540
  bbox:
  - -116.207381
  - 43.622082
  - -116.2068036
  - 43.6224308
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

# 82000201 — Friedline Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"150-by-50-foot flat-roofed brick block...long dimension on State...three-quarter round second-story turret with tall flared conical cap at corner...two-story porches...recessed centered entry bays on each of four pairs"; stone foundation, corbelled cornice. Photo from west.

## Match decision

Point-in chosen 9f643b0f v2 score90 dist0 area658m2, 45.7m long (150ft documented) in street frame; ba57ab1a is a 14m2 shed, rejected.
Anchor = footprint ring vertex-mean (-116.2070758, 43.62228244375), never the NRHP point
(-116.20710546499998, 43.62233046700004).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 7.6 m / total 11.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.56, 0.32, 0.24, 1], roof [0.34, 0.32, 0.3, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Greek-cross panels and dentils simplified to bands; rear patios omitted.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/3/4/4 = 3.8
Verdict: PASS
Largest discrepancy: two-story porches are solid beige boxes rather than open post-supported porches, and the corner turret is squarish
footprintProblem: none

The 150-foot brick block, flat roof, corner turret with conical cap, four entry/porch bays and regular sash rhythm match the nomination and photo, and the plan sits cleanly in the point-in footprint including its porch notches. Porch openness, turret roundness and Greek-cross/dentil detail are simplified, but massing, openings and brick material carry it over the threshold.
