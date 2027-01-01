---
nrhp_ref: 84000160
name: Whitehead, Charles C., House
state: utah
county: summit
city: Park City
address: 937 Park Ave.
gers_id: 763c62d2-16bb-4628-ba31-8bfc870b7491
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.50027157
lat: 40.64822833
eave_height_m: 3.8
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000160.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000160.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000160
anchor:
  lon: -111.50027157
  lat: 40.64822833
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003993db9b04e05bc00b5751cdf6524440402bd5aa02e05bc075498be9f8524440b74192fe03e05bc04a6249b9fb52444051d20d5e05e05bc02d21c43afa524440daa1abbe04e05bc075498be9f85244403979365005e05bc02898d64bf85244403993db9b04e05bc00b5751cdf6524440
  bbox:
  - -111.5003276
  - 40.6481568
  - -111.5001628
  - 40.648307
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
# Whitehead, Charles C., House (84000160)

## Evidence
1-story frame hall-and-parlor c.1886, gable roof, symmetrical NE facade with door between two windows, small hip-roof porch on lathe-turned piers, 2 windows each side, second south entrance, rear roof extensions (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 2 (763c62d2, 123.9 m2, 10.5 m SW) accepted by size convergence: hall-and-parlor plus two original rear extensions; nearest candidate 0 (72.2 m2) is too small for the documented plan and candidates NE are across Park Ave from the NE-facing facade. Scores are within 1.8 of each other, identity held.
Chosen footprint: GERS 763c62d2-16bb-4628-ba31-8bfc870b7491 (Overture 2026-12-16.0, version
1), area 123.9 m2, candidate score 29.5, distance 10.5 m.
Anchor is the footprint ring vertex-mean (-111.50027157, 40.64822833),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.8 m, total
6.6 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
hip-roof porch cap added (duplicate overlay roof removed in regression pass), rear shed lowered, facade rhythm enlarged. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Whitehead, Charles C., House (84000160). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity. Identity is flagged held in tranche/README and cache does not prove identity, so verdict is HELD regardless of form scores.
Scores: 2/3/2.5/3.5/2.5 = 2.70
Verdict: HELD
Largest discrepancy: Identity unresolved (scores within 1.8); roof geometry is chaotic overlapping planes with floating wall sheets behind, porch roof fragmented into triangles.
footprintProblem: unsure-match
Regression check: Open porch present but roof broken; facade door-between-windows weak; floating/overlapping planes are real geometry, not painter bowties.
Justification: Hall-and-parlor outline only; roof/extension geometry needs rebuild and identity is unproven.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.92, 0.9, 0.84), roof (0.55, 0.57, 0.58), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity unresolved (scores within 1.8); grey roof planes still overlap chaotically over the small hall-and-parlor.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: hip porch cap added, duplicate overlay roof removed, rear shed lowered, facade rhythm enlarged; improvement without new floating geometry.
Justification: Symmetrical facade, hip porch on piers and side windows match photo/Section 7, but identity-held stays HELD.
