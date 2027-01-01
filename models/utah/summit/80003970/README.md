---
nrhp_ref: 80003970
name: Park City Community Church
state: utah
county: summit
city: Park City
address: 402 Park Ave.
gers_id: f0463545-2937-49e4-9862-9bfe2f5a8617
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.49604725
lat: 40.64302302
eave_height_m: 6.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003970.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003970.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003970
anchor:
  lon: -111.49604725
  lat: 40.64302302
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009829f74cc0df5bc0c7f88b344c524440f27dcc62bddf5bc08b92eb014e52444010d9f62cbedf5bc0a19a37f350524440b5842117c1df5bc072c0ae264f5244409829f74cc0df5bc0c7f88b344c524440
  bbox:
  - -111.4961603
  - 40.6429506
  - -111.4959342
  - 40.6430954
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
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Park City Community Church (80003970)

## Evidence
1899 brick church, rectangular gable roof, Gothic pointed doors/windows, lancet windows, engaged corner bell tower with steep bell-cast pyramid roof and pointed-arch entry, narrower north entry (Section 7 + photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: named Park City Community Church, score 50.9, 14.1 m. This footprint was rejected for the LDS meetinghouse (78002696) and is assigned only here.
Chosen footprint: GERS f0463545-2937-49e4-9862-9bfe2f5a8617 (Overture 2026-12-16.0, version
2), area 174.0 m2, candidate score 50.9, distance 14.1 m.
Anchor is the footprint ring vertex-mean (-111.49604725, 40.64302302),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is not held.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 6.2 m, total
9.8 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain brick texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
corner bell tower raised/enlarged with bell-cast flare tier and trim band; paired pointed-arch entry and lancet above full scale.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Park City Community Church (80003970). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity.
Scores: 3.5/3.5/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Corner bell tower is too short and its bell-cast pyramid roof is plain grey; large pointed-arch paired-door entry shrinks to a narrow slit.
footprintProblem: none
Regression check: Lancet side windows regular (5 bays); gable roof correct; no floating geometry.
Justification: Brick Gothic church form and lancets match photo; tower/entry emphasis is under-scaled, just below bar.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.55, 0.29, 0.21), roof (0.55, 0.57, 0.58), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: Bell-cast flare of tower roof is only a trim tier and grey roof palette is plain.
footprintProblem: none
Regression check: Stage 5 vs 3: corner tower raised/enlarged, paired pointed-arch entry and lancet above full scale; lancet rhythm regular, no regression.
Justification: Brick gabled church, engaged corner tower with pyramid roof, lancets and pointed entry match photo/Section 7.
