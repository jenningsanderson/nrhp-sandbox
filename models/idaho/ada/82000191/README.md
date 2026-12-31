---
nrhp_ref: '82000191'
name: John Daly House
state: idaho
county: ada
city: Boise
address: 1015 W. Hays St.
gers_id: b936f843-cd88-43f6-b2bd-c64e63002de3
overture_version: 1
status: finished
held_reason: null
lon: -116.20024037499999
lat: 43.621635
eave_height_m: 7.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000191.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000191.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000191
sculpt: sculpt.py
anchor:
  lon: -116.20024037499999
  lat: 43.621635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d1c2afa2d00c5dc0e94889b894cf4540f3c06ca7d20c5dc098141f9f90cf454071e888d7d00c5dc09fc321c08ecf4540848a60d2ce0c5dc0f0f78bd992cf4540d1c2afa2d00c5dc0e94889b894cf4540
  bbox:
  - -116.2003573
  - 43.6215439
  - -116.2001234
  - 43.6217261
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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

# 82000191 — John Daly House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"two-story Georgian revival, coursed sandstone first floor and stucco second, monumental portico outset over balconied veranda across entire south facade and back along east side to gabled ell, truncated hip roof, front pediment on four two-story Corinthian columns pierced with oxeye window, veranda supports pairs of Ionic columns triplets at corners (photos from east-northeast and northwest)"

## Match decision

Nearest outline 11.2x17.2 m converging with house plus veranda/portico depth; neighbouring houses 9-11 m away rejected.
Chosen GERS b936f843-cd88-43f6-b2bd-c64e63002de3 v1 score 35.7 dist 4.3 m
area 186.0 m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean (-116.20024037499999, 43.621635), never the NRHP point
(-116.200172281, 43.62174195400007).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination; documented size
   inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat
   sash, dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled.

Heights eave 7.6 m / total 11.0 m from documented dimensions
where given and photo proportion. Wall [0.66, 0.58, 0.48, 1], roof [0.36, 0.32, 0.28, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor
left white/absent so the texture carries the colour.
Gaps: East ell and rear kitchen porch simplified; stucco upper carried by trim material (two-tone split).
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/4/4/4 = 4.0
Verdict: PASS
Largest discrepancy: balcony balustrade and paired/triplet veranda columns are simplified
footprintProblem: none
Monumental pedimented portico on four two-story columns with oxeye, wraparound veranda, sandstone first floor, stucco second, truncated hip roof and converging footprint match nomination and both photos.
