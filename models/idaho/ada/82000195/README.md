---
nrhp_ref: '82000195'
name: William Dunbar House
state: idaho
county: ada
city: Boise
address: 1500 W. Hays St.
gers_id: c05114a4-9443-40da-976c-9c6e0b81e29f
overture_version: 2
status: finished
held_reason: null
lon: -116.206583
lat: 43.625465
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000195.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000195.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000195
sculpt: sculpt.py
anchor:
  lon: -116.206583
  lat: 43.625465
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b20ddc813a0d5dc070287cb60ed0454013640454380d5dc0b83cd68c0cd04540ba66f2cd360d5dc07ba2ebc20fd045405a10cafb380d5dc0328e91ec11d04540b20ddc813a0d5dc070287cb60ed04540
  bbox:
  - -116.206696
  - 43.625383
  - -116.20647
  - 43.625547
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

# 82000195 — William Dunbar House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"one-story frame colonial cottage, bungaloid proportions, lateral block with side-facing gables covered with wide clapboards, lateral ridgebeams either side of higher hipped central section with short lateral ridge, centered entrance with sidelights through small gabled portico with miniature barrel vault on fluted Doric columns, brick parapet stoop, triple nine-over-one sash either side, gable lunettes and eave returns, exterior chimney on left side, rear porch and sleeping porch, north dormer 1934 (photo from south)"

## Match decision

Point-in outline 13.2x13.4 m converging with lateral cottage block plus rear porches; neighbouring outline rejected.
Chosen GERS c05114a4-9443-40da-976c-9c6e0b81e29f v2 score 90.0 dist 0.0 m
area 170.8 m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean (-116.206583, 43.625465), never the NRHP point
(-116.20656830799999, 43.625478186000066).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination; documented size
   inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat
   sash, dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled.

Heights eave 3.6 m / total 6.8 m from documented dimensions
where given and photo proportion. Wall [0.82, 0.78, 0.7, 1], roof [0.4, 0.36, 0.31, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor
left white/absent so the texture carries the colour.
Gaps: Barrel vault portico approximated with low gable; rear porch positions from text.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/3/4/4 = 3.8
Verdict: PASS
Largest discrepancy: barrel-vault portico is approximated by a low gable and windows are tall/narrow
footprintProblem: none
One-story lateral cottage, side gables, higher hipped centre, centred portico with sidelights, triple sash groups, exterior chimney, rear dormer and point-in footprint match nomination and south photo.
