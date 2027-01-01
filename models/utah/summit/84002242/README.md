---
nrhp_ref: 84002242
name: Buck, John W., House
state: utah
county: summit
city: Park City
address: 1110 Woodside Ave.
gers_id: 2faaa21d-1a9e-4371-a59f-9279b2ce82eb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.50190987
lat: 40.65007587
eave_height_m: 3.7
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002242.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002242.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002242
anchor:
  lon: -111.50190987
  lat: 40.65007587
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000495a3b9b1fe05bc07f349c3237534440a8a1574d21e05bc04a27124c3553444096c6d40220e05bc0f2b96ea53253444068efe76f1de05bc02609788835534440c1069f411ee05bc067f2cd363753444091966f221fe05bc067b04e3a36534440495a3b9b1fe05bc07f349c3237534440
  bbox:
  - -111.5020326
  - 40.6499831
  - -111.5017967
  - 40.6501225
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Buck, John W., House (84002242)

## Evidence
1928 1-story square bungalow, hip roof, narrow lap siding, raised concrete foundation, centered entrance between identical window bays (large pane flanked by narrow double-hung), small gable porch on Tuscan columns, south second entrance (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 (6441b023, 252.9 m2, 26-point ring) rejected as merged/oversize for the documented square bungalow; candidate 2 (2faaa21d, 160.5 m2, 7.8 m SW) accepted by size/shape convergence. Identity held.
Chosen footprint: GERS 2faaa21d-1a9e-4371-a59f-9279b2ce82eb (Overture 2026-12-16.0, version
2), area 160.5 m2, candidate score 32.2, distance 7.8 m.
Anchor is the footprint ring vertex-mean (-111.50190987, 40.65007587),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.7 m, total
6.2 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
identical window bays completed with narrow flank sash, Tuscan columns/capitals to scale, south entrance and foundation band. Identity remains held (form was already close).
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Buck, John W., House (84002242). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity. Identity is flagged held in tranche/README and cache does not prove identity, so verdict is HELD regardless of form scores.
Scores: 4/3.5/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Identity unresolved: candidate 0 rejected as merged, candidate 2 accepted by size/shape convergence; cache does not prove this square bungalow is Buck.
footprintProblem: unsure-match
Regression check: Hip roof correct; centred entrance between identical large window bays regular; small gable porch on columns open; no floating parts.
Justification: Best identity-held model in tranche - form matches photo closely - but identity-held stays HELD per instructions.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.92, 0.9, 0.84), roof (0.3, 0.27, 0.25), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 4/4/3.5/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: Identity unresolved: cache does not prove this square bungalow is Buck, despite close form.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: identical window bays completed with narrow flank sash, Tuscan columns/capitals and south entrance added; rhythm regular, no regression.
Justification: Square hip-roof bungalow, centred entrance between identical bays and gable porch match photo/Section 7, but footprint/identity keeps it HELD.
