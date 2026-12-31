---
nrhp_ref: 97001317
name: Porter, Nathan and Rebecca Cherry and Eliza Ford, Farmstead
state: utah
county: davis
city: Centerville
address: 370 West 400 South
gers_id: d2ec2225-040b-4a15-9a7a-8f1b962dff35
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.885018
lat: 40.91337748
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001317.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001317.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001317
anchor:
  lon: -111.885018
  lat: 40.91337748
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000893d59d6a2f85bc0435fd5b4e67444405fbeabd4a2f85bc05861e932eb7444400514eae9a3f85bc0ed20c033eb7444400514eae9a3f85bc00449e9e3eb744440a63627e5a4f85bc09908c0e4eb7444403bf6fde5a4f85bc0e84f1bd5e9744440f903d48aa5f85bc07c0ff2d5e97444408ec3aa8ba5f85bc06cde82b6e6744440893d59d6a2f85bc0435fd5b4e6744440
  bbox:
  - -111.8851041
  - 40.9132906
  - -111.8849384
  - 40.9134489
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: c2d01a7f-88fe-4aa6-8736-302603004e77
  rejudge_agent: 0f6a18e3-e996-44d0-8281-e4fbaff63c55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001317 — Porter, Nathan and Rebecca Cherry and Eliza Ford, Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Porter Farmstead Victorian residence c.1890 (modelled building): central-block projecting bays red brick faces south, stone foundation, segmental-arch 1-over-1 windows, dentiled cornice, brackets sunburst, carved bargeboards, shingled gables, front gable dogtooth band + round window bulls-eye molding, south porch raised slab three box columns; Classical c.1860 house, granary, barn are separate GERS footprints not modelled. Photo p.1 viewed (south Victorian facade).

## Match decision

REASSIGNED identity_held: nearest candidate 25.5 m/99 m2 is the Classical house; this 207 m2 footprint 34.9 m east is the larger Victorian main residence by size/form/south facade. Farmstead complex flagged; other resources separate. Chosen GERS d2ec2225-040b-4a15-9a7a-8f1b962dff35, score 5.1, dist 34.9 m,
area 207.2 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.885018, 40.91337748), never the NRHP
point [-111.88541879399997, 40.91326696200008]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 4.4 m, total 7.2 m. Eave 4.4/total 7.2 m from Section 7 stories + photo proportions; Overture height 6.6813201904296875.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Central-block projecting bays on south facade, shingled front gable (roof material) with dogtooth band + round bulls-eye window, dentiled cornice/brackets, porch on three box columns with rail, segmental-arch windows sparse (cut over-dense arches). Identity (Victorian vs Classical house) remains HELD.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 97001317 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Identity-held farmstead reassignment; stays HELD.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Central-block projecting bays, shingled front gable/round window, box-column porch weak; arched windows over-dense
footprintProblem: unsure-match
Fix instructions: Prove Victorian residence identity vs Classical house; projecting bays, dogtooth/round window, dentiled cornice, three box columns

Regression/detail check: candidate.gltf is byte-identical to rounds/stage-3.gltf;
stages 1-3 only, no prior judge round to regress from. Detail pass vs Section
7/photo silhouette (porches, dormers, chimneys, gables, signature features)
is reflected in features score above; no complexity-without-evidence beyond
dense regular side windows noted where applicable. Pass bar mean>=3.5, no
category <3, footprint>=3; identity-held models stay HELD unless proven.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Evidence: cache-ut15
nomination Text/Photos p.1 thumb (97001324 text-only, photo not digitized;
85001141 photo interior, exterior from Section 7), README evidence/fix claim,
rounds/stage-5.gltf rendered az0 (contact sheet) + az90/az180/az270 elevations,
palette from glTF materials (wall/roof/trim/accent only — second-phase
materials collapse to cream trim, capping materials where phases differ);
candidate.gltf hash-identical to rounds/stage-5.gltf. Window shards in the
painter renderer not counted; invented/blank elevations counted.

Re-judge scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Shingled front gable dogtooth/round bulls-eye window and projecting bays not legible; identity (Victorian vs Classical) unproven
footprintProblem: unsure-match
Regression check: Over-dense arches cut, porch/bays added; rear volume cream and facade signature still weak.
Justification: Red-brick Victorian massing/porch plausible; signature gable detail and identity keep it held. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
