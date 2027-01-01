---
nrhp_ref: 97001315
name: Holland--Smith--Brown House
state: utah
county: davis
city: Centerville
address: 19 South 200 East
gers_id: bd1f0ca4-de78-4dba-b26d-e5a67e08bfd2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.87596332
lat: 40.91693733
eave_height_m: 3.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001315.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001315.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001315
anchor:
  lon: -111.87596332
  lat: 40.91693733
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000021263cfc10f85bc0b2da57795d7544407a408f0711f85bc0c6adddd15a754440f3f22a210ef85bc096fb2eb65a754440cf786c150ef85bc0faced4905d754440f9af62a70ef85bc0774cdd955d754440db3a93910ef85bc0456ee1d462754440d474875e10f85bc0e565a8e562754440092c257010f85bc00b7c45b75e754440bced9d2c10f85bc04d3dc1b45e75444004cb113210f85bc0771ecb715d75444021263cfc10f85bc0b2da57795d754440
  bbox:
  - -111.8760394
  - 40.9168308
  - -111.8758596
  - 40.9170806
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: c2d01a7f-88fe-4aa6-8736-302603004e77
  rejudge_agent: 0f6a18e3-e996-44d0-8281-e4fbaff63c55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001315 — Holland--Smith--Brown House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Brick Victorian in phases: c.1872 one-story Classical hall-parlor symmetrical central door, stucco-covered brick, sandstone foundation, full-width hip porch Victorian balusters/columns c.1890; rear larger 1.5-story central-block projecting bays, patterned-shingle gable, carved bargeboard, fanlight, small dormers N/S, segmental-arch window pairs; 1986 south addition subordinate. Photo p.1 viewed (front porch + rear gable).

## Match decision

Point-in-footprint score 90, 0.0 m, 300 m2; accepted (all phases in trace; historic blocks modelled, 1986 wing simplified). Chosen GERS bd1f0ca4-de78-4dba-b26d-e5a67e08bfd2, score 90.0, dist 0.0 m,
area 299.5 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.87596332, 40.91693733), never the NRHP
point [-111.87596757299997, 40.91694245700006]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 3.8 m, total 6.8 m. Eave 3.8/total 6.8 m from Section 7 stories + photo proportions; Overture height 5.5318522453308105.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Separated phases: front one-story hall-parlor in stucco trim material with full-width hip porch (columns/rails), rear 1.5-story central block taller with projecting bays, patterned-shingle gable (roof material) + bargeboard, dormers N/S, segmental-arch pairs, 1986 south addition subordinate; cut dense windows.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 97001315 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Point-in-footprint, all phases in trace.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Phased house reads one long low bar; full hip porch, rear 1.5-story gable/bays/dormers weak, stucco-over-brick absent
footprintProblem: merged
Fix instructions: Separate front hall-parlor+hip porch from rear central-block gable, patterned shingle/bargeboard, dormers, stucco material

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

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Front hall-parlor/hip porch detached-looking from rear block; patterned-shingle gable/bargeboard/dormers illegible
footprintProblem: merged
Regression check: Phase separation and sparse segmental windows improved legibility, but created a gap between front and rear volumes.
Justification: Stucco front + red rear phases present; porch/gable signature features too weak, merged trace. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
