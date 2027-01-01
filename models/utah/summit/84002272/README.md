---
nrhp_ref: 84002272
name: Gray, Levins D., House
state: utah
county: summit
city: Park City
address: 355 Ontario Ave.
gers_id: d9f7e7d3-d320-478c-be12-be58941a59f5
overture_version: 1
status: held
held_reason: identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.4935203
lat: 40.64341873
eave_height_m: 3.9
total_height_m: 7.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002272.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002272.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002272
anchor:
  lon: -111.4935203
  lat: 40.64341873
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d7d4c3e196df5bc0c66b5ed559524440b41ebe4c94df5bc00d5aa3795b524440e95f92ca94df5bc0beb623415d5244400c16985f97df5bc00d88b59d5b524440d7d4c3e196df5bc0c66b5ed559524440
  bbox:
  - -111.4936141
  - 40.6433665
  - -111.4934265
  - 40.6434709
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
# Gray, Levins D., House (84002272)

## Evidence
1-story frame pyramid-house variant 1902, truncated hip roof, square plan, northwest corner recessed to form small front porch spanning half the facade (door+window, lathe-turned piers, geometric balustrade), broad single-sash+transom window centred on other half, dormer (recent, complementary), rear shed extension projecting beyond north wall (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted by nearest/size convergence but identity held: score 27.8 (<34), 12.2 m, 94.0 m2 fits square pyramid variant + rear shed; no name/address corroboration.
Chosen footprint: GERS d9f7e7d3-d320-478c-be12-be58941a59f5 (Overture 2026-12-16.0, version
1), area 94.0 m2, candidate score 27.8, distance 12.2 m.
Anchor is the footprint ring vertex-mean (-111.49352030, 40.64341873),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 0.83 to fit trace).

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
Recessed NW porch reads recessed (inset + cheek + balustrade); broad window/transom and dormer enlarged full scale; denser rhythm. Identity held (27.8).
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Gray, Levins D., House (84002272)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Identity unproven: score 27.8 (<34), 12.2 m, no name/address corroboration; cache does not prove this trace. Recessed NW porch half-facade is not clearly recessed
footprintProblem: unsure-match
Regression check: Truncated-hip square silhouette full scale; broad window + porch bay rhythm approximate; porch open; dormer present; nothing floating; no flat roof
Justification: Pyramid variant type is modelled fairly, but identity-held stays HELD explicitly.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven (score 27.8, 12.2 m, no name/address corroboration); cache does not prove trace
footprintProblem: unsure-match
Regression check: Recessed NW porch, broad window/transom and dormer enlarged vs stage 3; rhythm regular, no regression
Justification: Truncated-hip pyramid variant with recessed half-facade porch reads; identity-held, blue palette conjectural.
