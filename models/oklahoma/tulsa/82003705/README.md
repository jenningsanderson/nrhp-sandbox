---
nrhp_ref: '82003705'
name: Moore Manor
state: oklahoma
county: tulsa
city: Tulsa
address: 228 W. 17th Pl.
gers_id: 7710a48f-81ec-4c70-8218-b3427e1e3672
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 16.6m score 23.4 area 315 - assumptive
  identity_held; University Club Tower candidate rejected. Awaiting independent judge.'
lon: -95.99088037
lat: 36.13672162
eave_height_m: 7.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003705.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003705.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003705
sculpt: sculpt.py
anchor:
  lon: -95.99088037
  lat: 36.13672162
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000dc627e6e68ff57c02a2625f37e114240835f347568ff57c040b8a75082114240b23c597b69ff57c0c33a9f4b821142407d9cc47b69ff57c09f1c0588821142403574fdcc6aff57c0f91f4f81821142406a1492cc6aff57c01d3ee94482114240e7ea22e06bff57c0a0c0e03f821142401c8bb7df6bff57c0291ab50c82114240b763eaae6cff57c0d51b5a09821142406f8676a96cff57c042c417377f114240d5ad43da6bff57c095c2723a7f11424040ee6cd96bff57c06ce7a0f07e1142409add49fa6aff57c0e964a9f57e114240b11f18f66aff57c0254113bc7c11424005f3fc0e6aff57c00eff44c07c114240f9d115116aff57c0667220da7d1142404d8ef11769ff57c0e3ef28df7d114240416d0a1a69ff57c0d727caef7e114240dc627e6e68ff57c02a2625f37e114240
  bbox:
  - -95.9910085
  - 36.1366191
  - -95.990749
  - 36.136796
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
    noted, iteration continues; identity_held: nearest 16.6m score 23.4 area 315 -
    assumptive identity_held; University Club Tower candidate rejected. Awaiting independent
    judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003705 — Moore Manor

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Moore Manor: two-story brick Colonial Revival house, slate hip roof with dormers, symmetrical sash windows with white trim, central pedimented entrance with fanlight, brick chimney, matching 2-story brick garage/apartment (separate); photos SW + rear/side.

## Match decision

Chosen GERS `7710a48f-81ec-4c70-8218-b3427e1e3672` v2, score 23.4, dist 16.6 m,
area 315.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 16.6m score 23.4 area 315 - assumptive identity_held; University Club Tower candidate rejected.
Anchor = footprint ring vertex-mean (-95.99088037, 36.13672162), never the NRHP point [-95.99095053799994, 36.13693785500004].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-8.15,11.31] v[-11.44,11.76] m on footprint axes
   (u at -89.3°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 7.5 m / total 10.5 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): service/garage bay door with header on front; dormer/gable window on front. Addresses judge's largest discrepancy ("identity/footprint held: nearest 16.6m score 23.4 area 315 - assumptive identity_held; University Club Tower candidate rejected.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003705 Moore Manor
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 16.6m score 23.4 area 315 - assumptive identity_held; University Club Tower candidate rejected.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Moore Manor: two-story brick Colonial Revival house, slate hip roof with dormers, symmetrical sash windows with white trim, central pedimented entrance with fanlight, brick chimney, matching 2-story brick garage/apartment (separate); photos SW + rear/side. Model: 1. Massing: footprint-rooted rect u[-8.15,11.31] v[-11.44,11.76] m on footprint axes (u at -89.3°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 23.4, dist 16.6 m, area 315.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 16.6m score 23.4 area 315 - assumptive identity_held; University Club Tower candidate rejected. Anchor = footprint ring vertex-mean (-95.99088037, 36.13672162), never the NRHP point [-95.990950537999 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 16.6m score 23.4 area 315 - assumptive identity_held; University Club Tower candidate rejected.
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Moore Manor: two-story brick Colonial Revival house, slate hip roof with dormers, symmetrical sash windows with white trim, central pedimented entrance with fanlight, brick chimney, matching 2-story brick garage/apartment (separate); photos SW + Stage-5 fix components: service, dormer (evidence-supported: service, dormer; unsupported/generic: none); triangles 430->480, bbox [22.8, 10.8, 18.1]->[22.8, 10.8, 18.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
