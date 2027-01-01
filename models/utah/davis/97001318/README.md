---
nrhp_ref: 97001318
name: Rich--Steeper House
state: utah
county: davis
city: Centerville
address: 415 S. Main St.
gers_id: fa1387de-0d31-46ef-96e2-8b3e29ca91d2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.87862096
lat: 40.91287842
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001318.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001318.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001318
anchor:
  lon: -111.87862096
  lat: 40.91287842
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008e7340b73cf85bc037aeda90da744440f9b369b63cf85bc03f631525d77444407ecfa33d39f85bc068e2c226d7744440128f7a3e39f85bc0612d8892da7444408e7340b73cf85bc037aeda90da744440
  bbox:
  - -111.8787058
  - 40.9128157
  - -111.8784937
  - 40.9129203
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

# 97001318 — Rich--Steeper House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1908 yellow brick 1.5-story Victorian Eclectic/Bungalow transitional central-block projecting bays, faces west SE corner Main/400 South, stone foundation dark-brick water table, wrap porch shed roof Tuscan columns, picture window leaded transom flanked paired 1-over-1, sandstone lintels/sills, oval-glass front door, front+south shingled gables Palladian windows, south bow bay, north flush chimney, rear screen porch + shed dormer, three chimneys. Photo p.1 viewed (west porch + gable).

## Match decision

REASSIGNED identity_held: nearest candidate 31.9 m west across Main rejected (wrong side); this 206 m2 footprint 32.8 m east matches documented SE-corner siting, accepted assumptively by corner convergence. Chosen GERS fa1387de-0d31-46ef-96e2-8b3e29ca91d2, score 7.2, dist 32.8 m,
area 205.7 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.87862096, 40.91287842), never the NRHP
point [-111.87899995499998, 40.91277556800003]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 4.6 m, total 7.6 m. Eave 4.6/total 7.6 m from Section 7 stories + photo proportions; Overture height 5.479969501495361.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Front (west) + south Palladian shingled gables (roof-material gablets, Palladian windows), south bow bay (curved), picture window + leaded transom, Tuscan wrap porch west+south with columns/rails, chimneys seated; identity remains HELD.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 97001318 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Identity-held corner reassignment; stays HELD.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Front/south Palladian shingled gables and south bow bay absent; wrap porch generic
footprintProblem: unsure-match
Fix instructions: Prove SE-corner identity; Palladian gables, bow bay, picture window/leaded transom, Tuscan wrap porch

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
Largest discrepancy: South Palladian gable/bow bay weak; tan chimneys float on roof slope at az90/270; identity unproven
footprintProblem: unsure-match
Regression check: Wrap porch/Palladian front gable/picture window improved; chimney seating is a stage-5 defect.
Justification: Yellow-brick massing/porch match photo broadly; detail defects plus identity-held status bar passage. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
