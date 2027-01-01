---
nrhp_ref: 84002247
name: Clark, Peter, House
state: utah
county: summit
city: Park City
address: 1135 Park Ave.
gers_id: 3811e2c0-f586-4e7b-9d90-db2f671def7b
overture_version: 2
status: held
held_reason: held pending review
identity_held: false
lon: -111.50188182
lat: 40.65041435
eave_height_m: 3.9
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002247.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002247.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002247
anchor:
  lon: -111.50188182
  lat: 40.65041435
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002bfc74971fe05bc04b5068fe3d5344407aa290091de05bc04487c09140534440562536c41de05bc09db2e43b42534440ea268cc11ee05bc0df31e13c415344405bf6da221fe05bc05bc3561a4253444043aed4b320e05bc0b5ccd886405344402bfc74971fe05bc04b5068fe3d534440
  bbox:
  - -111.501996
  - 40.6503294
  - -111.5017723
  - 40.6504588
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
# Clark, Peter, House (84002247)

## Evidence
1-story frame pyramid house c.1895, truncated hip roof, square plan, symmetrical facade, door slightly off-centre between pairs of double-hung windows, hip-roof porch spanning facade on square piers, rear shed extension (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted by name convergence: named 'Peter Clark House', score 46.5, 9.7 m; nearer unnamed candidate 1 (191.5 m2, 1.6 m) rejected as neighbouring merged trace, name+size assign candidate 0.
Chosen footprint: GERS 3811e2c0-f586-4e7b-9d90-db2f671def7b (Overture 2026-12-16.0, version
2), area 140.7 m2, candidate score 46.5, distance 9.7 m.
Anchor is the footprint ring vertex-mean (-111.50188182, 40.65041435),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.9 m, total
7.35 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Tightened square pyramid block/rear shed to documented scale, steepened truncated hip, paired facade windows flanking off-centre door with headers, corner boards, water-table, porch balustrade.
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Clark, Peter, House (84002247)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Model reads overspread/low for a square-plan pyramid house (16.8x14.4 m rotated bbox, scale 1.08 on 140.7 m2 trace) and facade pairs are sparse behind the porch
footprintProblem: none
Regression check: Porch open spanning facade on square piers; silhouette is pyramid/hip at full scale but roof pitch low vs photo; bay rhythm symmetrical where visible; nothing floating; no flat roof
Justification: Name convergence supports identity and type is right, but openings/features and proportions are only adequate; mean below 3.5.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Tightened block still reads large/low-spread for square-plan pyramid house (15.1x12.8 m bbox) and steepened hip is tall
footprintProblem: none
Regression check: Paired facade windows, balustrade, headers added vs stage 3; openings regular, no regression
Justification: Pyramid massing, off-centre door between pairs and facade porch present; mean below pass bar.
