---
nrhp_ref: 84002226
name: Austin, William, House
state: utah
county: summit
city: Park City
address: 247 Ontario Ave.
gers_id: 8a164081-e1e6-43ed-9120-6bfebb805c5e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.49308228
lat: 40.64211373
eave_height_m: 4.0
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002226.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002226.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002226
anchor:
  lon: -111.49308228
  lat: 40.64211373
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008388d4b48bdf5bc0d5022093315244404da088458cdf5bc027b38bb333524440b05989d48fdf5bc01cc98a8631524440225a86938fdf5bc02fc4ea8f305244408ddfcac88fdf5bc017540a70305244406920f1868fdf5bc000d0bc772f524440fe9aac518fdf5bc0acff73982f524440e641d5438fdf5bc0355948652f5244408388d4b48bdf5bc0d502209331524440
  bbox:
  - -111.4931537
  - 40.6420714
  - -111.492902
  - 40.6422028
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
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
# Austin, William, House (84002226)

## Evidence
1-story T/L cottage c.1890, gable roof, porch along west side of stem wing, cross-wing gable end with 3-part projecting bay and flaring roof, small horizontal window above bay, rear shed extension (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: score 90.0, point-in-footprint.
Chosen footprint: GERS 8a164081-e1e6-43ed-9120-6bfebb805c5e (Overture 2026-12-16.0, version
2), area 157.2 m2, candidate score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-111.49308228, 40.64211373),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is not held.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.0 m, total
7.4 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
cross-wing 3-part projecting bay rebuilt full-scale with flaring roof, side lights and horizontal window above; stem porch enlarged; rhythm densified.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Austin, William, House (84002226). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity.
Scores: 3/2/2.5/3/4 = 2.90
Verdict: HELD
Largest discrepancy: Cross-wing 3-part projecting bay with flaring roof and small horizontal window above is absent - gable wall is blank; porch along stem is tiny.
footprintProblem: none
Regression check: T/L gable massing present; openings sparse; dark siding matches photo; no floating geometry.
Justification: Footprint is point-in and cottage outline/dark siding match, but signature bay/porch/openings are missing.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.36, 0.26, 0.19), roof (0.3, 0.27, 0.25), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3/3.5/3.5/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Cross-wing 3-part bay is small at az0 and dark roof/walls swallow the flaring bay roof and horizontal window.
footprintProblem: none
Regression check: Stage 5 vs 3: bay rebuilt full-scale with side lights/horizontal window, stem porch enlarged, rhythm densified and regular; no regression.
Justification: T/L cottage, stem porch and projecting bay are now present, just below pass mean.
