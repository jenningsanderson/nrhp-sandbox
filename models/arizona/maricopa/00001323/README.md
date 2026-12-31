---
nrhp_ref: '00001323'
name: Irving School
state: arizona
county: maricopa
city: Mesa
address: 155 N. Center St.
gers_id: c419b167-8d8b-4575-9af5-3e3c2849cff6
overture_version: 2
status: finished
held_reason: null
lon: -111.83089925
lat: 33.41879608
eave_height_m: 3.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001323.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001323.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001323
sculpt: sculpt.py
anchor:
  lon: -111.83089925
  lat: 33.41879608
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000bd67c98830f55bc0e4011bc693b5404010a5074f32f55bc020bea7cd93b54040c3c2a45332f55bc0517cc6cf90b540405dda159f27f55bc05753a3a190b54040e05c0d9a27f55bc0de2a3ef493b54040fbd3a12e2df55bc0251fbb0b94b54040f5b7a9262df55bc0a070766b99b54040cd165ae729f55bc0bdb7335d99b54040c7fa61df29f55bc04abc97569eb54040adda35212df55bc097b503649eb5404066fdc11b2df55bc07ec3e9c9a1b5404044ee337829f55bc0074bd0baa1b540403ed23b7029f55bc0f2b391eba6b54040a508ba0732f55bc087a17a10a7b54040ece52d0d32f55bc08923b48aa3b54040ac13e17030f55bc0e226fe83a3b54040bd67c98830f55bc0e4011bc693b54040
  bbox:
  - -111.8311967
  - 33.4184763
  - -111.8305421
  - 33.4191609
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001323 — Irving School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1936 one-storey E-plan school, overall approx 168x240ft, symmetrical Federal Moderne front with Ranch low gable roofs, ribbon windows with stylized lintels, central entry. Photo 1 viewed (later MAC signage not modelled).

## Match decision

Chosen GERS `c419b167-8d8b-4575-9af5-3e3c2849cff6` v2, score 90.0, dist 0.0 m,
area 2660.4 m², margin vs next listed candidate 65.0.
score90 point-in-footprint E-shaped 2660m2; confident.
Anchor = footprint ring vertex-mean (-111.83089925, 33.41879608), never the NRHP point
(-111.83102426999994, 33.418916111000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

Heights eave 3.6 m / total 5.4 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.86, 0.8, 0.7, 1], roof [0.42, 0.34, 0.28, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture stucco. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 00001323 Irving School

Scores: 4/3.5/3.5/3.5/4.5 = 3.80
Verdict: PASS
Largest discrepancy: ribbon windows collapse to dense dark dashes/bowties at this scale; stylized lintels not legible
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

Confident point-in E-plan is unmistakable: front spine plus three low-gable ranges, symmetrical central entry with porch slab/columns/steps, regular classroom ribbon rhythm on range sides/ends. Later MAC signage correctly not modelled. Palette from sculpt.py/README: pale stucco, brown low gable roofs, dark glass.

Regression/detail: no roofless ranges (all ranges gabled), no floating bbox openings over E-plan notches in either render, bands trim not accent-black, no unevidenced chimneys/dormers/signage, entry porch attached. Footprint 4.5: score 90 point-in E-shaped 2660.4 m2, margin 65.
