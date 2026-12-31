---
nrhp_ref: 97001319
name: Roberts, B.H., Louisa Smith and Cecilia Dibble, House
state: utah
county: davis
city: Centerville
address: 315 South 300 East
gers_id: 78f5abae-b337-4ecb-8c5a-768d1565b6ef
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.87327628
lat: 40.91419214
eave_height_m: 3.8
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001319.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001319.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001319
anchor:
  lon: -111.87327628
  lat: 40.91419214
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000ffc5ef9e2f75bc0c93cf20703754440f1b4a107e3f75bc044ae8a260675444085e16defe4f75bc050b8681206754440a3282be1e4f75bc06a06a7f4027544400ffc5ef9e2f75bc0c93cf20703754440
  bbox:
  - -111.8733481
  - 40.9141527
  - -111.8732284
  - 40.9142502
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

# 97001319 — Roberts, B.H., Louisa Smith and Cecilia Dibble, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1880-83 one-story stone Classical crosswing, wood shingle roof, stone chimney south face south wing, shed porch west elevation four wood columns raised slab, north hall-parlor block center door 6-over-6 windows symmetrical sandstone quoins, west rear ell c.1883, 1930s flat-roof garage/storage south, 1988-89 stone east addition. Photo p.1 viewed (north facade through trees).

## Match decision

Nearest 8.8 m, score 31.2, 103 m2, margin 2.7 over 28 m2 shed candidate; identity_held assumptive, size/form convergence for main house. Chosen GERS 78f5abae-b337-4ecb-8c5a-768d1565b6ef, score 31.2, dist 8.8 m,
area 103.0 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.87327628, 40.91419214), never the NRHP
point [-111.87319857999995, 40.91408080200006]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 3.8 m, total 6.0 m. Eave 3.8/total 6.0 m from Section 7 stories + photo proportions; Overture height 6.018484115600586.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Phase breaks explicit: north hall-parlor block, south crosswing, west rear ell, stone east addition, flat-roof garage subordinate; stone chimney on south face seated ground-to-ridge, four-column west porch, sandstone quoins; identity remains HELD.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 97001319 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Identity-held assumptive, margin 2.7; stays HELD.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Crosswing/ell/garage/east addition phases blurred; stone chimney south face weak
footprintProblem: unsure-match
Fix instructions: Prove identity; phase breaks, south-face stone chimney, four-column west porch, quoins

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
Largest discrepancy: Phase breaks (crosswing/ell/garage/east addition) still blurred; south-face stone chimney weak/detached at az90
footprintProblem: unsure-match
Regression check: Porch/quoins/phase volumes added, openings sparse; chimney/porch-roof slabs remain crude.
Justification: Stone crosswing plausible; identity unproven and phases illegible. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
