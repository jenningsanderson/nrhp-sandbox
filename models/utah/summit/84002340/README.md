---
nrhp_ref: 84002340
name: Murdock, Jack M., House
state: utah
county: summit
city: Park City
address: 652 Rossie Hill Dr.
gers_id: 1977b13d-1f69-4f17-a881-2824015e57dd
overture_version: 1
status: held
held_reason: identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.4888058
lat: 40.6445834
eave_height_m: 3.9
total_height_m: 7.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002340.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002340.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002340
anchor:
  lon: -111.4888058
  lat: 40.6445834
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e14c028a47df5bc0052a2d6d8252444099c57a5949df5bc0285c3409835244404b3f3ca649df5bc05f61c1fd8052444094c6c3d647df5bc03b2fba6180524440e14c028a47df5bc0052a2d6d82524440
  bbox:
  - -111.4888702
  - 40.6445429
  - -111.4887414
  - 40.6446239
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
# Murdock, Jack M., House (84002340)

## Evidence
1-story frame T/L cottage c.1895, gable roofs, hip-roof porch on lathe-turned piers spanning north side of stem-wing, window+door into stem-wing, second door off porch into east side of cross-wing, paired windows with pedimental heads centred on cross-wing gable end, single window east and west sides, 1-over-1 windows, small half-story shed extension at rear (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted but identity held: score 34.3, 5.7 m, margin only 3.9; 67.6 m2 fits T/L + half-story rear shed. (622 Rossie Hill 84002308 candidate 0 is a different footprint; the merged Carling trace claimed in SU-1 is rejected here.)
Chosen footprint: GERS 1977b13d-1f69-4f17-a881-2824015e57dd (Overture 2026-12-16.0, version
1), area 67.6 m2, candidate score 34.3, distance 5.7 m.
Anchor is the footprint ring vertex-mean (-111.48880580, 40.64458340),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 0.82 to fit trace).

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
Hip porch roof full scale; pediment headers paired cross-wing windows; half-story rear-shed window; corner boards, denser rhythm. Identity held (margin 3.9).
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Murdock, Jack M., House (84002340)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity unproven: margin only 3.9; cache does not prove this 67.6 m2 trace is the house
footprintProblem: unsure-match
Regression check: T/L silhouette full scale; paired pedimental cross-wing windows rhythm regular; hip porch open on piers spanning stem; half-story rear shed present; nothing floating; no flat roof
Justification: Clean T/L model, but identity-held stays HELD explicitly; cache does not prove match.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Identity unproven (margin 3.9); cache does not prove 67.6 m2 trace
footprintProblem: unsure-match
Regression check: Hip porch roof, pediment headers and half-story shed window strengthened vs stage 3; no regression
Justification: T/L form, north stem porch and paired cross-wing windows read; identity-held.
