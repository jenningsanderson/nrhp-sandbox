---
nrhp_ref: '80003288'
name: Oklahoma Gas and Electric Company Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 321 N. Harvey Ave.
gers_id: 9c2836a5-e5d1-406d-ad3b-c5fd29d9006e
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; unjudged stage-3 candidate; Score
  25.0, dist 15.0 m: nearest <=25 m on Harvey, 150 ft width matches footprint; identity_held.'
lon: -97.51983258
lat: 35.47063975
eave_height_m: 42
total_height_m: 43
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003288.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003288.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003288
sculpt: sculpt.py
anchor:
  lon: -97.51983258
  lat: 35.47063975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000d62eb7c5466158c0f35256783cbc4140b2cb01cc466158c00520a45d3bbc41407db83f72466158c04729d7ca3abc4140476062e2456158c0caabcec53abc414066c1c41f456158c06cd7df6d39bc41406c0e6b85446158c0789f3e5d38bc41408a89720e436158c02fb9f6aa3abc4140c071be7d426158c0b23beea53abc4140a3b7d331426158c0eeafc33d3bbc41404fb9782e426158c00b0bee073cbc414009f945ae406158c0c829954b3ebc41408542041c426158c074396fad40bc414067e43d18426158c0c146489341bc41400e3d1867426158c067fb462a42bc4140f07f91e1426158c0baf9a12d42bc41403629bb4f446158c07e4b4a8b44bc4140b98e71c5456158c043af9a4242bc414059106f42466158c097adf54542bc4140e83d84a7466158c0d8b628b341bc414065bb8cac466158c032a605d440bc41404c2bcfcd486158c02e7f74a03dbc4140ab92c83e486158c0d539abaa3cbc41406a8fcd44476158c0944a1d893cbc4140652eba06476158c0c3ceb9803cbc4140d62eb7c5466158c0f35256783cbc4140
  bbox:
  - -97.5200686
  - 35.4704701
  - -97.5195728
  - 35.4708418
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; unjudged stage-3 candidate;
    Score 25.0, dist 15.0 m: nearest <=25 m on Harvey, 150 ft width matches footprint;
    identity_held.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003288 — Oklahoma Gas and Electric Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Twelve-story limestone Gothic, 150x75 ft; arches north/east with cut-stone torches/medallions, granite column bases, vertically aligned three-window bays, engaged columns floors 2-6, plainer 1954 top six with major columns continued.

## Match decision

Chosen GERS `9c2836a5-e5d1-406d-ad3b-c5fd29d9006e` v2, score 25.0, dist 15.0 m,
area 918.7 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Score 25.0, dist 15.0 m: nearest <=25 m on Harvey, 150 ft width matches footprint; identity_held.
Anchor = footprint ring vertex-mean (-97.51983258, 35.47063975), never the NRHP point
(-97.51957151799996, 35.47087253900003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 41.1×44.9 m block (u at -90°, front at +v), roof form per nomination/photo.
2. Openings/features: 6 front bays, 8 side bays, 12 floor(s), gothic openings, centred entry.
3. Refinement: documented features (cornice,baseband); sign lettering not modelled.

Heights eave 42 m / total 43 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("identity/footprint held: Score 25.0, dist 15.0 m: nearest <=25 m on Harvey, 150 ft width matches footprint; identity_held.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80003288 Oklahoma Gas and Electric Company Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: Score 25.0, dist 15.0 m: nearest <=25 m on Harvey, 150 ft width matches footprint; identity_held.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Twelve-story limestone Gothic, 150x75 ft; arches north/east with cut-stone torches/medallions, granite column bases, vertically aligned three-window bays, engaged columns floors 2-6, plainer 1954 top six with major columns continued. Model: 1. Massing: footprint-rooted 41.1×44.9 m block (u at -90°, front at +v), roof form per nomination/photo. 2. Openings/features: 6 front bays, 8 side bays, 12 floor(s), gothic openings, centred entry. 3. Refinement: documented features (cornice,baseband); sign lettering not modelled. Match: score 25.0, dist 15.0 m, area 918.7 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Score 25.0, dist 15.0 m: nearest <=25 m on Harvey, 150 ft width matches footprint; identity_held. Anchor = footprint ring vertex-mean (-97.51983258, 35.47063975), never the NRHP point (- Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (19 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: Score 25.0, dist 15.0 m: nearest <=25 m on Harvey, 150 ft width matches footprint; identity_held.
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Twelve-story limestone Gothic, 150x75 ft; arches north/east with cut-stone torches/medallions, granite column bases, vertically aligned three-window bays, engaged columns floors 2-6, plainer 1954 top six with major columns Stage-5 fix components: fallback (evidence-supported: none; unsupported/generic: fallback); triangles 4158->4164, bbox [45.2, 43.0, 41.4]->[45.2, 43.0, 41.4] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (fallback) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
