---
nrhp_ref: '78002227'
name: Sooner Theater Building
state: oklahoma
county: cleveland
city: Norman
address: 101 E. Main St.
gers_id: c71c1252-ec84-4ed1-9641-19be90cfc1e6
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: REJECT point-in
  281m2 fragment; chosen named ''Sooner Theatre'' 712m2 dist 5.5m vs 50x140ft=650m2.
  Identity_held reassigned by name/size.'
lon: -97.44324711
lat: 35.22124659
eave_height_m: 11.0
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002227.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002227.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002227
sculpt: sculpt.py
anchor:
  lon: -97.44324711
  lat: 35.22124659
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000cfbc1c765f5c58c04359f8fa5a9c414069d43208625c58c0fcb26ac6589c4140a612f9895e5c58c0439e6eea4d9c4140172aff5a5e5c58c00eb9beb44d9c4140e2a6abe05c5c58c0f6a402dd4d9c41408f7ddaf25b5c58c0d7570d784f9c414060e234e95b5c58c0b99a86f24f9c4140cfbc1c765f5c58c04359f8fa5a9c4140
  bbox:
  - -97.4434834
  - 35.2211214
  - -97.4431098
  - 35.2215265
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: REJECT
    point-in 281m2 fragment; chosen named ''Sooner Theatre'' 712m2 dist 5.5m vs 50x140ft=650m2.
    Identity_held reassigned by name/size.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002227 — Sooner Theater Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Sooner Theater: three-story brick/tile, 50 ft Main St front stretching 140 ft north, stage house loft ~47 ft, Spanish tile/stone facade, marquee, stained-glass second-floor windows, tile false-front first floor. Photos viewed.

## Match decision

Chosen GERS `c71c1252-ec84-4ed1-9641-19be90cfc1e6` v2, score 52.0, dist 5.5 m,
area 712.1 m², sources OpenStreetMap. REJECT point-in 281m2 fragment; chosen named 'Sooner Theatre' 712m2 dist 5.5m vs 50x140ft=650m2. Identity_held reassigned by name/size.
Anchor = footprint ring vertex-mean (-97.44324711, 35.22124659), never the NRHP point
(-97.44314039799997, 35.221344516000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.1×45.9 m frame on footprint axes (u at 27.9°),
   roof/tower massing per nomination (flat).
2. Openings/features: 3-bay front / 8-bay sides, 3 floor(s),
   arch openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("identity/footprint held: identity_held: REJECT point-in 281m2 fragment; chosen named 'Sooner Theatre' 712m2 dist 5.5m vs 50x140ft=650m2. Identity_held reassigned by name/size.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 11.0 m / total 14.5 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 78002227 Sooner Theater Building
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: REJECT point-in 281m2 fragment; chosen named 'Sooner Theatre' 712m2 dist 5.5m vs 50x140ft=650m2. Identity_held reassigned by name/size.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Sooner Theater: three-story brick/tile, 50 ft Main St front stretching 140 ft north, stage house loft ~47 ft, Spanish tile/stone facade, marquee, stained-glass second-floor windows, tile false-front first floor. Photos viewed. Model: 1. Massing: footprint-rooted 16.1×45.9 m frame on footprint axes (u at 27.9°), roof/tower massing per nomination (flat). 2. Openings/features: 3-bay front / 8-bay sides, 3 floor(s), arch openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as doc Match: score 52.0, dist 5.5 m, area 712.1 m², sources OpenStreetMap. REJECT point-in 281m2 fragment; chosen named 'Sooner Theatre' 712m2 dist 5.5m vs 50x140ft=650m2. Identity_held reassigned by name/size. Anchor = footprint ring vertex-mean (-97.44324711, 35.22124659), never the NRHP point (-97.44314039799 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 win calls, 7 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: REJECT point-in 281m2 fragment; chosen named 'Sooner Theatre' 712m2 dist 5.5m vs 50x140ft=650m2. Identity_held reassigned by name/size.
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
