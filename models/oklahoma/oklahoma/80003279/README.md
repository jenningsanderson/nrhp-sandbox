---
nrhp_ref: '80003279'
name: Citizens State Bank
state: oklahoma
county: oklahoma
city: Edmond
address: 102 S. Broadway
gers_id: 2bb70fa7-0365-4a24-9b93-23117f2a1273
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: point-in-footprint but footprint merged downtown
  block 2455m2; modelled 25x80ft bank at NRHP point. Awaiting judge.'
lon: -97.480968
lat: 35.65388211
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003279.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003279.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003279
sculpt: sculpt.py
anchor:
  lon: -97.480968
  lat: 35.65388211
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e00000036e103e0c45e58c0d7be805eb8d34140265de96bcc5e58c048fe60e0b9d341403e29eed3cc5e58c048742a74b9d341402585c31cce5e58c0fed1dcafa7d34140eee64e55c65e58c09fcfdb33a6d3414024cf9ac4c55e58c0a7e9b303aed341402efeb627c85e58c077ef4d78aed34140a631b500c85e58c08ee32c91b0d34140770f75c4c65e58c0b201c754b0d3414029a3db5cc65e58c0267ca5e2b5d341406a4716d5c75e58c026d8c92ab6d34140b82979d0c75e58c0ea77616bb6d3414024e93f10c55e58c0d37d4adfb5d3414036e103e0c45e58c0d7be805eb8d34140
  bbox:
  - -97.4813301
  - 35.6535096
  - -97.4807663
  - 35.65411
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
    noted, iteration continues; identity_held: point-in-footprint but footprint merged
    downtown block 2455m2; modelled 25x80ft bank at NRHP point. Awaiting judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003279 — Citizens State Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Citizens State Bank, Edmond: red sandstone two-story territorial commercial 25x80ft, beveled corner, arched openings, contrasting sandstone lintels, repetitive arched facade. 102 S Broadway.

Cache: `cache-ok7-5/80003279-Text.pdf` + `80003279-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 2bb70fa7-0365-4a24-9b93-23117f2a1273 v2, score 90.0, dist 0.0m, area 2455m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 85.7 over next candidate. identity_held: point-in-footprint but footprint merged downtown block 2455m2; modelled 25x80ft bank at NRHP point. Awaiting judge.
Anchor = footprint ring vertex-mean (-97.48096800, 35.65388211), never the NRHP point
(-97.48118421099997, 35.65399655500005). Model frame u at 83.3°, model 7.6×24.4 m
centred (10.3, 20.9) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 8.2 m / total 9.0 m from nomination
stories/dimensions and photo proportion. Wall [0.62, 0.4, 0.32, 1], roof
[0.42, 0.4, 0.38, 1], accent [0.82, 0.74, 0.62, 1], texture stone.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): sill band and central arched opening aligned on front face; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: point-in-footprint but footprint merged downtown block 2455m2; modelled 25x80ft bank at NRHP point.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80003279 Citizens State Bank
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: point-in-footprint but footprint merged downtown block 2455m2; modelled 25x80ft bank at NRHP point.
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Citizens State Bank, Edmond: red sandstone two-story territorial commercial 25x80ft, beveled corner, arched openings, contrasting sandstone lintels, repetitive arched facade. 102 S Broadway. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 2bb70fa7-0365-4a24-9b93-23117f2a1273 v2, score 90.0, dist 0.0m, area 2455m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 85.7 over next candidate. identity_held: point-in-footprint but footprint merged downtown block 2455m2; m Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: point-in-footprint but footprint merged downtown block 2455m2; modelled 25x80ft bank at NRHP point.
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Citizens State Bank, Edmond: red sandstone two-story territorial commercial 25x80ft, beveled corner, arched openings, contrasting sandstone lintels, repetitive arched facade. 102 S Broadway. Cache: `cache-ok7-5/80003279-Text.pdf` + `80003279-Photos.pdf` (sequential fetch, no 429). Mapillary not used. Citizens State Stage-5 fix components: arch, reveals (evidence-supported: arch, reveals; unsupported/generic: none); triangles 1200->1244, bbox [25.2, 8.2, 10.5]->[25.2, 8.2, 10.5] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
