---
nrhp_ref: '86002196'
name: Philcade Building
state: oklahoma
county: tulsa
city: Tulsa
address: 511 S. Boston Ave.
gers_id: 95224eeb-3ea6-412f-9556-fa9b50ecc547
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.99085076
lat: 36.15089681
eave_height_m: 46
total_height_m: 50
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002196.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002196.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002196
sculpt: sculpt.py
anchor:
  lon: -95.99085076
  lat: 36.15089681
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000001b6e765a6dff57c0ed87331a54134240997851056dff57c05f2fa8ca52134240c9a365ee6bff57c0c0d3bf7f4e13424052cf27976bff57c08b7e7e294d1342406a1492cc6aff57c07b4d0f0a4a1342409d9ca1b863ff57c0de76a1b94e1342404ff6854666ff57c050b1c5c9581342401b6e765a6dff57c0ed87331a54134240
  bbox:
  - -95.9910494
  - 36.150697
  - -95.9904615
  - 36.1511471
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

# 86002196 — Philcade Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Philcade Building: thirteen-story Art Deco companion to Philtower, buff brick with terra-cotta, three-story ornate base with storefront arches, regular office grid, setback upper floors, flat roof; photo west elevations.

## Match decision

Chosen GERS `95224eeb-3ea6-412f-9556-fa9b50ecc547` v2, score 90.0, dist 0.0 m,
area 1539.7 m², sources ['OpenStreetMap']. score 90 point-in-footprint area 1540.
Anchor = footprint ring vertex-mean (-95.99085076, 36.15089681), never the NRHP point [-95.99092587999996, 36.150907121000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-12.07,30.04] v[-19.01,17.72] m on footprint axes
   (u at 22.1°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 46 m / total 50 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 86002196 Philcade Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Philcade Building: thirteen-story Art Deco companion to Philtower, buff brick with terra-cotta, three-story ornate base with storefront arches, regular office grid, setback upper floors, flat roof; photo west elevations. Model: 1. Massing: footprint-rooted rect u[-12.07,30.04] v[-19.01,17.72] m on footprint axes (u at 22.1°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 1539.7 m², sources ['OpenStreetMap']. score 90 point-in-footprint area 1540. Anchor = footprint ring vertex-mean (-95.99085076, 36.15089681), never the NRHP point [-95.99092587999996, 36.150907121000046]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Philcade Building: thirteen-story Art Deco companion to Philtower, buff brick with terra-cotta, three-story ornate base with storefront arches, regular office grid, setback upper floors, flat roof; photo west Stage-5 fix components: storefront, pilaster, transom_sill (evidence-supported: storefront; unsupported/generic: pilaster, transom_sill); triangles 3336->3388, bbox [53.1, 46.6, 50.1]->[53.1, 46.6, 50.1] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
