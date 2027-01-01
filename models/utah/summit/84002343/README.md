---
nrhp_ref: 84002343
name: Murray, George, House
state: utah
county: summit
city: Park City
address: 44 Chambers Ave.
gers_id: bafc1cbd-7a39-410b-a106-2f4636b19458
overture_version: 2
status: held
held_reason: identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.4932212
lat: 40.63903297
eave_height_m: 4.2
total_height_m: 7.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002343.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002343.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002343
anchor:
  lon: -111.4932212
  lat: 40.63903297
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005cb11aa691df5bc05d1d5b2aca5144401c6ca0af8fdf5bc07ad4a93ccb5144407527333990df5bc038f35080cd514440b56cad2f92df5bc0867c2b6dcc5144405cb11aa691df5bc05d1d5b2aca514440
  bbox:
  - -111.4932975
  - 40.6389821
  - -111.4931449
  - 40.6390839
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
# Murray, George, House (84002343)

## Evidence
1.5-story hall-and-parlor variant c.1900, wide-pitch gable roof covering at least two-rooms-deep essentially square plan, symmetrical facade door slightly off-centre between two double-hung windows, porch spanning facade formed by extending roof section (added by 1900), small shed-roof extension perpendicular at rear (Section 7 + photo: corrugated metal roof, chimney).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted by nearest/size convergence but identity held: score 29.6 (<34), 10.4 m, margin only 0.4 over 195.8 m2 candidate 1; candidate 0 (87.3 m2) fits essentially square plan, candidate 1 rejected by size.
Chosen footprint: GERS bafc1cbd-7a39-410b-a106-2f4636b19458 (Overture 2026-12-16.0, version
2), area 87.3 m2, candidate score 29.6, distance 10.4 m.
Anchor is the footprint ring vertex-mean (-111.49322120, 40.63903297),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 0.82 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.2 m, total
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
Rear perpendicular extension clean shed roof (not hip/sharded); porch roof as main-slope continuation; headers, corner boards, water-table, gable window, denser rhythm. Identity held (29.6, margin 0.4).
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Murray, George, House (84002343)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven: score 29.6 (<34), margin 0.4 over 195.8 m2 candidate 1; cache does not prove candidate 0. Rear perpendicular shed renders hip-like/sharded
footprintProblem: unsure-match
Regression check: Wide-pitch gable over square plan silhouette full scale; symmetrical door-between-windows rhythm regular; porch open formed by roof extension; corrugated-metal grey roof; nothing floating; no flat roof
Justification: Type/palette match photo, but identity-held stays HELD explicitly.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity unproven (score 29.6, margin 0.4 over 195.8 m2 candidate); cache does not prove candidate 0
footprintProblem: unsure-match
Regression check: Rear extension clean shed roof and porch as main-slope continuation vs hip/sharded stage 3; no regression
Justification: Square hall-and-parlor variant, facade porch and perpendicular rear shed read; identity-held.
