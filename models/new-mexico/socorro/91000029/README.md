---
nrhp_ref: '91000029'
name: Cooney, Captain Michael, House
state: new-mexico
county: socorro
city: Socorro
address: 309 McCutcheon Ave.
gers_id: b272d5f4-c884-4369-9c26-447509a34165
overture_version: 2
status: finished
held_reason: null
lon: -106.89493521
lat: 34.05528291
eave_height_m: 3.9
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000029.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000029.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000029
sculpt: sculpt.py
anchor:
  lon: -106.89493521
  lat: 34.05528291
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000003b6d8d0846b95ac0a285bafe13074140f4a6221546b95ac0245e9ece15074140dca6d31547b95ac0c52753bb1507414094c95f1047b95ac0cc46e7fc14074140c4d7327447b95ac0908a5af5140741400582a55f47b95ac05003610212074140c436f3f546b95ac08cbfed09120741405ffbb8ec46b95ac069a78bb910074140b949568f45b95ac06eda8cd310074140a11e91a545b95ac0de414706140741403b6d8d0846b95ac0a285bafe13074140
  bbox:
  - -106.8949862
  - 34.0551979
  - -106.8948706
  - 34.055353
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000029 — Cooney, Captain Michael, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo south/east viewed. One-story red brick front gable intersecting side gables, east entry porch in el arched frieze three chamfered + four square posts turned balusters, 1/1 windows segmental brick lintels stone/wood sills, three-sided bay below front gable south McCutcheon flared metal roof, low stone wall front.

## Match decision

Top candidate score 108.8 point-in name exact-ish 140.5m2; accepted.
Chosen GERS `b272d5f4-c884-4369-9c26-447509a34165` v2, area 140.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-106.89493521, 34.05528291), never the NRHP point (-106.89491315299995, 34.055259430000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.9×10.0 m frame (u at 92.6°, front S), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 3.9 m / total 6.4 m from nomination form and photo proportion.
Gaps/inference: Bay/porch positions from text/photo. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Front gable intersecting side gables restored (no hip slab), three-sided bay below the front gable with flared pyramid metal roof, east entry porch in the el with arched frieze band, posts and rail, and segmental-arch windows regular on the wall planes. Remaining: porch post count simplified, bay roof flared as pyramid.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
