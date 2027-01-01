---
nrhp_ref: 07001249
name: Burlington Gymnasium
state: colorado
county: kit-carson
city: Burlington
address: 450 11th St.
gers_id: a81c1c58-d6ac-4471-b91b-ad912ac2ffca
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -102.26337436
lat: 39.3052319875
eave_height_m: 8.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001249.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001249.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001249
sculpt: sculpt.py
anchor:
  lon: -102.26337436
  lat: 39.3052319875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000028000000e16fc50fdf9059c0c6d4a76620a74340f771d98de39059c09c55fa6420a7434044543c89e39059c07a23a93b05a7434068305750e29059c0e663d23a05a743407a6d3656e29059c047ee44a401a74340669f6c6fdc9059c059fd118601a7434030ffd76fdc9059c05739590f04a743402fab0bd3d29059c081b8061104a74340052c5ed1d29059c0ad52d55f0aa7434019ac38d5da9059c00784317d0aa74340c6c4e6e3da9059c0802260be06a7434030ffd76fdc9059c0bbdeecc506a743403c20bf6ddc9059c0329985d107a7434094765902df9059c0fc0ffae307a74340a08037eede9059c0b7eee6a90ea74340e807bf1edd9059c010f230a30ea74340a7d6b100dc9059c0d48b907010a74340fb78e8bbdb9059c08736001b10a74340fba99619db9059c03338a51710a74340dd4bd015db9059c04bf03ca70fa74340088c9a54d99059c0bc35559c0fa743400ea8925cd99059c0da345b1e10a74340d938acbad89059c02d33b62110a743404a84fc22d79059c08b49247612a74340983be933d69059c08cd9925511a74340a62089a8d39059c09cf05c2915a7434020eba9d5d79059c02df477a51ba743406a508fc8d29059c00a7ab9991ba74340e2b19fc5d29059c04352b06b20a7434014de2fb0d89059c0bacac97a20a74340c7fbccb4d89059c0e62d0db21ba74340f077de7cd99059c0f2f56ba11aa74340fb952941da9059c09e95b4e21ba743401f69705bdb9059c01c19f55a1aa74340a8357282db9059c0164218891aa74340774f79cfdc9059c0ac7df09018a743403660ebaddc9059c08eda0e5718a74340ed3488c5de9059c084807c0915a743400bd869ffde9059c0c641f80615a74340e16fc50fdf9059c0c6d4a76620a74340
  bbox:
  - -102.2638888
  - 39.304734
  - -102.2628645
  - 39.3056787
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001249 — Burlington Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; merged school-complex footprint 5887m2; modelled gym only per text dims, anchor is complex vertex-mean. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Gymnasium 137x70ft, 2 stories balcony, concrete skeleton/block stucco, wood-truss barrel roof asphalt, flat lobby/stage ends, pilasters above parapet, Deco ziggurat crenellation, vertical 10-light steel sash. Photo1 viewed. Footprint is whole school complex.

## Match decision

Chosen GERS `a81c1c58-d6ac-4471-b91b-ad912ac2ffca` v4, candidate #0, score 90.0, dist 0.0 m,
area 5886.9 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Footprint problem: merged school-complex footprint 5887m2; modelled gym only per text dims, anchor is complex vertex-mean.
Anchor = footprint ring vertex-mean (-102.26337436, 39.3052319875), never the NRHP point [-102.26310907099997, 39.30489646400008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 41.8×21.3 m block on footprint axes (u at 72.3°,
   front at +v), gable roof, eave 8.6 m / total 10.6 m.
2. Openings/features: 7 front bays, 2 floor(s), rect windows, central door;
   features: steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.82, 0.78, 0.7, 1] roof [0.5, 0.48, 0.45, 1],
   texture stucco/concrete block. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 07001249 Burlington Gymnasium

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3, openings/bays 3, features 2, materials/color 3.5, footprint fit 2 (mean 2.70)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: barrel roof rendered as gable and pilasters/Deco ziggurat crenellation absent; footprint is whole 5887m2 school complex, anchor is complex vertex-mean
footprintProblem: too-big
