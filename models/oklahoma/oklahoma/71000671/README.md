---
nrhp_ref: '71000671'
name: Old North Tower, Central State College
state: oklahoma
county: oklahoma
city: Edmond
address: 400 E. Hurd St., Central State College campus
gers_id: 1269bd53-496c-4d5a-b452-8c79c1860b80
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest named footprint ''Evans Hall'' 20.2m,
  score 19.8, size/form converge; assumptive match. Awaiting judge.'
lon: -97.47383652
lat: 35.65626452
eave_height_m: 12.5
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000671.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000671.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000671
sculpt: sculpt.py
anchor:
  lon: -97.47383652
  lat: 35.65626452
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005314f93f515e58c008066bf706d4414093f7167b545e58c0fcb3d59b07d4414016bc8d72555e58c0aa42a8f7f9d341407dbe1c2c525e58c01bd0775cf9d341405314f93f515e58c008066bf706d44140
  bbox:
  - -97.4739653
  - 35.6560474
  - -97.4737091
  - 35.6564822
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest named footprint ''Evans Hall''
    20.2m, score 19.8, size/form converge; assumptive match. Awaiting judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000671 — Old North Tower, Central State College

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Old North Tower, Central State College (UCO): 1892 three-story square pressed-red-brick core+basement, 1894 tower+wings of native red sandstone, slate roof, 32096sqft gross. Photo viewed: stone wings, central crenellated tower, steep gables, arched entry.

Cache: `cache-ok7-5/71000671-Text.pdf` + `71000671-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 1269bd53-496c-4d5a-b452-8c79c1860b80 v2, score 19.8, dist 20.2m, area 836m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 20.2m'], margin 2.3 over next candidate. identity_held: nearest named footprint 'Evans Hall' 20.2m, score 19.8, size/form converge; assumptive match. Awaiting judge.
Anchor = footprint ring vertex-mean (-97.47383652, 35.65626452), never the NRHP point
(-97.47393530199997, 35.655879363000054). Model frame u at 83.4°, model 46.3×18.2 m
centred (0.0, -0.1) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 12.5 m / total 17.5 m from nomination
stories/dimensions and photo proportion. Wall [0.55, 0.34, 0.28, 1], roof
[0.32, 0.34, 0.38, 1], accent [0.78, 0.7, 0.6, 1], texture stone.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; sill band and central arched opening aligned on front face. Addresses judge's largest discrepancy ("identity/footprint held: nearest named footprint 'Evans Hall' 20.2m, score 19.8, size/form converge; assumptive match.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 71000671 Old North Tower, Central State College
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest named footprint 'Evans Hall' 20.2m, score 19.8, size/form converge; assumptive match.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Old North Tower, Central State College (UCO): 1892 three-story square pressed-red-brick core+basement, 1894 tower+wings of native red sandstone, slate roof, 32096sqft gross. Photo viewed: stone wings, central crenellated tower, steep gables, arched entry. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 1269bd53-496c-4d5a-b452-8c79c1860b80 v2, score 19.8, dist 20.2m, area 836m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 20.2m'], margin 2.3 over next candidate. identity_held: nearest named footprint 'Evans Hall' 20.2m, score 19.8, size/form converge; assumptive Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest named footprint 'Evans Hall' 20.2m, score 19.8, size/form converge; assumptive match.
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Old North Tower, Central State College (UCO): 1892 three-story square pressed-red-brick core+basement, 1894 tower+wings of native red sandstone, slate roof, 32096sqft gross. Photo viewed: stone wings, central crenellated tower, steep gables, arched entry. Cache: `cache-ok7-5/71000671-Text.pdf` + `71000671-Photos.pdf` Stage-5 fix components: tower, arch (evidence-supported: tower, arch; unsupported/generic: none); triangles 3298->3376, bbox [24.3, 17.5, 49.0]->[24.3, 17.5, 49.0] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
