---
nrhp_ref: 82004163
name: Hoyt, Samuel P., House
state: utah
county: summit
city: Hoytsville
address: Off I-80
gers_id: 330b804b-6a4d-4f9e-8c3d-201af10456de
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.38535349
lat: 40.87153334
eave_height_m: 7.4
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004163.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004163.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004163
anchor:
  lon: -111.38535349
  lat: 40.87153334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008a66af88abd85bc09af27c618d6f4440508248d0a9d85bc0d5ae09698d6f444068c416cca9d85bc0dc15551a8c6f44405d7ef156a7d85bc0ac91b8228c6f44402dfa545fa7d85bc05d589297906f444038407ad4a9d85bc08cdc2e8f906f444002a0e5d4a9d85bc051de228b8f6f44408a66af88abd85bc08162bf828f6f44408a66af88abd85bc09af27c618d6f4440
  bbox:
  - -111.3854696
  - 40.8714631
  - -111.3852136
  - 40.8716001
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
# Hoyt, Samuel P., House (82004163)

## Evidence
2.5-story sandstone Georgian, uncoursed ashlar, cut-stone quoins/surrounds, 5-bay symmetrical east facade, pedimented double-door entry, belt course, keystoned arches, attic Gothic windows in gable ends, massive stone end chimneys, 2-story rear T extension (Section 7 + photos).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 (330b804b, 253.5 m2, 9.9 m) accepted by nearest/size convergence for the large stone house + rear T extension; candidate 1 SE is likely the frame barn. Score 30.1 (<34), so identity held.
Chosen footprint: GERS 330b804b-6a4d-4f9e-8c3d-201af10456de (Overture 2026-12-16.0, version
5), area 253.5 m2, candidate score 30.1, distance 9.9 m.
Anchor is the footprint ring vertex-mean (-111.38535349, 40.87153334),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is held: the assignment is provisional/assumptive for the reasons above.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 7.4 m, total
10.8 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain ashlar texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
massive stone end chimneys rebuilt at gable ends; 5-bay facade windows enlarged, pedimented entry portico, quoins and attic Gothic windows added; roof pitch/colour corrected. Identity remains held.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for Hoyt, Samuel P., House (82004163). Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity. Identity is flagged held in tranche/README and cache does not prove identity, so verdict is HELD regardless of form scores.
Scores: 3.5/3/2.5/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Identity unresolved (score 30.1); massive stone end chimneys render as thin stacks and 5-bay symmetrical facade/pedimented entry/belt course are illegible.
footprintProblem: unsure-match
Regression check: Rear T extension present; window heights irregular; roof too dark/steep vs photo; no floating geometry.
Justification: Sandstone Georgian massing is recognisable, but signature stone chimneys and facade order are missing and identity is unproven.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.79, 0.73, 0.61), roof (0.44, 0.4, 0.37), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity unresolved; 5-bay symmetrical facade is still hard to count through painter overlap at az0.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: massive stone end chimneys rebuilt, facade windows enlarged, pedimented entry, quoins and attic Gothic windows added; no regression.
Justification: Sandstone Georgian massing, belt course, pedimented entry and end chimneys match photo/Section 7, but identity-held stays HELD.
