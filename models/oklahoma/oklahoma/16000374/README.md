---
nrhp_ref: '16000374'
name: Sunshine Cleaners
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1002 NW. 1st St.
gers_id: 01aba5c1-97aa-4dcb-9184-40116904bc80
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.52913475
lat: 35.4686245
eave_height_m: 8.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000374.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000374.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000374
sculpt: sculpt.py
anchor:
  lon: -97.52913475
  lat: 35.4686245
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000550ca194da6158c00589edee01bc4140b749a01ce06158c0295fd04202bc414046048827e06158c00be7bfacf5bb414007133587da6158c035666daef5bb4140550ca194da6158c00589edee01bc4140
  bbox:
  - -97.5293063
  - 35.4684349
  - -97.5289629
  - 35.468819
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

# 16000374 — Sunshine Cleaners

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1929 Art Deco Sunshine Cleaners, buff brick one/two-story, symmetrical eight-bay north facade (two-story portion), pilasters with cast-stone base/cap, boarded windows, 1953 drive-thru bays and iconic SUNSHINE CLEANERS neon sign. Nomination photo viewed: long buff-brick block, sign on roof east.

Cache: `cache-ok7-5/16000374-Text.pdf` + `16000374-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 01aba5c1-97aa-4dcb-9184-40116904bc80 v2, score 90.0, dist 0.0m, area 1293m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 74.1 over next candidate. awaiting judge; sign lettering not modelled
Anchor = footprint ring vertex-mean (-97.52913475, 35.46862450), never the NRHP point
(-97.52912399999997, 35.46860400000003). Model frame u at 89.7°, model 42.5×31.1 m
centred (0.2, -0.1) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 8.6 m / total 10.6 m from nomination
stories/dimensions and photo proportion. Wall [0.72, 0.58, 0.42, 1], roof
[0.4, 0.38, 0.36, 1], accent [0.75, 0.3, 0.25, 1], texture brick.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): sign/frieze band (lettering not modelled); pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("sign lettering not modelled") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 16000374 Sunshine Cleaners
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: sign lettering not modelled
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1929 Art Deco Sunshine Cleaners, buff brick one/two-story, symmetrical eight-bay north facade (two-story portion), pilasters with cast-stone base/cap, boarded windows, 1953 drive-thru bays and iconic SUNSHINE CLEANERS neon sign. Nomination photo viewed: long buff-brick block, sign on roof east. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 01aba5c1-97aa-4dcb-9184-40116904bc80 v2, score 90.0, dist 0.0m, area 1293m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 74.1 over next candidate. awaiting judge; sign lettering not modelled Anchor = footprint ring vertex-mean Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: sign lettering not modelled
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1929 Art Deco Sunshine Cleaners, buff brick one/two-story, symmetrical eight-bay north facade (two-story portion), pilasters with cast-stone base/cap, boarded windows, 1953 drive-thru bays and iconic SUNSHINE CLEANERS neon sign. Nomination photo viewed: long buff-brick block, sign on roof east. Cache: Stage-5 fix components: sign, pilaster (evidence-supported: sign, pilaster; unsupported/generic: none); triangles 1112->1120, bbox [31.5, 10.6, 43.0]->[31.6, 10.6, 43.0] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
