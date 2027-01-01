---
nrhp_ref: '79001990'
name: First Presbyterian Church of Lawton
state: oklahoma
county: comanche
city: Lawton
address: 8th St. and D Ave.
gers_id: cc1facad-91dc-4ae6-8624-9f7470968cd8
overture_version: 4
status: finished
held_reason: null
lon: -98.39979894999999
lat: 34.60367241666666
eave_height_m: 6.0
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001990.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001990.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001990
sculpt: sculpt.py
anchor:
  lon: -98.39979894999999
  lat: 34.60367241666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000083609f4a979958c0f5c3639a444d4140e8e390c3969958c09bc019a1444d414042d0d1aa969958c0e56a1aca3f4d414007a74fbc949958c0805df2e43f4d41405aeac5f5949958c0e6cfb7054b4d41406530eb6a979958c00f2153e34a4d414083609f4a979958c0f5c3639a444d4140
  bbox:
  - -98.3998668
  - 34.6035092
  - -98.3997031
  - 34.603852
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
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

# 79001990 — First Presbyterian Church of Lawton

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

First Presbyterian 1902 one-story brick Gothic sanctuary c.41x125 ft, cut-stone foundation, red brick, corner/side buttresses 9ft8, arched stained-glass windows stone sills, large arched north window with diamond side windows, steep cedar-shingle gable roof with two dormers, gable cross ornament, offset west entry gable+hip covered doorway, 1946 two-story brick addition hip roof rectangular windows. Section 7 read; Photos viewed.

## Match decision

score 90 point-in-footprint, margin 75.1; 468.4m2; identity confident (sanctuary+addition footprint).
Chosen GERS `cc1facad-91dc-4ae6-8624-9f7470968cd8` v4, score 90.0, dist 0.0 m,
area 468.4 m², sources ['Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-98.39979894999999, 34.60367241666666), never the NRHP point [-98.39978872699999, 34.60373958100007].

## Model / stages / palette / heights

1. Massing: exact Overture footprint prism, 37.57×13.76 m on footprint axes (u at 91.9°,
   front at +v), documented roof form.
2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos.
3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs
   as documented; lettering not modelled.

Heights eave 6.0 m / total 11.5 m from nomination form, story count and photo
proportion. Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or text-led where
labelled) were the evidence base.

## Judge reviews

# Judge — 79001990 First Presbyterian Church of Lawton
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: sanctuary/addition volumes not separately footprinted, steep gable over whole footprint approximates sanctuary
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: First Presbyterian 1902 one-story brick Gothic sanctuary c.41x125 ft, cut-stone foundation, red brick, corner/side buttresses 9ft8, arched stained-glass windows stone sills, large arched north window with diamond side windows, steep cedar-shingle gable roof with two dormers, gable cross ornament, offset west entry gable+hip covered doorway, 1946 two-story brick addition hip roof rectangular windows. Section 7 read; P Model: 1. Massing: exact Overture footprint prism, 37.57×13.76 m on footprint axes (u at 91.9°, front at +v), documented roof form. 2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos. 3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs as documented; lettering Match: score 90 point-in-footprint, margin 75.1; 468.4m2; identity confident (sanctuary+addition footprint). score 90.0, dist 0.0 m, area 468.4 m², sources ['Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean (-98.39979894999999, 34.60367241666666),  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (7 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
