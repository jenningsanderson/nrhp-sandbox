---
nrhp_ref: 82004164
name: Myrick, William and Martha, House
state: utah
county: summit
city: Kamas
address: N of Kamas
gers_id: 5b754fe9-ccf6-40b4-9cf6-a65975a33121
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.28121593
lat: 40.66955607
eave_height_m: 5.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004164.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004164.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004164
anchor:
  lon: -111.28121593
  lat: 40.66955607
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000048b76fffd15bc09915e52db25544400048b76fffd15bc0b03d0edeb2554440b3deb941fed15bc0b03d0edeb2554440b3deb941fed15bc0a86e2efeb6554440356fe6a100d25bc03d2e05ffb6554440356fe6a100d25bc004560e2db25544400048b76fffd15bc09915e52db2554440
  bbox:
  - -111.2812886
  - 40.6695
  - -111.2811436
  - 40.6696471
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Myrick, William and Martha, House (82004164)

## Evidence
1.5-story Eastlake T-plan cottage, forward gable beveled to a bay below with square upper corners on fan bracketing, leaded transom, fish-scale shingles, pedimented gable with scalloped bargeboards and rosette, paired upper windows, elaborate porch along the stem with turret at its end, 3 fancy dormers (Section 7 + photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 (5b754fe9, 184.8 m2, 13.6 m) accepted nearest/size; score 26.4 (<34), identity held.
Chosen footprint: GERS 5b754fe9-ccf6-40b4-9cf6-a65975a33121 (Overture 2026-12-16.0, version
5), area 184.8 m2, candidate score 26.4, distance 13.6 m.
Anchor is the footprint ring vertex-mean (-111.28121593, 40.66955607),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 5.6 m, total
9.4 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
Eastlake forward gable/bay, porch turret and three fancy dormers rebuilt full-scale; fish-scale shingle bands, rosette, paired upper windows, fan brackets and bargeboards added. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Myrick, William and Martha, House (82004164). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity. Identity is flagged held in tranche/README and cache does not prove identity, so verdict is HELD regardless of form scores.
Scores: 2.5/2.5/2/3/2.5 = 2.50
Verdict: HELD
Largest discrepancy: Identity unresolved (score 26.4); elaborate Eastlake forward gable/bay, porch turret, fish-scale shingles and three fancy dormers are essentially absent - one small dormer and a tiny porch remain.
footprintProblem: unsure-match
Regression check: Porch open but undersized; openings sparse/irregular; silhouette far plainer than photo; no floating parts.
Justification: T-plan cottage outline only; this is the tranche's clearest signature-feature failure, and identity is also unproven.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.92, 0.9, 0.84), roof (0.3, 0.27, 0.25), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Identity unresolved; Eastlake forward gable/bay, porch turret and fish-scale shingles remain messy/overlapping rather than crisp signature features.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: dormers, turret, rosette, paired upper windows and bargeboard bands added full-scale; added trim bands overlap in painter view, a mild complexity regression, windows otherwise regular.
Justification: T-plan cottage massing and white palette improve on stage 3, but identity-held and feature legibility keep it HELD.
