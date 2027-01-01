---
nrhp_ref: 84002322
name: Jones, Elizabeth M., House
state: utah
county: summit
city: Park City
address: 412 Marsac Ave.
gers_id: 0b228961-7a00-4a44-8bee-e0ac65b0d2f7
overture_version: 2
status: held
held_reason: identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49403147
lat: 40.64367604
eave_height_m: 3.9
total_height_m: 7.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002322.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002322.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002322
anchor:
  lon: -111.49403147
  lat: 40.64367604
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000004441dfcc9edf5bc03f6f2a5261524440da684afc9bdf5bc092674de26252444009185dde9cdf5bc09013268c66524440f02b7bb79edf5bc096d69585655244408b941c669edf5bc073be333564524440c67b1f589fdf5bc06e01fcae63524440d8b8fe5d9fdf5bc01a03a1ab635244404441dfcc9edf5bc03f6f2a5261524440
  bbox:
  - -111.494102
  - 40.643595
  - -111.4938956
  - 40.6437545
publishable: false
footprint_problem: unsure-match
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: identity assumptive/provisional — see README match decision
  sculptor_agent: a0615442-0b4f-49cc-9e2f-183399232360
  judge_agent: d2d0839a-4f2b-4b65-8110-885de3de2824
  fix_agent: 647aa8e9-ecf1-47be-89c3-749f39b7eb6a
  rejudge_agent: f235e53b-e832-4e20-97fe-14777d31ccf9
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Jones, Elizabeth M., House (84002322)

## Evidence
1-story frame pyramid-house variant c.1902, truncated hip roof, square plan, no attached porch: northwest half of facade recessed with porch filling recess, single broad window on south half, door+1-over-1 window on recessed north half, door+paired windows on north side, rear deck (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted but identity held: score 38.2, 1.8 m, margin only 3.2, and 178.3 m2 trace is oversize for square pyramid plan (deck/additions merged); documented house modelled within trace. Candidate 1 (270.1 m2) is claimed in SU-1 by Barnes 84002230 and rejected here.
Chosen footprint: GERS 0b228961-7a00-4a44-8bee-e0ac65b0d2f7 (Overture 2026-12-16.0, version
2), area 178.3 m2, candidate score 38.2, distance 1.8 m.
Anchor is the footprint ring vertex-mean (-111.49403147, 40.64367604),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.9 m, total
7.25 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Tightened pyramid block within oversize/merged 178.3 m2 trace (not filled); recessed NW porch reads recessed; broad south window/header, north door, rear-deck rail, corner boards. Identity held (margin 3.2).
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Jones, Elizabeth M., House (84002322)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: 178.3 m2 trace oversize/merged (deck/additions) for square pyramid plan and margin only 3.2; identity unproven, cache does not prove trace. Recessed NW porch half-facade reads as attached porch
footprintProblem: merged
Regression check: Truncated-hip square silhouette full scale; broad south window + recessed door/window rhythm approximate; porch open; nothing floating; no flat roof
Justification: Type modelled within an oversize trace; merged footprint + identity-held hold it.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: 178.3 m2 trace oversize/merged (deck/additions) for square pyramid plan, margin 3.2; identity unproven
footprintProblem: merged
Regression check: Block tightened within trace, recessed NW porch and rear-deck rail added vs stage 3; no regression
Justification: Recessed half-facade porch and broad south window read; held on merged footprint/identity.
