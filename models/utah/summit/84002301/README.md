---
nrhp_ref: 84002301
name: House at 577 Deer Valley Road
state: utah
county: summit
city: Park City
address: 577 Deer Valley Rd.
gers_id: f8d3775d-2a0b-4764-a9cc-2834a8f781ac
overture_version: 2
status: held
held_reason: held pending review
identity_held: false
lon: -111.49050505
lat: 40.6454739
eave_height_m: 3.8
total_height_m: 7.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002301.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002301.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002301
anchor:
  lon: -111.49050505
  lat: 40.6454739
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006724e76965df5bc0d26b58f89f524440f6dece7465df5bc0f73306e79d52444086feae7463df5bc01a80b2ce9d524440f743c76963df5bc0f6b704e09f5244406724e76965df5bc0d26b58f89f524440
  bbox:
  - -111.4905674
  - 40.6454409
  - -111.4904427
  - 40.6455069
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
# House at 577 Deer Valley Road (84002301)

## Evidence
1-story frame hall-and-parlor house c.1890, gable roof, broadside to street, symmetrical facade door slightly off-centre between two windows, porch centred over facade openings, two rooms deep with original rear shed (saltbox-like) plus second smaller shed projecting beyond west wall, window in each gable end, 1-over-1 windows (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: score 35.5, 4.5 m, margin 5.7, 72.0 m2 fits hall-and-parlor + two rear sheds.
Chosen footprint: GERS f8d3775d-2a0b-4764-a9cc-2834a8f781ac (Overture 2026-12-16.0, version
2), area 72.0 m2, candidate score 35.5, distance 4.5 m.
Anchor is the footprint ring vertex-mean (-111.49050505, 40.64547390),
never the NRHP point. Duplicate-GERS check across tranche SU-2 and against
SU-1 claims: this GERS id is claimed only by this ref.
Identity is not held.
Model placed within the footprint trace at documented scale
(layout scale factor 0.82 to fit trace).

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
Two rear sheds separated into clean non-overlapping volumes; gable-end windows proportioned; headers, corner boards, denser rhythm.
Porch columns seated under porch roofs; panelized walls/roofs, wall baseColorFactor and dark-glass accent retained. `candidate.gltf` byte-identical to `rounds/stage-5.gltf`, rebuilt by `uv run python sculpt.py` no arguments. FOOTPRINTS/GERS unchanged; JUDGE.md/index untouched pending re-judge; held status unchanged.

## Judge reviews

# Judge — House at 577 Deer Valley Road (84002301)

Method: independent critical judge (did not sculpt this model); rendered candidate.gltf at 2 azimuths (0/180, painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation and thin-roof shard overlaps treated as painter artifacts, not geometry), compared cache-su2 Photos p.1 + Section 7 text and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held models stay HELD unless cache proves the match.
Scores: M/O/F/Mat/FP = 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Two rear sheds (saltbox + smaller west projection) render as messy intersecting shards; gable-end windows oversized
footprintProblem: none
Regression check: Broadside hall-and-parlor silhouette full scale; door-between-windows rhythm regular; centred porch open on piers; nothing floating; no flat roof
Justification: 72.0 m2 trace fits type and facade is fair, but rear-extension features keep mean just below 3.5.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix these); rendered rounds/stage-5.gltf at azimuths 0/180 (painter renderer based on pipeline/render_gltf_png.py, materials from glTF baseColorFactor palette; X-triangulation/thin-roof shard overlaps treated as painter artifacts, not geometry), stage-3 render/geometry regression check, compared cache-su2 Section 7/descriptions + Photos evidence and README match decision. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3; identity-held stay HELD unless cache proves match.
Re-judge scores: M/O/F/Mat/FP = 4/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Rear shed volumes still simplified vs saltbox + west projection in text
footprintProblem: none
Regression check: Two rear sheds separated into clean volumes and gable windows proportioned vs messy stage 3; no regression
Justification: Hall-and-parlor facade, centred porch, gable-end windows and two rear sheds match evidence; footprint fit sound.
