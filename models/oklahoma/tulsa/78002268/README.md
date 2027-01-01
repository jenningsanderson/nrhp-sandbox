---
nrhp_ref: '78002268'
name: Haskell State School of Agriculture
state: oklahoma
county: tulsa
city: Broken Arrow
address: 808 E. College St.
gers_id: 6053cd2d-8a99-4266-b7cc-4a08804908b8
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 25.8m score 14.2 area 307 - assumptive
  identity_held; industrial 19596m2 candidate rejected. Awaiting independent judge.'
lon: -95.78086015
lat: 36.05342005
eave_height_m: 11
total_height_m: 12
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002268.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002268.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002268
sculpt: sculpt.py
anchor:
  lon: -95.78086015
  lat: 36.05342005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d40ca9a2f8f157c084a7469eda06424009313c9bfaf157c02ba4fca4da06424009313c9bfaf157c02f0acc54d20642400491459af8f157c0e2106047d2064240d40ca9a2f8f157c084a7469eda064240
  bbox:
  - -95.7809208
  - 36.0532922
  - -95.7807985
  - 36.0535475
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
    noted, iteration continues; identity_held: nearest 25.8m score 14.2 area 307 -
    assumptive identity_held; industrial 19596m2 candidate rejected. Awaiting independent
    judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002268 — Haskell State School of Agriculture

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Haskell State School of Agriculture / Fine Arts Building, Broken Arrow: three-story brick, photo front - symmetrical sash windows, central pedimented entrance portico with columns, white cornice/frieze, flat/low roof, side fire escapes (not modelled), basement level.

## Match decision

Chosen GERS `6053cd2d-8a99-4266-b7cc-4a08804908b8` v4, score 14.2, dist 25.8 m,
area 306.6 m², sources ['OpenStreetMap']. nearest 25.8m score 14.2 area 307 - assumptive identity_held; industrial 19596m2 candidate rejected.
Anchor = footprint ring vertex-mean (-95.78086015, 36.05342005), never the NRHP point [-95.78052014299999, 36.053594012000076].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-14.12,14.17] v[-5.55,5.46] m on footprint axes
   (u at -89.6°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 11 m / total 12 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("identity/footprint held: nearest 25.8m score 14.2 area 307 - assumptive identity_held; industrial 19596m2 candidate rejected.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 78002268 Haskell State School of Agriculture
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 25.8m score 14.2 area 307 - assumptive identity_held; industrial 19596m2 candidate rejected.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Haskell State School of Agriculture / Fine Arts Building, Broken Arrow: three-story brick, photo front - symmetrical sash windows, central pedimented entrance portico with columns, white cornice/frieze, flat/low roof, side fire escapes (not modelled), basement level. Model: 1. Massing: footprint-rooted rect u[-14.12,14.17] v[-5.55,5.46] m on footprint axes (u at -89.6°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 14.2, dist 25.8 m, area 306.6 m², sources ['OpenStreetMap']. nearest 25.8m score 14.2 area 307 - assumptive identity_held; industrial 19596m2 candidate rejected. Anchor = footprint ring vertex-mean (-95.78086015, 36.05342005), never the NRHP point [-95.78052014299999, 36.053594012000076]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 25.8m score 14.2 area 307 - assumptive identity_held; industrial 19596m2 candidate rejected.
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Haskell State School of Agriculture / Fine Arts Building, Broken Arrow: three-story brick, photo front - symmetrical sash windows, central pedimented entrance portico with columns, white cornice/frieze, flat/low roof, side fire escapes (not modelled), basement Stage-5 fix components: porch_gable (evidence-supported: porch_gable; unsupported/generic: none); triangles 788->794, bbox [12.6, 12.2, 28.6]->[13.5, 12.2, 28.6] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
