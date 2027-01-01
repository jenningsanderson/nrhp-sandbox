---
nrhp_ref: 84000156
name: House at 101 Prospect Street
state: utah
county: summit
city: Park City
address: 101 Prospect St.
gers_id: c6daf4c8-69bf-45f3-9f8e-bdbf1c80e98f
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.4936794
lat: 40.63826559
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000156.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000156.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000156
anchor:
  lon: -111.4936794
  lat: 40.63826559
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005fb296a798df5bc0f25aae23b35144408e33976599df5bc01b36806db35144405e3931da99df5bc0f34c79beb05144402310afeb97df5bc03b2d89fdaf5144401e6a807797df5bc03997e2aab25144402943b00598df5bc099fb3fe2b2514440a05fa5cc97df5bc0bc13a232b4514440a02ef76e98df5bc056348c71b45144405fb296a798df5bc0f25aae23b3514440
  bbox:
  - -111.4937654
  - 40.6381833
  - -111.4936198
  - 40.6383192
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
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
# House at 101 Prospect Street (84000156)

## Evidence
1-story frame bungalow c.1925, clipped-gable low-pitch roof, almost square plan, narrow lap siding, major facade on north broad side, enclosed vestibule with clipped gable centered, 3-panel multi-pane facade windows (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 explicitly rejected by size (29.0 m2, a shed/garage). Candidate 1 (c6daf4c8, 111.4 m2, 19.6 m NW) accepted by size convergence for the almost-square bungalow; identity held.
Chosen footprint: GERS c6daf4c8-69bf-45f3-9f8e-bdbf1c80e98f (Overture 2026-12-16.0, version
1), area 111.4 m2, candidate score 20.4, distance 19.6 m.
Anchor is the footprint ring vertex-mean (-111.49367940, 40.63826559),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.6 m, total
6.0 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
facade windows rebuilt as 3-panel multi-pane groups, clipped-gable ridge lowered, vestibule enlarged, side rhythm regularised. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for House at 101 Prospect Street (84000156). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity. Identity is flagged held in tranche/README and cache does not prove identity, so verdict is HELD regardless of form scores.
Scores: 3/2.5/3/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Identity unresolved (candidate 1 by size, 19.6 m); facade windows are large squares, not 3-panel multi-pane, and clipped-gable roof dominates the almost-square bungalow.
footprintProblem: unsure-match
Regression check: Enclosed vestibule with clipped gable present; side windows narrow/irregular; no floating geometry.
Justification: Bungalow massing and vestibule are recognisable, but openings/roof proportion diverge and identity is unproven.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.92, 0.9, 0.84), roof (0.3, 0.27, 0.25), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3/3.5/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity unresolved (candidate by size); clipped-gable roof still dominates the almost-square bungalow.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: facade windows rebuilt as 3-panel multi-pane groups, ridge lowered, vestibule enlarged, side rhythm regular; no regression.
Justification: Bungalow massing, centred vestibule and multi-pane facade match photo/Section 7, but identity-held stays HELD.
