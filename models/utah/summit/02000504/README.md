---
nrhp_ref: 524612
name: Watson, Patrick B., House
state: utah
county: summit
city: Park City
address: 962 Norfolk Ave.
gers_id: 477d4797-c240-4265-ae19-05497adf4c36
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.50125668
lat: 40.6484208
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000504.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000504.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000504
anchor:
  lon: -111.50125668
  lat: 40.6484208
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009516e41d16e05bc0b320393eff52444084c5973f15e05bc03d52335afd524440bb9c121013e05bc01eeb98a9ff524440028ef3ed13e05bc094b99e8d015344409516e41d16e05bc0b320393eff524440
  bbox:
  - -111.5013499
  - 40.6483567
  - -111.5011635
  - 40.6484849
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Watson, Patrick B., House (02000504)

## Evidence
Wood weatherboard Victorian Eclectic cottage c.1892, raised on new concrete foundation with wood skirting, gable-roof rear extension + rear porch/stair, 2-over-2 windows, west porch (2002 amendment + photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: score 37.5, 2.5 m, margin 8.7 over candidate 1; size 106.7 m2 fits the small cottage + rear extension.
Chosen footprint: GERS 477d4797-c240-4265-ae19-05497adf4c36 (Overture 2026-12-16.0, version
2), area 106.7 m2, candidate score 37.5, distance 2.5 m.
Anchor is the footprint ring vertex-mean (-111.50125668, 40.64842080),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is not held.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.6 m, total
6.4 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
ridge lowered and roof lightened so cottage reads at house scale; west porch enlarged; denser regular side windows; attic window and skirting added.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Watson, Patrick B., House (02000504). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity.
Scores: 3/3/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Oversized, dominant dark roof plane makes the small weatherboard cottage read as a long low barn; west porch and rear extension are present but subordinate.
footprintProblem: none
Regression check: Open porch on posts; windows regular but sparse; tiny ridge chimney; no floating parts.
Justification: Footprint match is strong (2.5 m) and materials/weatherboard are right, but massing proportions and opening rhythm are too coarse for the photo cottage.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.92, 0.9, 0.84), roof (0.46, 0.41, 0.37), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3/3.5/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Long low massing still reads more barn than small weatherboard cottage; roof plane remains dominant despite lowering/lightening.
footprintProblem: none
Regression check: Stage 5 vs 3: ridge lower, roof lighter, side windows denser and regular, porch enlarged; no regression.
Justification: West porch, rear extension, skirting and regular 2-over-2 rhythm now read, but massing keeps mean below 3.5.
