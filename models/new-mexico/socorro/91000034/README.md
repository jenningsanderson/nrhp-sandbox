---
nrhp_ref: '91000034'
name: Eaton, Nestor P., House
state: new-mexico
county: socorro
city: Socorro
address: 313 McCutcheon Ave.
gers_id: 9b998bc9-f74f-4a0e-b38f-7bd043e843e5
overture_version: 2
status: finished
held_reason: null
lon: -106.89534652
lat: 34.05520209
eave_height_m: 3.9
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000034.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000034.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000034
sculpt: sculpt.py
anchor:
  lon: -106.89534652
  lat: 34.05520209
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000979f65274db95ac019ca8976150741401f381db74eb95ac0a2235e431507414090381a764eb95ac0aa549ade0f074140737e2f2a4eb95ac0a54fabe80f074140dea74f174eb95ac0525788580e0741406ddb9cef4cb95ac07c04487e0e074140f0749dfc4cb95ac0ecb9f1930f07414032daf4b14cb95ac0e6b4029e0f07414079b768b74cb95ac03338a51710074140a31f0da74cb95ac0f276291a100741402cd505bc4cb95ac02c5b90d21107414091555bfb4cb95ac05cdf2cca11074140979f65274db95ac019ca897615074140
  bbox:
  - -106.8954294
  - 34.0551253
  - -106.8953035
  - 34.0553425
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

# 91000034 — Eaton, Nestor P., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo west/south viewed. One-story brick front gable intersecting side gables, flat front porch three chamfered posts low wall, smaller porch el east, rectangular flat bay long double-hung east gable, rear adobe corrugated addition, white-painted brick asphalt roof, casement replacements segmental keystone lintels discernible, west el porch enclosed.

## Match decision

Top candidate score 108.1 point-in 'Eaton/Darr House' 206.4m2; accepted. Far 'Nestor P. Eaton House' candidate rejected (duplicate name elsewhere).
Chosen GERS `9b998bc9-f74f-4a0e-b38f-7bd043e843e5` v2, area 206.4 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-106.89534652, 34.05520209), never the NRHP point (-106.89534635499996, 34.05525275000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.6×10.2 m frame (u at -85.5°, front S), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 3.9 m / total 6.4 m from nomination form and photo proportion.
Gaps/inference: White paint over brick palette. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Gable roof mass lowered (ridges 6.2/6.4 to 5.65/5.9m), windows densified with keystone blocks, porch posts supplemented; white-brick colour carried by baseColorFactor without diamond texture.
Systemic material fix: wall texture set to plain stucco (no diamond-pattern brick/stone/clapboard texture) and wall colour carried as explicit glTF `baseColorFactor` (evidence WALL colour) via `write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`; roof/trim/accent materials already carried baseColorFactor and were re-verified. Additions/secondary masses demoted in height/material where the judge found the complex or portion oversized. Regression check vs stage 5: openings kept regular, no irregular/overlapping openings added; FOOTPRINTS, anchor and GERS unchanged (shared-pair portions stay). `rounds/stage-6.gltf` = no-argument `candidate.gltf` (verified byte-identical). Verdict remains HELD pending independent re-judge; no new scores claimed here.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

Intersecting front and side gables rebuilt cleanly (no garbled hip/gable slab), flat front porch with three chamfered posts and low wall, smaller el porch, rectangular flat bay on the east gable, segmental keystone windows regular on wall planes, and rear adobe addition with shed roof. Remaining: west el enclosure simplified.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
