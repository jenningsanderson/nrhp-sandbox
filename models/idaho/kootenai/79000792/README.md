---
nrhp_ref: '79000792'
name: Coeur d'Alene City Hall
state: idaho
county: kootenai
city: Coeur d'Alene
address: 5th and Sherman Sts.
gers_id: b06bb57d-190a-4f18-aeb8-e690538dd391
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: wrong-shape
identity_confidence: high
lon: -116.779485967
lat: 47.673215817
eave_height_m: 12.0
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000792.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000792.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000792
sculpt: sculpt.py
anchor:
  lon: -116.779485967
  lat: 47.673215817
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000020196140e5315dc08dd7176426d64740eccf8fd0e0315dc0feee1d3526d64740e0698d9ce0315dc0c4b70b282fd6474098248568e3315dc0b2a83e462fd64740a961646ee3315dc077aa32422ed6474026f03d12e5315dc0ad61d0532ed6474020196140e5315dc08dd7176426d64740
  bbox:
  - -116.7796174
  - 47.673041
  - -116.7793342
  - 47.6733177
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000792 — Coeur d'Alene City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

three-story Renaissance Revival brick city hall raised smooth stone foundation, round-arched entry modillion keystone terra-cotta spandrels, outset brick Ionic pilasters terra-cotta caps frieze/cornice balustrade separating first/second, two-story Corinthian pilasters upper bays garlanded galvanized cornice dentils, third flat-arched lintels leaf keystones. Photo corner, paired windows three bays front.

## Match decision

First Interstate Bank candidate dist1.0m at 5th/Sherman, historic city hall reused as bank; named modern City Hall 305m away rejected; L outline simplified.
Anchor = footprint ring vertex-mean (-116.779485967, 47.673215817), never the NRHP point
(-116.77962110199996, 47.67325165800003). Overture 2026-12-16.0, GERS b06bb57d-190a-4f18-aeb8-e690538dd391 v2,
score 39.0, dist 1.0m, area 587.7m2.
footprintProblem: wrong-shape. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 0deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 12.0 m / total 13.0 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.59, 0.43, 0.33, 1], roof [0.34, 0.32, 0.3, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: front orientation south to Sherman inferred; balustrade as band. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (judge HELD round)

L outline restored: north-east leg added per footprint (NW notch), with windows on leg/notch faces; outset Ionic (1st) and two-story Corinthian pilasters with caps, balustrade between 1st/2nd, garland swags at cornice, arched-entry spandrel band.
`rounds/stage-5.gltf` = `candidate.gltf` (clean no-args sculpt.py, FOOTPRINTS ring-mean anchor unchanged). Rendered 4 azimuths; no floating parts; plain sash, dark glazing [0.10,0.14,0.18]. Awaiting independent re-judge; JUDGE.md unchanged.

## Judge reviews

Scores: 3.5/3.5/2.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: L outline squared off; Ionic/Corinthian pilasters, balustrade and arched entry barely read
footprintProblem: wrong-shape
Final scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: L outline restored but footprint wrong-shape cap; round-arched entry still rectangular door
footprintProblem: wrong-shape
