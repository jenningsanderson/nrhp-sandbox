---
nrhp_ref: 03001282
name: North Conway 5 and 10 Cent Store
state: new-hampshire
county: carroll
city: North Conway
address: 2683 Main St.
gers_id: 5619eb80-9be7-492d-a5cf-8aca8ee5d866
overture_version: 1
status: finished
held_reason: null
lon: -71.12721488333334
lat: 44.05273441666666
eave_height_m: 7.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001282.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001282.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001282
sculpt: sculpt.py
anchor:
  lon: -71.12721488333334
  lat: 44.05273441666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002389b9ff23c851c0a9bf5e61c10646403f7c4f9b27c851c0bc64d295be0646408da9054026c851c0ee98ba2bbb064640fb438e0821c851c0c8b02f7ebf064640421bca9a22c851c0fb41b85dc3064640942af63c24c851c0de2e4503c20646402389b9ff23c851c0a9bf5e61c1064640
  bbox:
  - -71.1274174
  - 44.052587
  - -71.1270162
  - 44.0528371
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 12766158-ec8c-48ff-82f5-e11f3783d6e5
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001282 — North Conway 5 and 10 Cent Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

2.5-story wood-frame c1840/c1900 Boom Town Front store, gable end to Main St (SW, u=-16), 3x5 bays, narrow clapboard, corner boards/frieze, granite foundation, asphalt gable roof, tall narrow square brick chimney at NE corner of front roof, recessed entry between large plate-glass display windows wrapping NW corner on steel posts, hand-crank awning full width, bracketing under sign band, 2/2 second-story sash, louvered gable panel centered on Boom Town front, 1-story c1940 back ell east/NE with painted steel roof, small square paired casements (4 N, 4 S, 1 E). Photos 1/3/5 viewed: dark brown-gray siding, white trim, sign band.

## Match decision

confident: 5619eb80-9be7-492d-a5cf-8aca8ee5d866 v1 score 90.0 dist 0.0m area 403.1m2 name=Zeb's General Store evidence=['point-in-footprint', 'dist 0.0m']. Overture release 2026-12-16.0.
Anchor = primary footprint ring vertex-mean (-71.12721488333334, 44.05273441666666), never the NRHP point [-71.12721896999994, 44.05276137300007].


## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 30°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or flagged inference).
3. Refinement: bands/cornices, porches/porticoes, chimneys, dormers, signs (lettering not modelled), steps/rails as documented.

Heights eave 7.2 m / total 9.0 m. Eave 7.2m/total 9.0m (Boom Town parapet 8.8m) from 2.5-story form + photos.
Mapillary: not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 03001282 North Conway 5 and 10 Cent Store
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Add documented lower side bays so long elevations are not blank below second story
footprintProblem: none
Boom Town false front, sign band, awning, plate-glass displays and tall NE chimney read clearly vs photos.
Front 3-bay upper rhythm is right, but side elevations have upper sash only and blank lower walls.
Dark brown-gray clapboard/white trim palette and back ell with paired casements are convincing; identity point-in-footprint as Zeb's.
