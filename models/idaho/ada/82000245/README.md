---
nrhp_ref: '82000245'
name: St. John's Cathedral Block
state: idaho
county: ada
city: Boise
address: 8th and Hays, 9th and Fort Sts.
gers_id: 8f21b3b3-d99f-429e-bf06-4896c6af46fa
overture_version: 2
status: held
held_reason: awaiting independent judge
lon: -116.19861194285714
lat: 43.62146950714286
eave_height_m: 11.0
total_height_m: 27.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000245.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000245.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000245
sculpt: sculpt.py
anchor:
  lon: -116.19861194285714
  lat: 43.62146950714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000005a10cafbb80c5dc0ea060abc93cf45407077d66ebb0c5dc0c3e1bb838ecf4540a1ed3d01b90c5dc02f14b01d8ccf4540488b3386b90c5dc042e1fd028bcf45401f155a31b70c5dc0b446f3b688cf4540c659c7a7b60c5dc09c74b6db89cf4540dad028b8b30c5dc0a9e628f686cf454003da0c26b40c5dc0741b1e0c86cf454015037f53b30c5dc0da42eb3c85cf454046d8a667b00c5dc02a2966738bcf45407a0d0bffb30c5dc010655efd8ecf454039c25895b30c5dc0e0f42ede8fcf4540a355d22fb60c5dc01aed026f92cf4540fcf95ba7b60c5dc0f12bd67091cf45405a10cafbb80c5dc0ea060abc93cf4540
  bbox:
  - -116.19894
  - 43.6212536
  - -116.1982669
  - 43.621696
publishable: true
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: null
  footprint_fit: null
  held_reason: awaiting independent judge
  review_status: not yet judged
---

# 82000245 — St. John's Cathedral Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Block contains Romanesque revival stone cathedral on southeast corner; two-and-a-half-story brick/stone/stucco Bishop Glorieux house southwest, squarish 43-by-54ft block, slightly flared hipped roof, large gabled half-timbered dormers, brick first story on rusticated stone, porch on double Doric columns, corbelled brick chimney; two-story flat-roofed red brick St Joseph's School northwest, 84ft8in by 61ft8in, entrance centred facing Fort, mission-style gable; two-story concrete gymnasium northeast, eight-bay facade. Photos: Bishop house from southwest, school from southeast, gymnasium.

## Match decision

Cathedral 8f21b3b3 named Cathedral of Saint John the Evangelist area1230m2 is anchor; school+gymnasium merged 81ef1603 area2214m2 and Bishop house 68750714 area417m2 modelled as the other block buildings, rejected as anchor. Hence one-of-several. Cathedral stone colour carries wall; brick school/gym in roof-tone two-tone split.
Anchor = footprint ring vertex-mean (-116.19861194285714, 43.62146950714286), never the NRHP point
(-116.19856234299999, 43.62164064600006).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 55.6 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 11.0 m / total 27.5 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.62, 0.54, 0.44, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Cathedral interior/apse simplified; school/gym split within merged outline by documented school size; dormer half-timbering not differentiated beyond trim bands.
Mapillary not used — NPS text/photos were sufficient.
