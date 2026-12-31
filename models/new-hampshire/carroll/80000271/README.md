---
nrhp_ref: 80000271
name: Madison School, District No. 1
state: new-hampshire
county: carroll
city: Madison
address: NH 113
gers_id: 85726437-e45c-48c6-843f-fc268cc6e5db
overture_version: 2
status: finished
lon: -71.1523395
lat: 43.8964718
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000271.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000271.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000271
sculpt: sculpt.py
anchor:
  lon: -71.1523395
  lat: 43.8964718
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009e341eb6bec951c0a4085f4ebff2454045454195bfc951c08b4a8f4bc1f245402cfd3a26c1c951c0a4c0a7debff2454086ec1747c0c951c0bd7e77e1bdf245409e341eb6bec951c0a4085f4ebff24540
  bbox:
  - -71.1524139
  - 43.8964197
  - -71.1522651
  - 43.8965239
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: e58e7eb5-c6f3-45f1-8f5e-e5ef7f3d3dd2
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000271 — Madison School, District No. 1

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: assumptive identity_held (reassigned); awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1.5-story gable clapboard frame on split granite, chimney inside rear wall at ridge, north closet projection and NE woodshed; south gable facade two doorways with transoms, square louvered gable window, bank of five windows NE/east, pair north, two small west windows under entablature; Greek Revival pilaster corner boards, wide architrave, deep cornice returns. Photos show two front doors, sign, five-window east bank, dark lower band.

## Match decision

REJECTED top c916b02d 477.9m2 23x20.7m south across NH113 (far too large, wrong side) and 383a1d4c 2724m2 elementary school. Reassigned 85726437 v2 score3.2 dist36.8m area72.2, 8.0x9.1m one-room scale, north of road/west-southwest of elementary, size+position convergence; 25-50m band so assumptive identity_held.
Anchor = footprint ring vertex-mean (-71.1523395, 43.8964718), never the NRHP point
(-71.15286687199995, 43.89643507400007). Identity: assumptive identity_held (reassigned).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 33°, U -4.409999999999999..4.409999999999999, V -3.9..3.9), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   and material palette per evidence. Eave 3.6 m, total 6.4 m
   (tower/cupola may exceed total where noted in sculpt.py).

## Judge reviews

# Judge review — 80000271 Madison School, District No. 1
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Add school sign, north closet projection and NE woodshed
footprintProblem: unsure-match
Two front doors with transoms, square louvered gable window, five-window east bank and dark lower band match photo exactly.
Reassigned 8.0x9.1m footprint fits one-room scale and road position after rejecting oversize candidates; identity still assumptive.
Greek Revival entablature/cornice present; sign lettering/board absent.
