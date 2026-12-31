---
nrhp_ref: '82000196'
name: Pedro Echevarria House
state: idaho
county: ada
city: Boise
address: 5605 State St.
gers_id: 5756ba6c-a168-4a50-b1e0-64b97471b3bb
overture_version: 3
status: finished
held_reason: null
lon: -116.2589495
lat: 43.65564225
eave_height_m: 3.6
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000196.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000196.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000196
sculpt: sculpt.py
anchor:
  lon: -116.2589495
  lat: 43.65564225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d9b5bddd92105dc006836beee8d3454080d250a390105dc0b6494563edd345408b321b6492105dc04a5f0839efd34540e415889e94105dc06a1492ccead34540d9b5bddd92105dc006836beee8d34540
  bbox:
  - -116.259071
  - 43.655546
  - -116.258828
  - 43.655738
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

# 82000196 — Pedro Echevarria House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"one-story red brick and frame house, thirty-by-sixty-foot rectangular plan, narrow-end front-facing gable over inset cross-facade porch with centered parapeted steps, low brick porch walls with stone coping, blocky brick posts supporting very low-pitched gable, stuccoed gable with three vertical fictive half-timber strips and figure-four brackets, lattice apex, exposed rafters, bracket-supported gable over squared oriel bay in dining room wall, brick exterior chimney forward from bay, continuous stone lintels and sills (photo from northeast)"

## Match decision

Nearest outline 18.7x10.7 m converging with documented 60x30 ft (18.3x9.1 m) plan plus oriel bay; larger neighbouring outline rejected.
Chosen GERS 5756ba6c-a168-4a50-b1e0-64b97471b3bb v3 score 37.9 dist 2.1 m
area 197.5 m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean (-116.2589495, 43.65564225), never the NRHP point
(-116.25900293099994, 43.655543359000035).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination; documented size
   inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat
   sash, dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled.

Heights eave 3.6 m / total 6.6 m from documented dimensions
where given and photo proportion. Wall [0.55, 0.3, 0.22, 1], roof [0.38, 0.34, 0.3, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor
left white/absent so the texture carries the colour.
Gaps: Frame rear portion tone not differentiated; oriel side from text (east wall).
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/3/3/4/4 = 3.6
Verdict: PASS
Largest discrepancy: half-timber strips protrude as thin sticks and oriel/porch detail is simplified
footprintProblem: none
Narrow-end front gable over inset porch with brick posts and parapeted steps, stucco gable, red-brick 30x60 ft plan, side oriel and forward chimney match nomination and northeast photo; footprint converges with documented dimensions plus bay.
