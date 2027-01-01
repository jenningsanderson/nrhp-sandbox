---
nrhp_ref: 84002248
name: Condon, David F. and Elizabeth, House
state: utah
county: summit
city: Park City
address: 1304 Park Ave.
gers_id: ac91927e-b44c-480c-87db-6705f776a59f
overture_version: 1
status: held
held_reason: identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.50302202
lat: 40.65261715
eave_height_m: 3.8
total_height_m: 7.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002248.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002248.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002248
anchor:
  lon: -111.50302202
  lat: 40.65261715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e711ed7431e05bc0727f3f468a5344407b44f1cf31e05bc02a430bbf8a534440511eccdc32e05bc013ab50ee88534440c2d9ad6532e05bc0313ac54f885344408d672b8a32e05bc09719db1088534440e17f2bd931e05bc038cf22258753444028d3687231e05bc00e36d0d7875344402272553431e05bc07f1fc484875344401138126830e05bc0432fede588534440d5d7a9a830e05bc090847d3b89534440827d2a5d30e05bc042435abe895344406a38c02731e05bc0e37ca0cb8a534440e711ed7431e05bc0727f3f468a534440
  bbox:
  - -111.5031044
  - 40.6525618
  - -111.5029519
  - 40.6526732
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
# Condon, David F. and Elizabeth, House (84002248)

## Evidence
1-story frame T/L cottage c.1885 by addition, gable roofs, stem-wing hall-and-parlor facade (door centred between two double-hung windows) with porch spanning that section, 3-part horizontal window in cross-wing gable end, rear shed extension on stem-wing (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted but identity held: score 40.0, 0.0 m, margin only 4.5 over candidate 1; 92.8 m2 fits T/L + rear shed.
Chosen footprint: GERS ac91927e-b44c-480c-87db-6705f776a59f (Overture 2026-12-16.0, version
1), area 92.8 m2, candidate score 40.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.50302202, 40.65261715),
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
7.05 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Resized cross-wing 3-part horizontal window to proportion with mullions/header/sill; denser rhythm, corner boards. Identity held (margin 4.5).
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Condon, David F. and Elizabeth, House (84002248)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3.5/3/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity unproven: margin only 4.5 over candidate 1; cache (Section 7/photo) proves the house type, not that this 92.8 m2 trace is it. Cross-wing 3-part window is oversized
footprintProblem: unsure-match
Regression check: T/L silhouette full scale; stem facade door-between-windows rhythm regular; porch open on piers; nothing floating; no flat roof
Justification: Model itself is a fair T/L cottage with porch and rear shed, but identity-held status stays HELD explicitly; cache does not prove the match.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/4/3.5/3/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity unproven (margin 4.5); cache proves T/L type, not this 92.8 m2 trace
footprintProblem: unsure-match
Regression check: 3-part cross-wing window resized with mullions vs oversized stage-3 version; rhythm regular, no regression
Justification: Stem porch, hall-and-parlor facade and proportioned 3-part window read; identity-held.
