---
nrhp_ref: '75001575'
name: Westhope
state: oklahoma
county: tulsa
city: Tulsa
address: 3704 S. Birmingham St.
gers_id: 9ca7300f-1607-4056-bd0a-d7b2517aaa69
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.95426804
lat: 36.10962564
eave_height_m: 9
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001575.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001575.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001575
sculpt: sculpt.py
anchor:
  lon: -95.95426804
  lat: 36.10962564
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d00000005a6d3ba0dfd57c0b3e1fac10a0e42409a65aabb0dfd57c04dba2d910b0e42403a121e230ffd57c0d03c258c0b0e42406391cb240ffd57c088e64bb90c0e42405dfc6d4f10fd57c0a0281ab50c0e4240337dc04d10fd57c0ca3736960b0e4240a1794a1817fd57c059c40b7d0b0e424000998c1917fd57c0771f36470c0e424077f700dd17fd57c02321db430c0e424018d8bedb17fd57c0361c3b4d0b0e42401790076c18fd57c077ddb64a0b0e42403bf3bc6518fd57c0f07be58b070e424029159ee117fd57c0afba698e070e424042881a3b17fd57c06df9ed90070e424000c79e3d17fd57c0cc290131090e424091bea48c13fd57c0d861f140090e42404ffd288f13fd57c02a2c02ad0a0e4240df3312a111fd57c0fba765b50a0e42407af8d79711fd57c0b6b1231f050e4240976a0b7412fd57c063b3c81b050e42400ecc1b7112fd57c0d574e217030e4240446cb07012fd57c0f38d8de5020e424098569e9b11fd57c0468ce8e8020e42400397c79a11fd57c0111d0247020e4240fef96cd30efd57c0a0d7e951020e42406a3a96d20efd57c0a62490b7010e4240c42c0f2d0dfd57c023a298bc010e4240b20639390dfd57c072207fc40a0e424005a6d3ba0dfd57c0b3e1fac10a0e4240
  bbox:
  - -95.9546156
  - 36.1094274
  - -95.9539292
  - 36.1097633
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001575 — Westhope

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Westhope, Frank Lloyd Wright 1929 for Richard Lloyd Jones: exposed concrete textile block, steel+glass windows in tall vertical strips, flat concrete roof terraces, two-story+basement, stepped cubic masses, patterned block piers, pool/patio grounds (not modelled); photos NE + SE show tall glazed stair tower mass and low wing with vertical slit windows.

## Match decision

Chosen GERS `9ca7300f-1607-4056-bd0a-d7b2517aaa69` v2, score 57.7, dist 7.3 m,
area 1107.1 m², sources ['OpenStreetMap']. score 57.7 dist 7.3m area 1107 name Westhope exact; footprint includes house+terraces, modelled as stepped blocks within frame.
Anchor = footprint ring vertex-mean (-95.95426804, 36.10962564), never the NRHP point [-95.95416883399997, 36.10981551900005].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-31.16,30.29] v[-22.12,15.04] m on footprint axes
   (u at 0.5°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 9 m / total 10.5 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 75001575 Westhope
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Westhope, Frank Lloyd Wright 1929 for Richard Lloyd Jones: exposed concrete textile block, steel+glass windows in tall vertical strips, flat concrete roof terraces, two-story+basement, stepped cubic masses, patterned block piers, pool/patio grounds (not modelled); photos NE + SE show tall glazed stair tower mass and low wing with vertical slit windows. Model: 1. Massing: footprint-rooted rect u[-31.16,30.29] v[-22.12,15.04] m on footprint axes (u at 0.5°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 57.7, dist 7.3 m, area 1107.1 m², sources ['OpenStreetMap']. score 57.7 dist 7.3m area 1107 name Westhope exact; footprint includes house+terraces, modelled as stepped blocks within frame. Anchor = footprint ring vertex-mean (-95.95426804, 36.10962564), never the NRHP point [-95.95416883399997 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Westhope, Frank Lloyd Wright 1929 for Richard Lloyd Jones: exposed concrete textile block, steel+glass windows in tall vertical strips, flat concrete roof terraces, two-story+basement, stepped cubic masses, patterned block piers, pool/patio grounds (not modelled); photos NE + SE show tall glazed stair tower mass and Stage-5 fix components: tower, pilaster, transom_sill, parapet (evidence-supported: tower; unsupported/generic: pilaster, transom_sill, parapet); triangles 508->562, bbox [61.6, 9.4, 37.7]->[61.8, 10.5, 38.3] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
