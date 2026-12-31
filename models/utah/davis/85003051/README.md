---
nrhp_ref: 85003051
name: Wilcox, James D., House
state: utah
county: davis
city: Farmington
address: 93 E. One Hundred N
gers_id: f017fa92-56ac-404d-aabb-605aeef3357e
overture_version: 3
status: finished
held_reason: null
identity_held: false
lon: -111.88570204
lat: 40.98233232
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003051.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003051.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003051
anchor:
  lon: -111.88570204
  lat: 40.98233232
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b8d8a326b0f85bc03b7881edbb7d44402495ce2caef85bc070010ddbbb7d4440001b1021aef85bc0e00ca3c5be7d4440945ee51ab0f85bc0aa8317d8be7d4440b8d8a326b0f85bc03b7881edbb7d4440
  bbox:
  - -111.8857514
  - 40.9822954
  - -111.885628
  - 40.9823866
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003051 — Wilcox, James D., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1.5-story hall-parlor stone house, symmetrical facade door centered between two windows, random-course rubble, stone slab lintels, early stone lean-to full rear width, Victorian front porch 1880s-90s, dormers aligned with facade windows. Photo p.1 viewed (facade + east gable end + porch + dormer).

## Match decision

Score 37.0, 3.0 m, 100 m2, margin 16.2; accepted. Chosen GERS f017fa92-56ac-404d-aabb-605aeef3357e, score 37.0, dist 3.0 m,
area 99.8 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.88570204, 40.98233232), never the NRHP
point [-111.88562797099996, 40.982268469000076]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 3.6 m, total 6.2 m. Eave 3.6/total 6.2 m from Section 7 stories + photo proportions; Overture height 6.809275150299072.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# Independent judge — 85003051 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Score 37 accepted.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Victorian porch ornament and stone texture simplified; rear lean-to not distinct
footprintProblem: none
Fix instructions: Add porch brackets/railing, distinguish rear lean-to; no massing change

Regression/detail check: candidate.gltf is byte-identical to rounds/stage-3.gltf;
stages 1-3 only, no prior judge round to regress from. Detail pass vs Section
7/photo silhouette (porches, dormers, chimneys, gables, signature features)
is reflected in features score above; no complexity-without-evidence beyond
dense regular side windows noted where applicable. Pass bar mean>=3.5, no
category <3, footprint>=3; identity-held models stay HELD unless proven.
