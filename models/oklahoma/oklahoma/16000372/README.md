---
nrhp_ref: '16000372'
name: Electric Transformer House
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 2412 N. Olie Ave.
gers_id: 615e206d-be6b-444a-8584-9743b609e5d0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.52856623
lat: 35.49386105
eave_height_m: 5.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000372.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000372.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000372
sculpt: sculpt.py
anchor:
  lon: -97.52856623
  lat: 35.49386105
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000bbb8333d36158c036960bf038bf4140abc31be3d46158c03c9bfae538bf41404688e1d9d46158c01beb2cc434bf41402f1e392dd36158c0c7ecd1c034bf41400bbb8333d36158c036960bf038bf4140
  bbox:
  - -97.5286186
  - 35.4937974
  - -97.5285142
  - 35.4939251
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

# 16000372 — Electric Transformer House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1911 Electric Transformer House, rectangular one-story medium-brown brick, flat roof/parapet, about 45x30ft, concrete floors/roof, Classical Revival, east side of Olie Ave. Nomination photo viewed: tall brick box, raised basement, small vents, red doors/ladder.

Cache: `cache-ok7-5/16000372-Text.pdf` + `16000372-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 615e206d-be6b-444a-8584-9743b609e5d0 v2, score 90.0, dist 0.0m, area 130m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 68.1 over next candidate. awaiting judge
Anchor = footprint ring vertex-mean (-97.52856623, 35.49386105), never the NRHP point
(-97.52856299999996, 35.493869000000075). Model frame u at -89.4°, model 14.1×9.3 m
centred (0.0, -0.0) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 5.2 m / total 5.6 m from nomination
stories/dimensions and photo proportion. Wall [0.45, 0.3, 0.24, 1], roof
[0.42, 0.4, 0.38, 1], accent [0.75, 0.72, 0.66, 1], texture brick.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 16000372 Electric Transformer House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1911 Electric Transformer House, rectangular one-story medium-brown brick, flat roof/parapet, about 45x30ft, concrete floors/roof, Classical Revival, east side of Olie Ave. Nomination photo viewed: tall brick box, raised basement, small vents, red doors/ladder. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 615e206d-be6b-444a-8584-9743b609e5d0 v2, score 90.0, dist 0.0m, area 130m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 68.1 over next candidate. awaiting judge Anchor = footprint ring vertex-mean (-97.52856623, 35.49386105),  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1911 Electric Transformer House, rectangular one-story medium-brown brick, flat roof/parapet, about 45x30ft, concrete floors/roof, Classical Revival, east side of Olie Ave. Nomination photo viewed: tall brick box, raised basement, small vents, red doors/ladder. Cache: `cache-ok7-5/16000372-Text.pdf` + Stage-5 fix components: parapet (evidence-supported: parapet; unsupported/generic: none); triangles 412->416, bbox [9.6, 5.2, 14.4]->[9.7, 5.5, 14.4] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
