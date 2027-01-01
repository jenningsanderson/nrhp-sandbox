---
nrhp_ref: 84002281
name: Haumann, Harry W., House
state: utah
county: summit
city: Park City
address: 939 Empire Ave.
gers_id: ab956e05-9a90-4319-94f4-368310d103a6
overture_version: 1
status: held
held_reason: held pending review
identity_held: false
lon: -111.50194378
lat: 40.64774935
eave_height_m: 4.5
total_height_m: 8.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002281.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002281.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002281
anchor:
  lon: -111.50194378
  lat: 40.64774935
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000014d1afad1fe05bc0fb50b351e7524440269efd921ee05bc09bb80b83e8524440f6e5160420e05bc05ef00e95eb52444019b95d1e21e05bc0be88b663ea52444014d1afad1fe05bc0fb50b351e7524440
  bbox:
  - -111.5020214
  - 40.6476843
  - -111.5018661
  - 40.6478144
publishable: false
footprint_problem: none
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: held pending review
  sculptor_agent: a0615442-0b4f-49cc-9e2f-183399232360
  judge_agent: d2d0839a-4f2b-4b65-8110-885de3de2824
  fix_agent: 647aa8e9-ecf1-47be-89c3-749f39b7eb6a
  rejudge_agent: f235e53b-e832-4e20-97fe-14777d31ccf9
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Haumann, Harry W., House (84002281)

## Evidence
1.5-story frame pyramid-house variant c.1897, truncated hip roof, larger/deeper than basic type, pent corners, decorative porch (lathe-turned piers, spindle band, geometric balustrade), dormers south+east, symmetrical facade door slightly off-centre between broad single-pane windows with leaded transoms, set-back north extension with clipped gables, own facade porch and pent northeast corner (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: score 90.0, point-in-footprint, 88.8 m2, margin 53.4; main block trace, extension modelled within/against it at documented scale.
Chosen footprint: GERS ab956e05-9a90-4319-94f4-368310d103a6 (Overture 2026-12-16.0, version
1), area 88.8 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.50194378, 40.64774935),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 0.82 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.5 m, total
8.15 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Extension clipped-gable roof replaced with clipped hip (no turret points); south+east dormers enlarged; pent corners main+extension; leaded transoms/headers, corner boards.
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Haumann, Harry W., House (84002281)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3/3/3/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: Set-back north extension's clipped gables render as pointed turret-like masses; south/east dormers and pent corners are weak/absent
footprintProblem: none
Regression check: Porch open and decorative in intent; facade door-between-broad-windows rhythm regular; silhouette full scale but extension silhouette distorted; nothing floating; no flat roof
Justification: Point-in match is strong, but this larger/deeper pyramid variant's signature dormers/pent corners/extension are under-modelled; mean below bar.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Set-back north extension and complex hip roofs still heavy; footprint is main-block trace only (88.8 m2)
footprintProblem: none
Regression check: Clipped hip replaces turret-like clipped gables, dormers/pent corners enlarged vs stage 3; no regression
Justification: Pyramid variant, decorative porch, south/east dormers and pent corners present; mean below pass bar.
