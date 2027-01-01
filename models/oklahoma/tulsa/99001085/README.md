---
nrhp_ref: '99001085'
name: Ambassador Hotel
state: oklahoma
county: tulsa
city: Tulsa
address: 1314 S. Main
gers_id: 4aea4473-6364-4ed9-b4c2-27fe7e13719a
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: exact-name candidate dist 29.4m area 467 height
  25.2 chosen over nearer low 778m2 block; 120x45ft=36.6x13.7m matches named footprint
  bbox - identity_held. Awaiting independent judge.'
lon: -95.98767329
lat: 36.14260511
eave_height_m: 30
total_height_m: 34
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001085.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001085.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001085
sculpt: sculpt.py
anchor:
  lon: -95.98767329
  lat: 36.14260511
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006c393c2938ff57c0c6d56df54112424066bbe76539ff57c0495865f0411242401ede736039ff57c081d9f3eb3d12424016342db132ff57c05d8d47043e12424028710cb732ff57c0a98eb00342124240fd78f9e733ff57c0c0d07eff4112424033198ee733ff57c0f6fde5a441124240a2d9d02838ff57c0eac5f594411242406c393c2938ff57c0c6d56df541124240
  bbox:
  - -95.9878783
  - 36.1425147
  - -95.987469
  - 36.1426396
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: exact-name candidate dist 29.4m area
    467 height 25.2 chosen over nearer low 778m2 block; 120x45ft=36.6x13.7m matches
    named footprint bbox - identity_held. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001085 — Ambassador Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Ambassador Hotel 1929: nine-story+basement brick/limestone Revival, footprint approx 120x45ft, limestone quoins delineating bays, grouped windows, three arched central entrances, ornate parapet/penthouse, flat roof; photo front.

## Match decision

Chosen GERS `4aea4473-6364-4ed9-b4c2-27fe7e13719a` v2, score 35.6, dist 29.4 m,
area 467.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. exact-name candidate dist 29.4m area 467 height 25.2 chosen over nearer low 778m2 block; 120x45ft=36.6x13.7m matches named footprint bbox - identity_held.
Anchor = footprint ring vertex-mean (-95.98767329, 36.14260511), never the NRHP point [-95.98762141999998, 36.14289694100006].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-18.4,18.28] v[-9.83,3.73] m on footprint axes
   (u at 0.5°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 30 m / total 34 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("identity/footprint held: exact-name candidate dist 29.4m area 467 height 25.2 chosen over nearer low 778m2 block; 120x45ft=36.6x13.7m matches named footprint bbox - identity_held.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 99001085 Ambassador Hotel
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: exact-name candidate dist 29.4m area 467 height 25.2 chosen over nearer low 778m2 block; 120x45ft=36.6x13.7m matches named footprint bbox - identity_held.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Ambassador Hotel 1929: nine-story+basement brick/limestone Revival, footprint approx 120x45ft, limestone quoins delineating bays, grouped windows, three arched central entrances, ornate parapet/penthouse, flat roof; photo front. Model: 1. Massing: footprint-rooted rect u[-18.4,18.28] v[-9.83,3.73] m on footprint axes (u at 0.5°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 35.6, dist 29.4 m, area 467.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. exact-name candidate dist 29.4m area 467 height 25.2 chosen over nearer low 778m2 block; 120x45ft=36.6x13.7m matches named footprint bbox - identity_held. Anchor = footprint ring vertex-mean (-95.98767329, 3 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: exact-name candidate dist 29.4m area 467 height 25.2 chosen over nearer low 778m2 block; 120x45ft=36.6x13.7m matches named footprint bbox - identity_held.
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Ambassador Hotel 1929: nine-story+basement brick/limestone Revival, footprint approx 120x45ft, limestone quoins delineating bays, grouped windows, three arched central entrances, ornate parapet/penthouse, flat roof; photo Stage-5 fix components: arches, pilaster (evidence-supported: arches, pilaster; unsupported/generic: none); triangles 2304->2384, bbox [35.3, 34, 14.0]->[35.3, 34, 14.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
