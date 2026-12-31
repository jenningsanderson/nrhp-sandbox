---
nrhp_ref: 98000639
name: Harris, Thomas and Caroline, House
state: utah
county: davis
city: Centerville
address: 275 South 200 East
gers_id: 4af150eb-088a-4f94-a83b-4ccfd5033cbf
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.87603806
lat: 40.91504288
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000639.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000639.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000639
anchor:
  lon: -111.87603806
  lat: 40.91504288
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c7365fdb11f85bc020cabcfa1d75444028a490bf0ff85bc0cdcb61f71d7544400a46cabb0ff85bc0dcdcf35723754440a9d898d711f85bc02fdb4e5b23754440c7365fdb11f85bc020cabcfa1d754440
  bbox:
  - -111.8760899
  - 40.914977
  - -111.8759603
  - 40.9151415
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

# 98000639 — Harris, Thomas and Caroline, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1906 1.5-story Victorian brick, hip roof simple cornice, random-rubble stone foundation, symmetrical east front small porch slender Doric columns, paired segmental-arch windows each side of pine front door stained-glass upper lights rosette mullions, square plan corners canted 45 degrees with diagonal windows, 1920s two-story north addition hip roof + smaller south/rear additions, later dormers two front one each side. Photo p.1 viewed (east facade, dormers, porch hood).

## Match decision

Nearest 14.7 m, score 25.3, 196 m2; identity_held assumptive: Deuel candidate south (3d552f77) is the neighbouring 271 S house, this north footprint matches 275 S address order; duplicate-GERS avoided. Chosen GERS 4af150eb-088a-4f94-a83b-4ccfd5033cbf, score 25.3, dist 14.7 m,
area 196.4 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.87603806, 40.91504288), never the NRHP
point [-111.87588085099998, 40.91487120800008]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 4.4 m, total 7.2 m. Eave 4.4/total 7.2 m from Section 7 stories + photo proportions; Overture height 5.819786071777344.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

45-degree canted corners as octagonal prism plan with diagonal windows, paired segmental-arch windows flanking door, slender Doric porch, dormers (2 front, 1 each side), north addition phase break narrower/lower. Painted-brick colour not documented in cached text - brick kept. Identity vs Deuel neighbour remains HELD.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 98000639 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Identity-held assumptive address-order; stays HELD.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: 45-degree canted corners/diagonal windows absent; paired segmental windows and Doric porch weak, long north addition dominates
footprintProblem: unsure-match
Fix instructions: Prove identity vs Deuel neighbour; canted corners, paired windows, slender Doric porch, dormers, phase break; check painted-brick color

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
Largest discrepancy: Walls red brick vs white/light facade in photo; cream two-story north addition dominates and reads detached
footprintProblem: unsure-match
Regression check: Canted corners/dormers/Doric porch improved; palette discrepancy uncorrected, addition overscale.
Justification: Hip-roof form/dormers/porch present; material colour, addition and identity vs Deuel neighbour bar passage. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
