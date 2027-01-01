---
nrhp_ref: '94000280'
name: Healdton Armory
state: oklahoma
county: carter
city: Healdton
address: Jct. of Fourth and Franklin Sts.
gers_id: d6e7fa48-9e46-4b54-92b7-573bfb703e94
overture_version: 4
status: finished
held_reason: null
lon: -97.4874956
lat: 34.23372403
eave_height_m: 6.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000280.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000280.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000280
sculpt: sculpt.py
anchor:
  lon: -97.4874956
  lat: 34.23372403
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001e311fb52e5f58c07fdf1a33e41d4140650e93ba2e5f58c020ac10a0f01d41401a756330355f58c04f30ad97f01d41405c36df2d355f58c0401f1b37eb1d4140028fb97c355f58c0401f1b37eb1d414079f0c979355f58c0af63b72ae41d41401e311fb52e5f58c07fdf1a33e41d4140
  bbox:
  - -97.4876396
  - 34.2335256
  - -97.4872258
  - 34.2339058
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000280 — Healdton Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Healdton Armory WPA 1935-36: 140x125 ft one-story red brick cast-concrete detail, south drill hall barrel roof, north flat-roof offices/garage, stepped castellated entry bay segmental arch, pilasters pediment caps, narrow vertical steel multi-light windows, vehicle doors west. Photos viewed.

## Match decision

Chosen GERS `d6e7fa48-9e46-4b54-92b7-573bfb703e94` v4, score 90.0, dist 0.0 m,
area 1562.1 m², sources Microsoft ML Buildings. Score 90.0 point-in margin 59.8, 1562m2 vs 140x125ft=1625m2. Identity confidence high.
Anchor = footprint ring vertex-mean (-97.48749560, 34.23372403), never the NRHP point
(-97.48727796499998, 34.23371349200005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 41.9×38.0 m frame on footprint axes (u at -89.8°),
   roof/tower massing per nomination (barrel).
2. Openings/features: 4-bay front / 6-bay sides, 1 floor(s),
   rect openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.

Heights eave 6.2 m / total 8.2 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 94000280 Healdton Armory
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Healdton Armory WPA 1935-36: 140x125 ft one-story red brick cast-concrete detail, south drill hall barrel roof, north flat-roof offices/garage, stepped castellated entry bay segmental arch, pilasters pediment caps, narrow vertical steel multi-light windows, vehicle doors west. Photos viewed. Model: 1. Massing: footprint-rooted 41.9×38.0 m frame on footprint axes (u at -89.8°), roof/tower massing per nomination (barrel). 2. Openings/features: 4-bay front / 6-bay sides, 1 floor(s), rect openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as  Match: score 90.0, dist 0.0 m, area 1562.1 m², sources Microsoft ML Buildings. Score 90.0 point-in margin 59.8, 1562m2 vs 140x125ft=1625m2. Identity confidence high. Anchor = footprint ring vertex-mean (-97.48749560, 34.23372403), never the NRHP point (-97.48727796499998, 34.23371349200005). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 6 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
