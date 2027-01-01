---
nrhp_ref: 84002274
name: Hansen, Frank, House
state: utah
county: summit
city: Park City
address: 1025 Park Ave.
gers_id: 5e854c32-e649-44ae-b554-1415df20911b
overture_version: 1
status: held
held_reason: identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.5009698
lat: 40.6492016
eave_height_m: 4.4
total_height_m: 7.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002274.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002274.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002274
anchor:
  lon: -111.5009698
  lat: 40.6492016
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003307f7b910e05bc0e1ecd63219534440f892212210e05bc0f45d00d0175344401c9d4e0d0fe05bc0e795a1e018534440571124a50fe05bc0d52478431a5344403307f7b910e05bc0e1ecd63219534440
  bbox:
  - -111.5010209
  - 40.6491642
  - -111.5009187
  - 40.649239
publishable: false
footprint_problem: too-small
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
# Hansen, Frank, House (84002274)

## Evidence
1.5-story frame shotgun house c.1893, gable roof, gable end to street, deep plan one room wide, pair of windows flanking side entrance, single window centred in gable above, hip-roof porch with lathe-turned piers/brackets spanning facade, 1-over-1 windows, second south entrance, 1-story shed-roof rear extension with square windows (Section 7 + photo: dark siding).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted but identity held: point-in-footprint score 90.0 yet only 37.0 m2, too small for shotgun + rear extension (trace covers part of house); neighbouring 89-105 m2 traces cannot be distinguished by name/address, so the point-in trace is kept and the documented house modelled at scale centred on it.
Chosen footprint: GERS 5e854c32-e649-44ae-b554-1415df20911b (Overture 2026-12-16.0, version
1), area 37.0 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.50096980, 40.64920160),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 0.82 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.4 m, total
7.95 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Documented shotgun at full scale centred on too-small 37.0 m2 partial trace (not filled, identity held): second south entrance, porch brackets, headers, corner boards, water-table, denser deep-plan rhythm.
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Hansen, Frank, House (84002274)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3/3.5/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Point-in trace is only 37.0 m2, far too small for shotgun house + rear extension; neighbouring traces indistinguishable, identity unproven in cache
footprintProblem: too-small
Regression check: Narrow gable-to-street shotgun silhouette full scale, deep plan; facade window pair + gable window rhythm regular; hip porch open on piers; nothing floating; no flat roof
Justification: Documented house modelled at scale centred on a partial trace; footprint fit 2 and identity-held keep it HELD.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3.5/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: 37.0 m2 point-in trace far too small for shotgun + rear extension; neighbouring traces indistinguishable, identity unproven
footprintProblem: too-small
Regression check: Second south entrance, brackets and headers added vs stage 3; deep-plan rhythm regular, no regression
Justification: Full-scale shotgun, facade porch and gable window modelled centred on partial trace; held on footprint/identity.
