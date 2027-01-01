---
nrhp_ref: '05001416'
name: Verden Separate School
state: oklahoma
county: grady
city: Chickasha
address: 315 E. Ada Sipuel Ave.
gers_id: 38dd4c1a-bf48-43af-8d80-fa7c197388f3
overture_version: 1
status: finished
held_reason: null
lon: -97.92891064
lat: 35.04428374
eave_height_m: 3.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001416.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001416.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001416
sculpt: sculpt.py
anchor:
  lon: -97.92891064
  lat: 35.04428374
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e9eb9ee1727b58c01f0ce13dac854140bff38b12747b58c09c2dc5faab8541402aef99db737b58c0153c855ca985414054e7acaa727b58c0971aa19fa9854140e9eb9ee1727b58c01f0ce13dac854140
  bbox:
  - -97.9289595
  - 35.044231
  - -97.9288737
  - 35.0443189
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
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

# 05001416 — Verden Separate School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless flagged text-only)

c.1915 one-room wood-frame separate school moved to Ada Sipuel Ave, faces south, concrete foundation 18in above grade, steep 1/1-pitch front gable, corrugated metal over wood shingles, drop/novelty siding once painted red, exposed rafter tails, central south entry (photo shows boarded double doors on gable end), few side windows. Photos viewed.

## Match decision

Chosen GERS `38dd4c1a-bf48-43af-8d80-fa7c197388f3` v1, score 55.9, dist 6.1 m,
area 59.6 m², Overture height None, sources ['OpenStreetMap'].
name-sim 0.88 'Verden Separate School House', score 55.9 dist 6.1m area 59.6, margin 39.8; 7.8x9.7m fits one-room school. Anchor = footprint ring vertex-mean (-97.92891064, 35.04428374), never the NRHP point [-97.92901493899996, 35.04434130100003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.8×9.7 m block (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signs as documented; lettering not modelled.

Heights eave 3.2 m / total 5.6 m from nomination/story count/photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos used, with text-only flags where Photos PDF was placeholder/not digitized.

## Judge reviews

# Judge — 05001416 Verden Separate School
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-5 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 4/3.5/3.5/3/4 = 3.60
Verdict: PASS
Largest discrepancy: siding palette pale vs once-red/weathered drop siding in photo; exposed rafter tails thin.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Steep front gable, boarded double doors, concrete foundation and few side windows match one-room school and footprint. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: gable silhouette correct; no invented chimney/dormers, openings regular; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.
