---
nrhp_ref: '85001761'
name: Christ Church--Episcopal
state: minnesota
county: swift
city: Benson
address: 310 13th St., N.
gers_id: f76b5d94-a877-4a4e-bdf4-e0df3fc4d582
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.59914549
lat: 45.31575375
eave_height_m: 4.5
total_height_m: 17.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001761.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001761.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001761
sculpt: sculpt.py
anchor:
  lon: -95.59914549
  lat: 45.31575375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000007ad7eabc57e657c0c54ec29668a84640d4539a8356e657c071981e0368a846401601a9a855e657c052cf27976ba846401a59e83958e657c06fb488cd6ca846403ed3a64558e657c0b74ce19c6ca8464084d558c25ae657c0da3631c96da846406013e3465be657c08d8bb49e6ba846405083b3a558e657c035eac6606aa84640674fb80d59e657c0a10216af68a8464009a9dbd957e657c077cb1f1d68a846407ad7eabc57e657c0c54ec29668a84640
  bbox:
  - -95.5993211
  - 45.3156742
  - -95.5989782
  - 45.3158504
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn15 c5268b9c+b750de25
  judge_agent: mn15 judge 2544d0c3 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001761 — Christ Church--Episcopal

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1879 Early Gothic Revival church 20x56 ft, gray board-and-batten, steep gabled roofs, pointed-arch stained/leaded windows, three-bay nave, small gabled apse, intersecting transepts, 56ft square entrance tower at east end (after 1966 move/180-degree turn) with flared second story, pyramidal shingled spire with flared belfry openings + cross, tripartite west apse window. Photos viewed.

## Match decision

Chosen GERS `f76b5d94-a877-4a4e-bdf4-e0df3fc4d582` v4, score 35.6, dist 4.4 m,
area 270.6 m², sources Microsoft ML Buildings, evidence ['dist 4.4m'].
awaiting judge; footprint 270m2 inflated/merged vs 20x56ft church; documented dims modelled within it. Anchor = footprint ring vertex-mean (-95.59914549, 45.31575375), never the NRHP point [-95.59933798099996, 45.31574614200008].

## Model / stages / palette / heights

1. Massing: footprint-frame bounds u -8.5..8.5, v -3..3 m at -18.4°, roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps, signs/crosses as documented; lettering not modelled.

Palette wall [0.62, 0.62, 0.6, 1], roof [0.3, 0.29, 0.28, 1], accent [0.4, 0.36, 0.3, 1], texture clapboard.
Heights eave 4.5 m / total 17.1 m. Eave 4.5m, ridge 8.2m, tower/spire total 17.1m = documented 56ft tower.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 85001761 Christ Church--Episcopal

Independent critical judge (separate from sculptor, mn15 retry). Compared candidate render and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn15 (11000469 Photos not digitized, text-only). Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3. Wall colour is in the embedded wall texture, which the PNG renderer does not show.

Scores: 3.5/3.5/3.5/3.0/2.5 = 3.2
Verdict: HELD
Largest discrepancy: 270.6 m2 footprint is about 2.6x the documented 20x56 ft church (about 104 m2), so the correctly sized model sits unproven inside an inflated/merged outline
footprintProblem: too-big

Massing/roof: steep gabled nave, intersecting transepts, small gabled apse and 56 ft east entrance tower with pyramidal spire and cross match the photo. Openings/bays: three-bay pointed-arch nave windows, tower Gothic windows and tripartite apse window present. Features: tower bands (flared second story only suggested), steps and nave chimney present; flared belfry openings simplified. Materials/color: gray board-and-batten rendered as clapboard texture in mid-gray, dark shingled spire/roof correct. Footprint fit: score 35.6/dist 4.4 m, documented dims modelled within an inflated ML footprint.

Regression/detail check: stage-3 bands/cross/chimney/steps keep Gothic openings regular; spire cross and chimney are distinct, no dormers invented.
