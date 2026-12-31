---
nrhp_ref: '00000262'
name: Shenandoah--Dives Mill
state: colorado
county: san-juan
city: Silverton
address: CO 110, 2 mi. NE of Silverton
gers_id: 5eca837f-4939-4869-9983-0fbcec97c5ed
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.62765649722222
lat: 37.82884263333333
eave_height_m: 15.0
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000262
sculpt: sculpt.py
anchor:
  lon: -107.62765649722222
  lat: 37.82884263333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000025000000661aa8e738e85ac0768fc7670dea42408a0a308738e85ac0bfff45860bea42400fb33cb434e85ac0e18739f70dea424041c2e6d22ee85ac0fb93f8dc09ea4240d0c4854d2ee85ac0581af8510dea4240b21b6ca02fe85ac00b35f91c0eea4240c54a16412de85ac09555c7e017ea4240131ca89d2be85ac08f3c6b1217ea42405ba093942ae85ac0a438471d1dea42408912e3eb21e85ac0a0e9db3818ea424031467fc31fe85ac0af4d19ee12ea4240854776001fe85ac0b46675bc13ea42400ee9013d1ee85ac0ba7fd18a14ea4240f03fe88f1fe85ac006b5842117ea424062d0532e1ee85ac0d1459e7f16ea424020cabcfa1de85ac01762f54718ea4240086bad791fe85ac076acad3319ea42403ddd2f551fe85ac0c85c19541bea424043f3efe920e85ac0107fa88f1bea4240feee1d3526e85ac0979efa511eea4240b151d66f26e85ac080d82d5d1cea4240a3f034f42ae85ac0bbfe13121fea42400e034ccf2ae85ac0ccab843820ea42408313d1af2de85ac0300f99f221ea4240ef25e88a2de85ac0a1681ec022ea42407bfc396032e85ac0c9db5bdb25ea42404ba3135333e85ac0368a517c21ea4240d561e01431e85ac02b5899df1fea4240f2a501cd31e85ac0a438471d1dea42402849320631e85ac06ec9607b1cea42409fbeafdb31e85ac07cc509021aea424075af93fa32e85ac0192ce63114ea4240d4f94be633e85ac06318665710ea42403edbb46334e85ac0bc49c27410ea4240862b56c334e85ac058e6adba0eea4240744a9b0535e85ac0b73066a60fea4240661aa8e738e85ac0768fc7670dea4240
  bbox:
  - -107.6284732
  - 37.828426
  - -107.6268298
  - 37.8292803
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000262 — Shenandoah--Dives Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; terraced mill massing simplified, additions omitted. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence

Four-level frame/metal mill irregular plan, truss-timber Oregon fir, native timber sheeting, gable+shed corrugated galvanized roofs various levels (aluminum/green/rust-red), concrete foundations, approx 90ft back/106ft front x 252ft sides; banks of windows each level originally, many covered 1981 corrugated siding; top level gabled, second shed, third gabled, lower aluminum shed; north three 9/9 triple, east triple sets, south fifteen 9-pane third level, west six 9/9 third; tram terminal/workshop/crushing additions not modelled separately.

## Match decision

Chosen GERS `5eca837f-4939-4869-9983-0fbcec97c5ed` v2, score 33.4, dist 6.6 m,
area 3548.8 m², sources OpenStreetMap, Microsoft ML Buildings. score33.4 dist6.6m area3549m2 named Mayflower Mill (other name in nomination), margin20.1; huge stepped footprint 126x95m bounding, model terraced mill mass inside outline axis.
Anchor = footprint ring vertex-mean (-107.62765649722222, 37.82884263333333), never the NRHP point
(-107.62748355799994, 37.828917741000055).

## Model / stages / palette / heights

1. Massing: footprint-rooted 76.0×30.0 m block on footprint axes (u at -18°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 15.0 m / total 19.0 m from nomination form and photo proportion.
Wall [0.58, 0.55, 0.5, 1] roof [0.5, 0.48, 0.45, 1] accent [0.85, 0.83, 0.78, 1] texture metal.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 00000262 Shenandoah--Dives Mill (san-juan, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3.5/2.5/2.5/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Terraced four-level massing is present but banks of windows per level, tram/workshop/crushing additions and varied corrugated roof levels are simplified to sparse openings on stepped slabs.
footprintProblem: merged

Footprint 3549m2 stepped complex far larger than modelled terraced block (merged/too-big). Metal palette plausible. Fix window banks and level-by-level roof forms.
