---
nrhp_ref: '82003706'
name: Petroleum Building
state: oklahoma
county: tulsa
city: Tulsa
address: 420 S. Boulder St.
gers_id: d69bb9a3-3441-4c0d-a83b-b8d01e3ab3b7
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.99169853
lat: 36.1511499
eave_height_m: 38
total_height_m: 40
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003706.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003706.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003706
sculpt: sculpt.py
anchor:
  lon: -95.99169853
  lat: 36.1511499
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cb8a3ca473ff57c07a782a3b58134240ee15cc4e75ff57c076604a6e5e134240f01648507cff57c03150638c5913424026a60bb17aff57c03b6d324f53134240cb8a3ca473ff57c07a782a3b58134240
  bbox:
  - -95.9919625
  - 36.1509799
  - -95.9914332
  - 36.1513193
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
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

# 82003706 — Petroleum Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Petroleum Building: ten-story rectangular steel/concrete faced buff brick, regular office window grid, stone base with arched/storefront openings, flat roof with cornice, slight setback crown; photos looking north.

## Match decision

Chosen GERS `d69bb9a3-3441-4c0d-a83b-b8d01e3ab3b7` v3, score 105.8, dist 0.0 m,
area 958.1 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 105.8 point-in-footprint area 958 Overture name Garrett Law Building = reuse.
Anchor = footprint ring vertex-mean (-95.99169853, 36.15114990), never the NRHP point [-95.99160225399999, 36.151160557000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-21.04,21.05] v[-11.42,11.43] m on footprint axes
   (u at 23.2°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 38 m / total 40 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003706 Petroleum Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Petroleum Building: ten-story rectangular steel/concrete faced buff brick, regular office window grid, stone base with arched/storefront openings, flat roof with cornice, slight setback crown; photos looking north. Model: 1. Massing: footprint-rooted rect u[-21.04,21.05] v[-11.42,11.43] m on footprint axes (u at 23.2°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 105.8, dist 0.0 m, area 958.1 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 105.8 point-in-footprint area 958 Overture name Garrett Law Building = reuse. Anchor = footprint ring vertex-mean (-95.99169853, 36.15114990), never the NRHP point [-95.99160225399999, 36.1511605570000 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Petroleum Building: ten-story rectangular steel/concrete faced buff brick, regular office window grid, stone base with arched/storefront openings, flat roof with cornice, slight setback crown; photos looking Stage-5 fix components: storefront, arches, pilaster, transom_sill (evidence-supported: storefront, arches; unsupported/generic: pilaster, transom_sill); triangles 3236->3362, bbox [47.9, 38.6, 37.8]->[47.9, 38.6, 37.8] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
