---
nrhp_ref: '10000581'
name: St. Pauli Norwegian Evangelical Lutheran Church
state: minnesota
county: big_stone
city: Almond Township
address: 33022 U.S. HWY 75
gers_id: 01975916-82f1-4e1a-8b9c-a320a5d77d2b
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; identity_held: score 0 dist 43.6m sole rural candidate'
lon: -96.43113424
lat: 45.42652172
eave_height_m: 4.5
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000581.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000581.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000581
sculpt: sculpt.py
anchor:
  lon: -96.43113424
  lat: 45.42652172
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000c0531223951b58c06458c51b99b64640603134e8951b58c0e7dabc1699b64640a70ea8ed951b58c05776c1e09ab646407c2766bd981b58c0b77efacf9ab64640e14b97b4981b58c02f3196e997b6464064100eac991b58c0b2b38de497b646403a9160aa991b58c0dc7af25597b64640115a6a18991b58c030794d5997b64640f3fba314991b58c0c59a801596b646402578431a951b58c00c8ffd2c96b64640c0531223951b58c06458c51b99b64640
  bbox:
  - -96.4312544
  - 45.4264552
  - -96.4309755
  - 45.4266015
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; identity_held: score 0 dist 43.6m sole rural candidate'
  sculptor_agent: mn15 c5268b9c+b750de25
  judge_agent: mn15 judge 2544d0c3 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000581 — St. Pauli Norwegian Evangelical Lutheran Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1896 white wood-frame Late Victorian/Gothic church, main body 46x30 ft, 1911 north addition 30x20 ft, front entrance west to US-75, stone foundation, asphalt shingle roof; photo 1 shows tall front tower/steeple. Section 7 summary + Photos viewed.

## Match decision

Chosen GERS `01975916-82f1-4e1a-8b9c-a320a5d77d2b` v4, score 0.0, dist 43.6 m,
area 268.7 m², sources Microsoft ML Buildings, evidence [].
awaiting judge; identity_held: score 0/dist 43.6m but sole rural candidate and outline shape (main block + north addition + west tower notch) converges with nomination; ML outline inflated vs 46ft length. Anchor = footprint ring vertex-mean (-96.43113424, 45.42652172), never the NRHP point [-96.43114753799995, 45.42606387600006].

## Model / stages / palette / heights

1. Massing: footprint-frame bounds u -6.6..12.4, v -7.4..2.8 m at 0°, roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps, signs/crosses as documented; lettering not modelled.

Palette wall [0.92, 0.9, 0.85, 1], roof [0.25, 0.24, 0.24, 1], accent [0.35, 0.3, 0.25, 1], texture clapboard.
Heights eave 4.5 m / total 16.0 m. Eave 4.5m, steeple total ~16m from photo proportion; nomination gives plan dims only.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 10000581 St. Pauli Norwegian Evangelical Lutheran Church

Independent critical judge (separate from sculptor, mn15 retry). Compared candidate render and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn15 (11000469 Photos not digitized, text-only). Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3. Wall colour is in the embedded wall texture, which the PNG renderer does not show.

Scores: 3.0/3.0/3.0/3.5/2.0 = 2.9
Verdict: HELD
Largest discrepancy: modelled main block is about 19.0x10.2 m and north addition about 13.4x6.0 m, versus documented 46x30 ft (14.0x9.1 m) main body and 30x20 ft (9.1x6.1 m) addition, on a score-0 footprint 43.6 m from the NRHP point
footprintProblem: unsure-match

Massing/roof: white wood-frame gabled nave, north addition and west vestibule tower/steeple with cross are recognisable from the photo, but both volumes are stretched along u. Openings/bays: regular Gothic side windows, tower door and small arch window above it are present; five south windows are not verified by the distant photo. Features: stone-foundation band and steps present, steeple is a broad pyramid rather than the slender photo spire. Materials/color: white clapboard and dark asphalt roof correct. Footprint fit: sole rural candidate and shape convergence help, but score 0/dist 43.6 m and 268.7 m2 ML area versus about 184 m2 documented plan leave identity and placement unproven.

Regression/detail check: stage-3 band/cross/steps add no irregular openings; silhouette correctly has a cross-topped steeple (not a statue/finial), no dormers or chimney invented.
