---
nrhp_ref: 84002239
name: Barry, George J., House
state: utah
county: summit
city: Park City
address: 250 Grant Ave.
gers_id: fcc27765-04e7-4c72-8382-00a1c4ebfb1e
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.4940616
lat: 40.64191975
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002239.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002239.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002239
anchor:
  lon: -111.4940616
  lat: 40.64191975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bb6070cd9ddf5bc0b08d1df9285244400ea4e6069edf5bc0fb7a19202c52444014baa69b9fdf5bc0cc9a58e02b524440c07630629fdf5bc0aa2c0abb28524440bb6070cd9ddf5bc0b08d1df928524440
  bbox:
  - -111.4941167
  - 40.641868
  - -111.4940065
  - 40.6419716
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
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
# Barry, George J., House (84002239)

## Evidence
1-story hall-and-parlor variant c.1885, gable roof, shed extensions east/north, facade door + window in 4-opening rhythm, porch spanning facade (shed roof extension on square columns, post balustrade, north end enclosed) (Section 7 + west-facade photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted (fcc27765, score 34.8, 5.2 m, 87.5 m2) but identity held: margin only 3.4 over candidate 1.
Chosen footprint: GERS fcc27765-04e7-4c72-8382-00a1c4ebfb1e (Overture 2026-12-16.0, version
3), area 87.5 m2, candidate score 34.8, distance 5.2 m.
Anchor is the footprint ring vertex-mean (-111.49406160, 40.64191975),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.8 m, total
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
facade-spanning porch roof lowered clear of eave with enclosed end and spindle rail; 4-opening facade enlarged. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Barry, George J., House (84002239). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity. Identity is flagged held in tranche/README and cache does not prove identity, so verdict is HELD regardless of form scores.
Scores: 2.5/2.5/2.5/3/2.5 = 2.60
Verdict: HELD
Largest discrepancy: Identity unresolved (margin 3.4); roof is fragmented stepped grey planes and facade-spanning porch with 4-opening rhythm does not read from either azimuth.
footprintProblem: unsure-match
Regression check: Shed extensions present; openings sparse; porch posts present but porch roof merged into main roof planes.
Justification: Hall-and-parlor variant outline and metal roof colour are plausible, but porch/facade signature is lost and identity unproven.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.88, 0.82, 0.7), roof (0.55, 0.57, 0.58), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity unresolved; facade-spanning porch/enclosed end still does not read clearly in either azimuth.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: porch roof lowered clear of eave with spindle rail, 4-opening facade enlarged and regular; no regression.
Justification: Hall-and-parlor massing, shed extensions and facade rhythm match photo/Section 7, but identity-held stays HELD.
