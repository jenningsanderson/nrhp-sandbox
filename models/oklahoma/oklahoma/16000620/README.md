---
nrhp_ref: '16000620'
name: Lincoln Park Bathhouse
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 2000 Remington Place
gers_id: b5eea38c-e53c-4948-81e4-ffe83ad58e95
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.47085241
lat: 35.51899262
eave_height_m: 4.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000620.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000620.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000620
sculpt: sculpt.py
anchor:
  lon: -97.47085241
  lat: 35.51899262
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001000000083972a62225e58c0b2e611ed74c2414065ee10b5235e58c06b0c3a2174c241405974a1a8225e58c0c77d50bc6fc241404d220c4d235e58c056664aeb6fc2414047342669235e58c0039c397f6ec24140e82bed79235e58c06fc8f5a56dc24140d692e92b235e58c00f92aa926dc241402f4e7cb5235e58c0360aa41f68c24140e2fb8799225e58c066321ccf67c241407d361724225e58c0698187b36cc24140ef50b92e215e58c0632074756cc24140607fc811215e58c033688de66dc24140e906af02215e58c0804754a86ec24140fbe4cd86215e58c0c136e2c96ec24140a29c6857215e58c0e4aa686270c2414083972a62225e58c0b2e611ed74c24140
  bbox:
  - -97.4709295
  - 35.518793
  - -97.4707648
  - 35.5191933
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000620 — Lincoln Park Bathhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1935 CCC Lincoln Park Bathhouse, rusticated stone+wood, one-story with two-story tower, side-gable main roof + pyramidal middle/tower, exposed rafter tails, centre section with gable-front arched entry, angled one-story wings north and southwest. Nomination photo viewed: red stone, steep shingle hip/gable.

Cache: `cache-ok7-5/16000620-Text.pdf` + `16000620-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS b5eea38c-e53c-4948-81e4-ffe83ad58e95 v1, score 90.0, dist 0.0m, area 355m2, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m'], margin 69.1 over next candidate. awaiting judge; angled wings approximated by footprint prism
Anchor = footprint ring vertex-mean (-97.47085241, 35.51899262), never the NRHP point
(-97.47084999999998, 35.51900600000005). Model frame u at 80.8°, model 43.9×17.9 m
centred (0.0, 1.0) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 4.4 m / total 8.6 m from nomination
stories/dimensions and photo proportion. Wall [0.55, 0.38, 0.28, 1], roof
[0.35, 0.32, 0.28, 1], accent [0.45, 0.32, 0.22, 1], texture stone.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; sill band and central arched opening aligned on front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: broken flat roof with floating posts/windows; bathhouse wings/tower weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 16000620 Lincoln Park Bathhouse
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2.5/2.5/2.5/3.5/4 = 3.00
Verdict: HELD
Largest discrepancy: render: broken flat roof with floating posts/windows; bathhouse wings/tower weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1935 CCC Lincoln Park Bathhouse, rusticated stone+wood, one-story with two-story tower, side-gable main roof + pyramidal middle/tower, exposed rafter tails, centre section with gable-front arched entry, angled one-story wings north and southwest. Nomination photo viewed: red stone, steep shingle hip/gable. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS b5eea38c-e53c-4948-81e4-ffe83ad58e95 v1, score 90.0, dist 0.0m, area 355m2, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m'], margin 69.1 over next candidate. awaiting judge; angled wings approximated by footprint prism Anchor = footprint ring vertex-mean (-97.4708 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: broken flat roof with floating posts/windows; bathhouse wings/tower weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1935 CCC Lincoln Park Bathhouse, rusticated stone+wood, one-story with two-story tower, side-gable main roof + pyramidal middle/tower, exposed rafter tails, centre section with gable-front arched entry, angled one-story wings north and southwest. Nomination photo viewed: red stone, steep shingle hip/gable. Cache: Stage-5 fix components: tower, arch, pilaster, transom_sill (evidence-supported: tower, arch; unsupported/generic: pilaster, transom_sill); triangles 486->574, bbox [24.1, 8.6, 45.6]->[24.3, 8.6, 45.6] m. Credit given only for: massing, openings. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
