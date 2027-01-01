---
nrhp_ref: 84002297
name: House at 343 Park Avenue
state: utah
county: summit
city: Park City
address: 343 Park Ave.
gers_id: 3f368013-9ab6-4f7a-b55a-59a9320ecf46
overture_version: 2
status: held
held_reason: identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49618102
lat: 40.64244552
eave_height_m: 3.9
total_height_m: 7.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002297.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002297.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002297
anchor:
  lon: -111.49618102
  lat: 40.64244552
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c73a66eabfdf5bc0a0b657303b52444009e23c9cc0df5bc0163da6a43d524440c617edf1c2df5bc0be3f941e3c524440ba10ab3fc2df5bc0dd781cab39524440c73a66eabfdf5bc0a0b657303b524440
  bbox:
  - -111.4962735
  - 40.6423849
  - -111.4960886
  - 40.6425062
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
# House at 343 Park Avenue (84002297)

## Evidence
1-story frame pyramid house c.1898, truncated hip roof, square plan, symmetrical facade door slightly off-centre between pairs of 1-over-1 double-hung windows with grooved Victorian molding/corner blocks, porch on lathe-turned piers spanning facade, rear shed extension at northwest corner (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted but identity held: score 33.7 (<34) tied with candidate 1, which is named 'John Doyle House' and rejected by name; candidate 0 (118.0 m2, 6.3 m) fits pyramid + rear shed by size/nearest convergence.
Chosen footprint: GERS 3f368013-9ab6-4f7a-b55a-59a9320ecf46 (Overture 2026-12-16.0, version
2), area 118.0 m2, candidate score 33.7, distance 6.3 m.
Anchor is the footprint ring vertex-mean (-111.49618102, 40.64244552),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 1.00 to fit trace).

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
Paired facade windows with headers/corner blocks, porch balustrade, corner boards, water-table, denser rhythm. Identity held (33.7 tie).
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — House at 343 Park Avenue (84002297)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven: score 33.7 (<34) tied with candidate 1 (rejected by name); cache does not prove candidate 0 is this house
footprintProblem: unsure-match
Regression check: Pyramid/hip silhouette full scale; paired-window facade rhythm regular; porch open on piers spanning facade; nothing floating; no flat roof
Justification: Good pyramid-house model with rear shed, but identity-held stays HELD explicitly.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity unproven (score 33.7 tied, candidate 1 rejected by name); cache does not prove candidate 0
footprintProblem: unsure-match
Regression check: Paired windows/headers, balustrade and corner boards added vs stage 3; rhythm regular, no regression
Justification: Square pyramid house, facade porch and rear shed read; identity-held.
