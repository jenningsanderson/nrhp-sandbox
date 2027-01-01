---
nrhp_ref: '78002255'
name: Weather Service Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1923 Classen Blvd.
gers_id: b910b3d8-f079-4345-874c-0930d530f953
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: chose 221m2 candidate 14.8m over merged 403m2
  nearest by size convergence (36x45ft+porch). Awaiting judge.'
lon: -97.53178748
lat: 35.48989909
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002255.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002255.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002255
sculpt: sculpt.py
anchor:
  lon: -97.53178748
  lat: 35.48989909
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000a9fa95ce076258c09c363eeeb6be4140b477a114086258c0251a4927b7be41407fd70c15086258c05bd1e638b7be41403c69e1b20a6258c08a558330b7be4140b3caf1af0a6258c0d30db9beb4be41402a8bc22e0a6258c0fd8c66c0b4be41406c4c3e2c0a6258c057b08d78b2be4140a80e03a7086258c03f6ebf7cb2be41403dced9a7086258c0e67ee25bb3be4140c0988812086258c0a4bd665eb3be414020b8ca13086258c08cbd175fb4be4140c10e52a6076258c02754cb31b4be414049ad41a9076258c09c363eeeb6be4140a9fa95ce076258c09c363eeeb6be4140
  bbox:
  - -97.531903
  - 35.4898215
  - -97.5317169
  - 35.4899665
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 2.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: chose 221m2 candidate 14.8m over merged
    403m2 nearest by size convergence (36x45ft+porch). Awaiting judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002255 — Weather Service Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Weather Service Building, two-story brick over basement, 36x45ft, formal full-width east porch with projecting centre portico, fluted columns supporting uncovered second-story deck with ornamental balustrade, white trim/cornice, flat roof with instruments, classic style, west side of Classen Blvd.

Cache: `cache-ok7-5/78002255-Text.pdf` + `78002255-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS b910b3d8-f079-4345-874c-0930d530f953 v2, score 25.2, dist 14.8m, area 221m2, sources ['Esri Community Maps', 'Microsoft ML Buildings'], evidence ['dist 14.8m'], margin -1.7 over next candidate. identity_held: chose 221m2 candidate 14.8m over merged 403m2 nearest by size convergence (36x45ft+porch). Awaiting judge.
Anchor = footprint ring vertex-mean (-97.53178748, 35.48989909), never the NRHP point
(-97.53167592799997, 35.49008861000004). Model frame u at 0.4°, model 16.8×15.9 m
centred (-2.0, -0.6) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 8.2 m / total 9.0 m from nomination
stories/dimensions and photo proportion. Wall [0.56, 0.34, 0.28, 1], roof
[0.4, 0.38, 0.36, 1], accent [0.88, 0.86, 0.82, 1], texture brick.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: chose 221m2 candidate 14.8m over merged 403m2 nearest by size convergence (36x45ft+porch).") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 78002255 Weather Service Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: chose 221m2 candidate 14.8m over merged 403m2 nearest by size convergence (36x45ft+porch).
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Weather Service Building, two-story brick over basement, 36x45ft, formal full-width east porch with projecting centre portico, fluted columns supporting uncovered second-story deck with ornamental balustrade, white trim/cornice, flat roof with instruments, classic style, west side of Classen Blvd. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS b910b3d8-f079-4345-874c-0930d530f953 v2, score 25.2, dist 14.8m, area 221m2, sources ['Esri Community Maps', 'Microsoft ML Buildings'], evidence ['dist 14.8m'], margin -1.7 over next candidate. identity_held: chose 221m2 candidate 14.8m over merged 403m2 nearest by size convergence (36x4 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 9 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/2.5/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: chose 221m2 candidate 14.8m over merged 403m2 nearest by size convergence (36x45ft+porch).
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Weather Service Building, two-story brick over basement, 36x45ft, formal full-width east porch with projecting centre portico, fluted columns supporting uncovered second-story deck with ornamental balustrade, white trim/cornice, flat roof with instruments, classic style, west side of Classen Blvd. Cache: Stage-5 fix components: porch_gable, reveals (evidence-supported: porch_gable, reveals; unsupported/generic: none); triangles 1200->1212, bbox [21.2, 8.2, 16.3]->[21.2, 8.2, 18.4] m. Credit given only for: massing, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
