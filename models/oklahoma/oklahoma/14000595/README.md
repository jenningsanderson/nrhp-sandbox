---
nrhp_ref: '14000595'
name: Oklahoma City Ford Motor Company Assembly Plant
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 900 W. Main St.
gers_id: 5d000316-df3b-4018-9ec5-8e29d29c4673
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.52804522
lat: 35.46753595
eave_height_m: 15.5
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000595.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000595.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000595
sculpt: sculpt.py
anchor:
  lon: -97.52804522
  lat: 35.46753595
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e6907989d66158c08e120544d2bb414092521a7bc06158c0f44d3f4dd2bb41405cb2857bc06158c06be33e28debb41404599b278d66158c0aca4ba25debb4140e6907989d66158c08e120544d2bb4140
  bbox:
  - -97.5287193
  - 35.4673543
  - -97.5273731
  - 35.4677172
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000595 — Oklahoma City Ford Motor Company Assembly Plant

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1916/1924 Ford assembly plant, concrete frame brick cladding flat roof, east end four stories, west end two stories, one-story train shed south, large multi-light industrial windows, turquoise/purple terra-cotta tile, limestone beltcourses, storefronts NE corner. Photos PDF not digitized; text only.

Cache: `cache-ok7-5/14000595-Text.pdf` + `14000595-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 5d000316-df3b-4018-9ec5-8e29d29c4673 v3, score 90.0, dist 0.0m, area 4879m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 85.0 over next candidate. awaiting judge; train shed not separately modelled
Anchor = footprint ring vertex-mean (-97.52804522, 35.46753595), never the NRHP point
(-97.52809899999994, 35.467449000000045). Model frame u at 0.1°, model 122.1×40.1 m
centred (-0.1, 0.0) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 15.5 m / total 16.2 m from nomination
stories/dimensions and photo proportion. Wall [0.62, 0.42, 0.34, 1], roof
[0.38, 0.37, 0.36, 1], accent [0.3, 0.55, 0.55, 1], texture brick.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): elevated platform slab on posts along front; storefront/display glazing either side of entry with sign/frieze band. Addresses judge's largest discrepancy ("train shed not separately modelled") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 14000595 Oklahoma City Ford Motor Company Assembly Plant
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination text/photo-only evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3.5/3/4 = 3.20
Verdict: HELD
Largest discrepancy: train shed not separately modelled
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1916/1924 Ford assembly plant, concrete frame brick cladding flat roof, east end four stories, west end two stories, one-story train shed south, large multi-light industrial windows, turquoise/purple terra-cotta tile, limestone beltcourses, storefronts NE corner. Photos PDF not digitized; text only. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 5d000316-df3b-4018-9ec5-8e29d29c4673 v3, score 90.0, dist 0.0m, area 4879m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 85.0 over next candidate. awaiting judge; train shed not separately modelled Anchor = footprint ring vert Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (1 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3/4 = 3.40
Verdict: HELD
Largest discrepancy: train shed not separately modelled
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1916/1924 Ford assembly plant, concrete frame brick cladding flat roof, east end four stories, west end two stories, one-story train shed south, large multi-light industrial windows, turquoise/purple terra-cotta tile, limestone beltcourses, storefronts NE corner. Photos PDF not digitized; text only. Cache: Stage-5 fix components: platform, storefront (evidence-supported: platform, storefront; unsupported/generic: none); triangles 2860->3184, bbox [122.3, 15.5, 46.5]->[122.3, 15.5, 48.9] m. Credit given only for: massing, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
