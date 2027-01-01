---
nrhp_ref: '85001759'
name: Lac qui Parle County Courthouse
state: minnesota
county: lac_qui_parle
city: Madison
address: 600 6th St.
gers_id: a98a55f7-0058-4156-be8d-d50d730a3276
overture_version: 4
status: finished
held_reason: null
lon: -96.19314418
lat: 45.01507125
eave_height_m: 10.5
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001759.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001759.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001759
sculpt: sculpt.py
anchor:
  lon: -96.19314418
  lat: 45.01507125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000054a7a89f5c0c58c07bef1417ec814640f487669e5c0c58c07b4b395fec81464026a8e15b580c58c0935ff536ec8146403ed3a645580c58c06d01a1f5f0814640db1f8370600c58c0eadacd42f1814640ec736b88600c58c07b1d273bec81464054a7a89f5c0c58c07bef1417ec814640
  bbox:
  - -96.1933919
  - 45.0150174
  - -96.1928877
  - 45.0151752
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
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

# 85001759 — Lac qui Parle County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless labelled text-only)

1899 Victorian Romanesque courthouse, symmetrical nine-bay facade, hipped asphalt-shingle roof, central clock/bell tower with steep pyramidal spire and arched belfry, projecting gables at outer bays, small gabled dormers above 3rd/7th bays, round-arched second-story windows, rectangular first-story windows, stone sills/beltcourses, recessed double-door entrance in large brick arch with Court House banner, stone basement. Front south.

## Match decision

Chosen GERS `a98a55f7-0058-4156-be8d-d50d730a3276` v4, score 39.3, dist 0.7 m,
area 651.4 m², sources Microsoft ML Buildings. score 39.3 dist 0.7m, margin 31.1 over west jail candidate; 39.7x17.4m fits nine-bay courthouse. Identity confident.
Anchor = footprint ring vertex-mean (-96.19314418, 45.01507125), never the NRHP point
(-96.19310769399999, 45.01501866600006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 39.7×17.4 m block on footprint axes
   (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 10.5 m / total 13.0 m from nomination form and
photo proportion. Gaps/inference: Tower height from photo proportion; side bays follow documented similar design; clock face simplified disc. Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient
(except text-only label above where stated).

## Judge reviews

# Judge review — lac_qui_parle 85001759

Judge: mn16j (separate judge, did not sculpt; session 56ca4466-4153-498f-ba53-1d9c543e3f2a). Evidence: nomination Section 7 + Photos from cache-mn16 (text-only where README labels it), README match decision, render of candidate.gltf vs photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/4/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: projecting gables at outer bays missing; tower belfry/clock detail crude and west chimney undocumented
footprintProblem: none

Critique: Nine-bay south front, arched upper/rectangular lower windows, dormers above 3rd/7th bays, central tower with pyramidal spire and clock disc, belt courses and stone basement present. Hip roof too plain/long. Detail: regular bays, spire is spire not statue, Court House banner lettering absent.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; HELD models need a fix round addressing the largest discrepancy, then separate re-judge.
