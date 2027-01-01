---
nrhp_ref: 84002267
name: Farthelos, Peter, House
state: utah
county: summit
city: Park City
address: 1150 Park Ave.
gers_id: 9d409876-d51e-48fe-b2d5-7169a632641d
overture_version: 3
status: held
held_reason: held pending review
identity_held: false
lon: -111.50168714
lat: 40.6507979
eave_height_m: 3.7
total_height_m: 6.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002267.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002267.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002267
anchor:
  lon: -111.50168714
  lat: 40.6507979
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000028aa6d791be05bc031ebc5504e53444015f7c4df1be05bc0ae7c3b2e4f53444086c0dbcd1de05bc0264344204d534440271aff991ce05bc0870f36864a534440b750e8ab1ae05bc00e492d944c5344400a945ee51ae05bc0afca2a114d53444069577c9e1ae05bc00225aa5c4d534440bd0d20321be05bc08445459c4e53444028aa6d791be05bc031ebc5504e534440
  bbox:
  - -111.5018191
  - 40.6507118
  - -111.5016247
  - 40.6508539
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
# Farthelos, Peter, House (84002267)

## Evidence
1-story frame bungalow c.1921, hip roof, square plan, symmetrical facade with door between large horizontal window bands, novelty siding, porch recessed under main roof spanning facade, small gable vestibule on south side (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted by name convergence: named 'Peter Farthelos House', score 50.8, 7.0 m; nearer unnamed candidate 1 (89.5 m2, 2.6 m) rejected, name+square-plan size assign candidate 0. (Same footprint rejected for Clark 84002247.)
Chosen footprint: GERS 9d409876-d51e-48fe-b2d5-7169a632641d (Overture 2026-12-16.0, version
3), area 139.3 m2, candidate score 50.8, distance 7.0 m.
Anchor is the footprint ring vertex-mean (-111.50168714, 40.65079790),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.7 m, total
6.75 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Tightened overspread block/vestibule; full-scale horizontal window bands with transoms/headers/sills flanking door; porch roof under main hip eave with cheek returns (recessed); muted conjectural green wall.
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Farthelos, Peter, House (84002267)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/2.5/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Documented large horizontal window bands flanking the door are largely absent/blank on the modelled elevations; recessed-under-main-roof porch does not read as recessed
footprintProblem: none
Regression check: Hip-roof bungalow silhouette full scale but overspread (scale 1.08); bay rhythm broken by blank walls; porch open; nothing floating; no flat roof
Justification: Name convergence supports identity, yet openings score below 3 and green/brown palette is conjectural vs B/W photo.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3/3.5/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Documented large horizontal window bands still read mainly as tall narrow windows on modelled elevations; green wall conjectural
footprintProblem: none
Regression check: Block tightened and recessed porch cheeks added vs stage 3; openings regular but band proportion not fully achieved, no other regression
Justification: Hip-roof square bungalow, recessed porch and south vestibule present; openings/materials below pass level.
