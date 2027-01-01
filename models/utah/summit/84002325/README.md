---
nrhp_ref: 84002325
name: Kimball, Burt, House
state: utah
county: summit
city: Park City
address: 817 Park Ave.
gers_id: e3a1c85a-2d89-464e-9785-4b6592936712
overture_version: 2
status: held
held_reason: identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.4993123
lat: 40.6475674
eave_height_m: 3.7
total_height_m: 6.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002325.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002325.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002325
anchor:
  lon: -111.4993123
  lat: 40.6475674
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006baadd65f5df5bc04bec3598e152444006d49b51f3df5bc05c7f0173e35244405fd44911f4df5bc06108ef61e5524440c4aa8b25f6df5bc050752387e35244406baadd65f5df5bc04bec3598e1524440
  bbox:
  - -111.4993986
  - 40.6475096
  - -111.499226
  - 40.6476252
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
# Kimball, Burt, House (84002325)

## Evidence
1-story frame hall-and-parlor house c.1889, gable roof, two rear extensions, white aluminum lap siding (1965, approximating original), raised on concrete foundation (1954), symmetrical facade door centred between two 2-over-2 windows, single 6-over-6 window on south end, house only 12x24 ft with original rear shed projecting beyond south wall (east entrance) and later perpendicular kitchen extension (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted but identity held: score 39.2, 0.8 m, margin only 2.3; 94.1 m2 fits tiny hall-and-parlor + two rear extensions.
Chosen footprint: GERS e3a1c85a-2d89-464e-9785-4b6592936712 (Overture 2026-12-16.0, version
2), area 94.1 m2, candidate score 39.2, distance 0.8 m.
Anchor is the footprint ring vertex-mean (-111.49931230, 40.64756740),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.
Model placed within the footprint trace at documented scale
(layout scale factor 1.08 to fit trace).

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.7 m, total
6.55 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Tiny 12x24 ft core at documented scale; kitchen extension shrunk; second rear extension clean volume; south-end window; raised foundation, headers, corner boards. Identity held (margin 2.3).
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — Kimball, Burt, House (84002325)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity unproven: margin only 2.3; cache does not prove trace. Documented house is only 12x24 ft, model (11.2x10.5 m bbox with extensions, scale 1.08) risks over-scaling the tiny core
footprintProblem: unsure-match
Regression check: Hall-and-parlor silhouette with two rear extensions full scale in intent; symmetrical door-between-2-over-2 rhythm regular; raised foundation present; no porch to enclose; nothing floating; no flat roof
Justification: White siding/facade match photo, but identity-held stays HELD explicitly.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity unproven (margin 2.3); extensions still large relative to documented 12x24 ft core
footprintProblem: unsure-match
Regression check: Core/kitchen extension shrunk to documented scale, raised foundation and south window added vs stage 3; no regression
Justification: Tiny hall-and-parlor core, symmetrical facade and rear extensions read; identity-held.
