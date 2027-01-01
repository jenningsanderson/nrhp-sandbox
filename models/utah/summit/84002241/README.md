---
nrhp_ref: 84002241
name: Brown, Otis L., House
state: utah
county: summit
city: Park City
address: 713 Woodside Ave.
gers_id: ac29802e-0eda-432b-9006-541a8b4975c5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49907465
lat: 40.64625695
eave_height_m: 4.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002241.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002241.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002241
anchor:
  lon: -111.49907465
  lat: 40.64625695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000df910c94efdf5bc0f4d1f3b8b95244405b0641ecf1df5bc0bfa48c13ba524440c06f8d19f2df5bc0193e7d5fb752444044fb58c1efdf5bc04f6be404b7524440df910c94efdf5bc0f4d1f3b8b9524440
  bbox:
  - -111.4991516
  - 40.6462103
  - -111.4989977
  - 40.6463036
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Brown, Otis L., House (84002241)

## Evidence
1.5-story hall-and-parlor c.1885, gable roof, facade symmetrical with south half recessed, 2-over-2 windows, porch on slender square piers spanning facade, west roof extending down saltbox-fashion, rear gable addition + shed (Section 7; photos not digitized).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient; the Photos PDF for this record is not digitized, so form rests on Section 7 text.

## Match decision
Candidate 0 (ac29802e, 111.3 m2, 11.8 m) accepted nearest/size; score 28.2 (<34), identity held. Nomination Photos PDF not digitized; form from Section 7 text only.
Chosen footprint: GERS ac29802e-0eda-432b-9006-541a8b4975c5 (Overture 2026-12-16.0, version
2), area 111.3 m2, candidate score 28.2, distance 11.8 m.
Anchor is the footprint ring vertex-mean (-111.49907465, 40.64625695),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.6 m, total
8.0 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
slope windows replaced by seated dormers, recessed-half step and saltbox rear roof plane added from Section 7 only (photos not digitized; inference labelled). Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Brown, Otis L., House (84002241). Cache Photos p.1 is the NPS cover (photos not digitized), so judgement rests on Section 7 + README. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity. Identity is flagged held in tranche/README and cache does not prove identity, so verdict is HELD regardless of form scores.
Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Identity unresolved (score 28.2) and nomination photos not digitized (cache p.1 is NPS cover), so form rests on Section 7 only; dormer-like windows sit in roof slope.
footprintProblem: unsure-match
Regression check: Facade porch open on slender piers spanning front; saltbox rear roof present; openings regular; no floating geometry.
Justification: 1.5-story hall-and-parlor, recessed half, porch and rear addition follow text, but identity/photo evidence cannot prove it.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.92, 0.9, 0.84), roof (0.3, 0.27, 0.25), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Photos not digitized (NPS cover), so Section 7 only. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity unresolved and photos not digitized, so form rests on Section 7 only.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: slope windows replaced by seated dormers, recessed-half step, saltbox rear plane and spanning porch added; rhythm regular, no regression.
Justification: Hall-and-parlor with recessed half, porch on piers and rear additions matches Section 7, but identity-held stays HELD.
