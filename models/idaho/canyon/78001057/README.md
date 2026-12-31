---
nrhp_ref: '78001057'
name: Horse Barn
state: idaho
county: canyon
city: Nampa
address: NE of Nampa at Idaho State School and Hospital
gers_id: 75796a7f-96e0-4170-b276-1eb37f107713
overture_version: 2
status: finished
held_reason: null
lon: -116.5256145
lat: 43.60322549999999
eave_height_m: 3.7
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001057.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001057.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001057
sculpt: sculpt.py
anchor:
  lon: -116.5256145
  lat: 43.60322549999999
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002aabe97aa2215dc0151a886533cd45402aabe97aa2215dc0e882fa9639cd4540ac3b16dba4215dc0e882fa9639cd4540ac3b16dba4215dc0151a886533cd45402aabe97aa2215dc0151a886533cd4540
  bbox:
  - -116.525687
  - 43.603131
  - -116.525542
  - 43.60332
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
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

# 78001057 — Horse Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials candidate = candidate). No stage-4: judge gate scores stage 3.
Status held: awaiting independent judge. No judge scores claimed.
Identity confidence: high (point-in-footprint, documented dims).

## Evidence (Section 7 read; Photos PDF viewed)

38 by 76 foot frame horse barn with flared round roof, centered sliding doors with six-light casement and door either side on gable end, vertical sliding hay door with square braced hood flanked by windows, rectangular cupola with flared round roof, shed dormer on north side, 14 windows on north first story and 15 on south. Photo shows white barn, huge curved/flared roof, cupola, shed dormer and row of small side windows.

## Match decision

Point-in-footprint; 20.9x11.7m outline matches documented 23.2x11.6m closely (length slightly short in footprint), accepted.
Candidate 75796a7f-96e0-4170-b276-1eb37f107713 v2, score 90.0, dist 0.0m, area 244.2m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-116.5256145, 43.60322549999999), never the NRHP point [-116.52561082899996, 43.60320431800005].

## Model / stages / palette / heights

1. Massing: documented-form block 20.9x11.6m in footprint frame (u at 90.0°), offset (0,0) from anchor; roof form per nomination.
2. Openings/features: doors/plain sash per Section 7/photos; no invented regular grids on unseen faces beyond documented counts.
3. Materials: wall [0.88, 0.87, 0.83, 1], roof [0.34, 0.32, 0.3, 1], dark glazing accent [0.10, 0.14, 0.18, 1], texture clapboard; eave 3.7m / total 8.4m from nomination stories/dimensions and photo proportion.

Gaps: Round roof approximated with steep gable plus flared eave bands; cupola roof approximated with pyramid. Mapillary not used — NPS text/photos were sufficient.

## Fix round (stage 5)

Judge (stage 3): Scores: 2.5/3.5/3/3.5/4 = 3.3; Verdict: HELD; Largest discrepancy: Signature flared round roof rendered as straight gable; cupola cap flat.; footprintProblem: none

Fix: Straight gable replaced with signature flared round-roof profile (curved segments, flared eaves, strip gable fills); cupola given matching flared round roof instead of flat/pyramid cap. Rendered 4 azimuths and compared with stage 3 (regression/detail pass: plain flat/segmental sash only, no X/star/pointed-arch panes; dark glazing accent [0.10,0.14,0.18]; wall colour via baseColorFactor, write_model stage=5). `rounds/stage-5.gltf` saved; `sculpt.py` builds it as `candidate.gltf` with no arguments, FOOTPRINTS embedded.

Remaining: Footprint length slightly short vs documented 76ft; shed dormer intersection approximate. Ship everything; held status retained pending independent re-judge, no new scores claimed.

## Judge reviews

Scores: 2.5/3.5/3/3.5/4 = 3.3
Verdict: HELD
Largest discrepancy: Signature flared round roof rendered as straight gable; cupola cap flat.
footprintProblem: none

Final scores: 4/3.5/3.5/3.5/4 = 3.7
Verdict: PASS
Largest discrepancy: Cupola shrunk with tiny windows and shed dormer reads as a white box, though flared round roof now matches photo.
footprintProblem: none
