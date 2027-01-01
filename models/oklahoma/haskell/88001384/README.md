---
nrhp_ref: '88001384'
name: Stigler School Gymnasium--Auditorium
state: oklahoma
county: haskell
city: Stigler
address: Fourth and E Sts.
gers_id: feabad10-b6d6-4a26-a0fe-09d2cf8d0444
overture_version: 4
status: finished
held_reason: null
lon: -95.12801185
lat: 35.25846312
eave_height_m: 4.5
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001384.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001384.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001384
sculpt: sculpt.py
anchor:
  lon: -95.12801185
  lat: 35.25846312
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008fbb52e02ec857c00b1060ec18a1414074acf7c033c857c0cf81e50819a1414080e4e7d033c857c0fda8e1b611a141409bf342f02ec857c0cdf6329b11a141408fbb52e02ec857c00b1060ec18a14140
  bbox:
  - -95.1281626
  - 35.2583498
  - -95.1278611
  - 35.2585765
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001384 — Stigler School Gymnasium--Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok2-4)

1936 Stigler gym/auditorium with classrooms: single story 83x86 ft, rusticated/coursed native sandstone (many black), arched roof except flat over classrooms, Art Deco parapets and pilasters, east entry recessed behind arch, casement panes painted white. Photos 45-A/45-B viewed.

## Match decision

Chosen GERS `feabad10-b6d6-4a26-a0fe-09d2cf8d0444` v4, score 35.0, dist 5.0 m,
area 668.2 m², sources Microsoft ML Buildings. score 35.0, dist 5.0 m, area 668.2 m2 vs nomination 83x86 ft=663 m2, margin 13.9; footprint 27.1x24.7 m.
Anchor = footprint ring vertex-mean (-95.12801185, 35.25846312), never the NRHP point
(-95.12801642099998, 35.258620145000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.1×24.7 m on footprint axes
   (u at 179.2°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: parapets/bands, chimneys, porch/canopy/sign bands as documented;
   lettering not modelled.

Heights eave 4.5 m / total 6.3 m from nomination dimensions and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient for this building.

## Judge reviews

# Judge review - 88001384 (independent judge, ok2-3/4, separate from sculptor)

Scores: 3/3/3/4/5 = 3.60
Verdict: PASS
Largest discrepancy: arched roof approximated as shallow gable/flat behind parapet
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7 + Photos from sculptor cache (cache-ok2-3/cache-ok2-4) vs render of candidate.gltf; README match decision checked. Identity_held / not-digitized flags carried where sculptor recorded them - not upgraded by this judge.

83x86ft footprint matches nomination area almost exactly (668 vs 663m2); rusticated native sandstone, Art Deco parapet/pilasters and recessed arched east entry present. White casements sparse. Regression/detail: openings regular/paired; parapet silhouette correct, roof curve is known approximation.
