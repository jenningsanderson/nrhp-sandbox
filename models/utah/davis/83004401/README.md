---
nrhp_ref: 83004401
name: Tingey, Thomas, House
state: utah
county: davis
city: Centerville
address: 20 N. 300 East
gers_id: 0d44cf59-0ca8-4d84-a3f0-7a60068bb3eb
overture_version: 1
status: finished
held_reason: null
identity_held: false
lon: -111.87374131
lat: 40.91737586
eave_height_m: 6.0
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004401.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004401.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004401
anchor:
  lon: -111.87374131
  lat: 40.91737586
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000059367348eaf75bc0b16197f26b75444005381845eaf75bc02d49f9a46e7544406967e267edf75bc0fdc45cad6e75444087c5a86bedf75bc0d5230d6e6b754440b73b10feeaf75bc02e2757676b754440237c39fdeaf75bc0dbe044f46b75444059367348eaf75bc0b16197f26b754440
  bbox:
  - -111.873866
  - 40.9173402
  - -111.8736737
  - 40.9174401
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 83004401 — Tingey, Thomas, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Early-1870s two-story gable-roofed fieldstone house, symmetrical facade, center doorway, granite quoins, gable-end brick chimneys, c.1910 one-story rear brick addition flush with side walls, full-width front porch c.1910 on imitation-stone block foundation, louvered shutters. Photo p.1 viewed (south facade, 3 bays x 2 floors).

## Match decision

Point-in-footprint score 90, 0.0 m, 170 m2; accepted. Chosen GERS 0d44cf59-0ca8-4d84-a3f0-7a60068bb3eb, score 90.0, dist 0.0 m,
area 169.6 m2, sources ['OpenStreetMap'], name None.
Anchor = footprint ring vertex-mean (-111.87374131, 40.91737586), never the NRHP
point [-111.87383615699997, 40.91740904200003]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 6.0 m, total 8.2 m. Eave 6.0/total 8.2 m from Section 7 stories + photo proportions; Overture height None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# Independent judge — 83004401 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Point-in-footprint, accepted.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Rear brick addition merged into deep stone block; shutters/quoins absent
footprintProblem: none
Fix instructions: Distinguish rear brick addition material, add granite quoins/shutters; keep facade rhythm

Regression/detail check: candidate.gltf is byte-identical to rounds/stage-3.gltf;
stages 1-3 only, no prior judge round to regress from. Detail pass vs Section
7/photo silhouette (porches, dormers, chimneys, gables, signature features)
is reflected in features score above; no complexity-without-evidence beyond
dense regular side windows noted where applicable. Pass bar mean>=3.5, no
category <3, footprint>=3; identity-held models stay HELD unless proven.
