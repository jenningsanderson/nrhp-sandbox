---
nrhp_ref: '78002248'
name: Oklahoma County Home for Girls
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 6300 N. Western Ave.
gers_id: 10925f2a-02c6-41d4-b696-bc3f9652fefc
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: rejected 21/27m2 shed nearest candidates; chose
  357m2 16x22m footprint 22.5m by size convergence. Awaiting judge.'
lon: -97.52930382
lat: 35.5358443
eave_height_m: 7.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002248.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002248.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002248
sculpt: sculpt.py
anchor:
  lon: -97.52930382
  lat: 35.5358443
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005342b0aade6158c008c4904193c4414076a565a4de6158c03abf72ce99c44140b010678fe16158c0767bffd599c44140570d1d96e16158c044801d4993c441405342b0aade6158c008c4904193c44140
  bbox:
  - -97.5293937
  - 35.5357439
  - -97.529214
  - 35.5359447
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
    noted, iteration continues; identity_held: rejected 21/27m2 shed nearest candidates;
    chose 357m2 16x22m footprint 22.5m by size convergence. Awaiting judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002248 — Oklahoma County Home for Girls

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1928 Oklahoma County Home for Girls (Blinn House), two-story mottled orange/brown brick rectangle ~40x60ft over basement, white trim, traditional front (west, Western Ave) and side porches, plain upper-middle-class house form; separate stone Shelter Office not modelled.

Cache: `cache-ok7-5/78002248-Text.pdf` + `78002248-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 10925f2a-02c6-41d4-b696-bc3f9652fefc v2, score 17.5, dist 22.5m, area 357m2, sources ['Esri Community Maps', 'Microsoft ML Buildings'], evidence ['dist 22.5m'], margin -15.2 over next candidate. identity_held: rejected 21/27m2 shed nearest candidates; chose 357m2 16x22m footprint 22.5m by size convergence. Awaiting judge.
Anchor = footprint ring vertex-mean (-97.52930382, 35.53584430), never the NRHP point
(-97.52896583299997, 35.535945224000045). Model frame u at 89.6°, model 22.1×16.1 m
centred (-0.0, -0.0) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 7.6 m / total 9.8 m from nomination
stories/dimensions and photo proportion. Wall [0.62, 0.42, 0.3, 1], roof
[0.38, 0.36, 0.34, 1], accent [0.88, 0.86, 0.82, 1], texture brick.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("identity/footprint held: rejected 21/27m2 shed nearest candidates; chose 357m2 16x22m footprint 22.5m by size convergence.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 78002248 Oklahoma County Home for Girls
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: rejected 21/27m2 shed nearest candidates; chose 357m2 16x22m footprint 22.5m by size convergence.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1928 Oklahoma County Home for Girls (Blinn House), two-story mottled orange/brown brick rectangle ~40x60ft over basement, white trim, traditional front (west, Western Ave) and side porches, plain upper-middle-class house form; separate stone Shelter Office not modelled. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 10925f2a-02c6-41d4-b696-bc3f9652fefc v2, score 17.5, dist 22.5m, area 357m2, sources ['Esri Community Maps', 'Microsoft ML Buildings'], evidence ['dist 22.5m'], margin -15.2 over next candidate. identity_held: rejected 21/27m2 shed nearest candidates; chose 357m2 16x22m footprint 22.5m b Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: rejected 21/27m2 shed nearest candidates; chose 357m2 16x22m footprint 22.5m by size convergence.
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1928 Oklahoma County Home for Girls (Blinn House), two-story mottled orange/brown brick rectangle ~40x60ft over basement, white trim, traditional front (west, Western Ave) and side porches, plain upper-middle-class house form; separate stone Shelter Office not modelled. Cache: `cache-ok7-5/78002248-Text.pdf` + Stage-5 fix components: porch_gable (evidence-supported: none; unsupported/generic: porch_gable); triangles 1034->1040, bbox [19.1, 10.6, 23.1]->[19.1, 10.6, 23.1] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (porch_gable) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
