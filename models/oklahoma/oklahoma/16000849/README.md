---
nrhp_ref: '16000849'
name: Medical Arts Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 100 Park Ave.
gers_id: 98b541ea-6379-4f8c-971d-3b9277f388f2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.51484533
lat: 35.46854062
eave_height_m: 38.0
total_height_m: 39.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000849.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000849.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000849
sculpt: sculpt.py
anchor:
  lon: -97.51484533
  lat: 35.46854062
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000ba2a476f56058c0c04af4e8fcbb4140bdd0121af76058c04900edfdfcbb4140abd84e4af76058c0ca2544aff5bb4140d3cc49deef6058c01767672cf5bb4140dfed30dcef6058c077cbc463f5bb41402cb98ac5ef6058c0a2a712affcbb41400ba2a476f56058c0c04af4e8fcbb4140
  bbox:
  - -97.5150934
  - 35.4684196
  - -97.5146345
  - 35.4686582
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000849 — Medical Arts Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1924-25 twelve-story stone Medical Arts Building (100 Park Ave), three-part vertical block, east+north visible elevations, temple-front entry centre east, two-story pilasters with Corinthian capitals dividing lower floors, 1/1 metal windows, 1965 modernization of lower block/windows. Nomination photos in text.

Cache: `cache-ok7-5/16000849-Text.pdf` + `16000849-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 98b541ea-6379-4f8c-971d-3b9277f388f2 v1, score 130.0, dist 0.0m, area 1021m2, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', 'road-name in building name', 'house-number in building name'], margin 87.8 over next candidate. awaiting judge
Anchor = footprint ring vertex-mean (-97.51484533, 35.46854062), never the NRHP point
(-97.51486499999999, 35.46853200000004). Model frame u at -2.4°, model 41.1×25.3 m
centred (-1.4, 0.1) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 38.0 m / total 39.2 m from nomination
stories/dimensions and photo proportion. Wall [0.8, 0.76, 0.68, 1], roof
[0.42, 0.4, 0.38, 1], accent [0.32, 0.34, 0.36, 1], texture ashlar.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 16000849 Medical Arts Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1924-25 twelve-story stone Medical Arts Building (100 Park Ave), three-part vertical block, east+north visible elevations, temple-front entry centre east, two-story pilasters with Corinthian capitals dividing lower floors, 1/1 metal windows, 1965 modernization of lower block/windows. Nomination photos in text. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 98b541ea-6379-4f8c-971d-3b9277f388f2 v1, score 130.0, dist 0.0m, area 1021m2, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', 'road-name in building name', 'house-number in building name'], margin 87.8 over next candidate. awaiting judge Anchor = footprint ring ve Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1924-25 twelve-story stone Medical Arts Building (100 Park Ave), three-part vertical block, east+north visible elevations, temple-front entry centre east, two-story pilasters with Corinthian capitals dividing lower floors, 1/1 metal windows, 1965 modernization of lower block/windows. Nomination photos in text. Cache: Stage-5 fix components: pilaster (evidence-supported: pilaster; unsupported/generic: none); triangles 7414->7420, bbox [43.0, 38.0, 27.3]->[43.0, 38.0, 27.3] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
