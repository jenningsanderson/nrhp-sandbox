---
nrhp_ref: 84002277
name: Harris, Joseph D., House
state: utah
county: summit
city: Park City
address: 959 Park Ave.
gers_id: fd7e2960-8d80-43af-b561-0f886fb6f319
overture_version: 1
status: held
held_reason: identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.5005301
lat: 40.6489926
eave_height_m: 3.8
total_height_m: 6.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002277.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002277.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002277
anchor:
  lon: -111.5005301
  lat: 40.6489926
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000506d156907e05bc0c705b17d12534440d2d5671808e05bc0028ef3ed13534440a2a7b7f509e05bc0cd5257e3115344401f3f654609e05bc092ca147310534440506d156907e05bc0c705b17d12534440
  bbox:
  - -111.5006079
  - 40.6489395
  - -111.5004523
  - 40.6490457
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
# Harris, Joseph D., House (84002277)

## Evidence
1-story frame hall-and-parlor house c.1895, gable roof, original rear extension built as single unit, symmetrical facade door centred between two 1-over-1 double-hung windows, roof edge extended to form front porch on slender square piers, shutters (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 explicitly rejected by size: 39.3 m2 at 0.5 m is too small for hall-and-parlor + original rear extension. Reassigned to candidate 1 (71.0 m2, 2.3 m, score 37.7) whose size fits; identity held (reassignment, margin 1.8).
Chosen footprint: GERS fd7e2960-8d80-43af-b561-0f886fb6f319 (Overture 2026-12-16.0, version
1), area 71.0 m2, candidate score 37.7, distance 2.3 m.
Anchor is the footprint ring vertex-mean (-111.50053010, 40.64899260),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 0.82 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.8 m, total
6.95 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Porch roof raised to main roof edge (roof-edge porch), shutters, headers/sills, corner boards, denser rhythm. Identity held (margin 1.8).
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Harris, Joseph D., House (84002277)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 4/3.5/3/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity unproven: reassignment from 39.3 m2 candidate 0 to 71.0 m2 candidate 1, margin 1.8; cache proves hall-and-parlor type, not this trace
footprintProblem: unsure-match
Regression check: Symmetrical door-between-windows rhythm regular; roof-edge porch open on slender piers; silhouette full scale with rear extension; nothing floating; no flat roof
Justification: One of the cleaner models (facade, porch, shutters implied), but identity-held stays HELD; cache does not prove match.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 4/3.5/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Identity unproven (reassignment margin 1.8); cache proves hall-and-parlor type, not this trace
footprintProblem: unsure-match
Regression check: Roof-edge porch, shutters and headers added vs stage 3; symmetrical rhythm retained, no regression
Justification: Symmetrical facade, roof-extended porch and rear extension read; identity-held.
