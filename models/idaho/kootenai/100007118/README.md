---
nrhp_ref: '100007118'
name: Hamilton, Boyd and Alta, House
state: idaho
county: kootenai
city: Coeur d'Alene
address: 627 North Government Way
gers_id: a5da7fa0-acd5-4406-bddb-b4ddf33979ba
overture_version: 2
status: finished
held_reason: null
footprintProblem: none
identity_confidence: high
lon: -116.786636225
lat: 47.678300288
eave_height_m: 6.1
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007118.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007118.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007118
sculpt: sculpt.py
anchor:
  lon: -116.786636225
  lat: 47.678300288
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000cd4b0f5457325dc01e49ee55d0d6474098ab7a5457325dc0dc6dcd0cd1d647402d6eed8e56325dc0dc6dcd0cd1d647408c8d2f9056325dc05ecaafd5d4d64740e52b819458325dc0c90ad9d4d4d647401acc159458325dc0b7b98cf6d3d6474072535e865a325dc08e3adff4d3d6474013341c855a325dc0f5c94054d0d64740cd4b0f5457325dc01e49ee55d0d64740
  bbox:
  - -116.7867752
  - 47.6782327
  - -116.7865331
  - 47.6783702
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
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

# 100007118 — Hamilton, Boyd and Alta, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

1908 two-story cross-gabled Colonial Revival, facade east, large wrap-around porch east+north with Tuscan columns/balustrade/pediment over entry, curved north-east porch wall five windows, triple bay south of entry under hip overhang, clapboard with shingles in gables, Palladian window east gable, north cross-gable ribbon windows + gable vent + brick chimney, south bay window + ribbon three above, enclosed rear porch southwest, dark asbestos shingle roof, concrete foundation. NPS PDF not digitized; Idaho SHPO nomination PDF used as substitute.

## Match decision

point-in-footprint area240m2 outline 18.1x15.2m matches house+porch; garage separate candidate not modelled.
Anchor = footprint ring vertex-mean (-116.786636225, 47.678300288), never the NRHP point
(-116.78662799999995, 47.67828900000006). Overture 2026-12-16.0, GERS a5da7fa0-acd5-4406-bddb-b4ddf33979ba v2,
score 90.0, dist 0.0m, area 240.5m2.
footprintProblem: none. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 90deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 6.1 m / total 9.4 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.84, 0.82, 0.76, 1], roof [0.23, 0.23, 0.25, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: SHPO substitute for NPS; porch curve simplified to angled segments; colour from B/W/colour figures. Mapillary not used — nomination text/photos were sufficient.

## Judge reviews

Scores: 4/3.5/3.5/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Curved NE porch wall and Palladian gable window simplified
footprintProblem: none
