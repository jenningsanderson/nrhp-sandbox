---
nrhp_ref: '78002246'
name: Kaiser's Ice Cream Parlour
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1039 N. Walker Ave.
gers_id: b4ec26c0-7d89-40e1-9d94-70cf307b0de0
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.52164532
lat: 35.4786408
eave_height_m: 4.8
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002246.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002246.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002246
sculpt: sculpt.py
anchor:
  lon: -97.52164532
  lat: 35.4786408
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e774b4055f6158c067e1a1de42bd4140e774b4055f6158c0cb2a114d45bd4140a2ddd737666158c095a1855f45bd41400d350a49666158c03d62f4dc42bd4140e774b4055f6158c067e1a1de42bd4140
  bbox:
  - -97.521868
  - 35.478603
  - -97.5214247
  - 35.4786796
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002246 — Kaiser's Ice Cream Parlour

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1919 Kaiser's Ice Cream Parlour, modest one-story brick, generous glass walls north+east facing 10th/Walker, stained glass above windows, roll-down canvas awnings, KAISERS signage, factory west half. Photo viewed: corner storefront, awnings, sign band.

Cache: `cache-ok7-5/78002246-Text.pdf` + `78002246-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS b4ec26c0-7d89-40e1-9d94-70cf307b0de0 v1, score 43.7, dist 9.1m, area 333m2, sources ['OpenStreetMap'], evidence ['dist 9.1m', "name-sim 0.51 'Kaisers Grateful Bean'"], margin 15.8 over next candidate. awaiting judge; name-sim 'Kaisers Grateful Bean'
Anchor = footprint ring vertex-mean (-97.52164532, 35.47864080), never the NRHP point
(-97.52132432799999, 35.47867461200008). Model frame u at 0.0°, model 40.2×8.5 m
centred (-0.1, 0.1) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 4.8 m / total 5.6 m from nomination
stories/dimensions and photo proportion. Wall [0.72, 0.6, 0.48, 1], roof
[0.42, 0.4, 0.38, 1], accent [0.35, 0.3, 0.28, 1], texture brick.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 78002246 Kaiser's Ice Cream Parlour
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1919 Kaiser's Ice Cream Parlour, modest one-story brick, generous glass walls north+east facing 10th/Walker, stained glass above windows, roll-down canvas awnings, KAISERS signage, factory west half. Photo viewed: corner storefront, awnings, sign band. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS b4ec26c0-7d89-40e1-9d94-70cf307b0de0 v1, score 43.7, dist 9.1m, area 333m2, sources ['OpenStreetMap'], evidence ['dist 9.1m', "name-sim 0.51 'Kaisers Grateful Bean'"], margin 15.8 over next candidate. awaiting judge; name-sim 'Kaisers Grateful Bean' Anchor = footprint ring vertex-mean (- Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (8 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1919 Kaiser's Ice Cream Parlour, modest one-story brick, generous glass walls north+east facing 10th/Walker, stained glass above windows, roll-down canvas awnings, KAISERS signage, factory west half. Photo viewed: corner storefront, awnings, sign band. Cache: `cache-ok7-5/78002246-Text.pdf` + `78002246-Photos.pdf` Stage-5 fix components: storefront, pilaster, transom_sill, parapet (evidence-supported: storefront; unsupported/generic: pilaster, transom_sill, parapet); triangles 900->956, bbox [41.8, 5.0, 10.1]->[41.8, 5.1, 10.1] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
