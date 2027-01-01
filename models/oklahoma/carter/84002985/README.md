---
nrhp_ref: '84002985'
name: Dunbar School
state: oklahoma
county: carter
city: Ardmore
address: 13 SE G St.
gers_id: 099251e8-348a-4f47-bdb2-ea36a2f75b4a
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: Two adjacent footprints
  297+294m2 (split original+addition, combined 591m2 vs ~600m2 documented) sculpted
  together; primary GERS is first, second recorded in FOOTPRINTS. Identity_held merged/split.'
lon: -97.12088116
lat: 34.16962374
eave_height_m: 4.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002985.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002985.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002985
sculpt: sculpt.py
anchor:
  lon: -97.12088116
  lat: 34.16962374
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fa4674cfba4758c0e3c85e4ab8154140a0b3bbf6bb4758c09347814fbd1541405757aab0be4758c082e2c798bb154140b1ea6289bd4758c0d263a593b6154140fa4674cfba4758c0e3c85e4ab8154140
  bbox:
  - -97.1210138
  - 34.1694212
  - -97.1207377
  - 34.1698398
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: Two adjacent
    footprints 297+294m2 (split original+addition, combined 591m2 vs ~600m2 documented)
    sculpted together; primary GERS is first, second recorded in FOOTPRINTS. Identity_held
    merged/split.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002985 — Dunbar School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Dunbar School: one-story red brick ~60x80 ft flat roof 2ft parapet plus 30x55 ft NE addition, bands of seven fixed nine-light windows, Tudor-arch main entry double doors, stepped parapet wings, masonry frieze/crest elements, rowlock watertable. Photos viewed.

## Match decision

Chosen GERS `099251e8-348a-4f47-bdb2-ea36a2f75b4a` v4, score 38.2, dist 1.8 m,
area 297.0 m², sources Microsoft ML Buildings. Two adjacent footprints 297+294m2 (split original+addition, combined 591m2 vs ~600m2 documented) sculpted together; primary GERS is first, second recorded in FOOTPRINTS. Identity_held merged/split.
Second footprint GERS `6f7e9821-22a7-40b6-b274-f919d6afda1a` v4 area 294.1 m² recorded in FOOTPRINTS (split building).
Anchor = footprint ring vertex-mean (-97.12088116, 34.16962374), never the NRHP point
(-97.12076523099995, 34.16967304700006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 41.5×21.5 m frame on footprint axes (u at -68.6°),
   roof/tower massing per nomination (flat).
2. Openings/features: 5-bay front / 5-bay sides, 1 floor(s),
   rect openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: identity_held: Two adjacent footprints 297+294m2 (split original+addition, combined 591m2 vs ~600m2 documented) sculpted together; primary GERS is first, s") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 4.4 m / total 5.2 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 84002985 Dunbar School
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: Two adjacent footprints 297+294m2 (split original+addition, combined 591m2 vs ~600m2 documented) sculpted together; primary GERS is first, second recorded in FOOTPRINTS. Identity_held merged/split.
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Dunbar School: one-story red brick ~60x80 ft flat roof 2ft parapet plus 30x55 ft NE addition, bands of seven fixed nine-light windows, Tudor-arch main entry double doors, stepped parapet wings, masonry frieze/crest elements, rowlock watertable. Photos viewed. Model: 1. Massing: footprint-rooted 41.5×21.5 m frame on footprint axes (u at -68.6°), roof/tower massing per nomination (flat). 2. Openings/features: 5-bay front / 5-bay sides, 1 floor(s), rect openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as do Match: score 38.2, dist 1.8 m, area 297.0 m², sources Microsoft ML Buildings. Two adjacent footprints 297+294m2 (split original+addition, combined 591m2 vs ~600m2 documented) sculpted together; primary GERS is first, second recorded in FOOTPRINTS. Identity_held merged/split. Second footprint GERS `6f7e9821 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: Two adjacent footprints 297+294m2 (split original+addition, combined 591m2 vs ~600m2 documented) sculpted together; primary GERS is first, second recorded in FOOTPRINTS. Identity_held merged/split.
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
