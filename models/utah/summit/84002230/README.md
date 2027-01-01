---
nrhp_ref: 84002230
name: Barnes, Charles, House
state: utah
county: summit
city: Park City
address: 413 Ontario Ave.
gers_id: 6d948c68-67e3-49fc-a723-d3d60c974bb6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49375729
lat: 40.64374968
eave_height_m: 5.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002230.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002230.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002230
anchor:
  lon: -111.49375729
  lat: 40.64374968
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003f3157ab9bdf5bc02b4eb51666524440ce4aff379bdf5bc0803edbb463524440ac0727fd98df5bc0c141d6ae64524440e7dabc1699df5bc09d7f60336552444036502a2b97df5bc09c1d047866524440828b153598df5bc0e28f47156a524440c3cdf3f19adf5bc05fb7634568524440abeae5779adf5bc0310bed9c665244403f3157ab9bdf5bc02b4eb51666524440
  bbox:
  - -111.4938763
  - 40.6436678
  - -111.4936016
  - 40.6438624
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Barnes, Charles, House (84002230)

## Evidence
House c.1900 (nomination description page OCR garbled; form from photo): 1.5-2 story frame house, steep front gable with decorative gable truss, upper front window, full front porch on columns with rail and lattice skirt, side windows, extension at rear (photo, NW corner).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 (6d948c68, 270.1 m2, 7.3 m) accepted provisionally as an oversize/merged trace; the documented house is modelled at house scale within it near the NRHP point. Identity held: score 32.7 and trace far exceeds a single small Park City house.
Chosen footprint: GERS 6d948c68-67e3-49fc-a723-d3d60c974bb6 (Overture 2026-12-16.0, version
2), area 270.1 m2, candidate score 32.7, distance 7.3 m.
Anchor is the footprint ring vertex-mean (-111.49375729, 40.64374968),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 5.8 m, total
9.0 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
massing lowered to house proportions within merged trace, decorative gable truss and lattice porch skirt added, upper window enlarged. Identity/merged trace remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Barnes, Charles, House (84002230). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity. Identity is flagged held in tranche/README and cache does not prove identity, so verdict is HELD regardless of form scores.
Scores: 3/2.5/3/3/2 = 2.70
Verdict: HELD
Largest discrepancy: Footprint is an oversize/merged 270.1 m2 trace and identity is held; model is a tall 2-story box, gable truss absent, side windows irregular.
footprintProblem: merged
Regression check: Front porch open with rail/lattice skirt present; steep front gable and upper window present; no floating parts.
Justification: Photo form (front gable, full porch) is recognisable at house scale within trace, but merged footprint, identity and proportions hold it.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.62, 0.6, 0.55), roof (0.3, 0.27, 0.25), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3.5/3/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity held on an oversize/merged trace; gable truss is small and side windows remain irregular.
footprintProblem: merged
Regression check: Stage 5 vs 3: massing lowered to house proportions within trace, gable truss, lattice porch skirt and upper window added; no new floating geometry.
Justification: Steep front gable, full porch on columns and frame palette match photo, but merged/identity-held stays HELD.
