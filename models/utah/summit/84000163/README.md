---
nrhp_ref: 84000163
name: Birch, Annie, House
state: utah
county: summit
city: Hoytsville
address: Off I-80
gers_id: d96f6e8d-829e-4bf6-b892-402124a56e77
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.3998175
lat: 40.88669043
eave_height_m: 3.7
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000163.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000163.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000163
anchor:
  lon: -111.3998175
  lat: 40.88669043
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ee44a40197d95bc0ea0ebd207d714440e329f57695d95bc090c3bbb77d7144405a5a571696d95bc0b8ee4163817144404876001f97d95bc0f42098fe807144406b6688be96d95bc0fb4564b37e714440a1a75c3c97d95bc0195f0f817e714440ee44a40197d95bc0ea0ebd207d714440
  bbox:
  - -111.3998557
  - 40.8866311
  - -111.3997476
  - 40.8867611
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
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
# Birch, Annie, House (84000163)

## Evidence
Long 1-story brick pair house c.1875, mirrored 3-room facade (single windows outside, door + 2 windows center), lean-to rear extension, cornice returns, limestone quoins/pedimented heads/keystones/water table, rubble stone foundation (Section 7 + photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 (d96f6e8d, 83.1 m2, 10.3 m) accepted: nearest and isolated (next candidate 67.8 m away), long narrow bbox fits the long 1-story house; score 29.7 (<34), identity held.
Chosen footprint: GERS d96f6e8d-829e-4bf6-b892-402124a56e77 (Overture 2026-12-16.0, version
1), area 83.1 m2, candidate score 29.7, distance 10.3 m.
Anchor is the footprint ring vertex-mean (-111.39981750, 40.88669043),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.7 m, total
6.2 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain brick texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
mirrored pair-house facade restored (singles outside, door + windows centre), horizontal bands replaced by water table, segmented limestone quoins and pedimented heads/keystones. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Birch, Annie, House (84000163). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity. Identity is flagged held in tranche/README and cache does not prove identity, so verdict is HELD regardless of form scores.
Scores: 3/2.5/2.5/3/2.5 = 2.70
Verdict: HELD
Largest discrepancy: Identity unresolved (score 29.7); mirrored pair-house facade (door + windows centre, singles outside) does not read and limestone quoins render as horizontal bands.
footprintProblem: unsure-match
Regression check: Long 1-story brick mass and lean-to present; openings irregular/missing on facade azimuth; chimneys present; no floating parts.
Justification: Long narrow brick form fits footprint, but facade order and stone trim are wrong and identity is unproven.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.55, 0.29, 0.21), roof (0.42, 0.32, 0.24), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Identity unresolved; brick palette is redder/darker than the pale brick in photo and chimney fins look odd.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: mirrored pair-house facade restored, horizontal bands replaced by water table, segmented quoins and pedimented heads added; no regression.
Justification: Long 1-story pair house, mirrored openings, lean-to rear and limestone trim match Section 7/photo, but identity-held stays HELD.
