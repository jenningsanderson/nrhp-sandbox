---
nrhp_ref: 84002304
name: House at 62 Daly Avenue
state: utah
county: summit
city: Park City
address: 62 Daly Ave.
gers_id: d72f8291-db27-4329-abfe-41e33a5a3ed4
overture_version: 1
status: held
held_reason: identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49500357
lat: 40.63899099
eave_height_m: 3.8
total_height_m: 7.1499999999999995
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002304.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002304.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002304
anchor:
  lon: -111.49500357
  lat: 40.63899099
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000096f727a7acdf5bc069b16f82ca514440907c6f1daddf5bc0792a9611cd514440cab95ee4afdf5bc0d3bd4eeacb514440d034176eafdf5bc02e85515ac9514440caeda87baedf5bc0f252fbbec95144404238b066aedf5bc0b70c384bc95144400668b686addf5bc0401e55a8c95144408f1daf9baddf5bc07b64181cca51444096f727a7acdf5bc069b16f82ca514440
  bbox:
  - -111.4951106
  - 40.6389555
  - -111.4949129
  - 40.6390707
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
# House at 62 Daly Avenue (84002304)

## Evidence
1-story frame T/L cottage c.1885, gable roofs, cross-wing on south end of stem-wing, stem-wing saltbox form, porch spanning east side of stem-wing, 2-over-2 window in cross-wing gable end, door off porch into north side of cross-wing, door+window off porch into stem-wing, small north shed extension (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted by nearest/size convergence but identity held: score 29.8 (<34), 10.2 m, margin 2.5, 140.4 m2 fits T/L + north shed; candidate 1 is the Cassidy-area trace, not claimed here.
Chosen footprint: GERS d72f8291-db27-4329-abfe-41e33a5a3ed4 (Overture 2026-12-16.0, version
1), area 140.4 m2, candidate score 29.8, distance 10.2 m.
Anchor is the footprint ring vertex-mean (-111.49500357, 40.63899099),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.8 m, total
7.1499999999999995 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Saltbox stem rear slope one plane; cross-wing gable window enlarged with header/gable window; corner boards, denser rhythm. Identity held (29.8).
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — House at 62 Daly Avenue (84002304)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity unproven: score 29.8 (<34), margin 2.5; cache does not prove this 140.4 m2 trace
footprintProblem: unsure-match
Regression check: T/L saltbox-stem silhouette full scale; cross-wing gable window + porch door/window rhythm present; east porch open; nothing floating; no flat roof
Justification: Fair T/L model, but identity-held stays HELD explicitly.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity unproven (score 29.8, margin 2.5); cache does not prove 140.4 m2 trace
footprintProblem: unsure-match
Regression check: Saltbox stem slope cleaned, cross-wing gable window enlarged vs stage 3; no regression
Justification: T/L cottage, east stem porch and north shed read; identity-held.
