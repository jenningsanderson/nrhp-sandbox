---
nrhp_ref: '01000071'
name: Bizzell Library, University of Oklahoma
state: oklahoma
county: cleveland
city: Norman
address: 401 W. Brooks St.
gers_id: 31ad1331-3b67-4d41-a093-db81a313eeb6
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: Named ''Bizzell
  Memorial Library'' 5771m2 dist 20.7m margin 17.8; large footprint includes additions
  per nomination boundary. Identity_held name/size convergence (score<34).'
lon: -97.44601246
lat: 35.20804612
eave_height_m: 11.0
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000071.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000071.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000071
sculpt: sculpt.py
anchor:
  lon: -97.44601246
  lat: 35.20804612
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002400000057ddd90d915c58c061b9ef62ab9a4140fcea60b3925c58c061b9ef62ab9a4140fcea60b3925c58c0b67b03dda89a41407f53b362935c58c0b67b03dda89a41407f53b362935c58c0e26eb5f3a29a41407f53b362935c58c06893c3279d9a4140fcea60b3925c58c06893c3279d9a4140fcea60b3925c58c0c9d57e219a9a4140ec01a9038f5c58c0c9d57e219a9a41403a4668ba8d5c58c0c9d57e219a9a41403a4668ba8d5c58c06893c3279d9a414053b9e4138d5c58c06893c3279d9a414053b9e4138d5c58c05c6f40f09d9a414071c1be428b5c58c05c6f40f09d9a414071c1be428b5c58c0c9d57e219a9a4140531b41cf8b5c58c0c9d57e219a9a4140531b41cf8b5c58c083352960969a4140156f0965865c58c0242df070969a414077a38ff9805c58c083352960969a414077a38ff9805c58c0c9d57e219a9a4140ed8ed662815c58c0c9d57e219a9a4140ed8ed662815c58c05c6f40f09d9a41400c660234805c58c05c6f40f09d9a4140dc291dac7f5c58c05c6f40f09d9a4140dc291dac7f5c58c049a2f20a9f9a4140dc291dac7f5c58c075eed176a79a414041f2cea18c5c58c075eed176a79a414041f2cea18c5c58c09f5912a0a69a414053b9e4138d5c58c09f5912a0a69a414053b9e4138d5c58c0b67b03dda89a41403a4668ba8d5c58c0b67b03dda89a41403a4668ba8d5c58c061b9ef62ab9a4140402e162b8f5c58c061b9ef62ab9a4140402e162b8f5c58c055956c2bac9a414057ddd90d915c58c055956c2bac9a414057ddd90d915c58c061b9ef62ab9a4140
  bbox:
  - -97.4464957
  - 35.2077141
  - -97.4452925
  - 35.2083792
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: Named ''Bizzell
    Memorial Library'' 5771m2 dist 20.7m margin 17.8; large footprint includes additions
    per nomination boundary. Identity_held name/size convergence (score<34).'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000071 — Bizzell Library, University of Oklahoma

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Bizzell Library OU: Collegiate Gothic red brick/stone, rectangular, low tiled mansard roof crenelated molding, south facade 13 bays, central battlement Tudor-arch entry angular turret towers gargoyles/niches, perpendicular tracery windows, side elevations four bays corner turrets two-story bay windows shaped parapet gables. Boundary includes additions. Photos viewed.

## Match decision

Chosen GERS `31ad1331-3b67-4d41-a093-db81a313eeb6` v2, score 19.3, dist 20.7 m,
area 5771.2 m², sources OpenStreetMap, Microsoft ML Buildings. Named 'Bizzell Memorial Library' 5771m2 dist 20.7m margin 17.8; large footprint includes additions per nomination boundary. Identity_held name/size convergence (score<34).
Anchor = footprint ring vertex-mean (-97.44601246, 35.20804612), never the NRHP point
(-97.44603755099996, 35.20752671100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 109.4×73.5 m frame on footprint axes (u at 0.0°),
   roof/tower massing per nomination (hip).
2. Openings/features: 13-bay front / 4-bay sides, 2 floor(s),
   gothic openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: identity_held: Named 'Bizzell Memorial Library' 5771m2 dist 20.7m margin 17.8; large footprint includes additions per nomination boundary. Identity_held na") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 11.0 m / total 13.5 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 01000071 Bizzell Library, University of Oklahoma
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: Named 'Bizzell Memorial Library' 5771m2 dist 20.7m margin 17.8; large footprint includes additions per nomination boundary. Identity_held name/size convergence (score<34).
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Bizzell Library OU: Collegiate Gothic red brick/stone, rectangular, low tiled mansard roof crenelated molding, south facade 13 bays, central battlement Tudor-arch entry angular turret towers gargoyles/niches, perpendicular tracery windows, side elevations four bays corner turrets two-story bay windows shaped parapet gables. Boundary includes additions. Photos viewed. Model: 1. Massing: footprint-rooted 109.4×73.5 m frame on footprint axes (u at 0.0°), roof/tower massing per nomination (hip). 2. Openings/features: 13-bay front / 4-bay sides, 2 floor(s), gothic openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as d Match: score 19.3, dist 20.7 m, area 5771.2 m², sources OpenStreetMap, Microsoft ML Buildings. Named 'Bizzell Memorial Library' 5771m2 dist 20.7m margin 17.8; large footprint includes additions per nomination boundary. Identity_held name/size convergence (score<34). Anchor = footprint ring vertex-mean (-97 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: Named 'Bizzell Memorial Library' 5771m2 dist 20.7m margin 17.8; large footprint includes additions per nomination boundary. Identity_held name/size convergence (score<34).
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
