---
nrhp_ref: '82000304'
name: Shepherd Hardware
state: idaho
county: bear-lake
city: Paris
address: Main St. north of Center
gers_id: 5cac8a04-4080-4acb-85a9-4383c0880b8f
overture_version: 2
status: held
held_reason: awaiting independent judge
lon: -111.40142189999999
lat: 42.2271332
eave_height_m: 4.6
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000304.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000304.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000304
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
footprint_problem: too-big
quality:
  verdict: HELD
  score: null
  footprint_fit: null
  held_reason: awaiting independent judge
  review_status: not yet judged
---

# 82000304 — Shepherd Hardware

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story brick, 'long rectangular plan and a narrow storefront' set back from Main; front two-thirds buff brick on stone, rear red-yellow brick; plain brick pilasters, corbelled/outset-brick cornice and toothed band on parapet; shopfront mostly glass, inset central double entry, display windows vertically bisected, deep upper lights. Photo from east.

## Match decision

Point-in merged outline 5cac8a04 v2 score90 dist0 area882m2; northern strip (v8..17, 26x9m) is the long narrow hardware block, southern remainder is adjoining commercial fabric demoted to plinth. Rejected 28.7m candidate north.
Candidate 5cac8a04-4080-4acb-85a9-4383c0880b8f v2 score 90.0 dist 0.0m area 882.4m2.
Anchor = footprint ring vertex-mean (-111.40142189999999, 42.2271332), never the NRHP point
(-111.40149171899998, 42.227250455000046).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north, rotated 0 deg);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where shingle gables meet siding.

Heights eave 4.6 m / total 5.3 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.72, 0.58, 0.42, 1], roof [0.32, 0.28, 0.25, 1],
accent [0.1, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Exact party-wall line and rear-section colour change approximated; side walls blank as adjoining.
Mapillary not used — NPS text/photos were sufficient.
