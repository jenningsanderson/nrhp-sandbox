---
nrhp_ref: '84002978'
name: Black Theater of Ardmore
state: oklahoma
county: carter
city: Ardmore
address: 536 E. Main St.
gers_id: 99a78845-906e-4b7b-aea3-33b747813f6a
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: REJECT nearest 37m2
  fragment; chosen 177m2 dist 33.9m vs nomination 34x62ft=196m2, long edge 16.6m.
  Identity_held: reassigned by size convergence, point offset SW.'
lon: -97.1234657
lat: 34.17027842
eave_height_m: 7.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002978.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002978.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002978
sculpt: sculpt.py
anchor:
  lon: -97.1234657
  lat: 34.17027842
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dee11bafe54758c093ee9d87c9154140a9a04731e54758c06e686f95cc154140e3f43f0ae84758c01a08b8d6cd15414018361488e84758c0aace0fc8ca154140dee11bafe54758c093ee9d87c9154140
  bbox:
  - -97.1235676
  - 34.1702127
  - -97.1233638
  - 34.1703442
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
    nearest 37m2 fragment; chosen 177m2 dist 33.9m vs nomination 34x62ft=196m2, long
    edge 16.6m. Identity_held: reassigned by size convergence, point offset SW.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002978 — Black Theater of Ardmore

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Black Theater of Ardmore: 34x62 ft two-story red brick, flat roof stepped parapet with raised central north parapet ~5ft, toothing/dentil frieze, double door gothic-arch lights + transoms, row of twelve fixed lights above, 1/1 sash windows, some bricked openings. Photos viewed.

## Match decision

Chosen GERS `99a78845-906e-4b7b-aea3-33b747813f6a` v4, score 6.1, dist 33.9 m,
area 176.7 m², sources Microsoft ML Buildings. REJECT nearest 37m2 fragment; chosen 177m2 dist 33.9m vs nomination 34x62ft=196m2, long edge 16.6m. Identity_held: reassigned by size convergence, point offset SW.
Anchor = footprint ring vertex-mean (-97.12346570, 34.17027842), never the NRHP point
(-97.12302658199997, 34.17042900900003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.7×16.6 m frame on footprint axes (u at 75.2°),
   roof/tower massing per nomination (flat).
2. Openings/features: 3-bay front / 4-bay sides, 2 floor(s),
   rect openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band with dentil/bracket course and raised front parapet; entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: identity_held: REJECT nearest 37m2 fragment; chosen 177m2 dist 33.9m vs nomination 34x62ft=196m2, long edge 16.6m. Identity_held: reassigned by size conver") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 7.2 m / total 8.4 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 84002978 Black Theater of Ardmore
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: REJECT nearest 37m2 fragment; chosen 177m2 dist 33.9m vs nomination 34x62ft=196m2, long edge 16.6m. Identity_held: reassigned by size convergence, point offset SW.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Black Theater of Ardmore: 34x62 ft two-story red brick, flat roof stepped parapet with raised central north parapet ~5ft, toothing/dentil frieze, double door gothic-arch lights + transoms, row of twelve fixed lights above, 1/1 sash windows, some bricked openings. Photos viewed. Model: 1. Massing: footprint-rooted 10.7×16.6 m frame on footprint axes (u at 75.2°), roof/tower massing per nomination (flat). 2. Openings/features: 3-bay front / 4-bay sides, 2 floor(s), rect openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as doc Match: score 6.1, dist 33.9 m, area 176.7 m², sources Microsoft ML Buildings. REJECT nearest 37m2 fragment; chosen 177m2 dist 33.9m vs nomination 34x62ft=196m2, long edge 16.6m. Identity_held: reassigned by size convergence, point offset SW. Anchor = footprint ring vertex-mean (-97.12346570, 34.17027842),  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: REJECT nearest 37m2 fragment; chosen 177m2 dist 33.9m vs nomination 34x62ft=196m2, long edge 16.6m. Identity_held: reassigned by size convergence, point offset SW.
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band with dentil/bracket course and raised front parapet; entry transom light and continuous sill band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
