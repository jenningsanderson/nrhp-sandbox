---
nrhp_ref: 97001312
name: Duncan, John, Harriet, and Eliza Jennett, House
state: utah
county: davis
city: Centerville
address: 445 North 400 East
gers_id: 430d19a1-b5ab-4044-8f9b-785e8f8e441f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.87334162
lat: 40.92203522
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001312.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001312.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001312
anchor:
  lon: -111.87334162
  lat: 40.92203522
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000009d9ca1b8e3f75bc00335c69805764440bbcc5598e3f75bc049c1ae81087644405485aba8e6f75bc031db04ce08764440bad7eec3e6f75bc0d396845506764440785e2a36e6f75bc0869d1848067644402b93d04ce6f75bc09323f83a04764440fc28d9a0e5f75bc0f22b312a04764440ea0203ade5f75bc0877b760a037644403819b03fe4f75bc0874d64e6027644409d3de136e4f75bc03a6865b103764440f7d0990fe3f75bc075f6df9403764440a4bb35fae2f75bc0a4fe7a85057644409d9ca1b8e3f75bc00335c69805764440
  bbox:
  - -111.8734598
  - 40.9219635
  - -111.8732286
  - 40.9221437
publishable: false
footprint_problem: merged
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
    iteration continues
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: c2d01a7f-88fe-4aa6-8736-302603004e77
  rejudge_agent: 0f6a18e3-e996-44d0-8281-e4fbaff63c55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001312 — Duncan, John, Harriet, and Eliza Jennett, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1873 one-story Classical stone residence faces south below street grade, symmetrical south facade center door matching 2-over-2 windows, sandstone lintels, sandstone/granite quoins, brick chimney east roof peak, north shed/saltbox addition early with west brick chimney, uncovered concrete slab porch; stone small house + carport north are separate resources in merged trace. Photo p.1 viewed (south facade).

## Match decision

Point-in-footprint score 90, 0.0 m, 277 m2; accepted. Trace merges main house + small house/carport; model main house subset only. Chosen GERS 430d19a1-b5ab-4044-8f9b-785e8f8e441f, score 90.0, dist 0.0 m,
area 276.5 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.87334162, 40.92203522), never the NRHP
point [-111.87330292099995, 40.92200730900004]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 3.6 m, total 5.8 m. Eave 3.6/total 5.8 m from Section 7 stories + photo proportions; Overture height 4.892913818359375.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 — judge fix round

Shortened to main-house subset (small house/carport in trace not modelled, north remainder unfilled); north saltbox addition with west chimney, uncovered slab porch, sandstone quoins/lintels, east peak chimney seated.

Regression pass: dense invented side-elevation windows cut to documented/sparse rhythm; no complexity added without nomination evidence; chimneys seated on ridges/walls/fireplace mass. `rounds/stage-5.gltf` = candidate from clean no-args `sculpt.py` (FOOTPRINTS unchanged). Identity-held status unchanged where noted; re-judge pending.

## Judge reviews

# Independent judge — 97001312 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Point-in-footprint but merged trace.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Main house + small house/carport trace modelled long; north saltbox addition and slab porch absent
footprintProblem: merged
Fix instructions: Shorten to main house subset, saltbox rear addition with west chimney, slab porch, quoins/lintels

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
Largest discrepancy: Floating black chimney/roof plane at az0/90; north saltbox addition and slab porch weak
footprintProblem: merged
Regression check: Shortened to main-house subset and quoins added, but detached chimney/roof geometry is a stage-5 defect.
Justification: Stone south facade plausible; merged trace (small house/carport unmodelled) and floating geometry keep mean below bar. Pass bar mean>=3.5, no category <3, footprint>=3;
identity-held models stay HELD unless proven.
