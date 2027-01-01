---
nrhp_ref: '78002253'
name: St. Joseph's Cathedral
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 225 4th St., NW
gers_id: eb056575-aa09-481a-a5e5-14a4977de7b2
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held: point-in-footprint 216m2 is only front/tower
  portion of split footprint; modelled full 64x138ft church at NRHP point, footprint
  partial/complex. Awaiting judge.'
lon: -97.51837351
lat: 35.47237914
eave_height_m: 11.0
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002253
sculpt: sculpt.py
anchor:
  lon: -97.51837351
  lat: 35.47237914
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d625998b2e6158c03a2009fb76bc4140dc4191932e6158c0716d4d5f74bc4140ea9cfa9b2b6158c02a79d04774bc4140aee06d942b6158c0f32b8ce376bc41403149c0432c6158c005696be976bc4140fb9122322c6158c0271f717e79bc41401eef9fb82d6158c015e2917879bc414018eab0c22d6158c028e329f576bc4140d625998b2e6158c03a2009fb76bc4140
  bbox:
  - -97.5184678
  - 35.4722986
  - -97.5182849
  - 35.4724577
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.0
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held: point-in-footprint 216m2 is only front/tower
    portion of split footprint; modelled full 64x138ft church at NRHP point, footprint
    partial/complex. Awaiting judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002253 — St. Joseph's Cathedral

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1904 St Joseph's Cathedral, plain Gothic red brick cut-stone trim, 64x138ft rectangle, buttresses separating seven tall arched stained-glass windows each side, soaring central tower over main entrance flanked by twin square corner towers, central shingled steeple+cross, corner towers flat crenelated with miniature corner towers.

Cache: `cache-ok7-5/78002253-Text.pdf` + `78002253-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS eb056575-aa09-481a-a5e5-14a4977de7b2 v2, score 90.0, dist 0.0m, area 216m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 60.7 over next candidate. identity_held: point-in-footprint 216m2 is only front/tower portion of split footprint; modelled full 64x138ft church at NRHP point, footprint partial/complex. Awaiting judge.
Anchor = footprint ring vertex-mean (-97.51837351, 35.47237914), never the NRHP point
(-97.51835457899995, 35.47232719100003). Model frame u at -1.1°, model 19.5×42.0 m
centred (1.8, -5.7) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 11.0 m / total 24.0 m from nomination
stories/dimensions and photo proportion. Wall [0.56, 0.32, 0.26, 1], roof
[0.34, 0.33, 0.35, 1], accent [0.84, 0.8, 0.72, 1], texture brick.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: point-in-footprint 216m2 is only front/tower portion of split footprint; modelled full 64x138ft church at NRHP point, footprint partial/complex.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 78002253 St. Joseph's Cathedral
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2/3.5/3.5/2 = 2.80
Verdict: HELD
Largest discrepancy: identity/footprint held: point-in-footprint 216m2 is only front/tower portion of split footprint; modelled full 64x138ft church at NRHP point, footprint partial/complex.
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1904 St Joseph's Cathedral, plain Gothic red brick cut-stone trim, 64x138ft rectangle, buttresses separating seven tall arched stained-glass windows each side, soaring central tower over main entrance flanked by twin square corner towers, central shingled steeple+cross, corner towers flat crenelated with miniature corner towers. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS eb056575-aa09-481a-a5e5-14a4977de7b2 v2, score 90.0, dist 0.0m, area 216m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 60.7 over next candidate. identity_held: point-in-footprint 216m2 is only front/tower portion of split foo Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2/4/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: identity/footprint held: point-in-footprint 216m2 is only front/tower portion of split footprint; modelled full 64x138ft church at NRHP point, footprint partial/complex.
footprintProblem: too-small
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1904 St Joseph's Cathedral, plain Gothic red brick cut-stone trim, 64x138ft rectangle, buttresses separating seven tall arched stained-glass windows each side, soaring central tower over main entrance flanked by twin square corner towers, central shingled steeple+cross, corner towers flat crenelated with miniature Stage-5 fix components: tower, arches, pilaster, reveals (evidence-supported: tower, arches, pilaster, reveals; unsupported/generic: none); triangles 738->864, bbox [21.3, 25.2, 44.0]->[21.3, 25.2, 44.0] m. Credit given only for: massing, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
