---
nrhp_ref: 84002243
name: Campbell, William, House
state: utah
county: summit
city: Park City
address: 164 Norfolk St.
gers_id: 74e39592-af59-4970-bd60-4f9a09cc088e
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.49575997
lat: 40.64032218
eave_height_m: 4.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002243.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002243.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002243
anchor:
  lon: -111.49575997
  lat: 40.64032218
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000d56a5908bcdf5bc0ac826275f55144407cc6cf90bbdf5bc0ad2c76a0f3514440b988940bbadf5bc0d0baa184f4514440a174d833badf5bc089ac7f21f551444095c9bac9b9df5bc023cd6960f55144400654eef4b9df5bc0ff380609f65144407ecfa33db9df5bc0ffc23c75f65144408f68a78bb9df5bc0c9a942a8f751444095b2b1b7b9df5bc0c376418ef75144409b13c5f5b9df5bc0f23c5d82f85144408e00135dbcdf5bc05eb1d018f751444076340ef5bbdf5bc03b3d4a80f5514440d56a5908bcdf5bc0ac826275f5514440
  bbox:
  - -111.4958718
  - 40.6402474
  - -111.4956812
  - 40.6403964
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Campbell, William, House (84002243)

## Evidence
1-story pyramid house c.1900, pyramid roof, square form, symmetrical north facade with door between large horizontal windows, low hip-roof porch spanning facade on bracketed piers, dormer in north roof slope, west shed extension with separate entrance (Section 7 + photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted nearest (74e39592, score 34.6, 5.4 m) but identity held: candidates 0-2 are a near-identical row (scores 34.6/33.7/33.3, areas 153-177 m2).
Chosen footprint: GERS 74e39592-af59-4970-bd60-4f9a09cc088e (Overture 2026-12-16.0, version
3), area 152.6 m2, candidate score 34.6, distance 5.4 m.
Anchor is the footprint ring vertex-mean (-111.49575997, 40.64032218),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 4.2 m, total
8.4 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain clapboard texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
north dormer rebuilt large/seated, porch roof lowered so horizontal facade windows read, bracketed piers and west shed entrance added. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Campbell, William, House (84002243). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity. Identity is flagged held in tranche/README and cache does not prove identity, so verdict is HELD regardless of form scores.
Scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity unresolved (near-identical row, margins <1.3); north dormer is tiny versus the large dormer in photo and horizontal facade windows are partly hidden by porch roof.
footprintProblem: unsure-match
Regression check: Pyramid roof and facade-spanning hip porch on piers present, open; west shed extension present; no floating geometry.
Justification: Pyramid house form matches, but dormer scale and unproven identity hold it.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.92, 0.9, 0.84), roof (0.3, 0.27, 0.25), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity unresolved in near-identical row; horizontal facade windows are partly hidden by porch roof at az140.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: north dormer rebuilt large/seated, porch roof lowered, bracketed piers and west shed entrance added; no regression.
Justification: Pyramid-roof square form, spanning porch and large dormer match photo/Section 7, but identity-held stays HELD.
