---
nrhp_ref: 84002315
name: Jenkins, Joseph J., House
state: utah
county: summit
city: Park City
address: 27 Prospect Ave.
gers_id: 8bbd26c2-fadd-45e3-977b-9e934e9a0cc1
overture_version: 2
status: held
held_reason: identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49324087
lat: 40.6387341
eave_height_m: 6.6
total_height_m: 9.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002315.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002315.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002315
anchor:
  lon: -111.49324087
  lat: 40.6387341
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d9d2fe6291df5bc0746a1d0bc051444010d88b578fdf5bc02c5cfba7c05144402e9276a38fdf5bc025372ff3c25144408c3853d790df5bc031e5e896c25144408661760591df5bc01f74bff9c3514440747d1f0e92df5bc0e35b0eaac351444050d54ede91df5bc0d252793bc25144400ee3248392df5bc01aebd10ac25144406ed4546092df5bc00e7162fec0514440f75ed78a91df5bc03e51233ec1514440d9d2fe6291df5bc0746a1d0bc0514440
  bbox:
  - -111.4933174
  - 40.6386732
  - -111.4931239
  - 40.6387932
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
# Jenkins, Joseph J., House (84002315)

## Evidence
Two-story rectangular house 1891, gable roof, gable end to street with side entrance (shotgun-like), set into hillside (one story below grade at front), steep stairs to front door with small hip-roof porch (lathe-turned piers, straight-post balustrade), three-part Italianate bay flanking porch/door (double-hung windows, modillion cornice, inset panels), second entrance north wall to lower level (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted by nearest/size convergence but identity held: score 28.8 (<34), 11.2 m, near-tie with candidate 1 (28.6, 11.4 m); 126.6 m2 fits two-story rectangle + bay.
Chosen footprint: GERS 8bbd26c2-fadd-45e3-977b-9e934e9a0cc1 (Overture 2026-12-16.0, version
2), area 126.6 m2, candidate score 28.8, distance 11.2 m.
Anchor is the footprint ring vertex-mean (-111.49324087, 40.63873410),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 6.6 m, total
9.75 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Three-part Italianate bay projecting full scale (3.4 m wide, 1.5 m deep), windows all three faces, inset panel, modillion cornice; steep steps, corner boards, water-table. Identity held (near-tie).
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Jenkins, Joseph J., House (84002315)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3/2.5/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Identity unproven: score 28.8 vs 28.6 near-tie; cache does not prove trace. Signature three-part Italianate bay does not project/read as a bay in renders
footprintProblem: unsure-match
Regression check: Two-story gable-to-street silhouette full scale; window rhythm regular; small hip porch open with balustrade; nothing floating; no flat roof
Justification: Massing is plausible but the defining bay feature scores below 3 and identity-held stays HELD.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Identity unproven (28.8 vs 28.6 near-tie); cache does not prove trace
footprintProblem: unsure-match
Regression check: Three-part Italianate bay now projects full scale with windows/panel/cornice vs stage 3; steps added, no regression
Justification: Two-story gable-end form, hip porch and projecting bay read; identity-held.
