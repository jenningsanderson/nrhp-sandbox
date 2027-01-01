---
nrhp_ref: '79002010'
name: Skirvin Hotel
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1 Park Ave.
gers_id: 8cfd0492-c1d4-49ba-837d-ae31dd14ef3c
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: score 34.6, name-sim ''The Skirvin Hilton''
  5.4m, margin small over merged neighbour. Awaiting judge.'
lon: -97.513881
lat: 35.4689281
eave_height_m: 43.0
total_height_m: 46.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002010.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002010.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002010
sculpt: sculpt.py
anchor:
  lon: -97.513881
  lat: 35.4689281
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000002323b1eee96058c0841bdfcd09bc41409496db07ea6058c0f9927cdb02bc4140efa595e7e66058c016084cf102bc414060ebaddce66058c074ea6fae06bc4140d102b4ade66058c09850c1e105bc41407ea83462e66058c08c8e9a6505bc414037418af0e56058c0459a1d4e05bc4140fcfac67ce56058c00f11926005bc4140d824e428e56058c0eb200ac105bc4140c086f1e4e46058c0dffc868906bc4140086465eae46058c01cdf28c302bc4140e01e3af3e16058c076e272bc02bc4140b68883dfe16058c05c4c7d6a06bc4140e6de0db3e16058c0f1f7e69205bc4140a4d8767fe16058c063e1da3f05bc4140818f66d1e06058c0037d7d0805bc4140a551dc4ce06058c0b0da464d05bc41407c5f01f1df6058c02c9ace4e06bc4140c33c75f6df6058c0ff3b478902bc41403cef1010dd6058c03acac16c02bc4140dccfce0edd6058c0f5bc1b0b0abc4140e654d746e16058c048e988320abc4140bc5f60b1e16058c0e9cce26a09bc4140c14472e8e36058c084bfba8509bc41402323b1eee96058c0841bdfcd09bc4140
  bbox:
  - -97.5142841
  - 35.468824
  - -97.5134923
  - 35.4690612
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: score 34.6, name-sim ''The Skirvin
    Hilton'' 5.4m, margin small over merged neighbour. Awaiting judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002010 — Skirvin Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1910-11 Skirvin Hotel, two 14-story sections (orig 10), brown Flemish-bond brick, marble/limestone base to 3rd floor, limestone belt at 10th, 11-12th brick with Corinthian limestone pilasters, elaborate cornice+balustrade, 14th penthouse/roof garden set back, three towers separated by full-height rounded bays, Ionic entry columns/canopies Broadway+Park.

Cache: `cache-ok7-5/79002010-Text.pdf` + `79002010-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 8cfd0492-c1d4-49ba-837d-ae31dd14ef3c v1, score 34.6, dist 5.4m, area 1500m2, sources ['OpenStreetMap'], evidence ['dist 5.4m'], margin 0.7 over next candidate. identity_held: score 34.6, name-sim 'The Skirvin Hilton' 5.4m, margin small over merged neighbour. Awaiting judge.
Anchor = footprint ring vertex-mean (-97.51388100, 35.46892810), never the NRHP point
(-97.51398359499996, 35.46909094000006). Model frame u at -1.6°, model 71.9×26.3 m
centred (-0.4, 2.1) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 43.0 m / total 46.5 m from nomination
stories/dimensions and photo proportion. Wall [0.52, 0.36, 0.3, 1], roof
[0.42, 0.4, 0.38, 1], accent [0.82, 0.78, 0.7, 1], texture brick.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: score 34.6, name-sim 'The Skirvin Hilton' 5.4m, margin small over merged neighbour.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 79002010 Skirvin Hotel
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: score 34.6, name-sim 'The Skirvin Hilton' 5.4m, margin small over merged neighbour.
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1910-11 Skirvin Hotel, two 14-story sections (orig 10), brown Flemish-bond brick, marble/limestone base to 3rd floor, limestone belt at 10th, 11-12th brick with Corinthian limestone pilasters, elaborate cornice+balustrade, 14th penthouse/roof garden set back, three towers separated by full-height rounded bays, Ionic entry columns/canopies Broadway+Park. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 8cfd0492-c1d4-49ba-837d-ae31dd14ef3c v1, score 34.6, dist 5.4m, area 1500m2, sources ['OpenStreetMap'], evidence ['dist 5.4m'], margin 0.7 over next candidate. identity_held: score 34.6, name-sim 'The Skirvin Hilton' 5.4m, margin small over merged neighbour. Awaiting judge. Anchor = foot Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: score 34.6, name-sim 'The Skirvin Hilton' 5.4m, margin small over merged neighbour.
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1910-11 Skirvin Hotel, two 14-story sections (orig 10), brown Flemish-bond brick, marble/limestone base to 3rd floor, limestone belt at 10th, 11-12th brick with Corinthian limestone pilasters, elaborate cornice+balustrade, 14th penthouse/roof garden set back, three towers separated by full-height rounded bays, Ionic Stage-5 fix components: pilaster, reveals (evidence-supported: pilaster, reveals; unsupported/generic: none); triangles 12408->12420, bbox [72.9, 46.3, 29.8]->[72.9, 46.3, 29.8] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
