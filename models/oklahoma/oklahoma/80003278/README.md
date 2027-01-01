---
nrhp_ref: '80003278'
name: Tuton's Drugstore
state: oklahoma
county: oklahoma
city: Arcadia
address: 1st and Main Sts.
gers_id: aa5ff3a1-044c-44f3-b79b-d3681125dc64
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: point-nearest footprint only 63m2 (partial);
  modelled full 25x70ft at NRHP point. Awaiting judge.'
lon: -97.3253785
lat: 35.6633043
eave_height_m: 7.4
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003278.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003278.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003278
sculpt: sculpt.py
anchor:
  lon: -97.3253785
  lat: 35.6633043
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003b42bc64d25458c06b346f8be8d441408ec7b19ad35458c095b31c8de8d44140ede6f39bd35458c0679714c4e5d441409a61fe65d25458c03d1867c2e5d441403b42bc64d25458c06b346f8be8d44140
  bbox:
  - -97.3254156
  - 35.6632617
  - -97.3253414
  - 35.6633469
publishable: false
footprint_problem: none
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
    noted, iteration continues; identity_held: point-nearest footprint only 63m2 (partial);
    modelled full 25x70ft at NRHP point. Awaiting judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003278 — Tuton's Drugstore

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1917 Tuton's Drugstore, two-story sandstone territorial commercial 25x70ft, symmetrical lower floor arched doorways SE corner + larger arched windows, repeated western south half, rectangular window row south, two arched second-floor east windows, keystoned voussoirs, wood stair west end to apartment.

Cache: `cache-ok7-5/80003278-Text.pdf` + `80003278-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS aa5ff3a1-044c-44f3-b79b-d3681125dc64 v4, score 38.4, dist 1.6m, area 63m2, sources ['Microsoft ML Buildings'], evidence ['dist 1.6m'], margin 27.9 over next candidate. identity_held: point-nearest footprint only 63m2 (partial); modelled full 25x70ft at NRHP point. Awaiting judge.
Anchor = footprint ring vertex-mean (-97.32537850, 35.66330430), never the NRHP point
(-97.32540875199999, 35.66324707000007). Model frame u at 89.8°, model 21.3×7.6 m
centred (-6.3, 2.7) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 7.4 m / total 8.1 m from nomination
stories/dimensions and photo proportion. Wall [0.68, 0.5, 0.38, 1], roof
[0.42, 0.4, 0.38, 1], accent [0.8, 0.72, 0.6, 1], texture stone.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): documented arched openings aligned on the front face; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: point-nearest footprint only 63m2 (partial); modelled full 25x70ft at NRHP point.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80003278 Tuton's Drugstore
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: point-nearest footprint only 63m2 (partial); modelled full 25x70ft at NRHP point.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1917 Tuton's Drugstore, two-story sandstone territorial commercial 25x70ft, symmetrical lower floor arched doorways SE corner + larger arched windows, repeated western south half, rectangular window row south, two arched second-floor east windows, keystoned voussoirs, wood stair west end to apartment. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS aa5ff3a1-044c-44f3-b79b-d3681125dc64 v4, score 38.4, dist 1.6m, area 63m2, sources ['Microsoft ML Buildings'], evidence ['dist 1.6m'], margin 27.9 over next candidate. identity_held: point-nearest footprint only 63m2 (partial); modelled full 25x70ft at NRHP point. Awaiting judge. Anchor  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: point-nearest footprint only 63m2 (partial); modelled full 25x70ft at NRHP point.
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1917 Tuton's Drugstore, two-story sandstone territorial commercial 25x70ft, symmetrical lower floor arched doorways SE corner + larger arched windows, repeated western south half, rectangular window row south, two arched second-floor east windows, keystoned voussoirs, wood stair west end to apartment. Cache: Stage-5 fix components: arches, steps (evidence-supported: arches, steps; unsupported/generic: none); triangles 1052->1162, bbox [7.9, 7.4, 23.2]->[8.8, 7.4, 23.2] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
