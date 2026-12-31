---
nrhp_ref: '91001892'
name: McCall District Administrative Site
state: idaho
county: payette
city: McCall
address: Jct. of W. Lake and Mission Sts.
gers_id: df4e9729-ca2c-4281-a9ea-7df50834df9d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.106913125
lat: 44.90932
eave_height_m: 4.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001892.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001892.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001892
sculpt: sculpt.py
anchor:
  lon: -116.106913125
  lat: 44.90932
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008e68f118d4065dc07e74eaca67744640de657561da065dc07e74eaca67744640de657561da065dc0cd6559e663744640736d03d2d9065dc0cd6559e663744640736d03d2d9065dc0c7f0d8cf6274464080272d5cd6065dc0c7f0d8cf6274464080272d5cd6065dc07a67fee2637446408e68f118d4065dc07a67fee2637446408e68f118d4065dc07e74eaca67744640
  bbox:
  - -116.1070789
  - 44.9092655
  - -116.1066954
  - 44.9094175
footprint_problem: one-of-several
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001892 — McCall District Administrative Site

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

McCall District Administrative Site (8 contributing buildings); Section 7 Building A Hay Barn 1934, 96x40ft wood frame, white clapboard/green trim, corrugated metal gable roof, 10 casement windows north/11 south, sliding garage doors east/west ends, five-panel east door. Photo A viewed facing west: gable end, big X-braced sliding door, pedestrian door left. Model is the principal footprint building (Building A scale) only; other site buildings lie outside this footprint. Nomination amended county to Valley; tranche/match record county is Payette.

## Match decision

Top candidate score 62.5, dist 7.5m, polygon-overlap 1.00, area 458.6m2; 30.2x16.8m bbox vs documented 29.3x12.2m barn (notch/addition in outline). Rejected smaller in-polygon candidates (142.9/25.9m2) as secondary site buildings.
Match confidence: medium (multi-building site; principal footprint). Chosen GERS df4e9729-ca2c-4281-a9ea-7df50834df9d v1, score 62.5, dist 7.5m, area 458.6m2, evidence ['dist 7.5m', 'polygon-overlap 1.00 of footprint'].
Anchor = footprint ring vertex-mean (-116.106913125, 44.909320000), never the NRHP point [-116.10677747047536, 44.909485162663835].

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.2x16.8 m model on footprint axes (u at 0.0°, centre offset 2.0,2.4 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 4.2 m / total 7.6 m from nomination form, documented dimensions and photo proportion.
Wall [0.92, 0.9, 0.84, 1], roof [0.55, 0.57, 0.55, 1], accent [0.25, 0.42, 0.3, 1], texture clapboard.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. steep-gable hay barn at documented 96x40ft scale with white X-braced sliding gable doors, 11 south/10 north plain sash casements, green trim; identity cap: principal Building A only of 8-building complex site. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (stage-5 rejudge HELD)

Casements enlarged to full size and evenly spaced at documented counts (11 south / 10 north, plain sashv), X-braced sliding gable doors widened; principal Building A only, 8-building complex cap remains honest. Plain sash/openings only (no X/star muntins), documented materials, floating elements seated, merged/complex models kept inset at documented scale, facade orientation as documented; FOOTPRINTS/anchor unchanged. Stage-6 = candidate, verified no-arg run; `rounds/stage-6.gltf` is the candidate copy.

## Judge reviews

# Judge review — 91001892 McCall District Administrative Site

Independent judge, stage-3 model (`rounds/stage-3.gltf`) rendered in 4 rotations and compared with nomination Section 7 and cached photos. Scores are massing/openings/features/materials/footprint-fit, each /5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

Scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: Low hipped slab roof and green side door instead of Building A steep gable hay barn with white X-braced sliding gable doors; only principal of 8 contributing buildings modelled
footprintProblem: complex

Section 7: 96x40ft white clapboard/green-trim barn, corrugated metal gable roof, 10-11 casements per long side, sliding doors at ends. Render: elongated hip-roofed block, sparse tiny openings, no gable-end X door. Materials white/green broadly right. Footprint 30.2x16.8m vs documented 29.3x12.2m with notch; multi-building site caps footprint fit.

Final scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: Steep gable and X-braced sliding doors now read (stage-3 hip/X-door failure fixed), but only principal Building A of 8-building complex and ~7-8 casements/side vs documented 10-11
footprintProblem: complex

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Casements enlarged and X-braced sliding doors read vs stage-5, but low/wide green-roofed barn vs steep photo gable, casements clustered with blank ends, and only principal Building A of 8-building complex
footprintProblem: complex
