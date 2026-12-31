---
nrhp_ref: 97001320
name: Smith--Larsen House
state: utah
county: davis
city: Centerville
address: 280 E. Center St.
gers_id: e2dcf369-f113-42ba-9987-1bf94bd0f15d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.87486546
lat: 40.91648226
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001320.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001320.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001320
anchor:
  lon: -111.87486546
  lat: 40.91648226
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000084882f6efef75bc03cd5c67d5075444096c50e74fef75bc096687f564f7544402a543717fff75bc0d1240c5e4f754440e38dcc23fff75bc0cde3d5de4c75444097e5eb32fcf75bc0f73471bc4c754440c04d9022fcf75bc0139ed0eb4f7544409c2c5a25fdf75bc036188ff74f754440deedd522fdf75bc0c55cad6e5075444084882f6efef75bc03cd5c67d50754440
  bbox:
  - -111.8749475
  - 40.9164043
  - -111.8747641
  - 40.9165189
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: c2d01a7f-88fe-4aa6-8736-302603004e77
  rejudge_agent: 0f6a18e3-e996-44d0-8281-e4fbaff63c55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001320 — Smith--Larsen House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1886 brick 1.5-story remade Bungalow c.1911: gable roof ridge parallel Center St, central front dormer Palladian diamond-light window, end-wall chimneys, roof edge bends to shed over full-width front porch three square columns, shingled upper gable ends, segmental-arch ground windows, door just off center flanked windows, rear hip one-story brick portion, west shed addition drop siding. Photo p.1 viewed (north porch + dormer).

## Match decision

Nearest 7.0 m, score 33.0, 165 m2, margin 10.1; identity_held assumptive (just below 34, corner-lot convergence). Chosen GERS e2dcf369-f113-42ba-9987-1bf94bd0f15d, score 33.0, dist 7.0 m,
area 165.2 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.87486546, 40.91648226), never the NRHP
point [-111.87501051299995, 40.91640922500005]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 4.2 m, total 7.0 m. Eave 4.2/total 7.0 m from Section 7 stories + photo proportions; Overture height 5.950460910797119.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Enlarged central front dormer with Palladian diamond-light window, main roof bending to shed over full-width porch on three square columns, shingled upper gable ends (roof material), segmental-arch ground windows, rear hip portion + west shed addition distinct. Painted-wall colour not documented in cached text (B&W photos) - brick kept, not invented. Identity remains HELD.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 97001320 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Identity-held assumptive just below threshold; stays HELD.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Central Palladian diamond-light dormer tiny/absent; porch roof bend and shingled gable ends absent, painted walls modelled red brick
footprintProblem: unsure-match
Fix instructions: Prove identity; enlarge dormer with Palladian window, roof-to-porch shed bend, three square columns, check wall paint/material vs photo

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

Re-judge scores: 3/3/3/2/3 = 2.80
Verdict: HELD
Largest discrepancy: Walls modelled red brick vs light/white walls in photo; porch roof bend/three square columns weak
footprintProblem: unsure-match
Regression check: Palladian dormer enlarged (az180) and windows sparse; palette discrepancy from stage 3 uncorrected.
Justification: Dormer/gable form present, but material colour contradicts photo and identity is unproven. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
