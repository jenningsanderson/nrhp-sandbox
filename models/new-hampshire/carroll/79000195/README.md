---
nrhp_ref: 79000195
name: Windermere
state: new-hampshire
county: carroll
city: Moultonborough
address: SW of Moultonborough on Long Island
gers_id: 4df019e7-67b4-4583-8092-614055070658
overture_version: 4
status: held
lon: -71.34218777
lat: 43.63459523
eave_height_m: 8.5
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000195.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000195.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000195
sculpt: sculpt.py
anchor:
  lon: -71.34218777
  lat: 43.63459523
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000cbcc165ae7d551c08a3e7a1e37d145408434be8ae7d551c0dee0b0d936d145409c06fb65e6d551c07478ad2935d14540a4175a42e3d551c08f7fb09d39d1454091ba9d7de5d551c0705a95e93cd145405546c8e5e4d551c046ef54c03dd145406cc779a4e6d551c0d3e5835440d145408f691261e8d551c034e087de3dd14540e4874a23e6d551c00007488f3ad145400641ecf1e7d551c0c60e74fe37d14540cbcc165ae7d551c08a3e7a1e37d14540
  bbox:
  - -71.3423083
  - 43.6344349
  - -71.3419958
  - 43.6347757
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (carroll-1): assumptive nearest/largest mansion-scale
  footprint 38.3m from NRHP point, identity not proven, footprint fit below bar (JUDGE)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (carroll-1): assumptive nearest/largest
    mansion-scale footprint 38.3m from NRHP point, identity not proven, footprint
    fit below bar (JUDGE)'
  sculptor_agent: e58e7eb5-c6f3-45f1-8f5e-e5ef7f3d3dd2
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000195 — Windermere

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, HELD fix round).
Status held: assumptive identity_held; awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

3-story Victorian mansion, handcut shingles/clapboards colonial yellow, white trim, black shutters, red roofs, nearly surrounded by covered columned porches; gatehouse/stable/poultry/tee/boathouse separate. Photo1 SW elevation: central gable, 3-story round turret with conical roof at right, wraparound porch, dormers, chimney. Photo3 is a smaller house (gatehouse/caretaker), aerial shows mansion+turret in clearing.

## Match decision

Chosen 4df019e7 v4 score1.7 dist38.3m area428.6, by far nearest and largest mansion-scale footprint; next candidates 185-294m south are outbuilding-scale cluster, rejected. 25-50m band with size/isolation convergence only, so assumptive identity_held.
Anchor = footprint ring vertex-mean (-71.34218777, 43.63459523), never the NRHP point
(-71.34275774699995, 43.63452136500007). Identity: assumptive identity_held.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -45°, U -14.95..12.7, V -12.36..13.129999999999999), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   and material palette per evidence. Eave 8.5 m, total 15.5 m
   (tower/cupola may exceed total where noted in sculpt.py).
5. Stage-5 fix (judge HELD 3.00, largest discrepancy: assumptive identity 38m away, solid porch mass, weak central gable): identity cannot be fixed in geometry and remains assumptive/held - mansion kept at documented scale inside the footprint; solid porch mass replaced by open wraparound porch (front + both sides, shed roofs on regular columns with rails), central front gable added intersecting the front slope with arch gable window, regular 3-story bay rhythm on all facades (windows on actual wall planes).

## Judge reviews

# Judge review — 79000195 Windermere
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Verify identity (38m assumptive) and open wraparound porch; add central front gable
footprintProblem: unsure-match
Round turret with conical roof, yellow walls, red roofs, dormers and chimney match Photo 1 mansion.
Porch is a solid mass, not covered columned wraparound porch; central gable and 3-story bay rhythm weak.
Footprint is nearest/largest mansion-scale only, 38.3m away — identity not proven, footprint fit below bar.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Verify identity — footprint is assumptive, 38m from NRHP point
footprintProblem: unsure-match
Solid porch mass replaced by open wraparound porch on regular columns, central front gable with arch window added, regular 3-story bay rhythm on all facades.
Turret/conical roof, yellow/red palette match Photo 1, but footprint fit stays below bar on identity. Improvement +0.40 over prior 3.00; HELD on footprint.
