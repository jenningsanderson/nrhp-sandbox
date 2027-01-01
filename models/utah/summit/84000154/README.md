---
nrhp_ref: 84000154
name: Bogan Boarding House
state: utah
county: summit
city: Park City
address: 221 Main St.
gers_id: fdfa73fc-8d4a-402c-81f5-faafe6292456
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.49470385
lat: 40.6412291
eave_height_m: 7.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000154.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000154.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000154
anchor:
  lon: -111.49470385
  lat: 40.6412291
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ce67e503a7df5bc0676d09af13524440ec94fda9a7df5bc0422f922c165244407912c770abdf5bc0f05014e8135244405be5aecaaadf5bc0158f8b6a11524440ce67e503a7df5bc0676d09af13524440
  bbox:
  - -111.4948389
  - 40.6411565
  - -111.4945688
  - 40.6413017
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Bogan Boarding House (84000154)

## Evidence
2.5-story frame rectangle, clipped-gable (gambrel-front) roof, raised first floor over stone base, 2-story front porch with pediment, symmetrical facade with centered doors between paired windows on both floors, paired gable windows, rear extension (Section 7 + east-facade photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: named Bogan Boarding House, score 56.3, 8.7 m.
Chosen footprint: GERS fdfa73fc-8d4a-402c-81f5-faafe6292456 (Overture 2026-12-16.0, version
3), area 189.2 m2, candidate score 56.3, distance 8.7 m.
Anchor is the footprint ring vertex-mean (-111.49470385, 40.64122910),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is not held.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 7.4 m, total
10.6 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
symmetrical facade restored (paired windows flanking centred doors both floors), solid porch pediment with disc in gambrel front, spindle rails both porch tiers.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Bogan Boarding House (84000154). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity.
Scores: 3.5/3/3/3/4 = 3.30
Verdict: HELD
Largest discrepancy: Symmetrical facade with centred doors between paired windows does not read; porch pediment appears as a pale broken patch in the gambrel roof.
footprintProblem: none
Regression check: Clipped-gable/gambrel silhouette full scale; 2-story porch open on posts; side windows regular; pediment patch is geometry, not just painter artifact.
Justification: Named footprint, frame rectangle, gambrel front and two-story porch match, but facade order/pediment execution holds it below bar.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.92, 0.9, 0.84), roof (0.3, 0.27, 0.25), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3/3.5/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: Model reads as a long side-elevation block; gambrel-front 2-story porch/pediment is small at the end and symmetrical facade does not read head-on.
footprintProblem: none
Regression check: Stage 5 vs 3: paired windows flanking centred doors restored, solid porch pediment/disc and spindle rails added; side rhythm regular, no regression.
Justification: Frame rectangle, clipped-gable roof, raised base and rear extension are present, but signature front remains subordinate.
