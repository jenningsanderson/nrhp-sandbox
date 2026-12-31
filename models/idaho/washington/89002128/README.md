---
nrhp_ref: '89002128'
name: Cambridge News Office
state: idaho
county: washington
city: Cambridge
address: 155 N. Superior St.
gers_id: d3fba8e2-5790-4c6e-ac9d-b867b4d5511c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.67515205
lat: 44.573218625
eave_height_m: 3.6
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002128.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002128.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002128
sculpt: sculpt.py
anchor:
  lon: -116.67515205
  lat: 44.573218625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000090436914372b5dc03a4261ab5f4946407a7d9c1f352b5dc018e87f5e5d49464056067a4d342b5dc04133e3c85e4946406dcc4642362b5dc0f84c9b166149464090436914372b5dc03a4261ab5f494640
  bbox:
  - -116.6752368
  - 44.5731619
  - -116.6750673
  - 44.5732754
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89002128 — Cambridge News Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

One-story red/yellow brick commercial building 20x32 ft facing east, concrete raft foundation, yellow-brick facade with 13'8in parapet false front, protruding red-brick corbelled cornice, red simulated quoins around door/windows, pair of double-hung sash flanking central door, red/yellow checkered panels above windows, red diamond over door, wooden shed roof south-to-north with original metal roofing, solid red-brick south wall, six north windows. 1939 timber rear addition 56x14.6ft galvanized siding. Photo front.

## Match decision

Chosen candidate 0 score 36.6 (>=34) dist 3.4m area 76.1m2 6.8x12.4m vs documented 6.1x9.8m plus rear addition start, margin 15.2. No duplicate GERS.
Anchor = footprint ring vertex-mean (-116.675152050, 44.573218625), never the NRHP point
(-116.67523784599996, 44.57319282900005).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 48°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 3.6 m / total 4.4 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.72, 0.55, 0.32, 1], roof [0.45, 0.46, 0.47, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture brick.
Gaps: Rear addition beyond footprint not modelled full length; checkered panels as trim boxes. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 judge fix

Stage-3 judge mean 3.00, footprint fit 3.5, footprintProblem none (merged recorded as too-big where applicable; cap stands, quality improved only). Shed roof lowered behind 13 ft 8 in parapet false front, red corbelled cornice/checkered panels/diamond/quoins in distinct red material against yellow brick, six north windows, galvanized rear addition distinguished with openings. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 2.5/3.5/2.5/3/3.5 = 3.00
Verdict: HELD
Largest discrepancy: Steep shed/gable roof mass dominates and buries the 13 ft 8 in parapet false front, so the yellow-brick facade with checkered panels, red diamond and corbelled cornice reads as a plain tan front under a grey roof; rear addition is truncated.
footprintProblem: none

Final scores: 3/3.5/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Checkered panels, diamond and north windows now read, but the steep roof still buries the 13 ft 8 in parapet false front.
footprintProblem: none
