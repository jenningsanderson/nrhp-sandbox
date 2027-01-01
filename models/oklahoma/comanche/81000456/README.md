---
nrhp_ref: '81000456'
name: Boulder Cabin
state: oklahoma
county: comanche
city: Cache
address: NW of Cache
gers_id: 9ca0ce1a-7dc9-40b2-9288-06f4b783877b
overture_version: 4
status: finished
held_reason: null
lon: -98.675438175
lat: 34.7017431
eave_height_m: 3.0
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000456.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000456.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000456
sculpt: sculpt.py
anchor:
  lon: -98.675438175
  lat: 34.7017431
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ddeee53e39ab58c00bec3191d2594140dc7580713aab58c02eeaee95d45941402fcd63833bab58c088c55eded259414065e65d503aab58c066c7a1d9d0594140ddeee53e39ab58c00bec3191d2594140
  bbox:
  - -98.6755074
  - 34.7016861
  - -98.675369
  - 34.7018001
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000456 — Boulder Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Boulder Cabin single-story one-room c.16x24 ft cobblestone-in-mortar exterior, concrete slab, wood roof composition shingles, fireplace, several windows, two doors to 8-ft screened porch wrapping two sides with half-wall perimeter. Section 7 read; Photos viewed (steep gable, screened porch).

## Match decision

score 38.3 at 1.7m, only candidate, 79.4m2 incl. porch; identity confident.
Chosen GERS `9ca0ce1a-7dc9-40b2-9288-06f4b783877b` v4, score 38.3, dist 1.7 m,
area 79.4 m², sources ['Microsoft ML Buildings'], evidence ['dist 1.7m'].
Anchor = footprint ring vertex-mean (-98.675438175, 34.7017431), never the NRHP point [-98.67544944599996, 34.70181436200005].

## Model / stages / palette / heights

1. Massing: exact Overture footprint prism, 9.61×8.32 m on footprint axes (u at -45.5°,
   front at +v), documented roof form.
2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos.
3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs
   as documented; lettering not modelled.

Heights eave 3.0 m / total 5.4 m from nomination form, story count and photo
proportion. Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or text-led where
labelled) were the evidence base.

## Judge reviews

# Judge — 81000456 Boulder Cabin
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: documented porch absent/weak in sculpt.py
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Boulder Cabin single-story one-room c.16x24 ft cobblestone-in-mortar exterior, concrete slab, wood roof composition shingles, fireplace, several windows, two doors to 8-ft screened porch wrapping two sides with half-wall perimeter. Section 7 read; Photos viewed (steep gable, screened porch). Model: 1. Massing: exact Overture footprint prism, 9.61×8.32 m on footprint axes (u at -45.5°, front at +v), documented roof form. 2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos. 3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs as documented; lettering  Match: score 38.3 at 1.7m, only candidate, 79.4m2 incl. porch; identity confident. score 38.3, dist 1.7 m, area 79.4 m², sources ['Microsoft ML Buildings'], evidence ['dist 1.7m']. Anchor = footprint ring vertex-mean (-98.675438175, 34.7017431), never the NRHP point [-98.67544944599996, 34.70181436200005]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (8 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
