---
nrhp_ref: '82000291'
name: Pendrey Drug Store Building
state: idaho
county: bear-lake
city: Paris
address: Main and Center Sts.
gers_id: 5cac8a04-4080-4acb-85a9-4383c0880b8f
overture_version: 2
status: held
held_reason: awaiting independent judge
lon: -111.40142189999999
lat: 42.2271332
eave_height_m: 7.0
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000291.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000291.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000291
sculpt: sculpt.py
anchor:
  lon: -111.40142189999999
  lat: 42.2271332
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000002db5de6fb4d95bc00d36751e151d454015731074b4d95bc0f1b8a816111d4540daa84e07b2d95bc0213d450e111d4540c366800bb2d95bc0876a4ab20e1d4540d1967329aed95bc0b7eee6a90e1d4540e8d84125aed95bc00fd253e4101d454090c18a53add95bc00fd253e4101d4540a703594fadd95bc029e78bbd171d454010ea2285b2d95bc0fa62efc5171d4540f8a75489b2d95bc03dba1116151d45402db5de6fb4d95bc00d36751e151d4540
  bbox:
  - -111.401639
  - 42.22701
  - -111.401203
  - 42.227288
publishable: true
footprint_problem: merged
quality:
  verdict: HELD
  score: null
  footprint_fit: null
  held_reason: awaiting independent judge
  review_status: not yet judged
---

# 82000291 — Pendrey Drug Store Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Pendrey Drug Store 1890s NW corner Main/Center: two-story buff brick approx 50ft on Center x 20ft on Main, corner entrance, gabled roof behind tall parapet/false front front+corner with outset cornice course inset panels toothed bands, tall segmentally-arched sash upper (two Main, one corner, five Center), wooden lintel scalloped frieze, transom lights bisected display windows coffered panels, two interior chimneys, rear lean-to. Photo from southeast.

## Match decision

Chosen 5cac8a04 v2 score39.5 dist0.5m but 882m2 35.9x30.9m merged block vs documented 15.2x6.1m; drug store modelled at documented scale inset SE corner toward Main/Center intersection, remainder demoted to plinth, hence merged.
Anchor = footprint ring vertex-mean (-111.40142189999999, 42.2271332), never the NRHP point
(-111.40124822399997, 42.22707118500006).
footprintProblem: merged

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 7.0 m / total 8.4 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.74, 0.64, 0.5, 1], roof [0.38, 0.35, 0.32, 1],
accent [0.1, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Inset position approximate; storefront damage/vehicle door not modelled, original disposition restored from text.
Mapillary not used — NPS text/photos were sufficient.
