---
nrhp_ref: '79003642'
name: Bourne Dairy
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 5801 Eastern St.
gers_id: 1252a578-20f5-45f3-ba3c-1bf32ebd7fa8
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: score 33.3 nearest 6.7m assumptive. Awaiting
  judge.'
lon: -97.4771431
lat: 35.52996838
eave_height_m: 5.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003642.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003642.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003642
sculpt: sculpt.py
anchor:
  lon: -97.4771431
  lat: 35.52996838
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000a39c1eca865e58c0b9162d40dbc341403073709f8b5e58c0848da152dbc34140e2a716b68b5e58c0b2bad573d2c34140832f4ca68a5e58c09a780778d2c34140a39c1eca865e58c07c314a86d2c34140a39c1eca865e58c0b9162d40dbc34140
  bbox:
  - -97.4772773
  - 35.52986
  - -97.4769769
  - 35.5301307
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: score 33.3 nearest 6.7m assumptive.
    Awaiting judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003642 — Bourne Dairy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Bourne Dairy: T-shaped dairy building (cross at south, long N-S), gable roofs same pitch, broad eaves, asphalt over wood shingles, single gabled dormer south slope, five entrances incl arched south oak door, uncoursed red rubble sandstone walls, steel projected windows south office; silo north (sandstone/concrete-block/white cedar, top missing).

Cache: `cache-ok7-5/79003642-Text.pdf` + `79003642-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 1252a578-20f5-45f3-ba3c-1bf32ebd7fa8 v2, score 33.3, dist 6.7m, area 800m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 6.7m'], margin 10.4 over next candidate. identity_held: score 33.3 nearest 6.7m assumptive. Awaiting judge.
Anchor = footprint ring vertex-mean (-97.47714310, 35.52996838), never the NRHP point
(-97.47734866499997, 35.529967931000044). Model frame u at 89.1°, model 30.1×27.2 m
centred (2.9, -1.6) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 5.2 m / total 8.4 m from nomination
stories/dimensions and photo proportion. Wall [0.62, 0.4, 0.32, 1], roof
[0.4, 0.36, 0.32, 1], accent [0.8, 0.76, 0.68, 1], texture stone.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): documented arched openings aligned on the front face; dormer/gable window on front. Addresses judge's largest discrepancy ("identity/footprint held: score 33.3 nearest 6.7m assumptive.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 79003642 Bourne Dairy
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: score 33.3 nearest 6.7m assumptive.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Bourne Dairy: T-shaped dairy building (cross at south, long N-S), gable roofs same pitch, broad eaves, asphalt over wood shingles, single gabled dormer south slope, five entrances incl arched south oak door, uncoursed red rubble sandstone walls, steel projected windows south office; silo north (sandstone/concrete-block/white cedar, top missing). Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 1252a578-20f5-45f3-ba3c-1bf32ebd7fa8 v2, score 33.3, dist 6.7m, area 800m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 6.7m'], margin 10.4 over next candidate. identity_held: score 33.3 nearest 6.7m assumptive. Awaiting judge. Anchor = footprint ring vertex-mean Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: score 33.3 nearest 6.7m assumptive.
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Bourne Dairy: T-shaped dairy building (cross at south, long N-S), gable roofs same pitch, broad eaves, asphalt over wood shingles, single gabled dormer south slope, five entrances incl arched south oak door, uncoursed red rubble sandstone walls, steel projected windows south office; silo north Stage-5 fix components: arches, dormer (evidence-supported: arches, dormer; unsupported/generic: none); triangles 554->644, bbox [29.0, 9.2, 31.5]->[29.0, 9.2, 31.5] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
