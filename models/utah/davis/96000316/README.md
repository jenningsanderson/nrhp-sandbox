---
nrhp_ref: 96000316
name: Whitaker, Thomas and Elizabeth Mills, House
state: utah
county: davis
city: Centerville
address: 168 N. Main St.
gers_id: 2436b8d3-28f8-444f-95d3-717dddddec10
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.87936073
lat: 40.91883347
eave_height_m: 4.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000316.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000316.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000316
anchor:
  lon: -111.87936073
  lat: 40.91883347
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f98ed08547f85bc035c0bb4b987544404863fe1b45f85bc0b870c56a98754440adcc4a4945f85bc08a2f2471a0754440e1bc93aa48f85bc04f458545a075444093c3279d48f85bc0af6d9bf39d75444011e50b5a48f85bc0036cf6f69d754440d5287f5248f85bc05cd19cab9c7544406a02fb9e47f85bc0c20cd7b49c754440f98ed08547f85bc035c0bb4b98754440
  bbox:
  - -111.8794352
  - 40.9187102
  - -111.8792181
  - 40.9189588
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: c2d01a7f-88fe-4aa6-8736-302603004e77
  rejudge_agent: 0f6a18e3-e996-44d0-8281-e4fbaff63c55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000316 — Whitaker, Thomas and Elizabeth Mills, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1862-66 west-facing 1.5-story stone house, symmetrical facade, side gables, moderate roof, wood lintels, plain entablature, sandstone quoins SW/NW, fanlight over front door (Colonial Revival remodel), dormers; c.1880 east ell, c.1910 brick north addition, 1950s frame NE, 1960s concrete-block SE additions. Photo p.1 viewed (west stone facade, dormers, arched entry).

## Match decision

Score 35.3, 4.7 m, 391 m2, margin 14.1; accepted. Footprint merges all addition phases; model original stone block + north/east additions subset. Chosen GERS 2436b8d3-28f8-444f-95d3-717dddddec10, score 35.3, dist 4.7 m,
area 390.5 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.87936073, 40.91883347), never the NRHP
point [-111.879436151, 40.918807798000046]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 4.4 m, total 7.0 m. Eave 4.4/total 7.0 m from Section 7 stories + photo proportions; Overture height 6.3558030128479.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Rebuilt merged 391 m2 trace as phased volumes with breaks: original 1.5-story stone west block (larger dormers, arched fanlight entry, sandstone quoins), lower east ell, north brick addition in contrasting trim material, subordinate later NE/SE additions; cut dense side windows. Later-addition exact extents remain inferred within merged trace.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 96000316 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Score 35.3 accepted; footprint merged.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: 391 m2 merged additions modelled as one long low bar; west facade/dormers/fanlight lost
footprintProblem: merged
Fix instructions: Rebuild as original stone block + distinct east ell/north brick/later additions with breaks, larger dormers, arched fanlight entry, quoins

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

Re-judge scores: 2/3/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Phased additions render as disjoint detached blocks with gaps; north brick addition is cream trim, not brick
footprintProblem: merged
Regression check: Regression: stage-5 phase separation broke the building into separated volumes (az0/90/180); dormers/fanlight improved.
Justification: West stone facade/dormers/arch entry present at az270, but disjoint merged-trace massing is below bar. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
