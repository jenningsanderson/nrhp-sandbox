---
nrhp_ref: '82001497'
name: Farmers Public Market
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 311 S. Klein St.
gers_id: e8f2888e-893d-47cc-ab14-ebea5bf43d6d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.53318728
lat: 35.46273406
eave_height_m: 9
total_height_m: 11
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001497.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001497.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001497
sculpt: sculpt.py
anchor:
  lon: -97.53318728
  lat: 35.46273406
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000089b3226a226258c09d537f7335bb41402d0b81b71b6258c08511b17735bb4140b6a970ba1b6258c0131159ff42bb4140ddb17d6d226258c02b5327fb42bb414089b3226a226258c09d537f7335bb4140
  bbox:
  - -97.5333513
  - 35.4625687
  - -97.5329417
  - 35.4629821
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

# 82001497 — Farmers Public Market

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story Spanish Colonial Revival main market 125x150 ft, stucco clay-tile walls, built-up roof, Spanish-tile towers and second-floor overhangs, terra-cotta ornament; U-shaped wood market mall originally around three sides (south removed). Aerial photo: symmetrical front, central and corner towers.

## Match decision

Chosen GERS `e8f2888e-893d-47cc-ab14-ebea5bf43d6d` v2, score 90.0, dist 0.0 m,
area 1692.0 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Modelled main building footprint; removed mall not modelled.
Anchor = footprint ring vertex-mean (-97.53318728, 35.46273406), never the NRHP point
(-97.53328470999998, 35.46280838500007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 37.1×45.7 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 9 front bays, 7 side bays, 2 floor(s), arch openings, centred entry.
3. Refinement: documented features (towers,sign); sign lettering not modelled.

Heights eave 9 m / total 11 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82001497 Farmers Public Market
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-story Spanish Colonial Revival main market 125x150 ft, stucco clay-tile walls, built-up roof, Spanish-tile towers and second-floor overhangs, terra-cotta ornament; U-shaped wood market mall originally around three sides (south removed). Aerial photo: symmetrical front, central and corner towers. Model: 1. Massing: footprint-rooted 37.1×45.7 m block (u at -180°, front at +v), roof form per nomination/photo. 2. Openings/features: 9 front bays, 7 side bays, 2 floor(s), arch openings, centred entry. 3. Refinement: documented features (towers,sign); sign lettering not modelled. Match: score 90.0, dist 0.0 m, area 1692.0 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Modelled main building footprint; removed mall not modelled. Anchor = footprint ring vertex-mean (-97.53318728, 35.46273406), never the NRHP point (-97.53328470999998, 35.46280838500007) Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Two-story Spanish Colonial Revival main market 125x150 ft, stucco clay-tile walls, built-up roof, Spanish-tile towers and second-floor overhangs, terra-cotta ornament; U-shaped wood market mall originally around three sides (south removed). Aerial photo: symmetrical front, central and corner Stage-5 fix components: tower, pilaster, transom_sill, parapet (evidence-supported: tower; unsupported/generic: pilaster, transom_sill, parapet); triangles 1958->2012, bbox [37.9, 13.6, 46.9]->[37.9, 13.6, 47.0] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
