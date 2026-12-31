---
nrhp_ref: '12000502'
name: Beede Farm
state: new-hampshire
county: carroll
city: Sandwich
address: 178 Mill Bridge Rd.
gers_id: 55b7fa19-9bce-4bf2-84c6-e54355691f3e
overture_version: 1
status: finished
held_reason: null
lon: -71.47940066999999
lat: 43.79287393
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000502.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000502.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000502
sculpt: sculpt.py
anchor:
  lon: -71.47940066999999
  lat: 43.79287393
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000006d6a4540aade51c0d3beb9bf7ae5454055849b8caade51c072f2c7597de54540fa8beabeadde51c091532a977ce5454054196b24aede51c041d8840f80e5454065952dedafde51c0ad8e77a27fe54540470955c5afde51c03c7da9447ee5454094a06417b1de51c06ca521f47de545405888b3c7b0de51c04ac1093b7be545407d4dc57cafde51c05c5a0d897be545405faae342afde51c03357618e79e545406d6a4540aade51c0d3beb9bf7ae54540
  bbox:
  - -71.4795588
  - 43.7927721
  - -71.4791413
  - 43.7931437
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 12766158-ec8c-48ff-82f5-e11f3783d6e5
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12000502 — Beede Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+embedded photos (Photos PDF not digitized))

House ca1830: 1.5-story side-gable 5x2-bay main house facing south, stone/split-granite foundation, centered brick ridge chimney, single rear gable dormer, 9/6 sash louvered blinds, center entry plain pilasters 5-light transom, windows close to eave; later 1.5-story side-gable west wing recessed lower roofline, 3-window groups + entry; 1-story side-gable 2-bay garage west; 2006 1-story rear addition north of wing. Barn ca1810-20: front-gable bank barn behind/north of house facing south, 4 bays, clapboard facade/east, off-center-east wagon entrance both gable ends with multi-pane transom, man doors at facade corners, 9-pane 1st + 6/6 upper/peak windows, east 9-pane stall windows, west blank + 1-story shed addition. Both footprints polygon-overlap 1.00 in NRHP polygon (point 102-118m away is polygon centroid). Embedded photo 25 viewed: white house+barn, dark roofs/shutters.

## Match decision

confident: 55b7fa19-9bce-4bf2-84c6-e54355691f3e v1 score 30.0 dist 117.7m area 388.3m2 name=None evidence=['polygon-overlap 1.00']; dc5b1dec-caaa-4936-9973-849ea4b7145b v2 score 30.0 dist 101.8m area 233.3m2 name=None evidence=['polygon-overlap 1.00']. Overture release 2026-12-16.0.
Anchor = primary footprint ring vertex-mean (-71.47940066999999, 43.79287393), never the NRHP point [-71.47979726968927, 43.793998177627216].
Additional footprint(s) modelled in same script: dc5b1dec-caaa-4936-9973-849ea4b7145b.

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 5°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or flagged inference).
3. Refinement: bands/cornices, porches/porticoes, chimneys, dormers, signs (lettering not modelled), steps/rails as documented.

Heights eave 3.4 m / total 6.2 m. House eave 3.4m/total 6.2m 1.5-story cape form; barn eave 4.6m/ridge 7.8m.
Mapillary: not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 12000502 Beede Farm
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Clarify house/wing/garage/2006 addition junctions so roofs do not merge into one sprawl
footprintProblem: complex
1.5-story 5-bay cape, center chimney, rear dormer and front-gable bank barn with off-center wagon door match evidence.
West wing, garage and rear addition roofs overlap confusingly in render; barn west shed windows contradict blank west side.
White clapboard/dark roofs correct; both footprints polygon-overlap 1.00.
