---
nrhp_ref: 84002331
name: Lindorff, Alfred, House
state: utah
county: summit
city: Park City
address: 40 Sampson Ave.
gers_id: 43e05429-07b2-4c37-983a-2268ee06fc0b
overture_version: 1
status: held
held_reason: identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.496542
lat: 40.64019538
eave_height_m: 3.9
total_height_m: 7.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002331.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002331.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002331
anchor:
  lon: -111.496542
  lat: 40.64019538
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e74e5546c8df5bc01432a193ef51444089c5b997c5df5bc07f9aa443f1514440ac3cdc69c6df5bc0a1dae044f45144400ac67718c9df5bc0a2b20694f2514440e74e5546c8df5bc01432a193ef514440
  bbox:
  - -111.4966489
  - 40.6401238
  - -111.4964351
  - 40.640267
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
# Lindorff, Alfred, House (84002331)

## Evidence
1-story frame house c.1895, gable roof with clipped gable on front extension, L-plan built in two sections (original north double-cell section with two doors/two windows, east front extension added to south half, 1-over-1 windows), perched on steep hill (Section 7 + photo: porch/deck on stone retaining).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted but identity held: score 38.1, 1.9 m, margin only 4.6; 164.2 m2 fits L-plan + front extension.
Chosen footprint: GERS 43e05429-07b2-4c37-983a-2268ee06fc0b (Overture 2026-12-16.0, version
1), area 164.2 m2, candidate score 38.1, distance 1.9 m.
Anchor is the footprint ring vertex-mean (-111.49654200, 40.64019538),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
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
Clipped-gable front extension strengthened (larger gable window/headers); steep-hill stone retaining platform + deck rail; second north-section door; corner boards. Identity held (margin 4.6).
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Lindorff, Alfred, House (84002331)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity unproven: margin only 4.6 on 164.2 m2 trace; cache does not prove match. Clipped gable of front extension and steep-hill perch/retaining are weak
footprintProblem: unsure-match
Regression check: L-plan two-section silhouette full scale; opening rhythm approximate; porch/deck open; nothing floating; no flat roof
Justification: Fair L-plan model, but identity-held stays HELD explicitly.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity unproven (margin 4.6 on 164.2 m2 trace); cache does not prove match
footprintProblem: unsure-match
Regression check: Clipped-gable front extension, retaining platform/deck and second door added vs stage 3; no regression
Justification: L-plan two-section form and hill perch read; identity-held.
