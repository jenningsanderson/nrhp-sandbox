---
nrhp_ref: '82000280'
name: LDS Stake Office Building
state: idaho
county: bear-lake
city: Paris
address: S. Main St.
gers_id: 8106f7ed-6193-457d-aed6-ae8d3e9aa882
overture_version: 2
status: finished
held_reason: null
lon: -111.40144000000001
lat: 42.22549
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000280.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000280.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000280
sculpt: sculpt.py
anchor:
  lon: -111.40144000000001
  lat: 42.22549
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009f76f86bb2d95bc02fdffab0de1c45409f76f86bb2d95bc007b47405db1c45409430d3f6afd95bc007b47405db1c45409430d3f6afd95bc02fdffab0de1c45409f76f86bb2d95bc02fdffab0de1c4540
  bbox:
  - -111.401515
  - 42.225434
  - -111.401365
  - 42.225546
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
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

# 82000280 — LDS Stake Office Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1910 former LDS Stake Office, west side S Main: approximately square 1.5-story buff-brick bungalow/Prairie/Romanesque, broad outset two-story entry pavilion east with round-arched portal and two small upper sash, pairs of segmentally-arched sash flanking, hipped roof ridge front-to-back drawn forward over entry, large hipped dormers sides/back with flared shingled sides, corbelled brick chimneys either side, rusticated red stone sills/bands on pilasters. Photo from east.

## Match decision

Point-in-footprint chosen 8106f7ed v2 score90.0 dist0.0 area153.1m2 12.3x12.5m, square plan converges with text; distinct from adjacent Tithing Office 7363d788 north (82000286).
Anchor = footprint ring vertex-mean (-111.40144000000001, 42.22549), never the NRHP point
(-111.40148032499997, 42.22544925300008).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 4.6 m / total 7.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.78, 0.68, 0.52, 1], roof [0.35, 0.32, 0.3, 1],
accent [0.1, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Dormer/chimney exact positions from text+photo proportion; rear openings at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82000280

Scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Side/back dormers are small gabled boxes rather than the documented large hipped dormers with flared shingled sides, and the entry pavilion cap reads as a steep pyramid.
footprintProblem: none

East facade matches the photo well: broad outset two-story entry pavilion, round-arched portal, two small upper sash, and pairs of segmentally-arched sash flanking, in buff brick (wall texture carries colour, baseColorFactor white in glTF) under a hipped roof with front-to-back ridge and flagpole. Point-in-footprint 153 m2 square plan converges with the approximately square 1.5-story text; corbelled chimneys either side present. Side elevations carry three plain sash and the dormers are undersized, but massing, openings and footprint are sound.
