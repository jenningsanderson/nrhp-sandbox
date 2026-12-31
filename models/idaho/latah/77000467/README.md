---
nrhp_ref: '77000467'
name: Ridenbaugh Hall
state: idaho
county: latah
city: Moscow
address: University of Idaho campus
gers_id: 59e533ce-eb32-4ed4-b192-c72bf5064fb3
overture_version: 2
status: finished
held_reason: null
lon: -117.00895922222223
lat: 46.72441434444445
eave_height_m: 11.0
total_height_m: 13.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000467.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000467.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000467
sculpt: sculpt.py
anchor:
  lon: -117.00895922222223
  lat: 46.72441434444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000d48e2caa8f405dc0bcda9b29be5c47403cb4d9a296405dc0c8e47915be5c47400c19349996405dc025d291b7b75c474031e47dc193405dc0618e1ebfb75c4740f02202c493405dc024fa6b68b95c4740c1768b1b92405dc0a177746db95c4740cd97721992405dc054b252f7b75c474063b9a5d590405dc0a8b0adfab75c47406f53f2a08f405dc0fbae08feb75c4740d48e2caa8f405dc0bcda9b29be5c4740
  bbox:
  - -117.0091941
  - 46.7243566
  - -117.0087664
  - 46.7245533
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 77000467 — Ridenbaugh Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

1902 three-story brick Italian Renaissance Revival, centered second-story frame loggia with Ionic columns supporting garlanded frieze and hipped roof, main entry below loggia round-arched portal flanking round windows, second-story round-arched windows connected by stone band, rusticated stone sills/bandings between floors and below third windows. Photo front/side from south: hip roof, regular arched bays, loggia right-center.

## Match decision

Named Ridenbaugh Hall, 8.6m from point score56, 647m2 outline with south loggia notch; rejected FarmHouse S. Chosen 59e533ce-eb32-4ed4-b192-c72bf5064fb3 v2, score 56.4, dist 8.6 m,
area 646.6 m2. Anchor = footprint ring vertex-mean (-117.00895922222223, 46.72441434444445),
never the NRHP point (-117.00885005399999, 46.724286877000054).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 11.0 m / total 13.9 m from nomination form, documented
dimensions and photo proportion. Wall [0.55, 0.27, 0.2, 1], roof [0.38, 0.4, 0.42, 1],
accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

## Judge reviews

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Second-story loggia shrunk to small porch and arched windows repeated on first floor where photo/text show rectangular; Ionic columns/frieze absent
footprintProblem: none
