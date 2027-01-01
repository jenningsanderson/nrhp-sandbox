---
nrhp_ref: '78002251'
name: Sinopoulo, John, House
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 4000 N. Kelley
gers_id: 46835f72-64a9-4164-a277-106934557215
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: rejected 24m2 nearest; chose 464m2 footprint
  within NRHP polygon by size/form convergence. Awaiting judge.'
lon: -97.49356002
lat: 35.51183567
eave_height_m: 8.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002251.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002251.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002251
sculpt: sculpt.py
anchor:
  lon: -97.49356002
  lat: 35.51183567
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001700000000828307975f58c096f9fd518ac141401e6a8077975f58c0a471a8df85c14140d602d605975f58c04a404cc285c141403c3e100f975f58c02d6f586485c14140f385da80995f58c08c5dec0786c141401129bcba995f58c051c13cbf83c14140c47aa356985f58c0c9af1f6283c141408e1f2a8d985f58c0e844cc3681c14140e3998697965f58c03586efb380c1414083914da8965f58c09bdbce0880c141406667d13b955f58c0548b2da97fc14140a2f54b1f955f58c0e8ba95ca80c1414007be58ce945f58c0c4ca0d2b81c14140b4a8f4b8945f58c058703fe081c14140a2c739fb945f58c011621d7d82c1414072b6ca5d955f58c0ff52509b82c14140a2235e43955f58c0e01f008283c1414031236184955f58c0b153ac1a84c14140e9fd350f965f58c0b081be3e84c141401e70b8ea955f58c0eb0901af85c14140ad58b219965f58c0a44396bb85c141400deebdae955f58c0cb2665f789c1414000828307975f58c096f9fd518ac14140
  bbox:
  - -97.4937579
  - 35.5117084
  - -97.4934523
  - 35.5120337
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
    noted, iteration continues; identity_held: rejected 24m2 nearest; chose 464m2
    footprint within NRHP polygon by size/form convergence. Awaiting judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002251 — Sinopoulo, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1915-19 Sinopoulo House 'Sundial', Mediterranean villa 14 rooms/four levels, two-story 32x47ft core N-S, stone balustraded terrace south, soaring two-story arched stained-glass doorway south, west vestibule under carport+bedroom+1929 studio, east conservatory half-dome, stucco/finials/red tile/bracketed eaves/balconies.

Cache: `cache-ok7-5/78002251-Text.pdf` + `78002251-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 46835f72-64a9-4164-a277-106934557215 v2, score 39.4, dist 30.6m, area 464m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['polygon-overlap 1.00 of footprint'], margin -15.1 over next candidate. identity_held: rejected 24m2 nearest; chose 464m2 footprint within NRHP polygon by size/form convergence. Awaiting judge.
Anchor = footprint ring vertex-mean (-97.49356002, 35.51183567), never the NRHP point
(-97.49322703744305, 35.51152765250969). Model frame u at 80.8°, model 33.9×28.3 m
centred (4.2, 3.5) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 8.6 m / total 11.2 m from nomination
stories/dimensions and photo proportion. Wall [0.84, 0.78, 0.68, 1], roof
[0.62, 0.34, 0.26, 1], accent [0.55, 0.42, 0.32, 1], texture stucco.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): sill band and central arched opening aligned on front face. Addresses judge's largest discrepancy ("identity/footprint held: rejected 24m2 nearest; chose 464m2 footprint within NRHP polygon by size/form convergence.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 78002251 Sinopoulo, John, House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: rejected 24m2 nearest; chose 464m2 footprint within NRHP polygon by size/form convergence.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1915-19 Sinopoulo House 'Sundial', Mediterranean villa 14 rooms/four levels, two-story 32x47ft core N-S, stone balustraded terrace south, soaring two-story arched stained-glass doorway south, west vestibule under carport+bedroom+1929 studio, east conservatory half-dome, stucco/finials/red tile/bracketed eaves/balconies. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 46835f72-64a9-4164-a277-106934557215 v2, score 39.4, dist 30.6m, area 464m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['polygon-overlap 1.00 of footprint'], margin -15.1 over next candidate. identity_held: rejected 24m2 nearest; chose 464m2 footprint within NRHP poly Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: rejected 24m2 nearest; chose 464m2 footprint within NRHP polygon by size/form convergence.
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1915-19 Sinopoulo House 'Sundial', Mediterranean villa 14 rooms/four levels, two-story 32x47ft core N-S, stone balustraded terrace south, soaring two-story arched stained-glass doorway south, west vestibule under carport+bedroom+1929 studio, east conservatory half-dome, stucco/finials/red tile/bracketed Stage-5 fix components: arch (evidence-supported: arch; unsupported/generic: none); triangles 2200->2238, bbox [33.0, 11.6, 39.3]->[33.0, 11.6, 39.3] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
