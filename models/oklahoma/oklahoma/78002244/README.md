---
nrhp_ref: '78002244'
name: Calvary Baptist Church
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 2nd and Walnut Sts.
gers_id: 187a689d-5031-4aa2-9dda-4082a2d7d665
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.50862131
lat: 35.46992087
eave_height_m: 11.5
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002244.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002244.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002244
sculpt: sculpt.py
anchor:
  lon: -97.50862131
  lat: 35.46992087
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000275cd94f906058c0cb5d955522bc4140d095ad9a8c6058c07803160a22bc41402999f7938c6058c04793e6ea22bc4140ad3594da8b6058c065daa3dc22bc4140a1cf91a68b6058c0c7b546a929bc414041c4bc7d8c6058c068ad0dba29bc4140652772778c6058c07f03498e2abc4140cefc6a0e906058c0141f44d72abc4140275cd94f906058c0cb5d955522bc4140
  bbox:
  - -97.5088081
  - 35.4697888
  - -97.5085236
  - 35.4700574
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002244 — Calvary Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Calvary Baptist Church, almost-square three-story box, sanctuary two stories, symmetrical Walnut St (west) facade English Tudor fenestration, low arches white stone against red brick, stained glass with cross mullions, flanking portals, three low Greco-Roman parapets. Photo viewed.

Cache: `cache-ok7-5/78002244-Text.pdf` + `78002244-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 187a689d-5031-4aa2-9dda-4082a2d7d665 v2, score 90.0, dist 0.0m, area 680m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 87.4 over next candidate. awaiting judge
Anchor = footprint ring vertex-mean (-97.50862131, 35.46992087), never the NRHP point
(-97.50867938699997, 35.469864047000044). Model frame u at 87.2°, model 28.7×24.6 m
centred (-0.0, 4.0) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 11.5 m / total 13.0 m from nomination
stories/dimensions and photo proportion. Wall [0.55, 0.32, 0.26, 1], roof
[0.4, 0.38, 0.36, 1], accent [0.85, 0.82, 0.76, 1], texture brick.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 78002244 Calvary Baptist Church
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/4/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Calvary Baptist Church, almost-square three-story box, sanctuary two stories, symmetrical Walnut St (west) facade English Tudor fenestration, low arches white stone against red brick, stained glass with cross mullions, flanking portals, three low Greco-Roman parapets. Photo viewed. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 187a689d-5031-4aa2-9dda-4082a2d7d665 v2, score 90.0, dist 0.0m, area 680m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 87.4 over next candidate. awaiting judge Anchor = footprint ring vertex-mean (-97.50862131, 35.46992087),  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Calvary Baptist Church, almost-square three-story box, sanctuary two stories, symmetrical Walnut St (west) facade English Tudor fenestration, low arches white stone against red brick, stained glass with cross mullions, flanking portals, three low Greco-Roman parapets. Photo viewed. Cache: Stage-5 fix components: parapet (evidence-supported: parapet; unsupported/generic: none); triangles 1492->1496, bbox [27.0, 13.0, 30.1]->[27.0, 13.0, 30.1] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
