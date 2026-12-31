---
nrhp_ref: '15000142'
name: Girl Scout Little House
state: kansas
county: clark
city: Ashland
address: 448 W. 6th Ave.
gers_id: 71629fb6-6a7a-40a8-adfc-87dbadc4059e
overture_version: 4
status: finished
held_reason: null
lon: -99.7716717
lat: 37.1908374
eave_height_m: 2.9
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000142.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000142.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000142
sculpt: sculpt.py
anchor:
  lon: -99.7716717
  lat: 37.1908374
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000da0242eb61f158c0aa6add616e9842406db9443f64f158c08cf50d4c6e984240fc5c233864f158c0e06f6a566c98424069a620e461f158c0fee4396c6c984240da0242eb61f158c0aa6add616e984240
  bbox:
  - -99.7717436
  - 37.1908062
  - -99.7715998
  - 37.1908686
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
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

# 15000142 — Girl Scout Little House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1937 WPA one-story native-stone 20x40ft side-gable, faces south, green shingle roof, exposed rafter tails, 8 multi-light double-hung windows (2/side), limestone lintels/sills, battered exterior stone chimney centred on west gable, 3 doors (S centre, N opposite, E kitchen) each with bracketed shed hood, stepped stone wingwalls + inscribed stone at south entry. Photos in Text PDF viewed; Photos PDF not digitized.

## Match decision

Chosen GERS `71629fb6-6a7a-40a8-adfc-87dbadc4059e` v4, score 90.0, dist 0.0 m,
area 83.7 m², sources Microsoft ML Buildings.
score 90.0 point-in-footprint, margin 71.7, area 83.7m2; 12.8x6.9m fits 40x20ft plan.
Anchor = footprint ring vertex-mean (-99.7716717, 37.1908374), never the NRHP point
(-99.77168599999999, 37.19082700000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block/polygon on footprint axes (u east 12.4m, v north 6.6m, front (south) at v0; anchor footprint vertex-mean.), roof/parapet massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos as documented above.
3. Refinement: cornices/parapets/pilasters, chimneys, porch/awning/marquee/sign panels as documented; lettering not modelled.

Palette wall [0.45, 0.36, 0.28, 1] / roof [0.32, 0.42, 0.36, 1] / accent [0.16, 0.18, 0.17, 1], texture stone.
Heights eave 2.9 m / total 5.6 m. Eave 2.9m/ridge 5.0m/chimney 5.6m from photo proportion vs 2.25m door; no Overture height used.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the documented
rhythm. Mapillary not used — nomination text/photos (or KSHS nomination where NPS not digitized) were sufficient.

## Judge reviews

# Judge — 15000142 Girl Scout Little House

Independent judge (not sculptor). Evidence: nomination Section 7 + photos from sculptor cache (cache-ks2-3 / cache-ks2-9), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette check. Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/4/4/3/4 = 3.8
Verdict: PASS
Largest discrepancy: roof pitch/overhang is steeper and larger than the modest green shingle roof in photos; stone palette is uniform brown without native-stone variation
footprintProblem: none

Critique: One-story 20x40 ft side-gable stone house, south centre door with hood/wingwalls/inscribed stone, two windows per long side, east gable windows + kitchen door with shed hood, battered west chimney and green roof match Text-PDF photos. Openings regular, no invented dormers/chimneys. Footprint 12.8x6.9 m fits plan, point-in-footprint. Minor: exposed rafter tails only suggested by eave band; west gable windows may be invented (chimney wall).

Regression/detail check: window regularity and bay rhythm checked against photos; silhouette details (chimneys, dormers, porch/tower/hoods, signage/lettering not modelled) checked — see critique. No complexity added without evidence noted beyond items flagged above.
