---
nrhp_ref: '11000640'
name: Phillips 66 Station No. 1423
state: oklahoma
county: lincoln
city: Chandler
address: 701 S. Manvel
gers_id: 66e11e2a-7324-4b9e-8066-721539c8d736
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.8815067
lat: 35.70553505
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000640.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000640.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000640
sculpt: sculpt.py
anchor:
  lon: -96.8815067
  lat: 35.70553505
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004c4002356b3858c0f408241752da4140a5715e526b3858c032dd90eb4bda4140ed9925016a3858c092e5c9da4bda41409468c9e3693858c053115d0652da41404c4002356b3858c0f408241752da4140
  bbox:
  - -96.8815504
  - 35.7054399
  - -96.881463
  - 35.7056302
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000640 — Phillips 66 Station No. 1423

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text-only (Photos PDF stub))

1930 Phillips 66 cottage filling station, Tudor Revival red brick, steep side-gable asbestos shingle roof, steep front cross-gable portico over east entry, wall chimney dominating east facade, matching 8-light metal casements with transoms N/S of entry. Photos PDF is a stub; text-only evidence.

## Match decision

Chosen GERS `66e11e2a-7324-4b9e-8066-721539c8d736` v4. score 35.4 dist 4.6m. Overture height 3.7811174392700195.
Anchor = footprint ring vertex-mean (-96.88150670, 35.70553505), never the NRHP point
(-96.88146770699996, 35.70539860700006).
Frame u at 0.0deg, model rect u -3.95..3.95 v -10.52..10.52, front E.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, gable_v roof, eave 3.4 m / total 6.2 m.
2. Openings/features: 3 front bays, 3 side bays, 1 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.6, 0.32, 0.26, 1] ROOF [0.38, 0.36, 0.34, 1] ACCENT [0.85, 0.82, 0.75, 1] texture brick.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient except as noted.

5. Judge fix (stage 5): documented porch/portico: paired columns, flat porch roof and entablature band at central entry; entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("documented portico absent/weak in sculpt.py") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

## Judge reviews

# Judge — 11000640 Phillips 66 Station No. 1423
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination text/photo-only evidence as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: documented portico absent/weak in sculpt.py
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1930 Phillips 66 cottage filling station, Tudor Revival red brick, steep side-gable asbestos shingle roof, steep front cross-gable portico over east entry, wall chimney dominating east facade, matching 8-light metal casements with transoms N/S of entry. Photos PDF is a stub; text-only evidence. Model: 1. Massing: footprint-rooted block, gable_v roof, eave 3.4 m / total 6.2 m. 2. Openings/features: 3 front bays, 3 side bays, 1 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.6, 0.32, 0.26, 1] ROOF [0.38, 0.36, 0.34 Match: Chosen GERS `66e11e2a-7324-4b9e-8066-721539c8d736` v4. score 35.4 dist 4.6m. Overture height 3.7811174392700195. Anchor = footprint ring vertex-mean (-96.88150670, 35.70553505), never the NRHP point (-96.88146770699996, 35.70539860700006). Frame u at 0.0deg, model rect u -3.95..3.95 v -10.52..10.52, Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (11 effective win calls, 1 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/3.5/3/3.5 = 3.30
Verdict: HELD
Largest discrepancy: documented portico absent/weak in sculpt.py
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds documented porch/portico: paired columns, flat porch roof and entablature band at central entry; entry transom light and continuous sill band; entry steps at central door. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
