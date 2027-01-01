---
nrhp_ref: '79002031'
name: McFarlin, Robert M., House
state: oklahoma
county: tulsa
city: Tulsa
address: 1610 Carson
gers_id: 8b853761-38a1-4621-ace8-23acd27190fc
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 13.5m score 26.5 area 330 - assumptive
  identity_held. Awaiting independent judge.'
lon: -95.99105798
lat: 36.13903398
eave_height_m: 7.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002031.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002031.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002031
sculpt: sculpt.py
anchor:
  lon: -95.99105798
  lat: 36.13903398
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000008cf271126fff57c09b6ad212d0114240c19206126fff57c080bff3e6cb11424033f2c3526eff57c080bff3e6cb11424033f2c3526eff57c057d0b4c4ca114240337f96f86dff57c057d0b4c4ca114240337f96f86dff57c0639813b4c91142409f80dc346cff57c0f857eab4c91142409f80dc346cff57c0868263e0ca1142402ec896e56bff57c0868263e0ca114240f82702e66bff57c0302aa913d01142408cf271126fff57c09b6ad212d0114240
  bbox:
  - -95.9911543
  - 36.138968
  - -95.9909605
  - 36.1391625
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
    noted, iteration continues; identity_held: nearest 13.5m score 26.5 area 330 -
    assumptive identity_held. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002031 — McFarlin, Robert M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Robert M. McFarlin House: two-story brown brick, low hip/tile roof with wide eaves, full-width front porch/loggia on columns, grouped windows, two-story garage same construction (separate, not modelled); photo east elevation through trees.

## Match decision

Chosen GERS `8b853761-38a1-4621-ace8-23acd27190fc` v2, score 26.5, dist 13.5 m,
area 330.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 13.5m score 26.5 area 330 - assumptive identity_held.
Anchor = footprint ring vertex-mean (-95.99105798, 36.13903398), never the NRHP point [-95.99081064399996, 36.139104244000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-14.2,7.29] v[-8.65,8.76] m on footprint axes
   (u at -90.0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 7.5 m / total 10.5 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front. Addresses judge's largest discrepancy ("identity/footprint held: nearest 13.5m score 26.5 area 330 - assumptive identity_held.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 79002031 McFarlin, Robert M., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 13.5m score 26.5 area 330 - assumptive identity_held.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Robert M. McFarlin House: two-story brown brick, low hip/tile roof with wide eaves, full-width front porch/loggia on columns, grouped windows, two-story garage same construction (separate, not modelled); photo east elevation through trees. Model: 1. Massing: footprint-rooted rect u[-14.2,7.29] v[-8.65,8.76] m on footprint axes (u at -90.0°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 26.5, dist 13.5 m, area 330.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 13.5m score 26.5 area 330 - assumptive identity_held. Anchor = footprint ring vertex-mean (-95.99105798, 36.13903398), never the NRHP point [-95.99081064399996, 36.139104244000066]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 13.5m score 26.5 area 330 - assumptive identity_held.
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Robert M. McFarlin House: two-story brown brick, low hip/tile roof with wide eaves, full-width front porch/loggia on columns, grouped windows, two-story garage same construction (separate, not modelled); photo east elevation through Stage-5 fix components: porch_gable, service (evidence-supported: porch_gable, service; unsupported/generic: none); triangles 598->638, bbox [15.6, 10.8, 20.6]->[17.3, 10.8, 20.6] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
