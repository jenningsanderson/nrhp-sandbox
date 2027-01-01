---
nrhp_ref: 78002696
name: LDS Park City Meetinghouse
state: utah
county: summit
city: Park City
address: 424 Park Ave.
gers_id: f20a865e-4c77-4648-8688-fbb28979f980
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.4961926
lat: 40.6433593
eave_height_m: 7.5
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002696.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002696.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002696
anchor:
  lon: -111.4961926
  lat: 40.6433593
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000044cf7701c0df5bc05ff6a1c15c5244404233993bc4df5bc0ae85b4215a524440eff2be3bc3df5bc0751d4f7056524440f28e9d01bfdf5bc0268e3c105952444044cf7701c0df5bc05ff6a1c15c524440
  bbox:
  - -111.4963521
  - 40.6432629
  - -111.4960331
  - 40.6434557
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# LDS Park City Meetinghouse (78002696)

## Evidence
Wood Gothic meetinghouse 74x42 ft, stone foundation, lap siding, large arched windows, large steeple with weather vane, mansard/truncated-hip metal roof, west dormer, rear addition (Section 7 + photos; 'Blue Church Lodge' caption).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 explicitly rejected: named Park City Community Church (402 Park Ave, ref 80003970). Reassigned to the Overture footprint named 'The Blue Church Lodge' (f20a865e, ~50 m north of the NRHP point), the nomination's common name for the 424 Park Ave meetinghouse; bbox 27x22 m fits 74x42 ft plus rear addition.
Chosen footprint: GERS f20a865e-4c77-4648-8688-fbb28979f980 (Overture 2026-12-16.0, version
2), area 317.1 m2, from the local Overture dump (named footprint, not in the candidate list).
Anchor is the footprint ring vertex-mean (-111.49619260, 40.64335930),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is not held.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 7.5 m, total
13.5 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
roof rebuilt as two-tier mansard/truncated hip with break band; west dormer enlarged and seated into the slope; rear rhythm completed.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for LDS Park City Meetinghouse (78002696). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity.
Scores: 3/3.5/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Roof reads as broad hip/gable, not mansard/truncated-hip; west dormer is a tiny floating-looking box on the slope.
footprintProblem: none
Regression check: Arched windows regular and full scale; steeple with spire present; rear addition present; no other floating geometry.
Justification: Reassignment to Blue Church Lodge footprint is well argued and white lap siding/arched openings/steeple match, but roof form is wrong enough to hold.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.92, 0.9, 0.84), roof (0.55, 0.57, 0.58), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Steeple reads as a small detached pyramid and west dormer remains tiny; mansard break is subtle.
footprintProblem: none
Regression check: Stage 5 vs 3: two-tier mansard/truncated-hip roof with break band replaces broad hip/gable, dormer seated, rear rhythm completed; no regression.
Justification: White lap-siding palette, large arched windows and mansard roof now match Section 7/photo, just below pass mean.
