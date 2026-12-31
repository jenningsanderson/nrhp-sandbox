---
nrhp_ref: '82000221'
name: Marks, M. J., House
state: idaho
county: ada
city: Boise
address: 1001 Hays St.
gers_id: be0e8054-6cf8-4711-a872-715c83282632
overture_version: 2
status: finished
held_reason: null
lon: -116.20114525
lat: 43.62214
eave_height_m: 6.5
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000221.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000221.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000221
sculpt: sculpt.py
anchor:
  lon: -116.20114525
  lat: 43.62214
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005872158bdf0c5dc00dfad2db9fcf4540a643a7e7dd0c5dc09b1e1494a2cf454011acaa97df0c5dc0828e56b5a4cf4540da1ce736e10c5dc0f56915fda1cf45405872158bdf0c5dc00dfad2db9fcf4540
  bbox:
  - -116.201246
  - 43.622066
  - -116.201044
  - 43.622214
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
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

# 82000221 — Marks, M. J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"colonial revival bungaloid southwest corner Tenth/Hays, two full stories low-pitched roof exposed rafters hipped porches both streets, first story stone, second flared dark shingles, hip dormer front below short lateral ridge, turned columns, Hays porch smaller, Tenth porch to corner, stone chimney Tenth side". Photo corner.

## Match decision

Chosen be0e8054 v2 dist4.6 area133m2, 12.2x13.2m near-square matching text "plan almost exactly square"; 5a9d8a97 SW across Hays rejected.
Anchor = footprint ring vertex-mean (-116.20114525, 43.62214), never the NRHP point
(-116.20103385699997, 43.622198181000044).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 6.5 m / total 9.3 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.52, 0.42, 0.32, 1], roof [0.34, 0.32, 0.3, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Sleeping/enclosed rear porches simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/3/4/3/4 = 3.6
Verdict: PASS
Largest discrepancy: second story is plain light tan rather than flared dark shingles
footprintProblem: none

Near-square two-story plan in a well-fitting footprint, low-pitched hip roof with front dormer, hipped porches to both streets on turned columns, stone first story and tall stone chimney all match the nomination and corner photo. Dark shingle material and some upper openings are simplified, but massing and features carry it over the threshold.
