---
nrhp_ref: '77001096'
name: St. Paul's Cathedral
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 127 7th St., NW
gers_id: 058e1332-92fe-4614-add3-67bfc8d78bf5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.51591768
lat: 35.47532649
eave_height_m: 11.5
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001096.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001096.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001096
sculpt: sculpt.py
anchor:
  lon: -97.51591768
  lat: 35.47532649
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000170000000b010a3f026158c08c2e6f0ed7bc4140c3f58315026158c047c5a464debc4140e67d7786046158c0dcb28d89debc414051d5a997046158c07eb6c480dbbc4140c28defe6046158c06674f684dbbc4140e05ee344056158c08fabec16dcbc41407432271e066158c0bf5d9b32dcbc4140d925aab7066158c00d71ac8bdbbc41408552c59e076158c0ad68739cdbbc4140918ab5ae076158c00259993ad9bc414032b32a1d076158c0085e8830d9bc4140e4fed945076158c0cae2fe23d3bc4140c170ae61066158c0beaa0e14d3bc4140156f0965066158c065ef7b8ad2bc414050172994056158c08236397cd2bc41406859f78f056158c08e26721cd3bc4140eda5df74016158c00b4856d9d2bc4140be0a3a6b016158c034c1cb67d4bc4140edeafaaa016158c01c7ffd6bd4bc4140ca8745b1016158c06a08d858d3bc41403fafd3a3046158c03ab24d85d3bc4140b6f9da8e046158c062ddd330d7bc41400b010a3f026158c08c2e6f0ed7bc4140
  bbox:
  - -97.5160939
  - 35.4751735
  - -97.5157116
  - 35.4755413
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3.5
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

# 77001096 — St. Paul's Cathedral

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1903-04 St Paul's Cathedral, Norman Gothic, ~120ft narthex(south) to chancel(north), nave ~50ft wide, gable nave roof, half-hexagon chancel, squared stained-glass windows, three windows in south gable, massive square tower with finials (never bell), stone. Photo viewed: steep gable, square tower left, arched entry porch.

Cache: `cache-ok7-5/77001096-Text.pdf` + `77001096-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 058e1332-92fe-4614-add3-67bfc8d78bf5 v2, score 108.6, dist 0.0m, area 818m2, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.75 'Saint Paul's Episcopal Cathedral'"], margin 77.0 over next candidate. awaiting judge
Anchor = footprint ring vertex-mean (-97.51591768, 35.47532649), never the NRHP point
(-97.51579670999996, 35.475379185000065). Model frame u at 87.9°, model 40.8×35.2 m
centred (3.4, -1.4) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 11.5 m / total 19.0 m from nomination
stories/dimensions and photo proportion. Wall [0.72, 0.66, 0.58, 1], roof
[0.36, 0.34, 0.36, 1], accent [0.45, 0.52, 0.6, 1], texture stone.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 77001096 St. Paul's Cathedral
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1903-04 St Paul's Cathedral, Norman Gothic, ~120ft narthex(south) to chancel(north), nave ~50ft wide, gable nave roof, half-hexagon chancel, squared stained-glass windows, three windows in south gable, massive square tower with finials (never bell), stone. Photo viewed: steep gable, square tower left, arched entry porch. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 058e1332-92fe-4614-add3-67bfc8d78bf5 v2, score 108.6, dist 0.0m, area 818m2, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.75 'Saint Paul's Episcopal Cathedral'"], margin 77.0 over next candidate. awaiting judge Anchor = footprint ring vertex-mean (- Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1903-04 St Paul's Cathedral, Norman Gothic, ~120ft narthex(south) to chancel(north), nave ~50ft wide, gable nave roof, half-hexagon chancel, squared stained-glass windows, three windows in south gable, massive square tower with finials (never bell), stone. Photo viewed: steep gable, square tower left, arched entry Stage-5 fix components: tower, porch_gable, arches (evidence-supported: tower, porch_gable, arches; unsupported/generic: none); triangles 580->700, bbox [36.8, 19.0, 42.8]->[38.3, 19.0, 42.8] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
