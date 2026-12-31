---
nrhp_ref: '78003077'
name: Shaffer Hotel
state: new-mexico
county: torrance
city: Mountainair
address: Broadway St.
gers_id: 17046e72-a4d6-4d88-bbd6-e5e3cbc93c0f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.241083325
lat: 34.519096075
eave_height_m: 7.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003077
sculpt: sculpt.py
anchor:
  lon: -106.241083325
  lat: 34.519096075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006861aaf46e8f5ac047167a0e7642414044b3a151708f5ac082d206167642414061287167708f5ac02203d42f6c424140c82a00216d8f5ac0c3cc881c6c424140b6ed201b6d8f5ac0c73bd1bf6e42414016e2ec316c8f5ac04abec8ba6e4241400aaafc216c8f5ac0a61eb3fd75424140221741086d8f5ac0239cbb02764241406861aaf46e8f5ac047167a0e76424140
  bbox:
  - -106.2412356
  - 34.5189243
  - -106.2409749
  - 34.5192287
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003077 — Shaffer Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

1923 two-story flat-roof masonry hotel with 1928 east addition, stucco, ground-floor dining/lobby/storefront openings, regular second-floor windows, Indian-design ornament and roof sign.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 1: GERS `17046e72-a4d6-4d88-bbd6-e5e3cbc93c0f` v2, score 25.0, dist 134.0 m, area 742.8 m², Overture name 'Shaffer Hotel', sources OpenStreetMap, Microsoft ML Buildings.

Exact-name reassignment: rejected United Methodist Church and B-Street Market candidates; chosen footprint is named Shaffer Hotel. NRHP point is offset 134 m.

Anchor = primary footprint ring vertex-mean (-106.241083325, 34.519096075), never the NRHP point
(-106.24257488599994, 34.518988825000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 0° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 7.4 m / total 8.8 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Facade is nearly blank: regular second-floor windows, storefronts, Indian-design ornament and HOTEL SHAFFER roof sign are absent/tiny; roof plane is warped.

Stage-5 changes: regular second-floor and ground windows on west/south/north faces; east storefront panels; stepped Indian-design ornament diamonds; enlarged HOTEL SHAFFER roof sign with letter bars on posts; segmented flat roof cap and parapet. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Facade ornament rebuilt at render scale: large stepped Indian-design diamond panels in brown/cream over every storefront bay, storefront glass enlarged with bold piers, roof sign enlarged with thick pale HOTEL SHAFFER letter bars on both faces. L-addition remains merged in footprint; hotel block is the legible portion. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: NRHP point offset; L-shaped addition footprint. Ornament and roof-sign lettering simplified.

## Judge reviews

None yet — awaiting independent judge.
